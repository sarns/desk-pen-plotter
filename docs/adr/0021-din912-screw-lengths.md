# 21. DIN 912 cap screws and screw length in slot 6

- Status: Accepted, amended by [0026](0026-motor-mount-hammer-nuts.md)
- Date: 2026-12-10

## Context

The first bill of materials mixed countersunk and cap screws. The ordered countersunk assortment contains only some sizes. A screw in a slot-6 profile that is too long runs onto the bottom of the slot before it clamps. Some parts have very little plastic under the screw head.

## Decision

Head type:

- Every screw without the word "countersunk" in the design tables is a DIN 912 cap screw, or an ISO 7380 button head where stated.
- The countersunk assortment (BOM pos 20) supplies only M4 × 10 and M5 × 10 countersunk screws, plus nuts and washers. It does not supply the M5 axles or the frame corner screws.
- The cap screws not in the assortment are bought separately: M5 × 30 (8), M5 × 16 (2) and M5 × 12 (1) as an estimated BOM line (pos 21).

Length in slot 6: clamp thickness plus about 4 mm.

- M5 × 6 at the gantry bracket and at `endstop-holder-y`. There is only 1.1 mm and 1.3 mm of plastic under the head.
- Motor mount: ~~countersunk M5 × 12 into the end face of the profile. M5 × 10 grips only 4 mm. M5 × 16 hits the corner end-face screw at y = 450. One screw per mount goes into the profile end face, with a thread cut for M5.~~ Since 2026-12-16 only countersunk M5 × 10 with hammer nuts (6 mm wall + 4 mm), see [0026](0026-motor-mount-hammer-nuts.md).

## Alternatives considered

- Longer screws in the slot. Rejected because they bottom out before clamping.

## Consequences

### Positive

- Clear rule for every screw. No mixed head types.
- Screws clamp properly instead of bottoming out.

### Negative

- Extra purchase of cap screws outside the assortment. These BOM lines are estimated, not read from a shop.
- The rule assumes flat slot-6 nuts. Check the nut height when buying.
- Very short screws (M5 × 6) leave little thread engagement margin.

## Related

- [0014 C-shaped gantry plates](0014-c-shaped-gantry-plates.md)
- [0017 Corner brackets](0017-standard-corner-brackets.md)
- [0020 Hammer nuts](0020-hammer-nuts.md)
- [../design.md](../design.md), [../bom.md](../bom.md)
