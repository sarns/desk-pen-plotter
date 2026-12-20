#!/usr/bin/env python3
"""Browser UI to jog the carriage by hand (runs on the PC, not on the board).

    python3 jog_ui.py                       board on the first /dev/ttyACM*, UI on http://127.0.0.1:8765
    python3 jog_ui.py --port /dev/ttyACM1 --http-port 9000

For commissioning the BTT SKR Pico with stock MicroPython, before the real
firmware is ported. The script talks to the board over the raw REPL: it loads a
small helper into the board's RAM (nothing is written to flash), sets both
TMC2209 over UART (1/16 microsteps, ~0.77 A run, ~0.39 A hold, StealthChop) and
stops if a driver does not confirm.

End switches (ADR 0010): X at the left end (-X), Y at the rear (+Y), NC contact
to GND, so 1 = triggered or cable off. Every move towards a switch stops as soon
as it reads 1 (checked in the step loop on the board).

Before homing the position is counted from where the carriage stood when the
board was set up (or "Set zero"), and there are no soft limits, only the
switch guard. Homing (ADR 0018: Y first, then X) sets X = 0 at the left switch
(positive to the right) and Y = 0 at the rear switch (negative to the front).
After homing every move is limited to the work area from jog_calibration.json
next to this script ("work_area": {"X": [0, 400], "Y": [-320, 0]}). Without a
work area the limits are 0...X_MAX and -Y_MAX...0 (saved with the "save
maximum" buttons), or 0...500 mm while there is no calibration yet. The page
shows the work area to scale and can move to typed-in coordinates.

Needs pyserial (pip install pyserial).
"""

import argparse
import glob
import json
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import serial

INVERT_X = True   # +X runs the other way round than with A = X + Y
CALIBRATION = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jog_calibration.json")
UNCALIBRATED_MAX = 500.0      # mm from the switch while no maximum is saved
SEARCH_MM, SEARCH_SPEED = 500.0, 10.0
BACKOFF_MM, SLOW_SPEED = 3.0, 2.0

