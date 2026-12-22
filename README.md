# Desk Pen Plotter

A DIY A3 pen plotter. It uses a CoreXY belt drive, a 2020 aluminium extrusion frame (slot 6) and 3D-printed PETG parts. A BTT SKR Pico V1.0 (RP2040, 4 × TMC2209) is the controller. The custom MicroPython firmware takes G-code over USB; it was written for the earlier Pimoroni Yukon and still has to be ported to the SKR Pico. The mechanics are modelled in SolidCraft, a parametric CAD program.

**Status (2026-12-22):** built and moving. Frame, axes, belts, motors and both endstops are connected; on 2026-12-20 XY jogging, homing and a 100 mm circle ran with stock MicroPython and `firmware/tools/jog_ui.py`. Nothing has been drawn with a pen yet, the servo/pen module is not reported as tested, and drag chains and cable clips are not finished. The controller changed from the Pimoroni Yukon to the BTT SKR Pico ([ADR 0024](docs/adr/0024-btt-skr-pico.md)); the own firmware in `firmware/src` is not ported yet and has only been simulated on a PC.

![Overview](docs/images/overview-iso.png)

![Travel](docs/images/travel.gif)

## Key specs

| Item | Value |
|---|---|
| Drawing area | design target A3 landscape, 420 × 297 mm; the full 420 mm width is probably not reachable (see Travel) |
| Travel | CAD model: approx. 430 × 327 mm (X usable approx. 415 mm). Measured 2026-12-20: X 403 mm (with the X switch at its old place), Y 343 mm. The switch then moved 10 mm right; X not re-measured, expected approx. 393 mm |
| Frame | 500 × 460 mm |
| Footprint including motors | approx. 564 × 534 mm |
| Kinematics | CoreXY: 2 fixed NEMA17 motors at the rear, 2 GT2 belts in two planes |
| Guides | MGN12H linear rails (2 × 400 mm Y, 1 × 500 mm X) |
| Pen lift | Servo MG90S with spring-loaded pen holder |
| Controller | BTT SKR Pico V1.0 (RP2040, 4 × TMC2209 via UART, 12/24 V), servo and endstops on the board |
| Homing | 2 endstops (X left, Y rear) |
| Printed parts | 16 parts, own printer with bed of 220 mm or more |
| Cost | approx. €335 including shipping, of which approx. €60 is estimated; about €35 over the €300 budget |

## Repository layout

```
README.md              this file
docs/                  documentation (see below)
docs/adr/              architecture decision records
docs/images/           images
cad/                   SolidCraft model and STEP export
print/                 STL files of the printed parts
firmware/README.md     commissioning guide
firmware/src/          config.py, gcode.py, main.py, plotter.py (still for the Yukon, port to the SKR Pico open)
firmware/tools/        jog_ui.py, send.py, simulation.py (run on the PC)
firmware/examples/     test-square.gcode
```

## Documentation

- [Mechanical design](docs/design.md): frame, belts, pen carriage, electronics placement, printed parts, fasteners
- [Bill of materials](docs/bom.md): quantities, shops, prices
- [Assembly, step 1: aluminium frame](docs/assembly-frame.md): frame profiles and corner brackets
- [Assembly, step 2: axes and drive](docs/assembly-axes.md): rails, motors, rollers and CoreXY belts
- [Assembly, step 3: pen carriage](docs/assembly-pen.md): gantry, pen holder, servo and springs
- [Assembly, step 4: electronics](docs/assembly-electronics.md): SKR Pico, wiring, switches and cable routing
- [Exploded view](docs/exploded-overview.pdf): A3 drawing, labelled with BOM positions
- [Wiring](docs/wiring.md): connections, cable lengths, pin assignment, [SKR Pico connection image](docs/images/skr-pico-connections.png)
- [Verification](docs/verification.md): what was checked in CAD and on the machine
- [Open issues](docs/open-issues.md): open points and known risks
- [Architecture decision records](docs/adr/README.md): why the design is the way it is
- [Firmware and commissioning](firmware/README.md)

## Getting started

The order for building one:

1. Print the parts in [print/](print/) (see [design.md](docs/design.md#printed-parts)).
2. Order the parts from the [bill of materials](docs/bom.md). Note the open points in [open-issues.md](docs/open-issues.md).
3. Assemble in this order:
   1. [Aluminium frame](docs/assembly-frame.md)
   2. [Axes and CoreXY drive](docs/assembly-axes.md)
   3. [Pen carriage](docs/assembly-pen.md)
   4. [Electronics](docs/assembly-electronics.md), using [wiring.md](docs/wiring.md)
4. Install the firmware and commission the machine with [firmware/README.md](firmware/README.md). Note: the firmware still targets the Yukon and must be ported to the SKR Pico first. Until then, XY motion and homing have been run with stock MicroPython and `firmware/tools/jog_ui.py`.
