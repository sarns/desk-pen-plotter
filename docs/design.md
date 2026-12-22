# Mechanical design

State: 2026-12-22. Everything described here is modelled in CAD. The plotter is built and moves; a first drawing worked on 2026-12-22, drag chains and cable clips are not finished. Quantities and prices are in the [bill of materials](./bom.md). The reasoning behind the main choices is in the [decision records](./adr/README.md).

![Overview](./images/overview-iso.png)

## Key points

| Topic | Decision |
|---|---|
| Kinematics | CoreXY: 2 fixed NEMA17 motors at the rear, 2 GT2 belts in two planes ([ADR 0008](./adr/0008-corexy-two-belt-planes.md)) |
| Frame | Aluminium profile 2020, slot 6 ([ADR 0005](./adr/0005-aluminium-extrusion-frame.md)) |
| Guides | Linear rails MGN12H (2 × 400 mm Y, 1 × 500 mm X) ([ADR 0003](./adr/0003-belt-drive-linear-rails.md)) |
| Pen | Servo MG90S ([ADR 0009](./adr/0009-servo-pen-lift-springs.md)) |
| Endstops | 2 pieces (X left, Y rear) for homing ([ADR 0010](./adr/0010-endstops-nc-x-left-y-rear.md)) |
| Electronics | BTT SKR Pico V1.0 (RP2040, 4 × TMC2209), servo and endstops on the board ([ADR 0024](./adr/0024-btt-skr-pico.md)) |
| Printed parts | Own printer, bed of 220 mm or more |
| Budget | up to approx. €300 (the current list is above it, see the [BOM](./bom.md)) |

## Dimensions

