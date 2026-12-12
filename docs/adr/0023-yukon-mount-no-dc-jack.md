# 23. Yukon mount without panel DC jack

- Status: Accepted, amended by [0024](0024-btt-skr-pico.md)
- Date: 2026-12-10

## Context

The Yukon sits behind the rear profile on a printed mount (`yukon-mount`). The power supply is 12 V / 3 A with a 5.5 × 2.1 mm DC plug. The Yukon takes 5 to 17 V on an XT30 socket. An earlier bill of materials listed a panel DC jack with screw terminal (5.5 × 2.1) for this.

## Decision

The mount has no jack holder. A DC coupler 5.5 × 2.1 with a cable hangs free behind the mount. Its wires are soldered to the lead of the XT30 plug and insulated with heat shrink. A cable tie through a slot in the base of the mount is the strain relief.

Mount geometry:

- Base plate 4 mm on the table behind the rear profile, plus a vertical plate on the profile fixed with 2 × M5 and a slot key in the outer slot.
- Board on four 12 mm standoffs, with a window in the base below. Printed flat, no supports.
- The top of the modules is at z ≈ 34. The belts run above, from z = 65.

Before plugging in, measure the polarity. The centre pin of a 5.5 × 2.1 plug is usually positive. Check it on the supply plug with a multimeter.

## Update 2026-12-11

The free-hanging DC coupler is dropped as well. The DC plug of the power supply is cut off and its lead is soldered straight to the XT30 lead. Measure the polarity before cutting. The BOM position (formerly pos 39) is removed.

## Update 2026-12-12

The Yukon is replaced by the BTT SKR Pico ([0024](0024-btt-skr-pico.md)). The mount stays, now as the controller mount (`controller-mount.stl`): standoffs Ø 6 mm on the 58 × 49 mm hole pattern of the SKR Pico, base plate 6 mm deeper (y up to 547), window 44 × 53 mm. There is no XT30 any more: the power supply lead gets wire end ferrules and goes into the POWER screw terminal of the board. Measure the polarity before connecting.

## Alternatives considered

- Panel DC jack with screw terminal in a holder on the mount. A holder existed briefly and was removed. The reason is not documented at the time.

## Consequences

### Positive

- Simpler mount.
- One less part to hold and fit.

### Negative

- The coupler hangs free. Strain relief relies on a cable tie.
- The joint on the XT30 lead is soldered by hand. Polarity must be verified by measurement.
- The positions of the connectors on the real board are not verified. The XT30 and USB-C face right, buttons A, B and BOOT face left, according to the GrabCAD model.

## Related

- [0004 Pimoroni Yukon](0004-pimoroni-yukon.md)
- [0013 Yukon slot assignment](0013-yukon-slot-assignment.md)
- [../design.md](../design.md), [../wiring.md](../wiring.md), [../bom.md](../bom.md)
