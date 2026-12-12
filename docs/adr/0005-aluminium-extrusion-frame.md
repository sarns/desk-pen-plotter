# 5. Aluminium frame from standard 2020 extrusion

- Status: Accepted
- Date: 2026-12-10

## Context

The frame carries the Y rails, the motors, the idlers and the paper area. It must be stiff enough for belt tension and cheap to buy and cut. It should be built from standard parts without machining beyond holes and threads.

## Decision

The frame is built from standard 2020 aluminium extrusion with slot 6, cut to length, and joined with standard hardware:

- 4 pieces of 460 mm (two sides, front, rear).
- 1 piece of 500 mm for the gantry.
- Outer frame size 500 x 460 mm.

The corners are screwed through the end faces and reinforced with standard angle brackets (see [0017](0017-standard-corner-brackets.md)).

Slot 6 sets the screw length rule: in a slot-6 profile a screw runs onto the slot bottom if it is longer than clamping thickness plus about 4 mm, so it never clamps. See [0021](0021-din912-screw-lengths.md).

## Alternatives considered

Not documented at the time. The first design state already used 2020 profile. The sources do not compare other profile sizes or slot widths.

## Consequences

### Positive

- Profiles can be bought cut to size (total length 2.34 m).
- Slots take hammer nuts, so parts can be placed anywhere (see [0020](0020-hammer-nuts.md)).
- The rear and side profiles give space for motor mounts, idler blocks and the controller mount.

### Negative

- Slot 6 limits fastener choice. Screw lengths are critical and were corrected after the first model.
- The core bore of the purchased profile must be checked before tapping M5 (about 4.2 mm is usual).
- The slot profile is modelled in simplified form (four slots, rectangular chamber, core bore 4.2 mm).

## Related

- [0017](0017-standard-corner-brackets.md)
- [0020](0020-hammer-nuts.md)
- [0021](0021-din912-screw-lengths.md)
- [../design.md](../design.md)
- [../bom.md](../bom.md)