| Dimension | Value |
|---|---|
| Frame outside | 500 × 460 mm |
| Total footprint with motors | approx. 564 × 534 mm |
| Travel | 430 × 332 mm by model limits (A3 landscape: 420 × 297 mm); usable X is less, see below |
| Limits in the model | `cx` -215 to 215, `gy` 75 to 407 |
| Usable X (CAD) | approx. 415 mm: from the X switch (`cx` ≈ -206) to the gantry plate (\|`cx`\| ≈ 209.3) |
| Measured 2026-12-22 | free to X 397, Y -327 mm (zero is 3 mm before the switches). Limits X 0 to 392, Y -322 to 0, see [firmware/README.md](../firmware/README.md#travel) |
| Belt plane A (red) | 68 mm above the table (69 mm at the gantry since 2026-12-17, see [Gantry brackets](#gantry-brackets)) |
| Belt plane B (green) | 79 mm above the table (80 mm at the gantry) |

The usable Y travel after homing is quoted as approx. 327 mm elsewhere in this repository (`Y_MAX` in `config.py` is 327.0). The 332 mm figure is the raw range of the model limits. On the machine, X is free for approx. 400 mm and Y for approx. 330 mm from the switch (2026-12-22, with the leaf spring pen holder). Why X is approx. 15 mm less than in CAD is unexplained. A3 landscape needs 420 mm in X, so it does not fit.

## Endstops

Requirement: the plotter finds its own zero after power-up, so the software is always calibrated to the same position.

- One micro switch KW4-3Z-3 each for X and Y (20 × 10 × 6.4 mm, metal lever). Measured 2026-12-20: holes Ø approx. 2.5, 2.6 mm from the contact side, spacing 9.5 mm (confirmed with the test plate). The switch is pushed onto two printed pins Ø 2.4 × 6 ([ADR 0030](./adr/0030-endstop-switch-on-pins.md)). They are wired as normally closed (NC) against GND, so a cable break looks like a triggered switch ([ADR 0010](./adr/0010-endstops-nc-x-left-y-rear.md), [ADR 0019](./adr/0019-kw4-endstop-switch.md)).
- **X:** left, triggers at `cx` approx. -206 since 2026-12-20 (switch moved 10 mm right: before, at `cx` approx. -216, the pen carriage hit the Y carriage before the switch triggered). The limit on the right is set in grblHAL with `$130=395`.
- **Y:** rear, triggers at `gy` approx. 404. The Y carriage reaches the rail end at `gy` approx. 407. There is no room at the front, where the pen would hit the frame brackets.
- Homing runs with the pen raised: Y first towards the rear, then X to the left ([ADR 0018](./adr/0018-homing-y-before-x.md)). Afterwards the travel limits apply. With the Y switch at the rear, the front limit stays at `gy` ≥ 75 (≥ 78 since 2026-12-19, because the pen module sits 3 mm further forward; `Y_MIN` = 3.0). Y travel is then about 324 mm (A3 needs 297 mm).
- The firmware side is in [firmware/README.md](../firmware/README.md).

The X switch sits on a console of the left gantry bracket, in front of the left end of the gantry profile (since 2026-12-17, [ADR 0029](./adr/0029-gantry-brackets-with-walls.md); before that on `Endschalterhalter_X`, screwed into the profile end). The left edge of the pen carriage triggers it. `Endschalterhalter_Y` sits on the rear profile. The rear edge of the left gantry bracket triggers it.

The endstops give the zero point and the travel limits. Steps per millimetre and squareness are calibrated additionally with a drawn test figure.

## Belt path

![Top view](./images/belts-top.png)

The belts lie one above the other and do not cross. B is the mirror image of A.

**Belt A:** carriage → gantry roller left → pulley motor A (rear left) → roller rear right → roller front right (180°) → gantry roller right → carriage.

| Roller | Quantity | Where |
|---|---|---|
| Pulley GT2 20T, 5 mm bore | 2 | motors |
| Toothed idler 20T, 5 mm bore | 6 | all corners, one per gantry end |
| Smooth idler Ø 12, 5 mm bore | 2 | one per gantry end (belt back runs on it) |

Belt length: A approx. 2.0 m, B approx. 2.1 m, plus the ends. Buy at least 4.5 m.

Tensioning: before tightening, push the front idler blocks forward in the profile slot (only a few millimetres of travel).

### Idler block anti-rotation

Each block sits with two M5 screws in the upper slot of the side profile, 15 mm apart. The second screw sits on a 5 mm high foot behind the block, which reaches to y = 29.5. The Y rail starts at y = 30. Under the block, a feather key 5.8 × 1.5 mm runs over the full length in the slot opening. Belt pull can then not turn the block about the screw, and the block can still slide in Y for tensioning. Reasoning: [ADR 0015](./adr/0015-idler-block-anti-rotation.md).

### Y rail centring

![Y rail centring at the four corners](./images/rail-centering.png)

Since 2026-12-16 both ends of each Y rail are held sideways, so the rails sit centred on the side profiles (x = ±240) and parallel ([ADR 0027](./adr/0027-rail-centering.md)). Gap: fork 12.2 mm for the 12 mm rail.

- **Front:** fork on the idler block. Two cheeks beside the rail (y 29…46, z 20…26) and a bridge over the rail start (y 30…36, z 28.4…31). The Y carriage only reaches y ≈ 52.6 at `gy` = 75. The block can still slide forward for belt tension.
- **Rear:** `rail-end-rear.stl` (2 ×) in the upper slot behind the rail end, y 416…458, 6 mm thick, one countersunk M5 × 10 with a hammer nut at y = 445, key in the slot opening. Two flat lips (z 20…22) hold the rail from y 416 to 430. The carriage reaches y = 430 at `gy` = 407 and has about 3 mm clearance above the profile (MGN12H H1 = 3), hence only 2 mm.
- Fit the rails with the front blocks and rear end pieces in place, then tighten the M3 rail screws.
- Built with `cad/rail-centering.py` from the idler block STL state before 2026-12-16. In the SolidCraft master since 2026-12-17 (fork features `ub27_*` on `Umlenkblock_links`/`_rechts`, bodies `Druck_Schienenende_hinten_links`/`_rechts`).

### Roller bearings

All idlers have two pressed-in ball bearings ("dual ball bearing" in the shop). They turn on a fixed M5 screw as axle. Washers and spacer sleeves Ø 8 mm hold them at belt height and touch only the inner ring. The pulleys sit on the motor shafts and run in the motor bearings.

| Rollers | Axle | Support |
|---|---|---|
| front (idler blocks) | cap screw M5 × 16 (DIN 912) from above into a threaded insert in the block, 1 mm washer below | one side only (cantilevered), lever approx. 5 mm above the block top |
| rear (motor mounts) | M5 through the corner bridge into a threaded insert in the motor mount | both sides: motor mount below, corner bridge above ([ADR 0012](./adr/0012-corner-bridges.md)) |
| gantry (toothed and smooth) | M5 × 30 from above, nut in the pocket of the gantry plate | both sides in the C-shaped gantry plate ([ADR 0014](./adr/0014-c-shaped-gantry-plates.md)) |

The front rollers are the only ones supported on one side. At approx. 50 N belt pull (both runs) and a 5 mm lever this is uncritical for the screw and the insert. Whether the roller tilts under load and the belt wanders only shows in operation. If so, add a bridge as at the rear.

### Idler washers

![Idler washer](./images/idler-washer.png)

The M5 axle screw of the front and rear toothed rollers is tightened firmly into the threaded insert. So that the roller still turns, only the inner ring of its bearings may be clamped. Printed stepped washers (`cad/idler-washer.py`) do this: a collar Ø 6.4 × 0.5 mm touches only the inner ring, and the base Ø 9 carries the screw head (DIN 912 M5, head Ø 8.5) or sits on the block. The base stays 0.5 mm clear of the bearing shield, outer ring and pulley flange. Hole Ø 5.3.

- One washer between block (or motor mount) and roller, one under the screw head or corner bridge, collar towards the roller. Secure the screw with medium-strength threadlocker.
- Front idler blocks: 1.0 mm below (replaces the 1 mm washer), 1.5 mm under the screw head. Rear: 1.0 or 1.5 mm, as the metal washers they replace.
- Bearing size is not given by the shop (Roboter-Bausatz RBS12569). The product photos show bearings Ø 10 flush with the flange faces and an inner ring of about Ø 6.5, consistent with 2 × MR105ZZ (5 × 10 × 4). Measure a roller and adjust `BUND_D` if the inner ring is smaller.
- Print in PETG, collar up, 0.1 mm layers (0.2 mm works), 100 % infill.
- Spacer sleeves (`cad/spacer-sleeve.py`, P15): printed instead of the purchased 8 / 5.3 × 12.5 mm sleeve. Ø 8 body, same collar Ø 6.4 × 0.5 towards the roller, the flat end against gantry plate or corner bridge. 12.5 mm for the four gantry rollers and the rear right corner roller; 11.5 mm for rear right once the corners are raised 1 mm (ADR 0029), so no filing. Print standing, collar up, PETG, 0.1 mm layers, 100 % infill.

## Pen carriage

![Pen carriage](./images/pen-carriage.png)

**Mounted since 2026-12-22: a one-part pen holder with leaf springs**, instead of pen module, pen holder, steel pins and compression springs described below. It is screwed to the same carriage base. The servo sits in it turned by 180° and the lift direction is reversed: pen down 1500 µs, pen up 1750 µs. Files: [`cad/pen-flexure.py`](../cad/pen-flexure.py), `print/pen-flexure.stl` and `print/pen-flexure-shim.stl`. Printing, assembly and servo angles: [pen-flexure.md](./pen-flexure.md) (German). It is not in the SolidCraft master.

![Leaf spring pen holder](./images/pen-flexure.png)

- **Two parts** (since 2026-12-16, [ADR 0028](./adr/0028-two-part-pen-carriage.md)): carriage base and pen module, joined in the plane y = 201 (front face of the plate on the X carriage). XY can be built and tested with the base only; the pen module is screwed on later.

![Carriage base and pen module](./images/pen-carriage-split.png)

- **Carriage base** (`pen-carriage.stl`, P1): plate at the front of the X carriage, 9 mm thick since 2026-12-19 (y 198…207), with 4 countersunk M3 × 12 in 90° countersinks (20 × 20 mm pattern), an arm over the gantry to a clamp tower behind it. The tower has one slot per belt plane with GT2 tooth grooves and two M3 clamp screws, so four belt ends in total. The belt slots are 3.0 mm wide and 7.4 mm high per plane (were 1.8 × 6.8, too tight for printed parts). Five blind holes Ø 4.0 × 6.5 take brass inserts M3 × 5.8, melted in from the front and flush, at (x, z) = (±26, 42), (−22, 80), (−22, 100), (−13, 100).
- **Pen module** (`pen-module.stl`, P13): lower and upper lugs for the steel pins and the servo frame, in the same place as before, joined by two posts x ±(23…29), z 29…69 (1 mm beside the pen holder) and an upper block x −29…29, z 69…107 with a Ø 14 clearance round the pen axis (x 0, y = `gy` − 43), so pens Ø 8–12 do not touch the block. Depth y 189…198 (3 mm further forward since 2026-12-19 because of the thicker plate). Since 2026-12-21 the servo window is 13.0 × 23.6 mm with a cable slot (4.6 mm wide, open to the top) in the upper frame bar for the MG90S cable, and the steel pins are glued into Ø 3.4 bores; the pen holder slides on them in bores printed Ø 2.8 and drilled to 3.1 mm after printing (since 2026-12-22; Ø 3.5 printed gave up to about 1 mm play at the pen tip) ([ADR 0028](./adr/0028-two-part-pen-carriage.md)). Fixed with 5 × M3 × 12 from the front into the inserts. The X carriage screws stay reachable with the module fitted. Assemble the module completely on the bench (springs, holder, pins, servo), then screw it on.
- Both parts print lying on the face y = 201, without supports. Made with `cad/pen-carriage-split.py` from the one-part STL. In the SolidCraft master since 2026-12-17 (bodies `Druck_Stiftschlitten` and `Druck_Stiftmodul`, screws `Schrauben_Stiftmodul`), including the updates of 2026-12-19 and 2026-12-21.
- **Pen holder** (`pen-holder.stl`): slides on two steel pins Ø 3 mm. V-seat and M4 clamp screw for pens Ø 8–12 mm.
- **Lift:** servo MG90S. A pin on the servo horn engages a slot in the holder and lifts it at the top edge of the slot. Lift 5.2 mm ([ADR 0009](./adr/0009-servo-pen-lift-springs.md)).
- **Contact force:** on each steel pin sits a compression spring (wire 0.3 mm, outer Ø 4 mm, free length 18 mm) between the upper tab of the carriage and a 5 mm deep pocket in the holder. With the pen down it is compressed to 15 mm, with the pen up to 9.8 mm. With an estimated 0.16 N/mm per spring, the pen presses with approx. 1 N on the paper. When lifting, the servo has to overcome approx. 2.7 N (it delivers approx. 18 N at the horn). With the pen down the pin hangs 2.3 mm free below the top edge of the slot. So the spring presses the pen down, and paper or pen height may vary by up to 2.3 mm. The spring force is calculated, not measured. Pens that press too hard scratch, then use a softer spring.
- **Steel pin assembly** ([ADR 0016](./adr/0016-steel-pins-from-below.md), [ADR 0025](./adr/0025-steel-pins-45mm.md)): standard pins Ø 3 × 45 mm, not shortened. The holes in the lower tab go through, those in the upper tab are 6.2 mm deep blind holes (above it sits the servo mount on the right). The upper tabs are 6.5 mm thick, so a 45 mm pin fits.
  1. Put the springs into the pockets of the holder.
  2. Slide the holder between the tabs and press it down approx. 3 mm against the springs (holder 24 mm plus spring protrusion 13 mm, gap 34 mm).
  3. Press the pins, with slightly chamfered ends, from below through the lower tab, the holder and the spring into the upper blind hole. Since 2026-12-21 they are glued in both tabs (bores Ø 3.4; no glue between the tabs). At the bottom they stay 1 mm short.
  4. Only then fit the servo horn with the pin in the slot and clamp the pen.
- Firmware: `M5` lifts, `M3 S…` lowers (pulse in µs). The end positions are set as described in [firmware/grblhal/README.md](../firmware/grblhal/README.md#pen).

![Pen lift](./images/pen-lift.gif)

In the model the parameter `servo` controls the lift: -20° pen down, +20° pen up. Servo horn, holder, pen and springs follow. The lift is `hub` = max(0; 11 mm · sin `servo` + 1.46 mm). The holder therefore only lifts from approx. -7.6° and reaches 5.2 mm at +20°. The motion study `Stifthub` lifts and lowers once. Set the end positions so that the pin hangs free at the bottom and the pen is approx. 5 mm clear at the top.

## Electronics

Controller: [BTT SKR Pico V1.0](https://github.com/bigtreetech/SKR-Pico) with RP2040 and four TMC2209 drivers in UART mode ([ADR 0024](./adr/0024-btt-skr-pico.md)). It replaces the Pimoroni Yukon with its modules ([ADR 0004](./adr/0004-pimoroni-yukon.md), superseded). It runs grblHAL ([ADR 0031](./adr/0031-grblhal.md), [firmware/README.md](../firmware/README.md)).

| Board connector | Connected |
|---|---|
| X (driver X) | motor A, rear left |
| Y (driver Y) | motor B, rear right |
| X-STOP (gpio4) | endstop X |
| Y-STOP (gpio3) | endstop Y |
| SERVOS (gpio29, 5 V) | servo MG90S |
| POWER (screw terminal) | power supply 12 V / 3 A |
| USB-C | PC |
| Z1, Z2, E, other inputs | free |

- **Plugs:** motors, switches and servo plug in with JST-XH 2.54 housings (pre-crimped pigtails soldered to the wires). Pin details: [wiring.md](./wiring.md#5-skr-pico-connections).
- **Power:** the board takes 12/24 V on a screw terminal. The DC plug of the power supply is cut off, the cores get ferrules. A cable tie on the controller mount serves as strain relief.
- **Endstops:** normally closed between signal and GND; the 5 V pin of the connectors stays empty. Remove the DIAG jumpers of X and Y.
- **Current:** set over UART by grblHAL (`$140`, `$141`): 0.77 A run, 50 % hold. BTT recommends a fan on the drivers above 0.8 A (the motors are rated 1.7 A). No fan for now; one is needed if the current is raised above 0.8 A.
- **Operation:** the board has no user buttons; homing and drawing are started in the browser with CNCjs. Buttons could be added on free pins later.
- Size of the SKR Pico: 85 × 56 mm, four holes Ø 2.7 on a 58 × 49 mm pattern, 3.5 mm from the left and the top edge (BTT size drawing and STEP model).

![Controller mount with SKR Pico](./images/controller-mount.png)

- **Controller mount** (`controller-mount.stl`, until 2026-12-12 `yukon-mount.stl`): 4 mm base plate on the table behind the rear profile (x -110…-10, y 458.5…547). A vertical plate on the profile with 2 × M5 and a slot nut plus feather key in the outer slot. The board sits on four standoffs Ø 6 mm, 12 mm high (self-tapping M2.5 × 8 in Ø 2.2), at x -99 / -41 and y 491.5 / 540.5; the standoff diameter stays inside the 6 mm keep-out ring of the board holes, because parts sit on the underside of the board. Window 44 × 53 mm in the base. Four cable tie slots at y 505 and 520. The motor connectors point to the rear, the endstop row to the frame (approx. 18 mm free to the vertical plate for the plugs), POWER, USB-C and servo point right. The highest part of the board (screw terminals) is at z approx. 27; the belts run from z = 65. The board model is the STEP file from the BTT repository, inserted as component `SKR_Pico`. The mount is printed lying on the floor, without supports.
- Wiring, cable lengths and pin assignment: [wiring.md](./wiring.md).

## Printed parts

Files are in [`print/`](../print/). The CAD model keeps the original German body names, so the table maps each STL to its CAD body.

| STL file | CAD body | Function |
|---|---|---|
| `motor-mount-left.stl` | `Motorhalter_links` | Motor A, roller for belt B behind it; cable passage 8 × 7 mm at the bottom of the flange wall; corner cheek on hammer nuts (see [Motor mounts](#motor-mounts)) |
| `motor-mount-right.stl` | `Motorhalter_rechts` | Motor B, roller for belt A in front of it; corner cheek on hammer nuts (see [Motor mounts](#motor-mounts)) |
| `idler-block-left.stl`, `idler-block-right.stl` | `Umlenkblock_links`, `Umlenkblock_rechts` | front rollers; fork that centres the Y rail start |
| `rail-end-rear.stl` (2 ×) | `Schienenende_hinten_links`, `Schienenende_hinten_rechts` (generated by `cad/rail-centering.py`) | centres the rear end of each Y rail |
| `gantry-plate-left.stl`, `gantry-plate-right.stl` | `Gantryplatte_links`, `Gantryplatte_rechts` | roller carrier in C shape on the gantry profile (bottom, top, web at the rear) |
| `gantry-bracket-left.stl`, `gantry-bracket-right.stl` | `Gantryhalter_links`, `Gantryhalter_rechts` (generated by `cad/gantry-bracket-walls.py`) | connect Y carriage and gantry profile; back wall, left also X switch console (see [Gantry brackets](#gantry-brackets)) |
| `pen-carriage.stl` | `Stiftschlitten` (only the part behind y = 201; split by `cad/pen-carriage-split.py`) | carriage base: plate on the X carriage, belt clamps, chain plate, 5 inserts M3 for the pen module |
| `pen-module.stl` | `Stiftmodul` (front part of the old `Stiftschlitten`, generated by `cad/pen-carriage-split.py`) | pen module: lugs for the steel pins, servo frame, screwed to the carriage base |
| `pen-holder.stl` | `Stifthalter` | pen holder that moves vertically, with spring pockets |
| `pen-flexure.stl`, `pen-flexure-shim.stl` | none (generated by `cad/pen-flexure.py`) | leaf spring pen holder and 1 mm shim, mounted instead of `pen-module.stl` and `pen-holder.stl`; print lying on the back, PETG, no supports, see [pen-flexure.md](./pen-flexure.md) |
| `endstop-holder-y.stl` | `Endschalterhalter_Y` (since 2026-12-20 generated by `cad/endstop-holder-y.py`) | holder for the Y micro switch on two pins, cut-out in the wall for the contact lugs, eyelet for the cable tie (2026-12-22); print standing on the end face x = -228 (the X switch sits on the left gantry bracket; `endstop-holder-x.stl` was dropped on 2026-12-17) |
| `corner-bridge-left.stl`, `corner-bridge-right.stl` | `Eckbruecke_links`, `Eckbruecke_rechts` | upper support of the rear corner rollers |
| `corner-cap-rear-right.stl`, `corner-cap-rear-left.stl`, `corner-cap-front-right.stl`, `corner-cap-front-left.stl` | none (generated by `cad/corner-caps.py`) | **draft, not tested:** top support for all four corner roller axles, at the rear instead of the corner bridges, see [corner-caps.md](./corner-caps.md) |
| `chain-mount-y.stl` | `Kettenhalter_Y` (since 2026-12-22 generated by `cad/cable-routing.py`) | fixed end of the Y drag chain at the left profile, with cable exit; print lying on the base |
| `cable-clip.stl` (8 ×) | none (generated by `cad/cable-routing.py`) | cable clip for slot 6 with two tracks; print standing on the end face of the hook |
| `controller-mount.stl` | `Controllerhalter` | carrier for the SKR Pico behind the rear profile |
| `endstop-pin-test.stl` | none (test, generated by `cad/endstop-holder-y.py`) | fit-test plate: pin pairs 9.5 mm and 8.5 mm (8.5 marked with a notch); 9.5 fits |
| `endstop-adapter-x.stl`, `endstop-adapter-y.stl` | none (interim, generated by `cad/endstop-adapter.py`) | adapter plate 2.5 mm for the OLD holders (two holes 9.5 mm): 2 × M3 × 6 DIN 7991 into the old holes, two pins on top; X switch sits 10 mm further right (x -253…-243, y 191.5…211.5) on a 10 mm cantilever beside the old console, triggers at cx approx. -206, no shift along its length; Y switch shifted 4.75 mm along its length and 4 mm forward (triggers approx. 4 mm earlier); both 2.5 mm higher |
| `drill-jig-2020.stl` | none (tool, generated by `cad/drill-jig-2020.py`) | drill jig for the Ø 5.5 cross holes of the end-face joints, 10 mm from the side profile ends |
| `idler-washer-0.5mm.stl`, `idler-washer-1.0mm.stl`, `idler-washer-1.5mm.stl`, `idler-washer-2.0mm.stl` | none (generated by `cad/idler-washer.py`) | stepped washers for the toothed rollers on the idler blocks and motor mounts; clamp only the bearing inner ring (see [Idler washers](#idler-washers)) |
| `spacer-sleeve-12.5mm.stl`, `spacer-sleeve-11.5mm.stl` | `Dist_o_Rolle_GR_A`, `Dist_u_Rolle_GR_B`, `Dist_o_Rolle_GL_A`, `Dist_u_Rolle_GL_B`, `Dist_Bruecke_HR` (generated by `cad/spacer-sleeve.py`) | spacer sleeves for the gantry rollers and the rear right corner roller; collar touches only the bearing inner ring (see [Idler washers](#idler-washers)) |

Proposal: PETG, 4 perimeters, 40 % infill. Motor mounts need supports. Carriage base and pen module print without supports, lying on the face y = 201. Print the gantry plates lying on the web. Print the gantry brackets lying on their underside (z = 33), without supports. Print the controller mount lying on its base, without supports.

### Motor mounts

![Motor mounts with corner cheek](./images/motor-mount-hammer-nuts.png)

The purchased profiles have no thread in the core bore, so the motor mounts no longer screw into the end face of the side profile ([ADR 0026](./adr/0026-motor-mount-hammer-nuts.md)). Since 2026-12-16 each mount reaches around the rear frame corner:

- **Rear slot (unchanged):** countersunk M5 × 10 through the 6 mm flange wall into a hammer nut in the rear slot of the rear profile at x = ±215.
- **Corner cheek (new):** 6 mm plate on the outer face of the side profile, y 417…460, z 0…20, rising to z = 40 at the flange wall. Two countersunk M5 × 10 at y = 424 and 436, z = 10, into hammer nuts in the outer slot. A key 5.8 × 1.5 mm (y 417…443) sits in the slot opening and aligns the cheek.
- **Corner screw:** the cheek has a Ø 11 clearance hole at y = 450 for the head of the frame corner screw M5 × 30, which stays reachable with the hex key. Fit the motor mount after the frame is screwed together.
- The old hole in the end face (x = ±240) is closed.
- Left only: the cable passage in the flange wall moved outwards to x -266…-258, z 0…7, so the signal bundle runs past the outside of the cheek.
- Below z = 33 nothing moves outside the side profiles at the rear (the gantry brackets start at z = 33). The Y drag chain lies at x ≈ -280…-268, outside the cheek (outer face x = -256).

The cheek was added to the STL files with `cad/motor-mount-hammer-nuts.py` (manifold3d + trimesh), starting from the STL state before 2026-12-16. Since 2026-12-17 it is also in the SolidCraft master `cad/desk-pen-plotter.sc` (features `mh26_*`).

### Gantry plates

![Gantry plate left](./images/gantry-plate.png)

Lower and upper plate are one part, joined by a 4 mm thick web at the rear ([ADR 0014](./adr/0014-c-shaped-gantry-plates.md)). Roller and sleeves are slid in from the front, the M5 screw comes from above, and the nut sits in a hexagonal pocket on top of the lower plate. The pocket is rotated so that it does not cut into the M4 countersinks. The nut takes about 3 mm of thread with M5 × 30. The web is 27 mm long on the left and only 12 mm on the right, because on the right the X drag chain reaches the plate when the carriage is fully right.

On the profile the lower plate sits with two M4 countersunk screws in the upper slot, at x = ±236.5 and ±226, 10.5 mm apart so that two slot nuts fit side by side. For the inner screw, the lower plate has a tongue (13 × 20 × 5 mm) out to x = ±219. Further out did not work: there is no room for a slot nut before the profile end, and the countersink would cut into the nut pocket of the roller.

### Gantry brackets

![New gantry brackets](./images/gantry-bracket-walls.png)

Since 2026-12-17 ([ADR 0029](./adr/0029-gantry-brackets-with-walls.md)). The old 4 mm plates were too thin for the M3 screws, their two M5 screws were only 8 mm apart, and the X endstop holder needed a thread in the profile end that the profiles do not have.

- **Base plate 5 mm** (z 33…38). The gantry profile and everything on it now sits **1 mm higher** (profile z 38…58).
- **To the Y carriage:** 3 × countersunk M3 × 8 (DIN 7991) in 90° countersinks at the top, in the 20 × 20 mm pattern without the inner front hole (its head would sit in the path of the X carriage). The screw sticks out 3.0 mm, the carriage thread is 3.5 mm deep. Screw the brackets to the carriages first, then lay the profile in.
- **Back wall** 6 mm, up to z = 57.5, on the rear face of the profile. Countersunk M5 × 10 + hammer nut in the rear slot: right 1 × at x = 241, left 2 × at x = -240 / -220. The right wall ends at x = 232, before the X chain angle.
- **Front edge** at y = 218 wherever the X carriage passes (|x| ≤ 243.5). The MGN12H X carriage reaches back to y = 217 and down to z = 34.5, and at `cx` = ±219 out to |x| = 241.7 (fixed 2026-12-18; until then the bracket started at y = 213 and the carriage ran into it). Further out (|x| 243.5…256) the plate reaches forward to y = 213 with a **lip** up to z = 40.5 (the X rail starts at z = 42). The profile lies between lip and wall.
- **Bottom:** 2 × countersunk M5 × 10 from below + hammer nut in the bottom slot, at x = ±204 and ±219 (15 mm apart), inside the Y carriage. The screw sticks out 5 mm into the slot, as the old M5 × 6 pan head did.
- **Left only:** end wall x -256…-250 as a stop for the profile end; console for the X switch x -253…-243, y 191.5…211.5, top z 42 (KW4-3Z-3 on two pins Ø 2.4 × 6 at x = -250.4, y = 201.5 ± spacing/2, [ADR 0030](./adr/0030-endstop-switch-on-pins.md); moved 10 mm right on 2026-12-20, before that x -263…-253 with 2 × M2 × 10 at x = -258, y = 199 / 209); arm for the moving end of the Y chain (unchanged).
- The rear edge of the left bracket stays at y = 252.5 and triggers the Y switch as before.
- Checked against the frame parts over `gy` 75…407 and against carriage, gantry plates, X rail and chain angle over `cx` -219…219: no new contacts.

**Belt height.** The gantry rollers and the belt clamps on the carriage are now 1 mm higher than the rollers at the corners. Over the shortest belt runs (about 50 mm at the front, 80 mm at the rear) that is about 1°. To bring the corners up as well:

| Place | Change |
|---|---|
| Motor pulleys A and B | loosen the grub screws, move 1 mm up the shaft |
| Front rollers (idler blocks) | 2.0 mm washer below instead of 1.0 mm, 1.0 mm on top instead of 1.5 mm; the M5 × 16 axle then has 4.0 mm of thread in the insert |
| Rear left roller (belt B) | below 2.0 mm instead of 1.0 mm, above the printed 0.5 mm ring (`idler-washer-0.5mm.stl`, Ø 6.4) instead of 1.5 mm. A DIN 988 shim 5 × 10 would also touch the bearing outer ring |
| Rear right roller (belt A) | below 2.0 mm instead of 1.0 mm, spacer sleeve 11.5 mm instead of 12.5 mm (`spacer-sleeve-11.5mm.stl`) |

Generated with `cad/gantry-bracket-walls.py` (manifold3d + trimesh) from scratch, not from the old STL. In the SolidCraft master since 2026-12-17: brackets rebuilt as features `gh29_*` (they follow `gy`), screws and hammer nuts `v29_*`. Everything on the gantry is lifted by the user parameter `gz` = 1 mm (feature `f_Gantry_anheben_ADR0029`). The pen body `Stift` is not lifted, its tip stays on the paper. The Y belt runs between corner and gantry (`Riemen_A2`, `_A5`, `_B2`, `_B5`) stay at corner height, so in the model they touch the lifted gantry roller flanges by 0.5 mm until the corners are raised as in the table above.

## Frame corners

- All four corners have an end-face joint ([ADR 0005](./adr/0005-aluminium-extrusion-frame.md)). Cut an M5 thread (approx. 15 mm deep) into the core bore of the front and rear profile ends. Drill the side profile through crosswise with Ø 5.5, 10 mm from the end, centred. Use a cap screw M5 × 30 (DIN 912) from outside. Check the core bore of the purchased profile first (Ø 4.2 is usual for M5). A printed drill jig (`drill-jig-2020.stl`) sets the hole: slide it onto the profile end up to the stop, its keys centre it in the two slots across the drilling direction, and the two guide bushings hold the drill 10 mm from the end. Drill both holes of a side profile through the same pair of faces.
- In addition, each corner has a standard aluminium bracket 20 × 20 for slot 6 on the inside ([alu-verkauf.de S206WS20A](https://alu-verkauf.de/en/products/s206ws20a), `Winkel_VL`, `_VR`, `_HL`, `_HR` in the model; [ADR 0017](./adr/0017-standard-corner-brackets.md)). All four are identical. Per bracket, one M5 × 8 with slot nut goes into the inner slot of the side profile and one into the inner slot of the front or rear profile. There are no printed corner parts on the frame any more.
- The shop page gives no dimensions. Assumed in the model: outside size 20 × 20 × 20 mm, legs 4 mm, two triangular cheeks 2.5 mm, hole Ø 5.5 at 12 mm from the inner corner. The product picture shows a set with two screws and two hammer nuts. The text does not say so.
- At the front the brackets limit the pen. At `cx` = ±215 the gantry only gets to `gy` = 75 at the profile. The Y travel is therefore about 327 mm. A3 landscape (297 mm) still fits. The sheet (from y = 45) does not touch the brackets.

## Cable routing

![Cable routing](./images/cable-routing.png)

![Cable clip, chain mount and Y switch holder](./images/cable-routing-parts.png)

The complete cable path with lengths is in [wiring.md](./wiring.md). Clip, cable exit and eyelet come from `cad/cable-routing.py` and `cad/endstop-holder-y.py` (2026-12-22). Servo and X endstop cables run in two drag chains 7 × 7 mm with bending radius 18 mm ([ADR 0011](./adr/0011-drag-chains.md)). In the model the chains are drawn as envelopes (black boxes) that follow `cx` and `gy`.

- **X chain** (approx. 290 mm): lies behind the gantry profile on an aluminium angle 20 × 20 × 2 mm, 250 mm long, held by 3 × M5 and slot nuts in the rear slot. Fixed end at x = 0 on the angle, moving end under a plate on top of the pen carriage.
- **Y chain** (approx. 245 mm): lies outside on the left on the table. Fixed end at `chain-mount-y` (`Kettenhalter_Y`, 2 × M5 into the outer slot of the left profile), moving end on an arm of the left gantry bracket.
- From the fixed end of the X chain, the cables run with cable ties along the gantry to the left to the Y chain. The X endstop cable joins there.
- Assembly: tighten the belt clamps on the carriage before fitting the X chain. The chain end then covers the upper clamp screws.

## Fasteners per assembly

Quantities and totals are in the [BOM](./bom.md). Here only lengths, head types and reasoning. Screw lengths follow [ADR 0021](./adr/0021-din912-screw-lengths.md).

**Head types.** All screws without a stated type are cap screws (DIN 912) or button head. Countersunk screws are used only where "countersunk" is stated. The countersunk assortment in the BOM therefore only supplies the M4 × 10 and M5 × 10 countersunk screws plus nuts and washers, not the M5 axles.

**Slot nuts.** All M5 slot nuts are hammer nuts for slot 6 ([ADR 0020](./adr/0020-hammer-nuts.md)). They can be put into the slot from above after assembly and turned across with the screw. Sliding T-nuts would have to be pushed in from the profile end before assembly.

**Screw length in slot 6:** clamp thickness plus approx. 4 mm. A longer screw bottoms out in the slot before it tightens. That is why the screws at endstop holder Y are only 6 mm long: under the head there is only 1.3 mm of plastic. The gantry brackets use countersunk M5 × 10 through 5 or 6 mm of plastic.

### Belt drive

| Part | Where |
|---|---|
| Threaded insert M5 | roller axles at the corners |
| Cap screw M5 × 16 (DIN 912) | front corner rollers |
| Cap screw M5 × 35 (DIN 912) | rear corner roller right (through the bridge) |
| Cap screw M5 × 25 (DIN 912) | rear corner roller left (through the bridge) |
| Cap screw M5 × 30 (DIN 912) + nut M5 (AF 8) | gantry rollers, nut in the pocket of the gantry plate |
| Washer 1 mm | below the corner rollers |
| Washer 1.5 mm | above the corner roller rear left |
| Washer 1.5 mm | gantry rollers |
| Spacer sleeve 8 / 5.3 × 12.5 mm | gantry rollers, corner roller rear right |
| Screw M3 × 10 + threaded insert M3 | bridge foot to motor mount (from below; × 12 would hit the end of the insert hole at the top) |
| Countersunk screw M3 × 8 | motors |
| Countersunk screw M5 × 10 | motor mount, 3 each: 1 in the rear slot (x = ±215), 2 in the outer slot of the side profile (y = 424 and 436) |
| Cap screw M5 × 10 | idler blocks (front and on the foot) |
| Hammer nut M5 slot 6 | motor mounts, idler blocks |
| Countersunk screw M4 × 10 + slot nut M4 | gantry plates (x = ±236.5 and ±226) |

Assembly order: fit the frame corner screws first, then screw the motor mounts to the frame, then insert the motors. The flange screws are covered afterwards. Each mount is held by 3 × countersunk M5 × 10 with hammer nuts; there is no thread in the profile end and no M5 × 12 ([ADR 0026](./adr/0026-motor-mount-hammer-nuts.md)).

### Frame corners

| Part | Where |
|---|---|
| Cap screw M5 × 30 (DIN 912) | end-face joint |
| Bracket 20 × 20 slot 6 (S206WS20A) | all corners, inside |
| Screw M5 × 8 + slot nut M5 | brackets (according to the product picture included in the set) |

### Carriage, gantry and endstops

| Part | Where |
|---|---|
| Countersunk screw M3 × 12 (DIN 7991) | carriage base to X carriage (since 2026-12-19, was button head M3 × 8) |
| Countersunk screw M3 × 8 (DIN 7991) | gantry bracket to Y carriage (3 per bracket) |
| Screw M3 × 10 | belt clamps |
| Cap screw M3 × 12 (DIN 912) + threaded insert M3 × 5.8 | pen module to carriage base (5 ×, [ADR 0028](./adr/0028-two-part-pen-carriage.md)) |
| Countersunk screw M5 × 10 + hammer nut M5 | gantry bracket to gantry profile: left 2 bottom + 2 back wall, right 2 bottom + 1 back wall |
| Low-head screw M5 × 6 (ISO 7380) + slot nut M5 | endstop holder Y |
| Screw M4 × 16 | pen clamp |
| Screw M2 × 8 | servo |
| Steel pin Ø 3 × 45 mm | pen guide (glued into the lugs since 2026-12-21, inserted from below), standard length ([ADR 0025](./adr/0025-steel-pins-45mm.md)) |
| Screw M3 × 8 + slot nut M3 | rails (25 mm pitch; the model has every hole, the BOM counts every second one plus reserve) |

### Cable routing

| Part | Where |
|---|---|
| Drag chain 7 × 7 mm, R 18, 1 m | both chains |
| Aluminium angle 20 × 20 × 2 mm, 250 mm | rest for the X chain |
| Screw M5 × 6 + slot nut M5 | aluminium angle |
| Screw M5 × 8 + slot nut M5 | `chain-mount-y` |
| Screw M3 × 8 + nut | chain ends |

### Controller mount

| Part | Where |
|---|---|
| Screw M5 × 10 + slot nut M5 | controller mount |
| Screw M2.5 × 8, self-tapping | SKR Pico onto the standoffs |

## CAD files and parameters

- `cad/desk-pen-plotter.sc`: SolidCraft model ([ADR 0007](./adr/0007-solidcraft-single-source.md)). `cad/desk-pen-plotter.step`: export for other CAD programs. The SKR Pico model in it comes from [bigtreetech/SKR-Pico](https://github.com/bigtreetech/SKR-Pico) (`3D/BTT SKR Pico V1.0.step`); a local copy and the BTT PDFs live in `cad/skr-pico/`, which is gitignored.
- **`gy`** moves the gantry in Y, **`cx`** moves the carriage in X. Belts follow. The pen centre is at y = `gy` - 43 (since 2026-12-19; front limit `gy` 78). Limits: `cx` -215 to 215, `gy` 75 to 407. These are the parameter ranges of the model, not the usable travel: the X switch triggers at `cx` ≈ -206 and the X carriage hits the gantry plate at |`cx`| ≈ 209.3.
- **`servo`** lifts the pen: -20° down, +20° up.
- **Motion studies:** `Verfahrweg` drives once through all four corners of the travel area (as GIF: [travel.gif](./images/travel.gif)). `Stifthub` lifts and lowers the pen once ([pen-lift.gif](./images/pen-lift.gif)).
- The profiles reproduce the slot-6 cross section in simplified form (parameters `p20`, `nut6`, `wand`, `kern`): four slots with 6.2 mm opening and a rectangular chamber, core bore Ø 4.2.
- Screws and slot nuts are simplified (group `Verbindungselemente`: head and shank as cylinder or cone, slot nut as a box 10 × 8.4 × 3.4 mm) with the lengths from the tables above.
- Not modelled: small parts on the carriage (belt clamps, servo, micro switches, pen clamp), the nuts of the gantry rollers, threaded inserts and cable clips.
- In the browser the bodies are sorted into groups (Rahmen, Y-Achse, Gantry, Stiftschlitten, Antrieb hinten, Umlenkung vorn, Riemen, Endschalter, Kabelführung, Elektronik).
- Verification results: [verification.md](./verification.md). Open points: [open-issues.md](./open-issues.md).
