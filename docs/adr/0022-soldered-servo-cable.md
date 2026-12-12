# 22. Servo cable soldered instead of extension lead

- Status: Accepted
- Date: 2026-12-10

## Context

The MG90S servo has a 25 cm lead. The servo sits on the pen carriage. The lead reaches the moving end of the X drag chain. From there the signal has to travel through both drag chains to the Yukon, about 1.7 m in total. The first plan joined servo and extension with a JR connector at the chain end. The JR housing is about 8 mm wide, and the chain is 7 mm inside, so the plug cannot go inside the chain. The planned RC servo extension (150 mm, old BOM pos 35) is no longer available.

## Decision

Cut the servo cable under the plate at the moving end of the X chain. Solder it to the wire (silicone cable 24 AWG) that runs through the chains. Put the joint outside the chain and insulate it with heat shrink.

At the Yukon the cable ends in 3 Dupont sockets on the 3-pin header of the Regulated module. With the two endstop pairs this makes 7 Dupont sockets at the Yukon. Since [0024](0024-btt-skr-pico.md) (SKR Pico) the cable ends in a 3-pole JST-XH plug on the SERVOS connector instead. The servo line is cut to 1.7 m.

## Alternatives considered

- JR connector at the chain end. Does not fit into the 7 mm chain.
- RC servo extension 150 mm, cut in the middle. Not available any more.

## Consequences

### Positive

- No connector in the chain.
- No extra part to buy.

### Negative

- Replacing the servo means cutting and soldering again.
- The joint must be kept outside the chain and strain-relieved.
- Wire colours: the silicone cable comes only in black and red. Mark the three servo wires.
- A 470 µF capacitor at the servo may be needed if it twitches. This was not checked.

## Related

- [0011 Drag chains](0011-drag-chains.md)
- [0013 Yukon slot assignment](0013-yukon-slot-assignment.md)
- [../wiring.md](../wiring.md), [../bom.md](../bom.md)
