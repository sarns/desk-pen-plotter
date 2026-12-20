#!/usr/bin/env python3
"""Browser UI to jog the carriage by hand (runs on the PC, not on the board).

    python3 jog_ui.py                       board on /dev/ttyACM0, UI on http://127.0.0.1:8765
    python3 jog_ui.py --port /dev/ttyACM1 --http-port 9000

For commissioning the BTT SKR Pico with stock MicroPython, before the real
firmware is ported. The script talks to the board over the raw REPL: it loads a
small helper into the board's RAM (nothing is written to flash), sets both
TMC2209 over UART (1/16 microsteps, ~0.77 A run, ~0.39 A hold, StealthChop) and
stops if a driver does not confirm.

There are no end switches. The position is counted from where the carriage
stands when the script starts (or when "Set zero" is pressed), and the soft
limits (--xlim, --ylim, in mm from that zero) only hold if the carriage really
stood in the middle. Pressing "Motors off" lets the carriage move freely, so
the count may be wrong afterwards.

Needs pyserial (pip install pyserial).
"""

import argparse
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import serial

INVERT_X = True   # +X runs the other way round than with A = X + Y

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
pa = 0
pb = 0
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
def pos():
    print('%.4f %.4f' % (XS * (pa + pb) / (2 * K), (pa - pb) / (2 * K)))
def zero():
    global pa, pb
    pa = 0; pb = 0
    pos()
def goto(x, y, speed, acc):
    global pa, pb
    ta = round((XS * x + y) * K); tb = round((XS * x - y) * K)
    da = ta - pa; db = tb - pb
    na = abs(da); nb = abs(db); n = max(na, nb)
    sa = 1 if da >= 0 else -1; sb = 1 if db >= 0 else -1
    _A[1].value(1 if da >= 0 else 0); _B[1].value(1 if db >= 0 else 0)
    enable(True)
    # steps of the leading motor per mm of carriage travel
    lead = n / max(((x - XS * (pa + pb) / (2 * K)) ** 2 + (y - (pa - pb) / (2 * K)) ** 2) ** 0.5, 1e-6)
    vmax = speed * lead; a = acc * lead; v0 = min(400.0, vmax); v = v0
    ea = eb = 0; ia = ib = 0
    t = time.ticks_us()
    try:
        for i in range(n):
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
    pos()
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


class Plotter:
    def __init__(self, board, xlim, ylim):
        self.b = board
        self.xlim, self.ylim = xlim, ylim
        self.x = self.y = 0.0
        self.enabled = False
        self.trusted = True       # False after the motors were switched off
        self.busy = False
        self.message = ""

    def _pos(self, out):
        self.x, self.y = (float(v) for v in out.split()[-2:])

    def state(self):
        return {"x": round(self.x, 2), "y": round(self.y, 2), "enabled": self.enabled,
                "trusted": self.trusted, "busy": self.busy, "message": self.message,
                "xlim": self.xlim, "ylim": self.ylim}

    def goto(self, x, y, speed, acc):
        x = max(-self.xlim, min(self.xlim, x))
        y = max(-self.ylim, min(self.ylim, y))
        speed = max(1.0, min(60.0, speed))
        self.busy, self.enabled = True, True
        self.message = ""
        try:
            self._pos(self.b.exec("goto(%r, %r, %r, %r)" % (x, y, speed, acc)))
        except RuntimeError as e:
            self.message = "stopped" if "KeyboardInterrupt" in str(e) else str(e)
            self._pos(self.b.exec("pos()"))
        finally:
            self.busy = False

    def zero(self):
        self._pos(self.b.exec("zero()"))
        self.trusted = True

    def motors(self, on):
        self.b.exec("enable(%s)" % on)
        if self.enabled and not on:
            self.trusted = False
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
</style></head><body>
<h1>Schlitten verfahren</h1>
<div class="pos"><span>X <span id="x">–</span></span><span>Y <span id="y">–</span></span></div>
<div class="status" id="status"></div>
<div class="row sel" id="steps"><label>Schritt (mm)</label></div>
<div class="row sel" id="speeds"><label>Tempo (mm/s)</label></div>
<div class="grid">
 <span></span><button class="mv" data-d="0,1">▲ +Y</button><span></span>
 <button class="mv" data-d="-1,0">◀ −X</button><button id="stop">STOP</button><button class="mv" data-d="1,0">+X ▶</button>
 <span></span><button class="mv" data-d="0,-1">▼ −Y</button><span></span>
