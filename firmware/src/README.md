# Old firmware for the Pimoroni Yukon (not in use)

> **Superseded.** The plotter has a BTT SKR Pico and runs grblHAL since 2026-12-22 ([ADR 0031](../../docs/adr/0031-grblhal.md), [../README.md](../README.md)). This guide and the files in this folder were only ever simulated on a PC and are kept for reference.

Firmware: Pimoroni's MicroPython with the Yukon library, with the files from this folder on top. The motion logic (`src/plotter.py`) is checked on the PC in a simulation (`tools/simulation.py`). **Nothing has been tested on the real build yet.** All values marked `CHECK` in `src/config.py` must be set during the first build.

See also: [wiring](../../docs/wiring.md), [ADR 0013: Yukon slot assignment](../../docs/adr/0013-yukon-slot-assignment.md), [ADR 0018: homing Y before X](../../docs/adr/0018-homing-y-before-x.md).

## Files

| File | Purpose | Copy to the Yukon |
|---|---|---|
| `src/main.py` | startup, modules, buttons, USB input | yes |
| `src/plotter.py` | CoreXY, ramps, homing, G-code commands | yes |
| `src/gcode.py` | splits G-code lines into words | yes |
| `src/config.py` | all settings | yes |
| `examples/test-square.gcode` | test drawing (as `drawing.gcode` for button A) | optional |
| `tools/send.py` | send a G-code file from the PC over USB | no |
| `tools/simulation.py` | test without hardware | no |

## Slot assignment

| Slot | Module | Connection |
|---|---|---|
| 1 | Dual Motor / Bipolar Stepper | Motor A (rear left): coil 1 on output 1, coil 2 on output 2 |
| 2 | Dual Motor / Bipolar Stepper | Motor B (rear right), same |
| 3 | Quad Servo Regulated (5 V) | Servo MG90S on output 1 |
| 5 | Quad Servo Direct | End switch X on connector 1, end switch Y on connector 3 |
| 4, 6 | free | |