# ---------------------------------------------------------------------------
# Code that runs on the board (MicroPython). Pins: SKR Pico V1.0.
# Motor A = driver X (UART address 0), motor B = driver Y (address 2).
# CoreXY: A moves with (XS*X + Y), B with (XS*X - Y). XS = -1 because +X ran the
# wrong way with XS = +1 (checked by jogging on 2026-12-20); set by INVERT_X above.
# ---------------------------------------------------------------------------
BOARD_CODE = r"""
from machine import UART, Pin
import time
K = 200 * 16 / 40
XS = -1 if INVERT_X else 1
_u = UART(1, baudrate=115200, tx=Pin(8), rx=Pin(9), timeout=50)
def _crc(data):
    c = 0
    for b in data:
        for _ in range(8):
            c = ((c << 1) ^ 0x07) & 0xFF if (c >> 7) ^ (b & 1) else (c << 1) & 0xFF
            b >>= 1
    return c
def _fl():
    while _u.any():
        _u.read()
def _wr(a, r, v):
    d = bytes([5, a, r | 0x80]) + v.to_bytes(4, 'big')
    _fl(); _u.write(d + bytes([_crc(d)])); time.sleep_ms(5); _fl()
def _rd(a, r):
    d = bytes([5, a, r])
    _fl(); _u.write(d + bytes([_crc(d)])); time.sleep_ms(10)
    x = (_u.read() or b'')[4:]
    if len(x) < 8 or _crc(x[:7]) != x[7]:
        return None
    return int.from_bytes(x[3:7], 'big')
_A = (Pin(11, Pin.OUT, value=0), Pin(10, Pin.OUT, value=0))
_B = (Pin(6, Pin.OUT, value=0), Pin(5, Pin.OUT, value=0))
_EN = (Pin(12, Pin.OUT, value=1), Pin(7, Pin.OUT, value=1))
# End switches (X-STOP gpio4, Y-STOP gpio3), NC contact to GND: free = 0, triggered = 1
_SX = Pin(4, Pin.IN, Pin.PULL_UP)
_SY = Pin(3, Pin.IN, Pin.PULL_UP)
def stops():
    print(_SX.value(), _SY.value(), 1 if _EN[0].value() == 0 else 0)
# keep the step count if the helper is loaded again (UI restarted, board not reset)
try:
    pa; pb; homed
except NameError:
    pa = 0
    pb = 0
    homed = 0
def setup():
    for a in (0, 2):
        _wr(a, 0x00, 0x1C0)
        _wr(a, 0x6C, 0x14010053)
        _wr(a, 0x10, 0x00080D06)
        _wr(a, 0x11, 20)
        c = _rd(a, 0x6C)
        if c is None or (c >> 24) & 0x0F != 4:
            raise RuntimeError('driver %d did not confirm 1/16 microsteps' % a)
    print('OK')
def enable(on):
    for e in _EN:
        e.value(0 if on else 1)
    if on:
        time.sleep_ms(100)
def _xy():
    return XS * (pa + pb) / (2 * K), (pa - pb) / (2 * K)
def pos():
    print('%.4f %.4f %d' % (_xy() + (homed,)))
def zero():
    global pa, pb, homed
    pa = 0; pb = 0; homed = 0
    pos()
def setaxis(axis, v):
    # set one coordinate, keep the other (used by homing)
    global pa, pb
    x, y = _xy()
    if axis == 'x':
        x = v
    else:
        y = v
    pa = round((XS * x + y) * K); pb = round((XS * x - y) * K)
    pos()
def goto(x, y, speed, acc):
    # move in a straight line; stop at once if a switch reads 1 while moving towards it
    global pa, pb
    x0, y0 = _xy()
    gx = x < x0 - 1e-6        # towards the X switch (left)
    gy = y > y0 + 1e-6        # towards the Y switch (rear)
    hit = 0; hc = 0
    ta = round((XS * x + y) * K); tb = round((XS * x - y) * K)
    da = ta - pa; db = tb - pb
    na = abs(da); nb = abs(db); n = max(na, nb)
    sa = 1 if da >= 0 else -1; sb = 1 if db >= 0 else -1
    _A[1].value(1 if da >= 0 else 0); _B[1].value(1 if db >= 0 else 0)
    enable(True)
    # steps of the leading motor per mm of carriage travel
    lead = n / max(((x - x0) ** 2 + (y - y0) ** 2) ** 0.5, 1e-6)
    vmax = speed * lead; a = acc * lead; v0 = min(400.0, vmax); v = v0
    ea = eb = 0; ia = ib = 0
    t = time.ticks_us()
    try:
        for i in range(n):
            if (gx and _SX.value()) or (gy and _SY.value()):
                hc += 1
                if hc >= 2:               # two reads in a row, against noise
                    hit = 1 if (gx and _SX.value()) else 2
                    break
            else:
                hc = 0
            ea += na; eb += nb
            if ea >= n:
                ea -= n; _A[0].value(1); ia += 1
            if eb >= n:
                eb -= n; _B[0].value(1); ib += 1
            time.sleep_us(2)
            _A[0].value(0); _B[0].value(0)
            left = n - i
            if v * v / (2 * a) >= left:
                v = max(v - a / v, v0)
            elif v < vmax:
                v = min(v + a / v, vmax)
            t = time.ticks_add(t, int(1000000 / v))
            w = time.ticks_diff(t, time.ticks_us())
            if w > 0:
                time.sleep_us(w)
    finally:
        pa += sa * ia; pb += sb * ib
    x, y = _xy()
    print('%.4f %.4f %d %d' % (x, y, homed, hit))
"""


class Board:
    """MicroPython raw REPL over USB serial."""

    def __init__(self, port):
        self.ser = serial.Serial(port, 115200, timeout=1)
        self.lock = threading.Lock()
        self.ser.write(b"\r\x03\x03")
        time.sleep(0.2)
        self.ser.reset_input_buffer()
        self.ser.write(b"\r\x01")
        self._read_until(b"raw REPL; CTRL-B to exit\r\n>", 3)

    def _read_until(self, end, timeout):
        buf = b""
        deadline = time.monotonic() + timeout
        while not buf.endswith(end):
            if time.monotonic() > deadline:
                raise TimeoutError("board did not answer (got %r)" % buf[-80:])
            buf += self.ser.read(1)
        return buf[: -len(end)]

    def exec(self, code, timeout=120):
        with self.lock:
            data = code.encode()
            for i in range(0, len(data), 256):
                self.ser.write(data[i : i + 256])
                time.sleep(0.01)
            self.ser.write(b"\x04")
            if self.ser.read(2) != b"OK":
                raise RuntimeError("board did not accept the code")
            out = self._read_until(b"\x04", timeout).decode(errors="replace")
            err = self._read_until(b"\x04", timeout).decode(errors="replace")
            self._read_until(b">", 2)
            if err.strip():
                raise RuntimeError(err.strip().splitlines()[-1])
            return out.strip()

    def interrupt(self):
        self.ser.write(b"\x03")


