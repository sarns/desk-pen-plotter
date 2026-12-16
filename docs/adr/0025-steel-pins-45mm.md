# 25. Standard 45 mm steel pins in thicker upper lugs

- Status: Accepted, amends [0016](0016-steel-pins-from-below.md), amended by [0028](0028-two-part-pen-carriage.md)
- Date: 2026-12-12

## Context

[ADR 0016](0016-steel-pins-from-below.md) used pins of Ø 3 × 43 mm. 43 mm is not a standard length, so the plan was to buy 3 × 45 and cut them. The pins on order are 3 × 45 mm. Cutting hardened pins cleanly is extra work, so the carriage should take 45 mm pins as they are.

In the old model the pin bores of one side spanned z 29 to 73.5 (lower lug 29 to 35, upper lug 69 to 73.5 with a 0.5 mm floor). That is 44.5 mm, too short for a 45 mm pin.

- Making the lower lug 2 mm thicker downwards does not work. Its underside (z 29) passes 1 mm above the Y rails (top at z 28) when the carriage is near the X ends. The interference check showed the thicker lug hitting both Y rails at `cx` = ±215 to ±219.
- Above the right upper lug is the floor of the servo pocket (servo block, z 74 to 78.8, servo from z 79). Above the left upper lug there is free space.

## Decision

- Both upper lugs grow upwards by 2 mm: z 69 to 75.5 (was 73.5). The underside stays at z 69, so the gap of 34 mm between the lugs, the holder and the springs do not change. The right lug now merges with the servo block above it (the 0.5 mm gap between them is filled).
- The upper blind bores are 6.2 mm deep (z 68.8 to 75, was 4.2 mm). Floor: 0.5 mm on the left as before, 3.8 mm to the servo pocket on the right.
- The pins are standard Ø 3 × 45 mm, not shortened. They sit at z 30 to 75. At the bottom they stay 1 mm short of the lower lug as before.
- Press fit length: 5 mm in the lower lug (unchanged), 6 mm in the upper lug (was 4 mm).
- The lower lug and the assembly order from ADR 0016 do not change.

## Alternatives considered

- Lower lug 2 mm thicker downwards: collides with the Y rails at the X ends (see Context).
- Move the servo up: more parts move (servo pocket, M2 holes, horn, slot in the holder) and the pen lift would have to be checked again. Not needed, because the servo block floor has room for the bore.
- Cut the pins to 43 mm: works with the old model, but needs a cut-off wheel and deburring of hardened pins.

## Consequences

### Positive

- Standard pins, no cutting.
- Longer press fit in the upper lug (6 mm instead of 4 mm).
- Clearances to the rails, the servo and the holder are the same as before.

### Negative

- The pen carriage must be printed again from the new STL.
- The left upper lug still has only a 0.5 mm floor above the blind bore. If it breaks through when pressing, the pin still holds by press fit.
- Pin length tolerance: a pin longer than 45 mm stays further out at the bottom. A shorter one stays further in.

## Related

- [0016 Pen-holder steel pins pressed in from below](0016-steel-pins-from-below.md)
- [0009 Servo pen lift with springs](0009-servo-pen-lift-springs.md)
- [../design.md](../design.md), [../bom.md](../bom.md), [../verification.md](../verification.md)
