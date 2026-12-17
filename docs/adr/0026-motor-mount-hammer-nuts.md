# 26. Motor mounts on hammer nuts with a corner cheek

- Status: Accepted
- Date: 2026-12-16

## Context

Each motor mount was held by two countersunk screws: M5 × 10 with a hammer nut in the rear slot of the rear profile, and M5 × 12 into the end face of the side profile, in an M5 thread cut into the core bore ([0021](0021-din912-screw-lengths.md)). The delivered 2020 profiles have no thread in the core bore. The end face screw would have needed a thread cut by hand into the rear end of each side profile.

## Decision

The end face screw is dropped. Each mount gets a corner cheek that reaches around the rear frame corner and lies on the outer face of the side profile:

- 6 mm thick, y 417…460, z 0…20, rising to z = 40 at the flange wall.
- Two countersunk M5 × 10 at y = 424 and 436 into hammer nuts in the outer slot. 6 mm wall + 4 mm follows the slot-6 rule of [0021](0021-din912-screw-lengths.md).
- Key 5.8 × 1.5 mm in the slot opening for alignment.
- Ø 11 clearance hole at y = 450 for the head of the frame corner screw M5 × 30.
- The screw in the rear slot of the rear profile stays. The old end face hole is closed.
- Left mount: the cable passage moves outward to x -266…-258 so the cables pass outside the cheek.

## Alternatives considered

- Cut an M5 thread into the core bore of the side profile ends. Rejected: hand-tapping two more profile ends, and the core bore of the delivered profile is not checked. Fastening with hammer nuts was requested instead.
- Cheek on the top slot of the side profile. Rejected: the Y rail and its carriage run there.

## Consequences

### Positive

- No thread cutting for the motor mounts.
- Three hammer nuts per mount on two faces hold the mount against tilting better than two screws in one plane.

### Negative

- Four more hammer nuts M5 (BOM pos 5: 6 → 10). The M5 × 12 countersunk screws are no longer needed.
- The mount can only be fitted after the frame corner screw is in, because its head sits in the cheek's clearance hole.
- The cheek was first built in the STL files (`cad/motor-mount-hammer-nuts.py`) and brought into the SolidCraft master on 2026-12-17 ([0007](0007-solidcraft-single-source.md)).

## Related

- [0005 Frame 2020 slot 6](0005-aluminium-extrusion-frame.md)
- [0020 Hammer nuts](0020-hammer-nuts.md)
- [0021 DIN 912 screw lengths](0021-din912-screw-lengths.md)
- [../design.md](../design.md#motor-mounts), [../assembly-axes.md](../assembly-axes.md), [../wiring.md](../wiring.md)
