# 19. KW4-3Z-3 endstop switches

- Status: Accepted, amended by [0030](0030-endstop-switch-on-pins.md) (measured hole position, pins instead of M2 screws)
- Date: 2026-12-10

## Context

The first bill of materials listed a miniature lever switch of 12 × 6 × 6 mm from roboter-bausatz.de (€0.74 each). During the order review it turned out that this switch did not fit the printed endstop holders.

## Decision

Use the KW4-3Z-3 microswitch from roboter-bausatz.de, €0.86 each:

- 20 × 10 × 6 mm, hole spacing 10 mm, metal lever, SPDT with contacts C, NO and NC.
- Wired as normally closed, C and NC, signal against GND ([0010](0010-endstops-nc-x-left-y-rear.md)).
- The holders `endstop-holder-x` and `endstop-holder-y` were changed to a hole spacing of 10 mm and the STL files re-exported.
- Fixing: M2 × 10 with a nut, four pieces.

## Alternatives considered

- The 12 × 6 × 6 mm miniature switch. Rejected because it did not fit the holders.

## Consequences

### Positive

- The switch fits the holders. The wire solders onto the C and NC lugs.

### Negative

- The position of the mounting holes relative to the lever was not measured. The holder assumes holes in the middle of the housing.
- The holders and their fit are not tested on real parts.

## Related

- [0010 Endstops](0010-endstops-nc-x-left-y-rear.md)
- [0013 Yukon slot assignment](0013-yukon-slot-assignment.md)
- [../design.md](../design.md), [../bom.md](../bom.md), [../wiring.md](../wiring.md), [../open-issues.md](../open-issues.md)
