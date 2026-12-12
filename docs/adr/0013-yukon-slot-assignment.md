# 13. Yukon slot assignment

- Status: Superseded by [0024](0024-btt-skr-pico.md)
- Date: 2026-12-10

## Context

The Pimoroni Yukon has six module slots ([0004](0004-pimoroni-yukon.md)). The plotter needs two stepper drivers, one 5 V servo output and two digital inputs for the endstops. Stepper drivers run on the RP2040 PWM hardware. Some slots share PWM channels, so the placement of the modules matters.

## Decision

| Slot | Module | Connected |
|---|---|---|
| 1 | Dual Motor / Bipolar Stepper (DRV8424P) | Motor A, rear left |
| 2 | Dual Motor / Bipolar Stepper (DRV8424P) | Motor B, rear right |
| 3 | Quad Servo Regulated (5 V) | Servo MG90S |
| 5 | Quad Servo Direct, used only as inputs | Endstop X on connector 1, endstop Y on connector 3 |
| 4, 6 | free | |

- Slots 1 and 5 share PWM channels, and so do slots 2 and 6. The stepper modules therefore sit in 1 and 2. Using slot 5 only as inputs does not disturb slot 1.
- The Direct module is wired to signal and GND only. The middle V+ pin carries the 12 V supply and must never be connected.
- The firmware names are `SLOT_MOTOR_A`, `SLOT_MOTOR_B`, `SLOT_SERVO` and `SLOT_SWITCHES`, with `SWITCH_X` and `SWITCH_Y` for the connectors.

## Alternatives considered

- Proto module (€4.70) instead of the Quad Servo Direct module (€5.89) for the endstop inputs. It saves €1.19, but it needs soldering and the pull-ups would have to be set by hand.

## Consequences

### Positive

- No PWM conflict between the stepper modules and the input module.
- The servo gets its 5 V from the regulator of the Regulated module.
- Slots 4 and 6 stay free for later additions.

### Negative

- The Direct module has 12 V on its middle pin. A wrong plug destroys the input. The wiring therefore uses two single Dupont sockets and leaves the middle position empty.
- The pin order (signal / V+ / GND) on the Direct and Regulated modules was not verified. Read the board print and measure against the XT30 ground before the first plug-in.
- Using an input-only Direct module costs €5.89 for two switches.

## Related

- [0004 Pimoroni Yukon](0004-pimoroni-yukon.md)
- [0010 Endstops](0010-endstops-nc-x-left-y-rear.md)
- [0022 Soldered servo cable](0022-soldered-servo-cable.md)
- [../wiring.md](../wiring.md), [../bom.md](../bom.md), [../../firmware/README.md](../../firmware/README.md)
