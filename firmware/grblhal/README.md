# grblHAL on the SKR Pico

The plotter runs [grblHAL](https://github.com/grblHAL/RP2040) on the BTT SKR Pico instead of a port of the MicroPython firmware in `firmware/src` ([ADR 0031](../../docs/adr/0031-grblhal.md)). **On the board since 2026-12-22:** drivers, switches, directions and homing work on the machine. The pen servo and a first drawing (60 mm square with diagonals and circle) work too. Before that, direction, homing, limits, pen commands and CNCjs were tested in the [grblHAL simulator](https://github.com/grblHAL/Simulator) with a model of this machine (2026-12-22). The simulator does not cover the TMC2209 drivers, the servo signal and the real switches.

While grblHAL is on the board, `tools/jog_ui.py` does not work (it needs MicroPython). Going back takes a few minutes, see the end.

## Files

| File | Purpose |
|---|---|
| `machine.cmake` | all settings of this plotter, with reasons |
| `board-map.patch` | swaps drivers X and Y (reversed X in CoreXY), puts the pen servo on gpio29 |
| `build.sh` | builds the `.uf2` from fixed versions |
| `pi/install-cncjs.sh`, `pi/cncjs.service` | CNCjs web interface on the Raspberry Pi |
| `../tools/send_grblhal.py` | sends a drawing or single commands, translates pen commands |

## Coordinates

After homing (Y first, then X) the carriage stands 3 mm in front of both switches. That is machine position X0 Y0. X counts up to the right, Y counts down to the front. So these values are 3 mm smaller than in the jog UI.

| | Range now | Setting |
|---|---|---|
| X | 0 to 392 mm | `$130=395` (from the switch). Measured: free to 397, 5 mm margin |
| Y | -322 to 0 mm | `$131=325`. Measured: free to -327, 5 mm margin |

For drawings, set the paper origin once to the front left. It is stored on the board:

```
G10 L2 P1 X0 Y-322
```

Then drawings use X 0 to 392 and Y 0 to 322. A target outside the range stops with `ALARM:2`.

## Pen

The servo runs as a "spindle", S is the pulse in microseconds (limited to 1000 to 1760 by `$31` and `$30`):

| Command | Effect |
|---|---|
| `M3 S1500` | pen down |
| `M5` | pen up (`$34`, 8.75 % = 1750 µs) |

After changing `$34` (or any other spindle setting) send Ctrl-X: until then the servo gets no signal.

Add `G4 P0.25` after each so the servo can finish. The values were set on the machine on 2026-12-22 for the leaf spring pen holder with the servo turned by 180°. With another holder or horn position set them again, `$36` must always be `$30` / 200. `M280` is not used: in grblHAL it does not wait for the move before it. Every reset, alarm and program end lifts the pen. A pause (feed hold) does not.

Files with `Z5`/`Z0` go through `send_grblhal.py`. For CNCjs, translate them first:

```bash
python3 firmware/tools/send_grblhal.py --dry-run - drawing.gcode > drawing-grblhal.gcode
```

## Flash

Do this standing at the machine, with the carriage away from the ends.

1. Stop the jog UI: `systemctl --user stop jog-ui` (or end `jog_ui.py`).
2. Put the board in boot mode. With MicroPython on it no jumper is needed: `mpremote bootloader`. If that fails: jumper JP1 on, press RST, take JP1 off again.
3. Copy the file to the drive `RPI-RP2`:

   ```bash
   sudo mount /dev/disk/by-label/RPI-RP2 /mnt
   sudo cp desk-pen-plotter-grblhal.uf2 /mnt/ && sync
   ```

   The board restarts by itself. An "I/O error" at the end is normal. Then `sudo umount /mnt`.

## First start

12 V must be on **before** the board starts. Otherwise the drivers do not answer and run with wrong microsteps. If in doubt, press RST.

```bash
python3 firmware/tools/send_grblhal.py /dev/ttyACM0
```

1. `$I` must show `BTT SKR Pico 1.0` and `KINEMATICS:CoreXY`. The message `Could not communicate with stepper driver!` must **not** appear. If it does, do not move anything: check 12 V, press RST.
2. Until the first homing the board refuses to unlock (`$X` gives `error:46`). For the direction test lift this lock for a moment: `$22=9`, then Ctrl-X. The board can then move at once, and there are no soft limits before homing.
3. `$X`, then `M122` shows the driver state: 770 mA and 16 microsteps for X and Y.
4. Switches: press each one by hand. Each must raise `ALARM:1`; then Ctrl-X and `$X`.
5. Direction, hand on the power switch, at least 2 cm free on every side: `$J=G91 X5 F600` must go right, `$J=G91 Y-5 F600` to the front. If not, stop and check `$3=0`.
6. Lock again: `$22=13`. `$H` homes: Y to the rear, then X to the left.
7. Pen without a pen in it: `M3 S1500`, then narrow down the end positions. Set pen up with `$34` (pulse / 200, so 1750 µs = `8.75`), and the upper stop with `$30` and `$36`. Then Ctrl-X.
8. Set the measured X travel: `$130=<distance from the switch to the stop, minus a few mm>`.
9. Set the paper origin (above), then draw: `send_grblhal.py /dev/ttyACM0 firmware/examples/test-square.gcode`.

## CNCjs on the Raspberry Pi

```bash
./pi/install-cncjs.sh              # installs only, starts nothing
systemctl --user start cncjs       # after flashing; stops the jog UI
systemctl --user enable cncjs      # start with the Pi (then also: disable jog-ui)
```

Open `http://<pi>:8000`, choose controller **Grbl**, port `/dev/ttyACM0`, 115200. CNCjs has no password at first: create a user under Settings > User Accounts before using it. In the simulator, homing, jogging, loading, pausing and finishing a drawing worked with CNCjs 1.14.2.

CNCjs and `send_grblhal.py` cannot use the port at the same time.

## Back to MicroPython

Send `$UF2` (board goes to boot mode), then copy the [MicroPython file for the Pico](https://micropython.org/download/RPI_PICO/) to `RPI-RP2` the same way. The jog UI stores nothing on the board, so nothing else is needed.