class Abort(Exception):
    pass


class Plotter:
    def __init__(self, board):
        self.b = board
        self.homed = False
        self.abort = False
        self.path_i = 0           # point of the running sequence (1-based), 0 = none
        self.cal = {}
        if os.path.exists(CALIBRATION):
            with open(CALIBRATION) as f:
                self.cal = json.load(f)
        self.x = self.y = 0.0
        self.enabled = False
        self.trusted = True       # False after the motors were switched off
        self.busy = False
        self.message = ""
        self.stops = None         # (x, y): 0 = free, 1 = triggered

    def _pos(self, out):
        v = out.split()
        self.x, self.y, self.homed = float(v[0]), float(v[1]), v[2] == "1"
        return int(v[3]) if len(v) > 3 else 0      # 1 = X switch, 2 = Y switch

    def limits(self):
        """(xmin, xmax, ymin, ymax) or None before homing."""
        if not self.homed:
            return None
        wa = self.cal.get("work_area")
        if wa:
            return (wa["X"][0], wa["X"][1], wa["Y"][0], wa["Y"][1])
        return (0.0, self.cal.get("X_MAX", UNCALIBRATED_MAX), -self.cal.get("Y_MAX", UNCALIBRATED_MAX), 0.0)

    def read_stops(self, force=False):
        if (self.busy and not force) or self.b is None:
            return
        try:
            sx, sy, en = (int(v) for v in self.b.exec("stops()").split())
            self.stops, self.enabled = (sx, sy), bool(en)
        except Exception:
            self.stops = None

    def state(self):
        return {"stops": self.stops, "x": round(self.x, 2), "y": round(self.y, 2), "enabled": self.enabled,
                "trusted": self.trusted, "busy": self.busy, "message": self.message,
                "homed": self.homed, "path_i": self.path_i, "limits": self.limits(), "cal": self.cal}

    def _move(self, x, y, speed, acc=100.0):
        """One move on the board; returns 1/2 if the X/Y switch stopped it."""
        if self.abort:
            raise Abort()
        try:
            return self._pos(self.b.exec("goto(%r, %r, %r, %r)" % (x, y, speed, acc)))
        except RuntimeError as e:
            self._pos(self.b.exec("pos()"))
            if "KeyboardInterrupt" in str(e):
                raise Abort()
            raise

    def goto(self, x, y, speed, acc, strict=False):
        lim = self.limits()
        if strict:
            if not lim:
                raise RuntimeError("Koordinaten anfahren geht erst nach der Referenzfahrt.")
            if not (lim[0] <= x <= lim[1] and lim[2] <= y <= lim[3]):
                raise RuntimeError("X %.1f / Y %.1f liegt außerhalb des Arbeitsbereichs (X %g…%g, Y %g…%g)."
                                   % ((x, y) + tuple(lim)))
        if lim:
            x = max(lim[0], min(lim[1], x))
            y = max(lim[2], min(lim[3], y))
        speed = max(1.0, min(60.0, speed))
        self.busy, self.enabled, self.abort = True, True, False
        self.message = ""
        self.path_i = 0
        try:
            hit = self._move(x, y, speed, acc)
            if hit:
                self.message = "Endschalter %s ausgelöst – gestoppt." % "XY"[hit - 1]
        except Abort:
            self.message = "stopped"
        except RuntimeError as e:
            self.message = str(e)
        finally:
            self.busy = False

    def run_path(self, points, speed, acc=100.0):
        """Move through up to 10 points in order, straight lines, inside the work area."""
        lim = self.limits()
        if not lim:
            raise RuntimeError("Punktfolge geht erst nach der Referenzfahrt.")
        pts = [(float(x), float(y)) for x, y in points]
        if not 1 <= len(pts) <= 10:
            raise RuntimeError("1 bis 10 Punkte erlaubt.")
        for i, (x, y) in enumerate(pts, 1):
            if not (lim[0] <= x <= lim[1] and lim[2] <= y <= lim[3]):
                raise RuntimeError("Punkt %d (X %.1f / Y %.1f) liegt außerhalb des Arbeitsbereichs." % (i, x, y))
        speed = max(1.0, min(60.0, speed))
        self.busy, self.enabled, self.abort = True, True, False
        try:
            for i, (x, y) in enumerate(pts, 1):
                self.path_i = i
                self.message = "Punktfolge: fahre zu Punkt %d von %d …" % (i, len(pts))
                hit = self._move(x, y, speed, acc)
                if hit:
                    self.message = "Endschalter %s ausgelöst – Punktfolge bei Punkt %d gestoppt." % ("XY"[hit - 1], i)
                    return
            self.message = "Punktfolge fertig (%d Punkte)." % len(pts)
        except Abort:
            self.message = "Punktfolge bei Punkt %d gestoppt." % self.path_i
        except RuntimeError as e:
            self.message = str(e)
        finally:
            self.busy = False
            self.path_i = 0

    def _home_axis(self, axis):
        # towards the switch: X to the left (-1), Y to the rear (+1)
        d = -1.0 if axis == "x" else 1.0
        bit = 0 if axis == "x" else 1
        name = axis.upper()

        def rel(mm, speed):
            dx, dy = (d * mm, 0.0) if axis == "x" else (0.0, d * mm)
            return self._move(self.x + dx, self.y + dy, speed)

        self.message = "Referenzfahrt %s …" % name
        self.read_stops(force=True)
        if self.stops and self.stops[bit]:
            rel(-5.0, SEARCH_SPEED)
            self.read_stops(force=True)
            if self.stops and self.stops[bit]:
                raise RuntimeError("Endschalter %s bleibt ausgelöst – Kabel prüfen." % name)
        if not rel(SEARCH_MM, SEARCH_SPEED):
            raise RuntimeError("Endschalter %s nach %d mm nicht erreicht – abgebrochen." % (name, SEARCH_MM))
        rel(-BACKOFF_MM, SEARCH_SPEED)
        if not rel(2 * BACKOFF_MM, SLOW_SPEED):
            raise RuntimeError("Endschalter %s beim langsamen Anfahren nicht ausgelöst." % name)
        self._pos(self.b.exec("setaxis(%r, 0.0)" % axis))
        rel(-BACKOFF_MM, SEARCH_SPEED)

    def home(self):
        self.busy, self.enabled, self.abort = True, True, False
        self.message = ""
        self.b.exec("homed = 0")
        self.homed = False
        try:
            self._home_axis("y")      # ADR 0018: Y first, then X
            self._home_axis("x")
            self._pos(self.b.exec("homed = 1\npos()"))
            self.trusted = True
            self.message = "Referenzfahrt fertig."
        except Abort:
            self.message = "Referenzfahrt gestoppt."
        except RuntimeError as e:
            self.message = str(e)
        finally:
            self.busy = False

    def save_max(self, axis):
        if not self.homed:
            raise RuntimeError("erst Referenzfahrt")
        v = round(self.x if axis == "x" else -self.y, 2)
        if v < 50:
            raise RuntimeError("%s = %.1f mm ist zu klein für ein Maximum" % (axis.upper(), v))
        self.cal["%s_MAX" % axis.upper()] = v
        self.cal["date"] = time.strftime("%Y-%m-%d %H:%M")
        with open(CALIBRATION, "w") as f:
            json.dump(self.cal, f, indent=2)
            f.write("\n")
        self.message = "%s-Maximum %.1f mm gespeichert." % (axis.upper(), v)

    def zero(self):
        self._pos(self.b.exec("zero()"))
        self.trusted = True
        self.message = ""

    def motors(self, on):
        self.b.exec("enable(%s)" % on)
        if self.enabled and not on:
            self.trusted = False
            if self.homed:
                self._pos(self.b.exec("homed = 0\npos()"))
        self.enabled = on


