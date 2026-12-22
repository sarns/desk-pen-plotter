# Architecture Decision Records

This folder holds the Architecture Decision Records (ADRs) of the pen plotter. An ADR records one significant decision: the context, what was decided, the alternatives and the consequences. The approach is described in [0001](0001-record-architecture-decisions.md).

## Add an ADR

1. Copy [template.md](template.md) to `NNNN-kebab-title.md`, using the next free number.
2. Fill in all sections. Use the date of the decision. If a reason was not written down, say so.
3. Add a row to the index below.
4. To replace a decision, write a new ADR and set the old one to `Superseded by [NNNN](...)`. Do not delete the old ADR.

## Index

[0001](0001-record-architecture-decisions.md) describes how decisions are recorded.

### General design direction

| No. | Title | Status |
|---|---|---|
| [0002](0002-corexy-a3-plotter.md) | CoreXY pen plotter in A3 format | Accepted |
| [0003](0003-belt-drive-linear-rails.md) | Belt drive and linear rails | Accepted |
| [0004](0004-pimoroni-yukon.md) | Pimoroni Yukon as electronic controller | Superseded by [0024](0024-btt-skr-pico.md) |
| [0005](0005-aluminium-extrusion-frame.md) | Aluminium frame from standard 2020 extrusion | Accepted |
| [0006](0006-3d-printable-parts.md) | Custom parts are 3D-printable | Accepted |

### Detail decisions

| No. | Title | Status |
|---|---|---|
| [0007](0007-solidcraft-single-source.md) | SolidCraft model as single source for geometry | Accepted |
| [0008](0008-corexy-two-belt-planes.md) | CoreXY drive with two non-crossing belt planes | Accepted |
| [0009](0009-servo-pen-lift-springs.md) | Servo pen lift with spring-loaded pen holder | Accepted, amended by [0016](0016-steel-pins-from-below.md) |
| [0010](0010-endstops-nc-x-left-y-rear.md) | Normally-closed endstops, X left and Y rear | Accepted (switch model changed by [0019](0019-kw4-endstop-switch.md), X switch mount by [0029](0029-gantry-brackets-with-walls.md)) |
| [0011](0011-drag-chains.md) | Cable routing in two 7 x 7 mm drag chains | Accepted |
| [0012](0012-corner-bridges.md) | Corner bridges above the rear corner idlers | Accepted |
| [0013](0013-yukon-slot-assignment.md) | Yukon slot assignment | Superseded by [0024](0024-btt-skr-pico.md) |
| [0014](0014-c-shaped-gantry-plates.md) | C-shaped gantry plates instead of four separate plates | Accepted |
| [0015](0015-idler-block-anti-rotation.md) | Anti-rotation of the front idler blocks | Accepted |
| [0016](0016-steel-pins-from-below.md) | Pen-holder steel pins pressed in from below | Accepted, amended by [0025](0025-steel-pins-45mm.md), [0028](0028-two-part-pen-carriage.md) |
| [0017](0017-standard-corner-brackets.md) | Four standard aluminium corner brackets S206WS20A | Accepted |
| [0018](0018-homing-y-before-x.md) | Homing Y first, then X | Accepted |
| [0019](0019-kw4-endstop-switch.md) | KW4-3Z-3 endstop switches | Accepted, amended by [0030](0030-endstop-switch-on-pins.md) |
| [0020](0020-hammer-nuts.md) | Slot-6 hammer nuts instead of sliding T-nuts | Accepted |
| [0021](0021-din912-screw-lengths.md) | DIN 912 cap screws and screw length in slot 6 | Accepted, amended by [0026](0026-motor-mount-hammer-nuts.md), [0029](0029-gantry-brackets-with-walls.md) |
| [0022](0022-soldered-servo-cable.md) | Servo cable soldered instead of extension lead | Accepted |
| [0023](0023-yukon-mount-no-dc-jack.md) | Yukon mount without panel DC jack | Accepted, amended by [0024](0024-btt-skr-pico.md) |
| [0024](0024-btt-skr-pico.md) | BTT SKR Pico V1.0 as controller | Accepted, amended by [0031](0031-grblhal.md) |
| [0025](0025-steel-pins-45mm.md) | Standard 45 mm steel pins in thicker upper lugs | Accepted, amended by [0028](0028-two-part-pen-carriage.md) |
| [0026](0026-motor-mount-hammer-nuts.md) | Motor mounts on hammer nuts with a corner cheek | Accepted |
| [0027](0027-rail-centering.md) | Y rails centred at all four corners | Accepted |
| [0028](0028-two-part-pen-carriage.md) | Two-part pen carriage: carriage base and pen module | Accepted |
| [0029](0029-gantry-brackets-with-walls.md) | Thicker gantry brackets with back wall and built-in X endstop console | Accepted, amended by [0030](0030-endstop-switch-on-pins.md) |
| [0030](0030-endstop-switch-on-pins.md) | Endstop switches pushed onto two printed pins | Accepted |
| [0031](0031-grblhal.md) | grblHAL instead of the own firmware | Accepted |
