#!/usr/bin/env python3
"""Checks plotter.py on the PC without hardware.

Simulates two stepper motors (with the resolution of the Pimoroni library), the
CoreXY belt drive, the two end switches and the servo. Homes from a random
start position, draws examples/test-square.gcode and drives to the corners of
the travel range. The end stops of the simulated machine do not come from
config.py but from the measured travel in jog_calibration.json, so a travel
range in config.py that is too large is reported as an error.

    python3 firmware/tools/simulation.py
"""

import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIRMWARE = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(FIRMWARE, "src"))

import config as C           # noqa: E402
import plotter as P          # noqa: E402

P.sleep_ms = lambda ms: None

CALIBRATION = os.path.join(HERE, "jog_calibration.json")
# This X travel was measured before the X switch moved 10 mm to the right.
# It is reduced here until a newer calibration is saved.
OLD_X_CALIBRATION = "2026-12-20 21:39"
X_SWITCH_SHIFT = 10.0


def measured_travel():
    """Real travel in mm from the switches to the opposite stops (X, Y)."""
    with open(CALIBRATION) as file:
        data = json.load(file)
    x = data["X_MAX"]
    if data["date"] <= OLD_X_CALIBRATION:
        x -= X_SWITCH_SHIFT
        print("note X travel %.0f mm is an estimate: %.0f mm measured before the switch moved"
              % (x, data["X_MAX"]))
    return x, data["Y_MAX"]


class FakeStepper:
    """Like OkayStepper: position in microsteps, targets are truncated."""

    def __init__(self):
        self.micro = 0
        self.moves = []

    def _micro(self, unit):
        return int(unit * C.STEPS_PER_MM * C.MICROSTEPS)

    def unit_diff(self, unit):
        return (self._micro(unit) - self.micro) / (C.STEPS_PER_MM * C.MICROSTEPS)

    def move_to(self, unit, duration):
        assert duration > 0
        target = self._micro(unit)
        self.moves.append((abs(target - self.micro), duration))
        self.micro = target

    def wait_for_move(self):
        pass

    def mm(self):
        return self.micro / (C.STEPS_PER_MM * C.MICROSTEPS)


class Machine:
    """True carriage position from the motor travel."""

    def __init__(self, start_x, start_y):
        self.sx = start_x             # true position in mm (0 = switch point X, as in config)
        self.sy = start_y
        self.a = FakeStepper()
        self.b = FakeStepper()

    def position(self):
        da = self.a.mm() / C.DIRECTION_A
        db = self.b.mm() / C.DIRECTION_B
        return self.sx + (da + db) / 2, self.sy + (db - da) / 2

    def switch_x(self):
        return self.position()[0] <= C.X_SWITCH

    def switch_y(self):
        return self.position()[1] >= C.Y_SWITCH


class FakeServo:
    def __init__(self):
        self.us = None

    def pulse(self, us):
        self.us = us


def check(condition, text):
    if not condition:
        raise SystemExit("ERROR: " + text)
    print("ok   " + text)


def main():
    random.seed(1)
    travel_x, travel_y = measured_travel()
    stop_right = C.X_SWITCH + travel_x
    stop_front = C.Y_SWITCH - travel_y
    for run in range(5):
        start = (random.uniform(20, stop_right - 15), random.uniform(10, C.Y_SWITCH - 5))
        m = Machine(*start)
        servo = FakeServo()
        p = P.Plotter(m.a, m.b, servo, m.switch_x, m.switch_y, lambda: None, lambda: None)

        # before homing: absolute moves forbidden, short relative moves allowed
        try:
            p.execute("G0 X100 Y100")
            check(False, "absolute move without homing rejected")
        except P.PlotterError:
            pass
        p.execute("G91")
        p.execute("G1 X10 F600")
        p.execute("G90")
        x, y = m.position()
        check(abs(x - start[0] - 10) < 0.05 and abs(y - start[1]) < 0.05,
              "Run %d: G91 X10 moves only X (%.2f, %.2f)" % (run, x - start[0], y - start[1]))

        p.execute("$H")
        x, y = m.position()
        check(abs(x - p.x) < 0.08 and abs(y - p.y) < 0.08,
              "Run %d: position is correct after homing (%.3f/%.3f vs %.3f/%.3f)"
              % (run, x, y, p.x, p.y))

        # drawing
        down = []
        with open(os.path.join(FIRMWARE, "examples", "test-square.gcode")) as file:
            for line in file:
                p.execute(line)
                if p.pen_down:
                    down.append(m.position())
                x, y = m.position()
                in_sync = abs(x - p.x) < 0.08 and abs(y - p.y) < 0.08
                if not in_sync:
                    raise SystemExit("ERROR: deviation at '%s': %.3f/%.3f vs %.3f/%.3f"
                                     % (line.strip(), x, y, p.x, p.y))
        xs = [u[0] for u in down]
        ys = [u[1] for u in down]
        check(abs(min(xs) - 165) < 0.08 and abs(max(xs) - 265) < 0.08 and
              abs(min(ys) - 120) < 0.08 and abs(max(ys) - 220) < 0.08,
              "Run %d: square 165..265 x 120..220 drawn" % run)
        check(servo.us == C.PEN_UP_US, "Run %d: pen up at the end" % run)

        # step rate per motor
        rate = max(n / d for n, d in m.a.moves + m.b.moves if n)
        limit = C.MOTOR_MAX * C.STEPS_PER_MM * C.MICROSTEPS
        check(rate <= limit * 1.001,
              "Run %d: highest rate %.0f microsteps/s (limit %.0f)" % (run, rate, limit))

        # travel range
        try:
            p.execute("G0 X500 Y10")
            check(False, "move outside the range rejected")
        except P.PlotterError:
            pass

    # corners of the travel range against the real stops
    corners = []
    for cx in (C.X_MIN, C.X_MAX):
        for cy in (C.Y_MIN, C.Y_MAX):
            p.execute("G0 X%g Y%g" % (cx, cy))
            corners.append(m.position())
    check(min(c[1] for c in corners) >= stop_front - 0.08,
          "Y_MIN %.1f is behind the front stop (Y %.1f)" % (C.Y_MIN, stop_front))
    right = max(c[0] for c in corners)
    if right > stop_right + 0.08:
        raise SystemExit("ERROR: X_MAX %.1f in config.py is beyond the right stop (X %.1f)"
                         % (C.X_MAX, stop_right))
    check(True, "X_MAX %.1f is before the right stop (X %.1f)" % (C.X_MAX, stop_right))

    print("\nall checks passed")


if __name__ == "__main__":
    main()