PAGE = r"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Plotter jog</title>
<style>
 body{font-family:system-ui,sans-serif;max-width:520px;margin:24px auto;padding:0 16px;color:#222;background:#f6f6f4}
 h1{font-size:20px;margin:0 0 12px}
 .pos{font:600 28px ui-monospace,monospace;background:#fff;border:1px solid #ddd;border-radius:8px;padding:12px 16px;display:flex;justify-content:space-between}
 .status{min-height:22px;margin:8px 0;font-size:14px}
 .warn{color:#b45309}.err{color:#b91c1c}
 .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:16px 0}
 button{font-size:18px;padding:14px 0;border:1px solid #bbb;border-radius:8px;background:#fff;cursor:pointer}
 button:hover:not(:disabled){background:#eef}
 button:disabled{opacity:.4;cursor:default}
 #stop{background:#dc2626;color:#fff;border-color:#b91c1c;font-weight:700}
 .row{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:10px 0}
 .row label{width:90px;font-size:14px}
 .sel button{font-size:15px;padding:8px 12px}
 .sel button.on{background:#2563eb;color:#fff;border-color:#2563eb}
 .tools button{font-size:14px;padding:10px 12px}
 small{color:#666}
 .stops{font-size:14px}.stop{padding:4px 10px;border-radius:12px;background:#e5e7eb}
 #plan{width:100%;background:#fff;border:1px solid #ddd;border-radius:8px;margin:8px 0;cursor:crosshair}
 .goto input{width:80px;font-size:16px;padding:6px}.goto button{font-size:15px;padding:8px 14px}
 #plist{font:14px ui-monospace,monospace;margin:4px 0;padding-left:28px}
 #plist li{padding:2px 0}#plist li.cur{color:#dc2626;font-weight:700}
 #plist button{font-size:12px;padding:1px 7px;margin-left:8px;border-radius:5px}
 .box{font-size:14px;border-radius:8px;padding:8px 12px;margin:8px 0}
 .box.no{background:#fef3c7;color:#92400e}.box.yes{background:#e0f2fe;color:#075985}
 .stop.free{background:#dcfce7;color:#166534}.stop.hit{background:#fee2e2;color:#991b1b;font-weight:700}
</style></head><body>
<h1>Schlitten verfahren</h1>
<div class="pos"><span>X <span id="x">–</span></span><span>Y <span id="y">–</span></span></div>
<div class="status" id="status"></div>
<div class="row stops"><span>Endschalter</span><span class="stop" id="sx">X –</span><span class="stop" id="sy">Y –</span></div>
<div class="row sel" id="steps"><label>Schritt (mm)</label></div>
<div class="row sel" id="speeds"><label>Tempo (mm/s)</label></div>
<div class="grid">
 <span></span><button class="mv" data-d="0,1">▲ +Y</button><span></span>
 <button class="mv" data-d="-1,0">◀ −X</button><button id="stop">STOP</button><button class="mv" data-d="1,0">+X ▶</button>
 <span></span><button class="mv" data-d="0,-1">▼ −Y</button><span></span>
</div>
<div class="box" id="ref"></div>
<div class="row sel" id="mode"><label>Klick in Plan</label>
 <button data-m="target">Einzelziel</button><button data-m="path">Punktfolge</button></div>
<svg id="plan" viewBox="-30 -22 460 375" xmlns="http://www.w3.org/2000/svg"></svg>
<div id="pathbox" hidden>
 <ol id="plist"></ol>
 <div class="row tools"><button class="mv" id="prun">Punktfolge abfahren</button><button id="pclear">Alle löschen</button>
 <small id="phint"></small></div>
</div>
<div class="row goto"><label>Anfahren</label>
 X <input id="gx" type="number" step="0.1"> Y <input id="gy" type="number" step="0.1">
 <button class="mv" id="go">Anfahren</button></div>
<div class="row tools">
 <button class="mv" id="homing">Referenzfahrt (Y, dann X)</button>
 <button class="mv" id="savex">X-Maximum hier speichern</button>
 <button class="mv" id="savey">Y-Maximum hier speichern</button>
</div>
<div class="row tools">
 <button class="mv" id="home">Zu (0, 0)</button>
 <button id="zero">Hier = (0, 0) setzen</button>
 <button id="on">Motoren an</button>
 <button id="off">Motoren aus</button>
</div>
<p><small>Pfeiltasten verfahren, Esc stoppt. Jede Fahrt Richtung Schalter (−X links, +Y hinten) stoppt, sobald er auslöst.
Nach der Referenzfahrt: X = Abstand vom linken Schalter (nach rechts positiv), Y = 0 am hinteren Schalter, nach vorn negativ.</small></p>
<script>
const STEPS=[0.1,1,10,50], SPEEDS=[5,10,20,40];
let step=10, speed=20, st={};
const $=id=>document.getElementById(id);
function sel(id,vals,get,set){const r=document.getElementById(id);
 vals.forEach(v=>{const b=document.createElement('button');b.textContent=v;
  b.onclick=()=>{set(v);draw()};b.dataset.v=v;r.appendChild(b)});}
sel('steps',STEPS,()=>step,v=>step=v); sel('speeds',SPEEDS,()=>speed,v=>speed=v);
async function api(path,body){const r=await fetch('/api/'+path,{method:body?'POST':'GET',
 headers:{'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});
 st=await r.json(); draw(); return st;}
function draw(){
 document.querySelectorAll('#steps button').forEach(b=>b.classList.toggle('on',+b.dataset.v===step));
 document.querySelectorAll('#speeds button').forEach(b=>b.classList.toggle('on',+b.dataset.v===speed));
 if(st.x===undefined)return;
 $('x').textContent=st.x.toFixed(2); $('y').textContent=st.y.toFixed(2);
 [['sx','X',0],['sy','Y',1]].forEach(([id,n,i])=>{const e=$(id),v=st.stops?st.stops[i]:null;
  e.className='stop'+(v===0?' free':v===1?' hit':'');e.textContent=n+' '+(v===0?'frei':v===1?'AUSGELÖST':'–')});
 const r=$('ref'), c=st.cal||{};
 const cal='Kalibrierung: X-Max '+(c.X_MAX!=null?c.X_MAX+' mm':'–')+', Y-Max '+(c.Y_MAX!=null?c.Y_MAX+' mm':'–')+(c.date?' ('+c.date+')':'');
 if(st.homed){r.className='box yes';const l=st.limits;
  r.textContent='Referenziert. Arbeitsbereich X '+l[0]+'…'+l[1]+' mm, Y '+l[2]+'…'+l[3]+' mm. '+cal}
 else{r.className='box no';r.textContent='Nicht referenziert: keine Software-Grenzen, nur die Endschalter schützen (−X und +Y). Vorsicht Richtung +X und −Y! '+cal}
 const s=document.getElementById('status');
 if(st.error){s.className='status err';s.textContent=st.error}
 else if(st.busy){s.className='status';s.textContent=st.message||'fährt …'}
 else if(st.message){s.className='status warn';s.textContent=st.message==='stopped'?'Gestoppt.':st.message}
 else if(!st.trusted){s.className='status warn';s.textContent='Motoren waren aus – Position evtl. falsch. Mitte neu setzen.'}
 else {s.className='status';s.textContent=st.enabled?'Motoren an (halten)':'Motoren aus'}
 document.querySelectorAll('.mv,#zero,#on,#off').forEach(b=>b.disabled=!!st.busy);
 document.querySelectorAll('#mode button').forEach(b=>b.classList.toggle('on',b.dataset.m===mode));
 $('pathbox').hidden=mode!=='path';
 $('pclear').disabled=!!st.busy;
 if(!st.homed||!pts.length)$('prun').disabled=true;
 if(!st.homed){$('savex').disabled=true;$('savey').disabled=true;$('go').disabled=true}
 plist();
 plan();
}
const NS='http://www.w3.org/2000/svg';let planKey='';
let mode='target', pts=[];
document.querySelectorAll('#mode button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;draw()});
function inArea(x,y){const l=st.limits||[0,400,-320,0];return x>=l[0]&&x<=l[1]&&y>=l[2]&&y<=l[3]}
function plist(){const o=$('plist');o.innerHTML='';
 pts.forEach(([x,y],i)=>{const li=document.createElement('li');li.textContent='X '+x.toFixed(1)+'  Y '+y.toFixed(1);
  if(st.path_i===i+1)li.className='cur';
  const b=document.createElement('button');b.textContent='×';b.className='mv';b.title='Punkt löschen';
  b.onclick=()=>{pts.splice(i,1);draw()};li.append(b);o.append(li)});
 $('phint').textContent=pts.length+'/10 Punkte'+(st.homed?'':' · abfahren erst nach Referenzfahrt');}
function el(t,a,txt){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;return e}
function plan(){const p=$('plan'), l=st.limits||[0,400,-320,0];
 const key=l.join(',');
 if(key!==planKey){planKey=key;p.innerHTML='';
  const w=l[1]-l[0], h=l[3]-l[2];
  p.setAttribute('viewBox',(l[0]-30)+' '+(-l[3]-22)+' '+(w+60)+' '+(h+55));
  for(let x=Math.ceil(l[0]/50)*50;x<=l[1];x+=50){p.append(el('line',{x1:x,x2:x,y1:-l[3],y2:-l[2],stroke:'#e5e7eb'}));
   p.append(el('text',{x:x,y:-l[2]+14,'font-size':10,'text-anchor':'middle',fill:'#666'},x))}
  for(let y=Math.floor(l[3]/50)*50;y>=l[2];y-=50){p.append(el('line',{x1:l[0],x2:l[1],y1:-y,y2:-y,stroke:'#e5e7eb'}));
   p.append(el('text',{x:l[0]-5,y:-y+3,'font-size':10,'text-anchor':'end',fill:'#666'},y))}
  p.append(el('rect',{x:l[0],y:-l[3],width:w,height:h,fill:'none',stroke:'#374151','stroke-width':1.5}));
  p.append(el('text',{x:l[0]+4,y:-l[3]-6,'font-size':11,fill:'#991b1b'},'◤ Schalter (X links, Y hinten)'));
  p.append(el('text',{x:l[1],y:-l[3]-6,'font-size':11,'text-anchor':'end',fill:'#374151'},'hinten'));
  p.append(el('text',{x:(l[0]+l[1])/2,y:-l[2]+28,'font-size':11,'text-anchor':'middle',fill:'#374151'},
   'vorn · X '+l[0]+'…'+l[1]+' mm, Y '+l[2]+'…'+l[3]+' mm'));
  p.append(el('g',{id:'pts'}));
  p.append(el('circle',{id:'tgt',r:4,fill:'none',stroke:'#2563eb','stroke-width':1.5,visibility:'hidden'}));
  p.append(el('circle',{id:'dot',r:5,fill:'#dc2626'}));
 }
 const d=$('dot');d.setAttribute('cx',st.x);d.setAttribute('cy',-st.y);d.setAttribute('fill',st.homed?'#dc2626':'#9ca3af');
 const gx=parseFloat($('gx').value), gy=parseFloat($('gy').value), t=$('tgt');
 if(isFinite(gx)&&isFinite(gy)){t.setAttribute('cx',gx);t.setAttribute('cy',-gy);t.setAttribute('visibility','visible')}
 else t.setAttribute('visibility','hidden');
 if(mode!=='target')t.setAttribute('visibility','hidden');
 const g=$('pts');g.innerHTML='';
 if(mode==='path'&&pts.length){
  g.append(el('polyline',{points:[[st.x,st.y]].concat(pts).map(([x,y])=>x+','+(-y)).join(' '),fill:'none',
   stroke:'#2563eb','stroke-width':1.2,'stroke-dasharray':'4 3'}));
  g.append(el('polyline',{points:pts.map(([x,y])=>x+','+(-y)).join(' '),fill:'none',stroke:'#2563eb','stroke-width':1.5}));
  pts.forEach(([x,y],i)=>{const cur=st.path_i===i+1;
   g.append(el('circle',{cx:x,cy:-y,r:7,fill:cur?'#dc2626':'#2563eb'}));
   g.append(el('text',{x:x,y:-y+3.5,'font-size':9,'text-anchor':'middle',fill:'#fff','font-weight':700},i+1))});
 }
}
$('plan').addEventListener('click',e=>{const p=$('plan'),pt=p.createSVGPoint();pt.x=e.clientX;pt.y=e.clientY;
 const q=pt.matrixTransform(p.getScreenCTM().inverse()), x=Math.round(q.x*10)/10, y=Math.round(-q.y*10)/10;
 if(mode==='target'){$('gx').value=x;$('gy').value=y;plan();return}
 const s=$('status');
 if(st.busy)return;
 if(pts.length>=10){s.className='status err';s.textContent='Höchstens 10 Punkte.';return}
 if(!inArea(x,y)){s.className='status err';s.textContent='Punkt liegt außerhalb des Arbeitsbereichs.';return}
 pts.push([x,y]);draw()});
$('pclear').onclick=()=>{if(!st.busy){pts=[];draw()}};
$('prun').onclick=async()=>{if(st.busy||!st.homed||!pts.length)return;
 st.busy=true;draw();await api('path',{points:pts,speed})};
['gx','gy'].forEach(id=>{$(id).addEventListener('input',plan);
 $(id).addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter')goTo()})});
async function goTo(){if(st.busy||!st.homed)return;
 const x=parseFloat($('gx').value), y=parseFloat($('gy').value), l=st.limits;
 const s=$('status');
 if(!isFinite(x)||!isFinite(y)){s.className='status err';s.textContent='Bitte X und Y eingeben.';return}
 if(x<l[0]||x>l[1]||y<l[2]||y>l[3]){s.className='status err';
  s.textContent='Außerhalb des Arbeitsbereichs: X '+l[0]+'…'+l[1]+', Y '+l[2]+'…'+l[3]+' mm.';return}
 st.busy=true;draw();await api('goto',{x,y,speed,strict:true})}
$('go').onclick=goTo;
async function jog(dx,dy){if(st.busy)return;
 const tx=Math.round((st.x+dx*step)*100)/100, ty=Math.round((st.y+dy*step)*100)/100;
 st.busy=true; draw(); await api('goto',{x:tx,y:ty,speed});}
document.querySelectorAll('.grid .mv').forEach(b=>b.onclick=()=>{const [dx,dy]=b.dataset.d.split(',').map(Number);jog(dx,dy)});
$('home').onclick=async()=>{st.busy=true;draw();await api('goto',{x:0,y:0,speed})};
$('homing').onclick=async()=>{if(!confirm('Referenzfahrt starten? Zuerst Y nach hinten, dann X nach links, je mit 10 mm/s bis zum Schalter.'))return;
 st.busy=true;draw();await api('home',{})};
$('savex').onclick=()=>{if(confirm('X = '+st.x.toFixed(1)+' mm als X-Maximum speichern?'))api('savemax',{axis:'x'})};
$('savey').onclick=()=>{if(confirm('Y-Abstand '+(-st.y).toFixed(1)+' mm als Y-Maximum speichern?'))api('savemax',{axis:'y'})};
$('stop').onclick=()=>fetch('/api/stop',{method:'POST'});
$('zero').onclick=()=>{if(confirm('Aktuelle Position als (0, 0) übernehmen? Die Referenzfahrt gilt danach nicht mehr.'))api('zero',{})};
$('on').onclick=()=>api('motors',{on:true});
$('off').onclick=()=>api('motors',{on:false});
document.addEventListener('keydown',e=>{const k={ArrowUp:[0,1],ArrowDown:[0,-1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key];
 if(k){e.preventDefault();jog(...k)} else if(e.key==='Escape'){fetch('/api/stop',{method:'POST'})}});
draw(); api('state'); setInterval(()=>api('state'),400);
</script></body></html>
"""


def make_handler(plotter):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code, body, ctype="application/json"):
            data = body.encode() if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _state(self, error=None):
            s = plotter.state()
            if error:
                s["error"] = error
            self._send(200, json.dumps(s))

        def do_GET(self):
            if self.path == "/":
                self._send(200, PAGE, "text/html; charset=utf-8")
            elif self.path == "/api/state":
                plotter.read_stops()
                self._state()
            else:
                self._send(404, "{}")

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(n) or b"{}")
            try:
                if self.path == "/api/stop":
                    if plotter.busy:
                        plotter.abort = True
                        plotter.b.interrupt()
                    return self._state()
                if plotter.busy:
                    return self._state("still moving")
                if self.path == "/api/goto":
                    plotter.goto(float(body["x"]), float(body["y"]), float(body.get("speed", 20)),
                                 float(body.get("acc", 100)), bool(body.get("strict")))
                elif self.path == "/api/path":
                    plotter.run_path(body["points"], float(body.get("speed", 20)))
                elif self.path == "/api/home":
                    plotter.home()
                elif self.path == "/api/savemax":
                    plotter.save_max("y" if body.get("axis") == "y" else "x")
                elif self.path == "/api/zero":
                    plotter.zero()
                elif self.path == "/api/motors":
                    plotter.motors(bool(body.get("on")))
                else:
                    return self._send(404, "{}")
                self._state()
            except Exception as e:  # report to the page instead of dropping the request
                self._state(str(e))

    return Handler


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", default=None, help="serial port of the board (default: first /dev/ttyACM*)")
    ap.add_argument("--host", default="127.0.0.1", help="address the UI listens on")
    ap.add_argument("--http-port", type=int, default=8765)
    args = ap.parse_args()
    if args.port is None:
        ports = sorted(glob.glob("/dev/ttyACM*"))
        if not ports:
            raise SystemExit("no board found (/dev/ttyACM*): plugged in and powered?")
        args.port = ports[0]
    if not os.access(args.port, os.R_OK | os.W_OK):
        raise SystemExit("no access to %s: run  sudo chmod 666 %s" % (args.port, args.port))
    print("board:", args.port)

    plotter = Plotter(None)
    # bind first: if the UI already runs, stop here before touching the board
    server = ThreadingHTTPServer((args.host, args.http_port), make_handler(plotter))
    board = plotter.b = Board(args.port)
    board.exec("INVERT_X = %s\n" % INVERT_X + BOARD_CODE)
    print("drivers:", board.exec("setup()"))
    plotter._pos(board.exec("pos()"))
    plotter.read_stops()
    print("position from the board: X %.2f Y %.2f, homed: %s" % (plotter.x, plotter.y, plotter.homed))
    print("UI: http://%s:%d  (Ctrl+C to quit, motors are switched off)" % (args.host, args.http_port))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        try:
            board.exec("enable(False)")
            board.ser.write(b"\x02")    # leave the raw REPL
        except Exception:
            pass


if __name__ == "__main__":
    main()
