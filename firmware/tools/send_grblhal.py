#!/usr/bin/env python3
"""Send G-code to the plotter running grblHAL (runs on the PC or the Pi, not on the board).

    python3 send_grblhal.py /dev/ttyACM0 drawing.gcode                    draw a file
    python3 send_grblhal.py /dev/ttyACM0                                  type lines by hand
    python3 send_grblhal.py --dry-run - drawing.gcode                     only print the lines

The pen servo is the "spindle" of grblHAL (see firmware/grblhal/README.md). So this
script translates the pen commands in a file:

    Z above 2.5 (or M5)   -> M5, then a pause       pen up
    Z up to 2.5 (or M3)   -> M3 S<pulse>, pause     pen down (--pen-down, microseconds)

In G91 a negative Z lowers the pen, a positive Z lifts it. All other lines go out as they
are. Every line waits for "ok". On an error or alarm sending stops and the pen goes up.
Ctrl-C stops the machine (feed hold, then reset: pen up, position stays valid).

Needs pyserial (pip install pyserial).
"""

import argparse
import re
import sys
import time

Z_THRESHOLD = 2.5
WORD = re.compile(r"([A-Z])\s*([-+]?(?:\d+\.?\d*|\.\d+))")


class SendError(Exception):
    pass


def clean(line):
    """Remove comments and spaces around the line."""
    return re.sub(r"\([^)]*\)", "", line.split(";", 1)[0]).strip()


class PenTranslator:
    """Replaces Z, M3, M4 and M5 by pen commands for grblHAL."""

    def __init__(self, pen_down, pause):
        self.down_cmd = "M3 S%g" % pen_down
        self.pause = "G4 P%g" % pause
        self.relative = False
        self.down = None                      # unknown until the first command

    def _pen(self, down):
        if down == self.down:
            return []
        self.down = down
        return [self.down_cmd if down else "M5", self.pause]

    def line(self, text):
        text = clean(text).upper()
        if not text or text.startswith("$"):
            return [text] if text else []
        words = [(letter, float(number), letter + number) for letter, number in WORD.findall(text)]
        pen = None
        keep = []
        for letter, value, _ in words:
            if letter == "G" and value in (90, 91):
                self.relative = value == 91
        has_pen_m = any(letter == "M" and value in (3, 4, 5) for letter, value, _ in words)
        for letter, value, raw in words:
            if letter == "Z":
                if not self.relative:
                    pen = value <= Z_THRESHOLD
                elif value:
                    pen = value < 0
            elif letter == "M" and value in (3, 4, 5):
                pen = value != 5
            elif letter == "S" and has_pen_m:
                pass                          # the pulse width comes from --pen-down
            else:
                keep.append(raw)
        out = self._pen(pen) if pen is not None else []
        if keep:
            out.append(" ".join(keep))
        if any(letter == "M" and value in (2, 30) for letter, value, _ in words):
            self.down = False                 # program end lifts the pen
        return out


class Plotter:
    def __init__(self, port):
        import serial
        self.ser = serial.serial_for_url(port, 115200, timeout=0.2)
        time.sleep(0.5)
        self.ser.reset_input_buffer()

    def read(self):
        return self.ser.readline().decode("utf-8", "replace").strip()

    def status(self, timeout=3):
        """Machine state, e.g. "Idle", "Run", "Alarm", "Hold:0" (stands still), "Hold:1" (slowing down)."""
        self.ser.write(b"?")
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            line = self.read()
            if line.startswith("<"):
                return re.split(r"[|>]", line[1:])[0]
            if line.startswith("ALARM"):
                raise SendError(line)
        raise SendError("no status report from the board (is grblHAL on it?)")

    def send(self, line):
        self.ser.write((line + "\n").encode())
        while True:                           # long moves may take minutes
            answer = self.read()
            if answer == "ok":
                return
            if answer.startswith(("error", "ALARM")):
                raise SendError("%s (line: %s)" % (answer, line))
            if answer:
                print(answer)

    def wait_idle(self):
        while True:
            state = self.status()
            if state in ("Idle", "Check"):
                return
            if state.split(":")[0] in ("Alarm", "Hold", "Door"):
                raise SendError("machine is in state %s" % state)
            time.sleep(0.3)

    def stop(self):
        """Feed hold until the machine stands still, then reset (lifts the pen)."""
        self.ser.write(b"!")
        end = time.monotonic() + 5
        while time.monotonic() < end:
            try:
                if self.status(1) not in ("Run", "Hold:1"):
                    break
            except SendError:
                break
            time.sleep(0.1)
        self.ser.write(b"\x18")


def send_file(plotter, lines):
    state = plotter.status()
    if state != "Idle":
        raise SendError("machine is in state %s, home first ($H)" % state)
    start = time.time()
    for number, line in enumerate(lines, 1):
        plotter.send(line)
        print("\r%d/%d" % (number, len(lines)), end="", flush=True)
    plotter.wait_idle()
    print("\ndone in %.0f s" % (time.time() - start))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("port")
    p.add_argument("file", nargs="?")
    p.add_argument("--pen-down", type=float, default=1500, help="servo pulse for pen down in microseconds")
    p.add_argument("--pause", type=float, default=0.25, help="seconds to wait after moving the pen")
    p.add_argument("--dry-run", action="store_true", help="print the translated lines, do not send")
    args = p.parse_args()

    lines = []
    if args.file:
        pen = PenTranslator(args.pen_down, args.pause)
        with open(args.file) as f:
            lines = [out for line in f for out in pen.line(line)]
    if args.dry_run:
        print("\n".join(lines))
        return 0

    plotter = Plotter(args.port)
    try:
        if args.file:
            send_file(plotter, lines)
        else:
            while True:
                line = input("> ").strip()
                try:
                    if line == "?":
                        print(plotter.status())
                    elif line:
                        plotter.send(line)
                except SendError as error:
                    print(error)
    except EOFError:
        pass
    except KeyboardInterrupt:
        plotter.stop()
        print("\nstopped, pen up")
        return 1
    except SendError as error:
        plotter.stop()
        print("\nstopped: %s" % error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
