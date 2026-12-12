# 4. Pimoroni Yukon as electronic controller

- Status: Superseded by [0024](0024-btt-skr-pico.md)
- Date: 2026-12-10

## Context

The plotter needs a controller for two stepper motors, a servo and two endstops that accepts G-code. A DLC32 board with FluidNC was considered first. It was replaced by the Pimoroni Yukon. The sources do not say why. Pimoroni has its own plotter example for the Yukon with a stepper class, `OkayStepper`.

## Decision

Controller: Pimoroni Yukon (RP2040, six module slots, XT30 power input, 5 to 17 V).

- Firmware: MicroPython with Pimoroni's Yukon library. Own files: `config.py`, `gcode.py`, `main.py`, `plotter.py`. It uses `OkayStepper` from Pimoroni's plotter example, calculates CoreXY, lifts the pen with the servo and accepts G-code over USB.
- Tested only against the library state of 2026-12-08 (commit a57a807 of pimoroni/yukon), and only in a PC simulation. Nothing has run on hardware.
- Supply: 12 V / 3 A power supply. Modules deliver 1.6 A continuous per coil; the motors are rated 1.7 A. Current limit set to 1.143 A (the driver steps are fixed: 0.786, 1.143, 1.611 A).
- Microsteps: 8 software microsteps, which gives 0.025 mm resolution.
- Motion: no look-ahead. Each line starts and ends at 20 mm/s, straight lines run up to 40 mm/s.
- Step pulses come from MicroPython timers: up to 3200 timer callbacks per second and motor. Whether this runs smoothly is unverified.
- Electronics cost EUR 86.51 plus about EUR 10 shipping from the UK (estimated, only shown at checkout).

## Alternatives considered

- MKS DLC32 (ESP32) with FluidNC and two TMC2209 drivers: about EUR 54 cheaper, but never tested.
- Proto module instead of Quad Servo Direct for the endstop inputs: saves EUR 1.19, but needs soldering and own pull-ups (listed as a saving option, not taken).

## Consequences

### Positive

- Hardware modules for stepper drivers, regulated servo supply and inputs, no loose driver boards.
- A PC simulation of the firmware exists for testing without hardware.
- The library and the plotter example give a starting point.

### Negative

- About EUR 54 more expensive than the DLC32 variant. The Yukon electronics are the largest item in the bill of materials; the total is about EUR 390 against the EUR 300 budget.
- Smoothness at up to 3200 callbacks per second is unverified. If it jerks, lower `RAPID` and `MOTOR_MAX`.
- A library update can change the `OkayStepper` API.
- Motor direction, current and servo end positions (marked `CHECK` in `config.py`) must be set at the first build.

## Related

- [0013](0013-yukon-slot-assignment.md)
- [0023](0023-yukon-mount-no-dc-jack.md)
- [../bom.md](../bom.md)
- [../wiring.md](../wiring.md)
- [../../firmware/README.md](../../firmware/README.md)
