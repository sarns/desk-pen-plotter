# 28. Two-part pen carriage: carriage base and pen module

- Status: Accepted, amends [0016](0016-steel-pins-from-below.md) and [0025](0025-steel-pins-45mm.md)
- Date: 2026-12-16

## Context

The pen carriage (`pen-carriage.stl`, P1) was one part: a 6 mm plate on the front of the X carriage (y 201…207), the arm with the belt clamp tower and chain plate behind it, and in front of the plate the lugs for the steel pins and the servo frame (y 185.5…201). The XY motion (belts, motors, homing, travel limits) should be brought up first, without servo, springs, pins and pen holder. With the one-part carriage the pen parts were always on it.

## Decision

- The carriage is split in the plane y = 201, the front face of the plate on the X carriage.
- **Carriage base** (`pen-carriage.stl`, P1, keeps its file name): plate on the X carriage (4 × M3, 20 × 20 pattern, unchanged), arm, belt clamp tower, chain plate. New: 5 holes Ø 4.0 through the plate for brass threaded inserts M3 × 5.8 (BOM pos 23), melted in from the front, flush. Positions (x, z): (±26, 42), (−22, 80), (−22, 100), (−13, 100) (until 2026-12-17 the last one was at (−3, 100), inside the pen). The left plate edge still triggers the X endstop.
- **Pen module** (`pen-module.stl`, P13, new): the old lower and upper lugs and the servo frame, unchanged in shape and position, plus a frame in the same depth (y 192…201) that joins them: two posts x ±(23…29), z 29…69, beside the pen holder (which reaches x ±22, 1 mm clearance), and an upper block x −29…29, z 69…107 around the servo window. Since 2026-12-17 the frame has a Ø 14 clearance round the pen axis (z 60…112): before, the block reached 3 mm into the Ø 10 pen. Fixed from the front with 5 × M3 × 12 (DIN 912) into the inserts.
- Pen centre, pin bores, springs, servo frame and pen holder (P2) stay where they were. The pen centre stays at y = `gy` − 40.
- Assembly order: the module is assembled on the bench (springs, holder, pins pressed in from below as in ADR 0016, servo, horn) and screwed on as one unit. The four X carriage screws (counterbores at x ±10, z 37 / 57) stay reachable with the module fitted.
- Both parts print lying on the face y = 201, without supports.
- The STL files are made with `cad/pen-carriage-split.py` from the one-part STL (state of ADR 0025). The SolidCraft master contains the split since 2026-12-17.

## Update 2026-12-19: thicker plate, wider belt slots

After a test print:

- The plate on the X carriage is 9 mm thick instead of 6 mm. It grows 3 mm to the front (y 198…207); the back stays on the X carriage. The four X carriage screws are now countersunk M3 × 12 (DIN 7991) in 90° countersinks (Ø 6.4, head 0.2 mm below the surface) instead of button heads in 2 mm flat counterbores. About 7.1 mm of plate remains under the head; the screw reaches 3.0 mm into the carriage (thread depth MGN12H 3.5 mm).
- Pen module and pen holder move 3 mm forward with the plate front: module y 189…198, pen centre y = `gy` − 43. Shapes are unchanged. To keep all pen parts at the front where they were, the front limit becomes `gy` = 78 (`Y_MIN` = 3.0 in `config.py`); Y travel after homing is about 324 mm (A3 needs 297 mm).
- Insert holes are now 6.5 mm deep blind holes from the plate front.
- Belt slots in the clamp tower: 3.0 mm wide instead of 1.8 mm (the jaw face moves from y 230.9 to 232.1, the tooth grooves on the front wall stay) and 7.4 mm high instead of 6.8 mm (z 64.3…71.7 and 75.3…82.7), so the printed belt ends slide in. The M3 clamp screws pull the jaw shut over the larger gap.
- The SolidCraft master contains this update since 2026-12-21.

## Update 2026-12-21: servo cable, pin bores

After fitting the real parts:

- The MG90S cable leaves the servo body at its upper end face, deep in the window (shaft at the bottom, z ≈ 86 in the model), so the servo could not be pushed into the window. The upper frame bar now has a cable slot 4.6 mm wide (x 14.5…19.1), open to the top, from the back face 8 mm to the front. The M2 tab screws engage further forward and are not affected. The servo window is 13.0 × 23.6 mm (was 12.6 × 23.2, now 0.4 mm clearance per side). Fitting: push the plug from the front through the window and out of the slot, then insert the servo.
- The printed pin bores were too tight for the press fit. The steel pins are now glued in: bores in the lugs Ø 3.4 (glue gap 0.2 mm), in the pen holder Ø 3.5 (sliding fit, was 3.2). The upper blind bores keep their depth.
- 2026-12-22: the pen holder bores are printed Ø 2.8 and drilled to 3.1 mm after printing. With Ø 3.5 printed, the play of 0.25 mm per side on two pins 35 mm apart gives up to about 1 mm of tilt at the pen tip.

## Alternatives considered

- Pen module with its own back plate in front of the carriage plate: the pen moves forward by the plate thickness. At `gy` = 75 and `cx` = ±215 the lower lug would then reach the bridge of the rail fork (y 30…36, z 28.4…31, [ADR 0027](0027-rail-centering.md)); with 6 mm the lug overlaps it. Firmware limits would change as well.
- Splitting the 6 mm plate into two 3 mm plates held by the same X carriage screws: weak arm support under belt tension, and the base is loose when the module is off.
- Hex nut pockets instead of inserts: the back of the plate at the upper screws is taken by the arm, so the pockets would have to go into the arm from above. Inserts are already in the BOM.

## Consequences

### Positive

- XY can be built, homed and tested with the base only; the pen module is added later without touching belts or X carriage screws.
- The pen module can be removed as a unit (pins, springs and servo stay in it).
- The left upper blind bore now has a solid block above it instead of a 0.5 mm floor (ADR 0025).
- No supports needed for either part.

### Negative

- Two more prints, 5 inserts and 5 screws more.
- The posts are only 6 mm wide; the lower M3 holes leave about 1.3 mm wall on each side.
- The joint is not tested. Pen force and drag are small (about 1 N pen force, 2.7 N lift force), the stiffness of the screwed joint is not calculated.
- Insert hole Ø 4.0 is taken from common practice for M3 inserts, not from the BN1052 datasheet. Check against the bought inserts.
- The insert holes go through the 6 mm plate; the 5.8 mm inserts must sit flush at the front.

## Related

- [0016 Pen-holder steel pins pressed in from below](0016-steel-pins-from-below.md)
- [0025 Standard 45 mm steel pins in thicker upper lugs](0025-steel-pins-45mm.md)
- [0009 Servo pen lift with springs](0009-servo-pen-lift-springs.md)
- [../design.md](../design.md), [../bom.md](../bom.md), [../open-issues.md](../open-issues.md), [../assembly-pen.md](../assembly-pen.md)
