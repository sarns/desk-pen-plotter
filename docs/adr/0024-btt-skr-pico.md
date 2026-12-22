# 24. BTT SKR Pico V1.0 as controller

- Status: Accepted, amended by [0031](0031-grblhal.md) (firmware)
- Date: 2026-12-12
- Amended 2026-12-22: motor pin order, endstop 5 V contact, servo supply, driver fan

## Context

The Pimoroni Yukon ([0004](0004-pimoroni-yukon.md)) needs a host board plus four modules (two stepper drivers, a regulated servo module and an input module). Together they cost about EUR 86.51 plus shipping from the UK, the largest item in the bill of materials. A comparison of controller boards (project research of 2026-12-11) found the BIGTREETECH SKR Pico V1.0 as the cheapest board that keeps the RP2040, so the own MicroPython firmware can be ported instead of replaced.

SKR Pico V1.0 facts used here (BTT manual, pin diagram, schematic and STEP model from [github.com/bigtreetech/SKR-Pico](https://github.com/bigtreetech/SKR-Pico)):

- RP2040, USB-C, power input 12/24 V on a 2-pole screw terminal (KF301), on-board fuse.
- 4 TMC2209 drivers in UART mode (X, Y, Z with two connectors Z1/Z2, E). BTT recommends a fan on the drivers above 0.8 A.
- Board 85 × 56 mm, four mounting holes on a 58 × 49 mm pattern, 3.5 mm from the left and top edge. The holes in the STEP model are Ø 2.7 mm.
- All signal and motor connectors are JST-XH 2.54 (XH2.54-2P/3P/4P in the STEP model). Motor connectors are 4-pole with pin order 1B, 1A, 2A, 2B (schematic, left to right in the pin diagram; see the amendment below). Endstop connectors are 3-pole: signal, GND, 5 V.
- Servo connector ("SERVOS", the BLTouch servo part): gpio29, 5 V, GND.
- Endstops: X-STOP gpio4, Y-STOP gpio3. The DIAG jumpers for sensorless homing connect the driver DIAG outputs to these pins and must be removed when real switches are used.

## Decision

The SKR Pico V1.0 replaces the Yukon with all its modules. Only the hardware changes now; the firmware is ported later.

| Board connector | Connected | Pins |
|---|---|---|
| X (driver X, UART address 0) | Motor A, rear left | 1B, 1A, 2A, 2B |
| Y (driver Y, UART address 2) | Motor B, rear right | 1B, 1A, 2A, 2B |
| X-STOP | Endstop X (gantry, left) | gpio4, GND, 5 V (5 V contact removed) |
| Y-STOP | Endstop Y (rear profile) | gpio3, GND, 5 V (5 V contact removed) |
| SERVOS | Servo MG90S | gpio29 (signal), 5 V, GND |
| POWER | 12 V power supply | 12/24 V, GND (screw terminal) |
| USB-C | PC | |
| Z1, Z2, E, Z-STOP, E0-STOP, PROBE, fans, heaters, thermistors | free | |

**Amended 2026-12-22 (motor pin order):** the BTT pin diagram prints 2B, 1B, 1A, 2A for the motor connectors, which contradicts the BTT schematic (SKR Pico V1.0-SCH.pdf). The schematic has XM1/YM1 pin 4 = 1B, 3 = 1A, 2 = 2A, 1 = 2B, so each coil sits on two adjacent pins. The schematic is followed. [The connection picture](../images/skr-pico-connections.png) is based on the BTT diagram, with the motor labels corrected. The motors ran on 2026-12-20; no rewiring is needed.

- Motor A goes to driver X and motor B to driver Y only as a naming convention. In CoreXY both motors take part in every axis; the firmware does the mixing.
- Endstops stay normally closed against GND ([0010](0010-endstops-nc-x-left-y-rear.md)). The switch connects signal and GND; the 5 V contact and wire are removed from the 3-pole housing completely (the 5 V pin has no fuse of its own, and the closed switch can short a connected 5 V wire to GND). The input pull-up comes from the RP2040.
- Cables plug in with JST-XH housings. To avoid a crimp tool, pre-crimped JST-XH pigtails are soldered to the existing wires.
- The board sits on the printed controller mount (formerly the Yukon mount, [0023](0023-yukon-mount-no-dc-jack.md)) on four standoffs Ø 6 mm, 12 mm high, with M2.5 × 8 self-tapping screws. The motor connectors point to the rear, the endstop row points to the frame, power, USB-C and servo point right.

## Alternatives considered

From the controller research of 2026-12-11:

- BTT SKR Mini E3 V3.0 (STM32, Marlin/Klipper): sold by roboter-bausatz.de, but the own firmware would be dropped.
- MKS DLC32 with FluidNC (ESP32): ready plotter firmware with WLAN, but drivers on sockets and not from a German shop.
- Raspberry Pi Pico 2 with two loose TMC2209 boards: cheaper (approx. EUR 26), but hand wiring on perfboard.
- Keeping the Yukon: about EUR 58 more than the SKR Pico incl. shipping, and the order deadline from the UK before Christmas.

## Consequences

### Positive

- One board instead of host plus four modules. Electronics cost drops from approx. EUR 96.51 (Yukon incl. estimated shipping) to approx. EUR 38.19 (SKR Pico incl. estimated shipping).
- TMC2209 drivers are quiet and their current is set by software over UART.
- Plug connectors for motors, switches and servo instead of screw terminals and loose Dupont sockets.
- Two spare drivers (Z, E) and spare inputs stay free.

### Negative

- The own firmware in `firmware/src` targets the Yukon. Solved on 2026-12-22 with grblHAL ([0031](0031-grblhal.md)) instead of a port. A port would need a new hardware layer: STEP/DIR stepper class (preferably PIO step pulses), TMC2209 configuration over UART, new pin numbers, and no buttons A/B.
- No fan for now (amended 2026-12-22): grblHAL sets 0.77 A run, 50 % hold. BTT recommends a fan above 0.8 A, so one is needed if the current is raised above that.
- The 5 V pins of the endstop and servo connectors have no fuse of their own (F1, 0.75 A, is only in the USB VBUS line). The regulator itself is a TPS5450 (5 A) per the schematic, enough for the servo (MG90S stall current approx. 0.7 A; amended 2026-12-22).
- The board has no reverse polarity protection documented; measure the power supply polarity before connecting.
- The STEP model is not redistributed with this repository (no license stated in the BTT repository); it is embedded in the CAD file like the earlier Yukon model.
- The board model's PCB is 0.62 mm thick; the real board is probably 1.6 mm. The screw heads in the CAD model sit on the model's top surface.

## Related

- Supersedes [0004](0004-pimoroni-yukon.md) and [0013](0013-yukon-slot-assignment.md); changes the power input of [0023](0023-yukon-mount-no-dc-jack.md)
- [0010 Endstops](0010-endstops-nc-x-left-y-rear.md), [0022 Soldered servo cable](0022-soldered-servo-cable.md)
- [../wiring.md](../wiring.md), [../bom.md](../bom.md), [../images/skr-pico-connections.png](../images/skr-pico-connections.png)
