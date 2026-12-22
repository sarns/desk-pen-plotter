# Firmware and operation

The plotter runs [grblHAL](https://github.com/grblHAL/RP2040) on the BTT SKR Pico since 2026-12-22 ([ADR 0031](../docs/adr/0031-grblhal.md)). It is operated in the browser with CNCjs on a Raspberry Pi. Homing, pen lift and a first drawing work on the machine.

**Build, flash, first start, settings and CNCjs setup: [grblhal/README.md](grblhal/README.md).**

## Draw

1. Switch on 12 V **before** the board starts, otherwise the motor drivers do not answer.
2. Open CNCjs (`http://<pi>:8000`), controller **Grbl**, port `/dev/ttyACM0`, 115200.
3. Home with `$H`: Y to the rear, then X to the left.
4. Insert the pen. Move to the front left paper corner, for example `$J=G53 G90 X20 Y-305 F3000`, and lay the paper with its corner under the pen tip.
5. Set the paper origin with the same numbers: `G10 L2 P1 X20 Y-305`. The console must answer `ok`.
6. Load the drawing and press ▶.

In breaks leave the pen down (`M3 S1500`), the leaf springs of the holder creep when they stay lifted.

### After an aborted run

After every abort (alarm, reset, power loss, stop) start cleanly:

1. Press stop (■) in CNCjs, then Reset.
2. Home with `$H`.
3. Set the paper origin again, for example `G10 L2 P1 X20 Y-305`. Without an `ok` in the console the old run is still waiting: repeat step 1.
4. Press ▶.

Otherwise ▶ continues the old run in the middle of a line. The board has forgotten the feed rate by then and reports `error:22`.

### Where drawings come from

- [Strava activities and GPX tracks](../docs/strava-plot.md): `tools/strava_plot.html`
- [Maps](../docs/map-plot.md): `tools/map_plot.html`
- `examples/overall-drawing-a4.gcode`: the [overall drawing](../docs/overall-drawing.pdf) of the plotter for A4 landscape, origin as above

### Files with `Z` moves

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
| `tools/strava_plot.html`, `tools/map_plot.html` | browser pages that make G-code from GPS tracks and maps | in use, no recorded drawing yet |
| `examples/overall-drawing-a4.gcode` | overall drawing GES-01, A4 landscape | usable, no recorded drawing yet |
| `examples/test-square.gcode` | test drawing, 100 mm square with diagonals (pen with `Z`, so send it with `send_grblhal.py`) | usable |
| `tools/jog_ui.py`, `tools/jog_calibration.json` | browser page for jogging and homing during commissioning; needs MicroPython on the board | not usable with grblHAL |
| `src/` | own MicroPython firmware for the earlier Pimoroni Yukon, see [src/README.md](src/README.md) | superseded, only simulated |
| `tools/send.py`, `tools/simulation.py` | sender and PC test for `src/` | superseded |
