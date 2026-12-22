# 30. Endstop switches pushed onto two printed pins

- Status: Accepted
- Date: 2026-12-20

## Context

The switches that were delivered do not match the assumptions of [0019](0019-kw4-endstop-switch.md). Measured on the real part on 2026-12-20:

- Housing 20 mm long (19.96 measured), approx. 10 mm wide, three contact lugs of 4 mm on one long side, the lever on the opposite long side.
- Two mounting holes, an M2.5 thread passes through (Ø approx. 2.5 mm). The user measured 8.5 mm between the holes. Scaled from the photo with the caliper as reference, the centre distance is approx. 9.5 mm, which is also the usual value for this 20 × 10 × 6.4 mm switch type. The fit-test plate settled it on 2026-12-20: 9.5 mm.
- The holes are not in the middle of the housing but approx. 2.6 mm from the side with the contact lugs.

The holders had two M2 holes 10 mm apart in the middle of the housing (X console on the left gantry bracket, `endstop-holder-y`). The switch does not fit. On `endstop-holder-y` the contact lugs also point into the wall behind the switch.

## Decision

- Both holders get two smooth printed pins Ø 2.4 × 6 mm instead of the M2 holes. The switch is pushed onto them. No M2 screws and nuts.
- Pin position: 2.6 mm from the contact side of the housing, centred along the housing. The housing and the lever stay where they were, so the trigger points do not change.
  - X (left gantry bracket console): pins at x = -250.4, y = 201.5 ± spacing/2, from z = 42. Contact lugs point outwards (-x), lever to the carriage (+x). On 2026-12-20 the console was moved 10 mm right (now x -253…-243, first x -263…-253 with pins at x = -260.4, y = 204): at the old place the pen carriage hit the Y carriage before the switch triggered. The switch now triggers at cx approx. -206.
  - Y (`endstop-holder-y`): pins at y = 436.9, x = -215.5 ± spacing/2, from z = 31.8. Contact lugs point to the rear (+y), lever to the front.
- `endstop-holder-y` gets a cut-out in the wall above the console (x -226…-205, z 31.8…40) for the contact lugs and wires. Its console now runs over the full width (x -228…-203) so it rests on the bed when the part is printed standing on its end face (x = -228). Printed like this, the pins lie horizontally and do not break off at a layer line.
- The pin spacing is a parameter of both scripts (`cad/gantry-bracket-walls.py`, `cad/endstop-holder-y.py`), default 9.5 mm. A fit-test plate with both spacings (`print/endstop-pin-test.stl`, 8.5 and 9.5 mm) confirmed 9.5 mm on 2026-12-20.
- The pins are 0.4 mm shorter than the switch is thick. The switch holds by friction; if it is loose, a drop of glue or a cable tie around switch and console fixes it.

## Alternatives considered

- M2.5 screws with nuts in new holes: needs nut pockets under the console and still depends on the exact spacing. Rejected at the user's request in favour of pins.
- Pins with heat-staked heads: possible later if friction is not enough; the pins would have to be approx. 1 mm longer.

## Consequences

### Positive

- No small screws and nuts; the switch is mounted in seconds.
- The real hole position (off-centre) is modelled, the trigger points stay the same.
- The Y switch no longer collides with the wall behind it.

### Negative

- Pins Ø 2.4 printed vertically (X console, bracket printed flat) are weaker than horizontal ones. The switch loads are small.
- The SolidCraft master (`cad/desk-pen-plotter.sc`) carries the pins too (parameter `sw_ab`); the STL files come from the Python scripts.

## Interim adapter

Until the new holders are printed, `cad/endstop-adapter.py` (`print/endstop-adapter-x.stl`, `print/endstop-adapter-y.stl`) carries the switch on the OLD holders: a 2.5 mm plate screwed into the two old holes (9.5 mm apart) with 2 × M3 × 6 DIN 7991, with the two pins on top. The X switch sits 10 mm further right (x -253…-243) on a cantilever beside the old console, because the pen carriage hit the Y carriage before the switch triggered; it now triggers at cx approx. -206 (the expected X travel of 420 mm turned out too large, see [../verification.md](../verification.md#on-the-machine)). The Y switch sits half a pitch (4.75 mm) further along its length so the pins clear the screw heads, and 4 mm further forward, so it triggers approx. 4 mm earlier. Both switches sit 2.5 mm higher.

## Related

- [0010 Endstops](0010-endstops-nc-x-left-y-rear.md), [0019 KW4 switch](0019-kw4-endstop-switch.md), [0029 Gantry brackets](0029-gantry-brackets-with-walls.md)
- [../design.md](../design.md), [../bom.md](../bom.md), [../open-issues.md](../open-issues.md)
