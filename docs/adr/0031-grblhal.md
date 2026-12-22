# 31. grblHAL instead of the own firmware

- Status: Accepted
- Date: 2026-12-22

## Context

The own MicroPython firmware (`firmware/src`) was written for the Pimoroni Yukon and would have needed a new hardware layer for the SKR Pico ([0024](0024-btt-skr-pico.md)). It also has no look-ahead, so curves made of many short pieces become slow, and no work offset for the paper.

## Decision

The plotter runs [grblHAL](https://github.com/grblHAL/RP2040), which has a board map for the SKR Pico V1.0 and CoreXY support. All settings of this machine are compile time defaults in `firmware/grblhal/machine.cmake`.

- Drivers X and Y are swapped in the board map to get the reversed X direction right, without any inversion.
- The pen servo on gpio29 is driven as a "spindle": `M3 S1500` lowers, `M5` lifts. Unlike `M280`, these commands wait for the move before them, and every reset or alarm lifts the pen.
- Homing stays Y first, then X ([0018](0018-homing-y-before-x.md)). Zero is 3 mm before the switches.
- CNCjs on a Raspberry Pi is the user interface.

## Alternatives considered

- Port the own firmware to the SKR Pico: new STEP/DIR and TMC2209 code, and look-ahead still missing. Not chosen.

## Consequences

### Positive

- Look-ahead, soft limits, work offsets and driver setup over UART come with the firmware.
- Works with common senders.

### Negative

- Files that move the pen with `Z` must be translated (`firmware/tools/send_grblhal.py`).
- `firmware/tools/jog_ui.py` needs MicroPython and does not work any more. `firmware/src` is kept for reference only.
- 12 V must be on before the board starts, otherwise the drivers are not configured.

## Related

- [0018 Homing](0018-homing-y-before-x.md), [0024 SKR Pico](0024-btt-skr-pico.md)
- [../../firmware/README.md](../../firmware/README.md), [../../firmware/grblhal/README.md](../../firmware/grblhal/README.md)
