# 27. Y rails centred at all four corners

- Status: Accepted
- Date: 2026-12-16

## Context

The MGN12 Y rails (12 mm) lie on the 20 mm top face of the side profiles and are held by M3 screws into slot nuts. The slot nuts do not centre the rail, so the two rails can sit off-centre and not parallel.

## Decision

Each rail end is held sideways by a printed fork with 12.2 mm gap:

- Front: fork on the idler block (cheeks y 29…46 and a bridge over the rail start). The carriage never gets closer than y ≈ 52.6.
- Rear: new part `rail-end-rear` (P12, 2 ×) in the upper slot behind the rail end, one countersunk M5 × 10 with hammer nut. Lips only 2 mm high, because the carriage runs over them at `gy` = 407 with about 3 mm clearance above the profile.

## Alternatives considered

- Removable centring gauge used only during assembly. Not chosen: the user asked for parts at the corners.
- Higher rear fork. Not possible: the carriage reaches the rail end.

## Consequences

### Positive

- Both rails centred and parallel without measuring.

### Negative

- Two more printed parts, two more hammer nuts and countersunk M5 × 10.
- Low rear lips: only about 1 mm clearance to the carriage underside, not tested.
- Geometry was first built in the STL files (`cad/rail-centering.py`) and brought into the SolidCraft master on 2026-12-17.

## Related

- [0003 Rails](0003-belt-drive-linear-rails.md), [0015 Idler block anti-rotation](0015-idler-block-anti-rotation.md), [0026 Motor mounts](0026-motor-mount-hammer-nuts.md)