</div>
<div class="row tools">
 <button class="mv" id="home">Zur Mitte (0, 0)</button>
 <button id="zero">Hier = Mitte setzen</button>
 <button id="on">Motoren an</button>
 <button id="off">Motoren aus</button>
</div>
<p><small>Pfeiltasten verfahren, Esc stoppt. Keine Endschalter: Grenzen ±<span id="lim"></span> mm gelten nur,
wenn der Schlitten beim Start bzw. bei „Mitte setzen“ wirklich mittig stand.</small></p>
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
 $('lim').textContent=st.xlim+' (X) / ±'+st.ylim+' (Y)';
 const s=document.getElementById('status');
 if(st.error){s.className='status err';s.textContent=st.error}
 else if(st.busy){s.className='status';s.textContent='fährt …'}
 else if(st.message){s.className='status warn';s.textContent=st.message==='stopped'?'Gestoppt.':st.message}
 else if(!st.trusted){s.className='status warn';s.textContent='Motoren waren aus – Position evtl. falsch. Mitte neu setzen.'}
 else {s.className='status';s.textContent=st.enabled?'Motoren an (halten)':'Motoren aus'}
 document.querySelectorAll('.mv,#zero,#on,#off').forEach(b=>b.disabled=!!st.busy);
}
async function jog(dx,dy){if(st.busy)return;
 const tx=Math.round((st.x+dx*step)*100)/100, ty=Math.round((st.y+dy*step)*100)/100;
 st.busy=true; draw(); await api('goto',{x:tx,y:ty,speed});}
document.querySelectorAll('.grid .mv').forEach(b=>b.onclick=()=>{const [dx,dy]=b.dataset.d.split(',').map(Number);jog(dx,dy)});
$('home').onclick=async()=>{st.busy=true;draw();await api('goto',{x:0,y:0,speed})};
$('stop').onclick=()=>fetch('/api/stop',{method:'POST'});
$('zero').onclick=()=>{if(confirm('Aktuelle Position als Mitte (0, 0) übernehmen?'))api('zero',{})};
$('on').onclick=()=>api('motors',{on:true});
$('off').onclick=()=>api('motors',{on:false});
document.addEventListener('keydown',e=>{const k={ArrowUp:[0,1],ArrowDown:[0,-1],ArrowLeft:[-1,0],ArrowRight:[1,0]}[e.key];
 if(k){e.preventDefault();jog(...k)} else if(e.key==='Escape'){fetch('/api/stop',{method:'POST'})}});
draw(); api('state'); setInterval(()=>{if(st.busy)api('state')},500);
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
                self._state()
            else:
                self._send(404, "{}")

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(n) or b"{}")
            try:
                if self.path == "/api/stop":
                    if plotter.busy:
                        plotter.b.interrupt()
                    return self._state()
                if plotter.busy:
                    return self._state("still moving")
                if self.path == "/api/goto":
                    plotter.goto(float(body["x"]), float(body["y"]), float(body.get("speed", 20)),
                                 float(body.get("acc", 100)))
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
    ap.add_argument("--port", default="/dev/ttyACM0", help="serial port of the board")
    ap.add_argument("--host", default="127.0.0.1", help="address the UI listens on")
    ap.add_argument("--http-port", type=int, default=8765)
    ap.add_argument("--xlim", type=float, default=200, help="soft limit in X, mm from zero")
    ap.add_argument("--ylim", type=float, default=150, help="soft limit in Y, mm from zero")
    args = ap.parse_args()

    plotter = Plotter(None, args.xlim, args.ylim)
    # bind first: if the UI already runs, stop here before touching the board
    server = ThreadingHTTPServer((args.host, args.http_port), make_handler(plotter))
    board = plotter.b = Board(args.port)
    board.exec("INVERT_X = %s\n" % INVERT_X + BOARD_CODE)
    print("drivers:", board.exec("setup()"))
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
