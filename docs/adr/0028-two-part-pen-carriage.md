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
