# 16. Pen-holder steel pins pressed in from below

- Status: Accepted, amends [0009](0009-servo-pen-lift-springs.md), amended by [0025](0025-steel-pins-45mm.md), [0028](0028-two-part-pen-carriage.md)
- Date: 2026-12-10

## Context

The pen holder slides on two steel pins of Ø 3 mm between the upper and lower lug of the pen carriage. A compression spring on each pin sits between the upper lug and a pocket in the holder. In the first design both pin bores in the lugs were blind. A 43 mm pin did not fit between the lugs: the gap is 34 mm, and the holder (24 mm) plus the spring protrusion (13 mm) fills it.

## Decision

- The bores in the lower lug go through. The bores in the upper lug stay blind, because the servo mount sits above it on the right.
- Assembly: put the springs into the pockets of the holder. Slide the holder between the lugs and press it about 3 mm down against the springs. Press the pins in from below, through the lower lug, holder and spring, into the upper blind hole. Chamfer the pin ends slightly.
- Press fit in both lugs. The pins end 1 mm recessed below the lower lug.
- Then fit the servo horn with the pin in the slot and clamp the pen.
- Pin length is 3 × 43 mm. This is not a standard length. Buy 3 × 45 and cut to 43 mm. (Replaced by [ADR 0025](0025-steel-pins-45mm.md): standard 3 × 45 mm pins, upper lugs 2 mm thicker.)

## Alternatives considered

- Blind bores in both lugs (first design). Rejected because the pins could not be inserted.

## Consequences

### Positive

- The pens can be assembled and the pins stay captive after assembly.
- The upper side stays closed for the servo mount.

### Negative

- Press fit in printed PETG. The fit depends on the printer and must be tested.
- Replacing a pin or spring means pressing the pins out again.
- The spring force (about 0.16 N/mm per spring) is estimated, not measured.

## Related

- [0009 Servo pen lift with springs](0009-servo-pen-lift-springs.md)
- [../design.md](../design.md), [../bom.md](../bom.md), [../open-issues.md](../open-issues.md)