Why these slots: the stepper motors run on the PWM hardware of the RP2040. Slots 1 and 5 share PWM channels, and so do slots 2 and 6. So the motors go in slots 1 and 2. Slot 5 only uses its pins as inputs, which does not disturb the PWM of slot 1 (Pimoroni's own plotter example does the same). See [ADR 0013](../../docs/adr/0013-yukon-slot-assignment.md).

**Finding the motor coils:** the 17HS4417 motors have open cable ends. Use a multimeter to find the two pairs with approx. 1.5 ohm (usually black/green and red/blue, CHECK). Connect one pair to output 1 and the other to output 2 of the screw terminals.

**End switches:** normally-closed (NC) contact between signal and GND, so on the microswitch terminals C and NC. **Do not connect the middle pin (V+)**: on the Direct module it carries the input voltage (12 V), which would destroy the input. Switch closed = 0, triggered or broken cable = 1.

**Power:** 12 V supply on the Yukon through the XT30 cable (check plus and minus before plugging in). The Yukon takes 5 to 17 V.

## 1. Flash MicroPython

1. Get `pimoroni-yukon-vX.X.X-micropython-with-filesystem.uf2` from [github.com/pimoroni/yukon/releases/latest](https://github.com/pimoroni/yukon/releases/latest) (it contains the library and examples).
2. Connect the Yukon to the PC with USB-C and switch it off with the PWR button (green LED off). Hold BOOT/USER and press PWR. A drive `RPI-RP2` appears.
3. Drag the `.uf2` file onto the drive. Writing the file system can take a few minutes, then the Yukon restarts.
4. The Pimoroni examples stay in the file system. Their own `main.py` is overwritten in the next step.

## 2. Copy the files

Install `mpremote` on the PC (`pip install mpremote`), then in the folder `firmware/src`:

```bash
mpremote cp config.py gcode.py plotter.py main.py :
```

From the folder `firmware`:

```bash
mpremote cp examples/test-square.gcode :drawing.gcode
```

`main.py` starts at every power-up. `mpremote` interrupts it automatically while copying. After a change to `config.py`, copy that file again and restart with `mpremote reset`.

## 3. First start without motors

Only the Yukon with its modules and the power supply, no motors. Watch the output with `mpremote`:

```bash
mpremote reset repl
```

Expected: the library reports the modules per slot (`[Slot1 'Dual Motor'] Initialising ... done` etc.), then `# penplotter ready, 12.0 V`. If it reports a wrong or missing module, something sits in the wrong slot. Leave with Ctrl-].

Then open an input line with `tools/send.py` without a file (on Linux the port is usually `/dev/ttyACM0`, CHECK):

```bash
python3 tools/send.py /dev/ttyACM0
```

`?` shows position and status, `M119` the end switches.

## 4. End switches

1. Switches connected, not pressed: `M119` reports `X:free Y:free`.
2. Press X: `X:triggered`. Same for Y.
3. Pull the cable off one switch: it must report `triggered` (a broken cable is detected).
4. If everything is the other way round, a normally-open (NO) contact is connected instead of the NC one. Rewire the switch to NC.

## 5. Servo and pen positions

1. Servo on slot 3, output 1. No pen, lever loose.
2. `M280 S1500` sets the servo directly (microseconds, 500 to 2500). Find values where the pen is safely up and where it rests on the paper with light pressure.
3. Enter them in `config.py` as `PEN_UP_US` and `PEN_DOWN_US`, copy, restart.
4. Test: `M3` lowers, `M5` lifts. `G0 Z5` lifts, `G0 Z0` lowers.

## 6. Motor direction (without belts!)

Motors connected, belts not yet fitted, shafts clearly visible from above. Before homing, only relative moves up to 50 mm are allowed:

```
G91
G1 X10 F300
G1 Y10 F300
G90
```

Expected (looking at the shafts from above, CHECK, derived from the belt path in the [README](../../README.md)):

| Command | Motor B (right) | Motor A (left) |
|---|---|---|
| +X (right) | counterclockwise | counterclockwise |
| +Y (to the rear) | counterclockwise | clockwise |

Rule: **X = both motors turn the same way, Y = opposite ways.** If it differs, change `config.py`:

| Observation | Fix |
|---|---|
| Opposite for X, same for Y | set `DIRECTION_A` or `DIRECTION_B` of one motor to `-1` |
| Pattern is right, but both directions reversed | flip both `DIRECTION_` values |
| X is right, Y is reversed | `SWAP_MOTORS = True` |

Fix the direction first, then fit the belts. Then repeat slowly with belts: +X must move the carriage to the **right**, +Y must move the gantry to the **rear**.

## 7. Motor current

The DRV8424P on the motor module limits the current in fixed steps (`CURRENT_LIMIT_A`, here 1.143 A; the motors tolerate 1.7 A). The library shapes the microsteps through the PWM duty cycle (`CURRENT_SCALE`). Check:

1. Move back and forth for 10 minutes and touch the motors: hand-warm is good, too hot to touch is too much.
2. If the plotter loses steps (square does not close, drawing shifted), raise `CURRENT_SCALE` in steps of 0.05 or set `CURRENT_LIMIT_A` to 1.611. Do not go higher: the module can deliver 1.6 A continuous current.
3. The Yukon library reports the module temperature. A shutdown because of overtemperature shows in the output of `mpremote repl`.

## 8. Homing

Push the carriage and gantry by hand to the middle. Then press button **B** or send `$H`. Sequence: pen up, Y to the rear until the switch, 3 mm back, approach again slowly, then X to the left the same way. Y goes first so that the pen does not end up in the front corner with the frame bracket when approaching X (see [ADR 0018](../../docs/adr/0018-homing-y-before-x.md)). Afterwards the pen is at X3 Y326.

Stop: press **BOOT** (stops after the current segment). If needed, pull the power supply. If an axis moves the wrong way (away from the switch), press BOOT at once and repeat section 6.

Travel range afterwards: X 1 to 395, Y 3 to 327 mm (`config.py`). The firmware rejects targets outside it (no hard end switches while drawing, only these limits).

## 9. Test drawing

Load A3 landscape, insert the pen, home. Then either press button **A** (draws `drawing.gcode` from the Yukon) or send from the PC:

```bash
python3 tools/send.py /dev/ttyACM0 examples/test-square.gcode
```

Expected: a 100 mm square with both diagonals. Check:

- Sides 100 mm: otherwise `STEPS_PER_MM` is wrong (belt pitch, tooth count).
- Diagonals equally long (141.4 mm): otherwise the gantry is skewed to the frame.
- Corners close: otherwise lost steps (section 7) or belts too loose.

## Supported commands

| Command | Effect |
|---|---|
| `G0` / `G1` X Y Z F | rapid / draw; F in mm/min, capped at 40 mm/s for G1 |
| `G4 P` | dwell, P in seconds |
| `G90` / `G91` | absolute / relative |
| `G21` | mm (G20, inches, is rejected) |
| `G28`, `$H` | homing (unlike Grbl, where G28 moves to a stored position) |
| `Z` | Z > 2.5 pen up, otherwise down; in G91: Z- lowers, Z+ lifts |
| `M3` / `M4` | pen down |
| `M5`, `M2`, `M30` | pen up |
| `M18` / `M84` | motors off (a new homing is needed afterwards) |
| `M114`, `?` | position and status |
| `M119` | end switches |
| `M280 S` | servo directly in microseconds |

`G17`, `G40`, `G49`, `G54`, `G61`, `G64`, `G80`, `G94` (often emitted by Inkscape or vpype) are accepted without effect. Other G-codes give `error`, other M-codes give an "ignored" message.

Replies over USB serial: `ok` after a successful line, `error: ...` after a failed one. Lines starting with `#` are messages.

## Limits of this firmware

- **No look-ahead:** every line starts and ends at 20 mm/s (`START_V`). Curves made of many short pieces become slow as a result. Long lines accelerate up to 40 mm/s.
- **Step pulses in MicroPython:** `OkayStepper` (Pimoroni, the "okay" in the name is intentional) sets every microstep in a timer call. At 60 mm/s rapid speed that is up to 3200 calls per second and motor. Whether this runs without stuttering: CHECK. If there are problems, lower `RAPID` and `MOTOR_MAX`.
- **Microsteps:** 8 software microsteps, so 0.025 mm resolution per motor. That is enough for a pen plotter.
- **No hard limit while drawing**, only the travel range limits after homing.
- If the library is updated, the API of `OkayStepper` may change. Tested against the state of github.com/pimoroni/yukon of 2026-12-08 (commit a57a807), on the PC only.
