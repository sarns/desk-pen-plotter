# Desk Pen Plotter

A DIY A3 pen plotter. It uses a CoreXY belt drive, a 2020 aluminium extrusion frame (slot 6) and 3D-printed PETG parts. A BTT SKR Pico V1.0 (RP2040, 4 × TMC2209) is the controller. It runs grblHAL and is operated in the browser with CNCjs on a Raspberry Pi. The mechanics are modelled in SolidCraft, a parametric CAD program.

**Status (2026-12-22):** built and drawing. The plotter runs grblHAL ([ADR 0031](docs/adr/0031-grblhal.md)) with CNCjs; homing, pen lift and a first drawing (60 mm square with diagonals and circle) work on the machine. A pen holder with leaf springs is mounted instead of the one with steel pins; see [its guide](docs/pen-flexure.md). Still open: a belt that jumped in places during an A4 drawing (cause unknown), the run to the edges of the travel range, the size check of the first drawing, drag chains and cable clips. See [open issues](docs/open-issues.md).

![Overview](docs/images/overview-iso.png)

![Travel](docs/images/travel.gif)

## Key specs

| Item | Value |
|---|---|
| Drawing area | 392 × 322 mm. The design target A3 landscape (420 × 297 mm) does not fit in width |
| Travel | CAD model: approx. 430 × 327 mm (X usable approx. 415 mm). Measured 2026-12-22: free to X 397 and Y -327 mm from the zero point; limits set 5 mm before that |
| Frame | 500 × 460 mm |
| Footprint including motors | approx. 564 × 534 mm, 564 × 548 mm with the controller mount |
| Kinematics | CoreXY: 2 fixed NEMA17 motors at the rear, 2 GT2 belts in two planes |
| Guides | MGN12H linear rails (2 × 400 mm Y, 1 × 500 mm X) |
| Pen lift | Servo MG90S; [leaf spring pen holder](docs/pen-flexure.md) (mounted since 2026-12-22) |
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
firmware/README.md     operation and overview
firmware/grblhal/      grblHAL for the SKR Pico: settings, build, flashing, CNCjs (in use)
firmware/tools/        send_grblhal.py, strava_plot.html, map_plot.html (in use); jog_ui.py, send.py, simulation.py (older tools)
firmware/src/          own MicroPython firmware for the Yukon (superseded)
firmware/examples/     test-square.gcode, overall-drawing-a4.gcode
```

## Documentation

- [Mechanical design](docs/design.md): frame, belts, pen carriage, electronics placement, printed parts, fasteners
- [Bill of materials](docs/bom.md): quantities, shops, prices
- [Assembly, step 1: aluminium frame](docs/assembly-frame.md): frame profiles and corner brackets
- [Assembly, step 2: axes and drive](docs/assembly-axes.md): rails, motors, rollers and CoreXY belts
- [Assembly, step 3: pen carriage](docs/assembly-pen.md): gantry, pen holder, servo and springs
- [Leaf spring pen holder](docs/pen-flexure.md) (German): the holder in use, printing, assembly, servo angles
- [Assembly, step 4: electronics](docs/assembly-electronics.md): SKR Pico, wiring, switches and cable routing
- [Overall drawing GES-01](docs/overall-drawing.pdf): A4, scale 1:5, main dimensions and parts (German)
- [Exploded view](docs/exploded-overview.pdf): A3 drawing, labelled with BOM positions
- [Wiring](docs/wiring.md): connections, cable lengths, pin assignment, [SKR Pico connection image](docs/images/skr-pico-connections.png)
- [Verification](docs/verification.md): what was checked in CAD and on the machine
- [Open issues](docs/open-issues.md): open points and known risks
- [Architecture decision records](docs/adr/README.md): why the design is the way it is
- [Firmware and operation](firmware/README.md), [grblHAL setup](firmware/grblhal/README.md)
- Making drawings: [Strava activities and GPX tracks](docs/strava-plot.md), [maps](docs/map-plot.md)

## Getting started

The order for building one:

1. Print the parts in [print/](print/) (see [design.md](docs/design.md#printed-parts)).
2. Order the parts from the [bill of materials](docs/bom.md). Note the open points in [open-issues.md](docs/open-issues.md).
3. Assemble in this order:
   1. [Aluminium frame](docs/assembly-frame.md)
   2. [Axes and CoreXY drive](docs/assembly-axes.md)
   3. [Pen carriage](docs/assembly-pen.md)
   4. [Electronics](docs/assembly-electronics.md), using [wiring.md](docs/wiring.md)
4. Flash grblHAL and commission the machine with [firmware/grblhal/README.md](firmware/grblhal/README.md). Daily operation is in [firmware/README.md](firmware/README.md).
