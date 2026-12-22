# Firmware and operation

The plotter runs [grblHAL](https://github.com/grblHAL/RP2040) on the BTT SKR Pico since 2026-12-22 ([ADR 0031](../docs/adr/0031-grblhal.md)). It is operated in the browser with CNCjs on a Raspberry Pi. Homing, pen lift and a first drawing work on the machine.

**Build, flash, first start, settings and CNCjs setup: [grblhal/README.md](grblhal/README.md).**

## Draw

1. Switch on 12 V **before** the board starts, otherwise the motor drivers do not answer.
2. Open CNCjs (`http://<pi>:8000`), controller **Grbl**, port `/dev/ttyACM0`, 115200.
3. Home with `$H`: Y to the rear, then X to the left.
4. Insert paper and pen, load the drawing, start.

Files that lift the pen with `Z5`/`Z0` must be translated first, because the pen is controlled with `M3 S1500` (down) and `M5` (up):

```bash
python3 firmware/tools/send_grblhal.py --dry-run - drawing.gcode > drawing-grblhal.gcode
```

Without CNCjs, the same script sends a file directly: `send_grblhal.py /dev/ttyACM0 drawing.gcode`. Only one program can use the port at a time.

## Travel

| | Machine coordinates | Drawing coordinates (paper origin front left) | Setting |
|---|---|---|---|
| X | 0 to 392 mm | 0 to 392 mm | `$130=395` |
| Y | -322 to 0 mm | 0 to 322 mm | `$131=325` |

Measured on 2026-12-22: free to X 397 and Y -327, so there are 5 mm of margin. The limits are set on the board; a run right up to them is not confirmed yet. A3 landscape (420 mm wide) does not fit, A4 does.

## Files

| Path | Purpose | State |
|---|---|---|
| `grblhal/` | settings, board patch, build script, CNCjs setup | in use |
| `tools/send_grblhal.py` | sends a file or single commands to grblHAL, translates pen commands | in use |
| `examples/test-square.gcode` | test drawing, 100 mm square with diagonals (pen with `Z`, so send it with `send_grblhal.py`) | usable |
| `tools/jog_ui.py`, `tools/jog_calibration.json` | browser page for jogging and homing during commissioning; needs MicroPython on the board | not usable with grblHAL |
| `src/` | own MicroPython firmware for the earlier Pimoroni Yukon, see [src/README.md](src/README.md) | superseded, only simulated |
| `tools/send.py`, `tools/simulation.py` | sender and PC test for `src/` | superseded |
