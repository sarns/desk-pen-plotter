# Verification

State: 2026-12-22. The checks in this file were done in the CAD model or in the PC simulation, except those under [On the machine](#on-the-machine).

Current front travel limit: `gy` = 75 (four standard aluminium corner brackets, [ADR 0017](./adr/0017-standard-corner-brackets.md)).

## On the machine

2026-12-20, stock MicroPython with `firmware/tools/jog_ui.py`:

- XY jog, homing and a 100 mm circle run.
- X travel: 403 mm, measured with the X switch at its old place. The switch then moved 10 mm right; measured again on 2026-12-22, see below.
- Y travel: 343 mm.

2026-12-22, grblHAL ([setup](../firmware/grblhal/README.md)), leaf spring pen holder:

- Switches, directions and homing work.
- Travel, counted from the zero point 3 mm before the switches: free to X 397 and Y -327 mm. Limits set to X 392 and Y -322.
- Pen servo works (down 1500 µs, up 1750 µs).
- First drawing (60 mm square with diagonals and circle) worked.
- Larger A4 test drawing: the belt jumped in places, cause open ([open-issues.md](./open-issues.md#motion)).

Not confirmed yet: a run right up to the limits, and the measured size of the drawn square (should be 60.0 mm, diagonals 84.9 mm).

## What was checked

| Check | Result |
|---|---|
| Interference grid over the whole travel (below) | Only the intended endstop contacts. One collision at `gy` 75 / `cx` -219, avoided by homing Y first ([ADR 0018](./adr/0018-homing-y-before-x.md)). |
| All 16 STL files against the model bodies | Volume difference < 0.01 %, identical bounding boxes |
| Firmware simulation on the PC (homing, CoreXY, test square, travel limits) | Passes |
| Pen lift with springs | No interference at `servo` = -5° and +20° |
| Clearance figures | See below |

## Interference grid

Whole model with corner bridges, drag-chain envelopes, C-shaped gantry plates and the four frame brackets.

| Axis | Values |
|---|---|
| `gy` | 75, 150, 230, 320, 404, 407 |
| `cx` | -219, -215, -100, 0, 100, 215 |

In addition, the four corners of the travel area with `servo` = +20°.

Result:

- Intended contacts of the endstops only: Y at `gy` = 407, X at `cx` = -219.
- One collision at `gy` = 75 and `cx` = -219: the pen hits the frame bracket. This is an overrun over the X switch at the front left. It does not occur in operation because homing moves Y first, to the rear, and only then X to the left ([ADR 0018](./adr/0018-homing-y-before-x.md)).

## Other checks

- Pen lift with springs at `servo` = -5° and +20°: no overlaps.
- Steel pins 45 mm with thicker upper lugs ([ADR 0025](./adr/0025-steel-pins-45mm.md), 2026-12-12): pen carriage and both pins against all other bodies at `gy` 75 / 150 / 230 / 320 / 407 and `cx` -219 / -215 / 0 / 100 / 214 / 219, and with `servo` = +20°: no overlaps except the intended X endstop contact at `cx` = -219. A lower lug made 2 mm thicker downwards instead hit both Y rails at `cx` = ±215 to ±219, so that variant was dropped. New `pen-carriage.stl` against the model: volume difference 0.003 %, same bounding box.
- Two-part carriage ([ADR 0028](./adr/0028-two-part-pen-carriage.md), 2026-12-16, STL booleans with manifold3d, not in SolidCraft): base and module do not overlap; pen holder (down and lifted 5.2 mm) and both Ø 3 × 45 pins against base and module: no overlaps. Lugs and servo frame of the module are identical to the old carriage (lower lugs and left upper lug: volume difference 0); around the servo frame only the joining frame was added, the window stays open. Base and module at `cx` = ±216 / ±219 against the X endstop holder and the gantry plates: no overlaps. Not checked against the full assembly (rails, frame, chains). Update 2026-12-19 (9 mm plate, module and holder 3 mm forward, belt slots 3.0 mm): module identical to the old one moved by 3 mm (volume difference 0); base, module and holder against each other (holder down and lifted) and the pins: no overlaps; against the current gantry brackets and gantry plates at `cx` = 0 / ±215 / ±216 / ±219: no overlaps. At `cx` = −219 the left plate edge is less than 0.5 mm from the endstop console of the left gantry bracket, as before (now over y 198…207 instead of 201…207).
- Controller mount at `gy` = 407 and `cx` = ±215: no overlaps (Yukon variant, 2026-12-10). After the change to the SKR Pico (2026-12-12): mount, board screws and the SKR Pico model (1891 bodies) against all other bodies in the centre position and at `gy` = 407 / `cx` = -215: no overlaps. One pair (mount against a MOSFET on the underside of the board) first failed in the boolean; the MOSFET bounding box (x -97…-94, y 494.8…497.8, z 14.7…16) is 3.9 mm from the standoff axis, the standoff radius is 3 mm.
- Profiles with four slots and the inserted Yukon model (2026-12-10, before the SKR Pico), screws and slot nuts, and gantry plates with tongue: no overlaps in the centre position, in the corner positions and at the X stops (`cx` = ±219), and with `servo` = +20°. The parts inside the GrabCAD Yukon model overlap each other. That is how the downloaded model is made.
- Leaf spring pen holder ([pen-flexure.md](./pen-flexure.md), 2026-12-22): no overlaps with carriage base, servo envelope and pens Ø 8, 10 and 12 at 0, 1, 3 and 6 mm deflection. Whole model at `gy` 78: 1.5 mm clearance to the left corner bracket at `cx` -206, 0.5 mm to the right one at `cx` 209. Forces are from an FEM calculation.
- Idler blocks with foot and feather key at `cx` = ±215.
- After the change to four frame brackets, checked again in the centre position, at `gy` = 75 with `cx` = -215 and 214, at `gy` = 407 with `cx` = 219, and at `gy` = 75 / `cx` = -215 with `servo` = +20°: no overlaps except the Y endstop contact.

## STL files against the model

All 16 STL files in [`print/`](../print/) matched the model bodies in volume and position (volume difference < 0.01 %, identical bounding boxes) before the script-made changes of 2026-12-16 (ADR 0026–0028). `pen-carriage.stl` and `pen-module.stl` no longer match the body `Stiftschlitten`.

## Clearances

| Item | Figure |
|---|---|
| Front travel limit | `gy` = 75. At `gy` = 65 the Ø 10 pen would hit the front bracket. |
| Pen Ø 12 | needs `gy` ≥ approx. 74 by calculation, for the assumed bracket shape |
| Sheet (from y = 45) | does not touch the brackets |
| Motor A shaft (24 mm long) to belt B | only approx. 1 mm by calculation |
| Gantry plate: web to roller | approx. 1.6 mm |
| Gantry plate: web to belt | 1.3 mm (left), 2.3 mm (right) |
| X endstop: switch to stop | triggers at `cx` approx. -206 (until 2026-12-20: -216); the X carriage hits the gantry plate from \|`cx`\| approx. 209.3 (approx. 3 mm overtravel), the gantry roller from `cx` approx. -219 |
| Y endstop: switch to rail end | triggers at `gy` approx. 404, rail end at `gy` approx. 407 |
| X rail length | at least approx. 484 mm (carriage reaches x = ±241.7 at `cx` = ±219) |
| Pen carriage under spring load | pin hangs 2.3 mm free below the top edge of the slot with the pen down |
| Slot nuts of the gantry plates | 0.5 mm apart, valid for slot nuts up to 10 mm long |

## Limits of these checks

- The interference check finds only volumes that penetrate each other. It does not find tight gaps, stiffness problems or tolerances.
- Slot nuts are modelled as simplified boxes, and the drag chains as envelope boxes, not as real chain models.
- Dimensions of the frame brackets (S206WS20A), servo and horn, and rollers are assumed, not measured. See [open-issues.md](./open-issues.md).
- The old own firmware (`firmware/src`, superseded by grblHAL) was verified in simulation only.
