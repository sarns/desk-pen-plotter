# Wiring

State: 2026-12-22 (controller changed from the Pimoroni Yukon to the BTT SKR Pico, [ADR 0024](adr/0024-btt-skr-pico.md)). The plotter is built and moves: frame, axes, belts, motors and both endstops are connected; XY jogging, homing and a 100 mm circle were run on 2026-12-20 with stock MicroPython and `firmware/tools/jog_ui.py`. Not yet done: nothing has been drawn with a pen, the servo/pen module has not been reported as tested, the drag chains and cable clips are not finished, and the own firmware in `firmware/src` is not yet ported from the Yukon. All lengths are calculated from CAD coordinates and must be re-measured on the real build. Prices come from the linked shop pages of 2026-12-10 (status "read") or are "estimated"; "not checked" means the information was not found on the page.

Related: controller and connector assignment in [ADR 0024](adr/0024-btt-skr-pico.md), drag chains in [ADR 0011](adr/0011-drag-chains.md), soldered servo cable in [ADR 0022](adr/0022-soldered-servo-cable.md), firmware setup in [../firmware/README.md](../firmware/README.md). Quantities and prices of record are in [bom.md](bom.md).

## Assumptions

- **Controller:** BTT SKR Pico on `controller-mount` behind the rear profile, x -110…-10, y 458.5…547, board underside at z = 16. Motor connectors X and Y point to the rear (y ≈ 548, x -83…-57), the endstop row points to the frame (y ≈ 484, X-STOP x -78…-68, Y-STOP x -67…-57), POWER, USB-C and SERVOS point right (x ≈ -18). Each cable keeps a **controller zone of 100 mm** from the profile edge as path to the connector and service length.
- **Power supply:** no socket. The DC plug of the power supply is cut off and its lead gets wire end ferrules and goes into the POWER screw terminal of the SKR Pico.
- **Motor mounts:** they occupy the back of the rear profile at x < -205 and x > 205 (6 mm flange wall, y 460…466, down to the table, two triangular ribs; a corner cheek x ±250…±256, y 417…460, z 0…40 lies on the outer face of each side profile). Below the motors (bottom edge z = 11 or 16) it is free; the ribs reach down only to y ≈ 472.
- **Frame:** side profiles run the full length (y 0…460). The back of the rear profile is at y = 460, slot centre z = 10. A 2020 profile has exactly one slot per side. The underside rests on the table and is not usable.
- **Cable diameter:** silicone wire 24 AWG (0.2 mm²), outer Ø approx. 1.4 mm (typically 1.2 to 1.6 mm, not checked).
- **Reserve:** 10 % on the sum of the sections. Cut length rounded up to 50 mm (servo 100 mm).
- Behind the frame the belts run at z = 65…82. All cables stay below z = 25, well below them.

## 1. Cable overview

| Signal | From | To | Route (sections in mm) | Length with reserve | Cores / cross-section | Connector |
|---|---|---|---|---|---|---|
| Motor A | Motor A (rear left) | SKR Pico X | Motor to first clip 60 + back side x -215 to -60: 165 + controller zone 100 = 325 | 358, **cut to 400 mm** | 4 × 24 AWG (0.2 mm²), 2 twisted pairs | Motor: unclear (see below); board: JST-XH 4-pole pigtail (pos 43), soldered |
| Motor B | Motor B (rear right) | SKR Pico Y | Motor to back side 70 + back side x 230 to -60: 290 + controller zone 100 = 460 | 506, **cut to 550 mm** | 4 × 24 AWG, 2 pairs | as motor A |
| Servo MG90S | Carriage (solder joint at the X chain end) | SKR Pico SERVOS | X chain 340 + gantry to the left 275 + transition 40 + Y chain 295 + bracket to slot 30 + left slot 253 + back side 190 + controller zone 100 = 1523 | 1675, **cut to 1.7 m** | 3 × 24 AWG | Carriage: soldered to the servo cable; board: JST-XH 3-pole pigtail, soldered |
| Endstop X | Switch on the gantry, left | SKR Pico X-STOP | Switch to Y chain end 60 + Y chain 295 + 30 + left slot 253 + back side 190 + controller zone 100 = 928 | 1021, **cut to 1.05 m** | 2 × 24 AWG, twisted | Switch: soldered; board: JST-XH 3-pole pigtail, only IO4 and GND used |
| Endstop Y | Switch on the rear profile (x -225…-205) | SKR Pico Y-STOP | Switch to slot 46 + service length 30 + back side x -215 to -60: 155 + controller zone 100 = 331 | 364, **cut to 400 mm** | 2 × 24 AWG, twisted | as X (IO3 and GND) |
| 12 V | Power supply | SKR Pico POWER | Power supply cable approx. 1.5 m (pos 13, per the page) straight to the board | no extra cable | lead of the power supply | Board: wire end ferrules in the screw terminal |

Motor cable according to the shop page (BOM pos 6): 4 leads, black A+, green A-, red B+, blue B-. **Cable length, connector type and cross-section are not stated** (the page refers to a datasheet). The BOM says "open cable ends"; that is not on the page. Therefore each motor is extended with its own lead up to the terminals. If the motor comes with a plug, the plug is cut off or the extension gets the matching mate. If the motor cable is longer than motor-to-first-clip, it is shortened there, not coiled. The joint is soldered and insulated with heat-shrink tubing. It sits at the motor clip and does not move.

According to the page the servo has 25 cm of cable (connector not stated). That only reaches the chain end at the carriage, where the solder joint to the wire sits (see [ADR 0022](adr/0022-soldered-servo-cable.md)).

## 2. Routing in detail

Terms: **signal bundle** = servo (3 cores), endstop X (2), endstop Y (2). **Motor bundle** = motors A and B.

### 2.1 Gantry and Y chain (servo and switch X)

1. The servo hangs on the carriage. Its cable (25 cm) runs to just below the plate at the moving end of the X chain. There it is cut and soldered to the wire (heat-shrink tubing); the joint stays outside the chain. The previously planned servo extension with connector is no longer available. To replace the servo, separate the solder joint.
2. X chain: 290 mm plus 25 mm lead-in at each end up to the strain relief = 340 mm. Fixed end at x = 0 on the aluminium angle.
3. From the chain end to the left along the gantry profile to the left end (x ≈ -255): 255 mm plus 20 mm height offset. Fixing: cable ties 200 × 2.5 **around the profile** (circumference 80 mm), spacing ≤ 100 mm: at x = -20, -100, -180 (3 pieces; since 2026-12-17 the left gantry bracket with its back wall sits around the profile end from x = -196, so no tie at x = -250). The ties run around the back and top, past gantry plate and bracket, so do not lay them over the gantry plates (web on the left is 27 mm long).
4. The X endstop sits on the console of the left gantry bracket, in front of the left end of the gantry profile (x -253…-243, z 42…48, [ADR 0030](adr/0030-endstop-switch-on-pins.md)). Its cable (2 cores, twisted) runs approx. 60 mm to the moving end of the Y chain on the arm of the left gantry bracket and is strain-relieved there together with the servo cable.
5. Y chain: 245 mm plus 25 mm lead-in at each end = 295 mm. Moving end at the left gantry bracket, fixed end at `chain-mount-y` (x -282…-250, y 232…262, z 0…20).
6. From the fixed end to the outer slot of the left profile (x = -250, z = 10): approx. 30 mm across. One cable tie on the chain mount for strain relief, then a bend with radius ≥ 18 mm into the slot. Since 2026-12-22 `chain-mount-y` has this cable exit (`cad/cable-routing.py`): the open side of the fixed chain end points forward, so the base plate reaches forward to y = 200. The bundle is tied down at y = 230, goes round the Ø 16 post at (-265, 216) with approx. 10 mm radius in a 5.5 mm wide channel, passes the two M5 heads on the outside and is tied down again at y = 259 (x = -262). From there it runs to the lower track of the first clip.

### 2.2 Left outer slot to the rear

7. The signal bundle lies on the **outer face of the left profile** (x = -250) in the lower track of the cable clips, from y ≈ 262 to y = 460: 198 mm, with bend allowance 253 mm. Clip screws at **y = 290, 345, 395**, hook to the rear (spacing ≤ 100 mm). Since 2026-12-16 the corner cheek of the motor mount covers the face from y = 417, so no clip there; the last clip ends at y = 413.
8. **Rear left corner:** the left motor mount lies with its flange wall over the whole corner (x -282…-205). For this the wall has a **cable passage 8 × 7 mm** at the bottom outside the profile (x -266…-258, z 0…7; until 2026-12-16 x -258…-250, moved for the corner cheek). The bundle runs along the outside of the corner cheek, goes through the passage, runs under motor A (free up to z = 11) behind the rib foot line (y ≥ 474) to the right, exits next to the mount at x ≈ -200 and arrives on the back of the rear profile. Radii ≥ 10 mm. Extra length compared with the direct path: approx. 30 mm, included in the reserve.

### 2.3 Back of the rear profile (y = 460)

9. **Two tracks** on the outer face, held by a printed clip (`cable-clip.stl`, P16, 8 ×; screw M5 × 10 into an M5 hammer nut in the slot, cable outside, each track 5.3 × 5 mm): **lower track z ≈ 4 mm = signal bundle, upper track z ≈ 16 mm = motor bundle.** The 12 mm distance keeps motor and signal cables apart.
10. Clip screws (spacing ≤ 100 mm): **x = -185, -140** (hook to the right, between left motor mount and controller mount; the gap up to x = -191 stays free for the Y switch cable) and **x = 50, 120, 190** (between controller mount and right motor mount; at x = 190 turn the clip by 180° so that the hook points left). Lay the cables first, then push the clip over them and tighten. At x < -205 and x > 205 the flange wall of the motor mounts lies on the profile; at x -110…-10 the controller mount.
11. Clips protrude 6.6 mm from the face, 11 mm at the screw head (limit 12 mm, to y = 472, z ≤ 20). Belts (z ≥ 65) and motors are not touched.
12. Motor A: the cable leaves the motor (exit at the housing, position not checked), runs under the motor together with the signal bundle (but not bundled with it) to the right out of the mount, approx. 70 mm to the clip at x = -185, then in the upper track to the controller.
13. Motor B: the housing is at y 490.9…533.2, so 31 mm behind the back face. The cable runs under the motor to the left out of the mount (under the inner rib, y ≥ 474), approx. 70 mm to the clip at x = 190, then in the upper track to the left, up to the controller.
14. At the controller mount (x -110 on the left, x -10 on the right) the tracks leave the back face towards the controller zone. Motor cables go round the mount to the rear edge (connectors X and Y), the endstop cables go to the row facing the frame. The mount has cable tie slots in the base on both sides.

### 2.4 Y endstop

15. The switch (x -225…-205, y 426.5…439.5, z 31.8…38.2) sits above the profile. The cable leaves the holder to the rear, runs over the top (z = 20) 20 mm to the back edge and drops over the edge into the lower track of the back face (signal bundle). A cable tie through the two slots of the eyelet on `endstop-holder-y` (tab x -203…-193, since 2026-12-22) holds it. It comes down to the back face only at x ≈ -198, to the right of the flange wall of the motor mount.
16. 30 mm service length as a loose loop behind the holder so the switch can be replaced.

### 2.5 Power

17. Cut the DC plug off the power supply lead (12 V / 3 A, cable approx. 1.5 m). **Find the polarity first:** with the supply plugged in, measure which core is plus with a multimeter (on 5.5 × 2.1 the centre pin is usually plus). Crimp wire end ferrules on both cores. Secure the lead with a cable tie through a slot in the base of the controller mount as strain relief.
18. Clamp plus to **12/24V** and minus to **GND** of the POWER terminal (labels as printed on the board, see the image in section 5). The board's input is fused, but a reverse polarity protection is not documented: measure again before switching on.

## 3. Chain fill

Inner cross-section 7 × 7 mm = 49 mm². Rule: conductor area ≤ 60 % (29 mm²), conductors not twisted into a bundle, in one or two layers.

| Chain | Contents | Conductor area | Fill | Arrangement |
|---|---|---|---|---|
| X | Servo, 3 × Ø 1.4 mm | approx. 4.6 mm² | approx. 9 % | 3 side by side, 4.2 mm wide |
| Y | Servo 3 + switch X 2 = 5 × Ø 1.4 mm | approx. 7.7 mm² | approx. 16 % | 3 + 2 in two layers, 4.5 × 3.0 mm |

Both fit with a large margin. A flat ribbon cable (3.5 × 1.2 mm, the assumption from the task) would have approx. 4.2 mm² and would also fit, but it is stiffer than silicone wire. Recommendation: **highly flexible silicone wire 24 AWG**, conductors loose in the chain, **not** tied to each other with cable ties. Minimum bending radius for moving silicone wire is about 10 × Ø = 14 mm; the chain has R 18. The Ø figure is not checked; at Ø up to 2 mm the fill stays below 25 %.

## 4. Strain relief, bending radii, EMC

- **Chain ends:** one cable tie 200 × 2.5 around the bundle at each chain end, 20 to 25 mm before the first chain link, fastened to the plate or the holder. Behind the tie the bundle must still be able to run freely over at least R 18. The conductors lie in the chain with some slack; they must not tighten when the chain is stretched.
- **Fixed cables:** bending radius ≥ 5 × Ø (8 mm), in the model ≥ 10 mm.
- **At the controller:** JST-XH plugs on motors, switches and servo, ferrules on the power lead. Strain-relieve each bundle with a cable tie through the slots in the mount base 20 to 30 mm before the connectors, so that no pull reaches the plugs.
- **Motor cables:** one twisted pair per coil (black + green, red + blue), lay approx. 20 mm. Both motors in the upper track, separated from the signals (12 mm distance).
- **Switch signals:** signal and GND twisted, together over the whole length. The servo signal (PWM, 50 Hz) may run in the same chain. Cross motor cables only at right angles.
- **Normally-closed circuit:** a broken cable counts as triggered and the firmware aborts. A loose contact in the cable shows up as an `M119` error.
- **Servo:** 3 × 24 AWG at 1.9 m (with servo) have approx. 0.3 Ω loop resistance per lead. At stall current (approx. 0.7 A) about 0.2 V drops there, uncritical for the pen. A 470 µF capacitor at the servo is possible if it twitches (not checked).

## 5. SKR Pico connections

See [ADR 0024](adr/0024-btt-skr-pico.md). Pin names as printed in the [BTT pin diagram](https://github.com/bigtreetech/SKR-Pico/tree/master/Hardware). Exception: the motor pin order follows the BTT schematic (see below). The firmware in [`../firmware/src`](../firmware/src/) still targets the Yukon and is ported later.

![SKR Pico connections](images/skr-pico-connections.png)

The picture is based on the BTT pin diagram. The motor pin labels in it were corrected to the schematic on 2026-12-22; the original diagram prints 2B, 1B, 1A, 2A.

| No. | Board connector | Connected | Plug | Wires |
|---|---|---|---|---|
| 1 | X (driver X, step gpio11, dir gpio10, enable gpio12) | Motor A, rear left | JST-XH 4-pole | 1B black, 1A green, 2A red, 2B blue |
| 2 | Y (driver Y, step gpio6, dir gpio5, enable gpio7) | Motor B, rear right | JST-XH 4-pole | as X |
| 3 | X-STOP (gpio4, GND, 5V) | Endstop X | JST-XH 3-pole | switch C and NC on gpio4 and GND, 5V contact removed |
| 4 | Y-STOP (gpio3, GND, 5V) | Endstop Y | JST-XH 3-pole | as X-STOP |
| 5 | SERVOS (gpio29, 5V, GND) | Servo MG90S | JST-XH 3-pole | orange/yellow signal, red 5V, brown/black GND |
| 6 | POWER (12/24V, GND) | Power supply 12 V / 3 A | screw terminal | ferrules |
| 7 | USB-C | PC | USB-C cable | |
| 8 | X-DIAG, Y-DIAG jumpers | remove | | |

- **Motor coil assignment:** per the [BTT schematic](https://github.com/bigtreetech/SKR-Pico/tree/master/Hardware) (SKR Pico V1.0-SCH.pdf) the pins of XM1 and YM1 are 4 = 1B (driver OB2), 3 = 1A (OB1), 2 = 2A (OA1), 1 = 2B (OA2). From left to right in the pin diagram this is 1B, 1A, 2A, 2B, so each coil sits on two adjacent pins (1B/1A and 2A/2B). The diagram itself prints 2B, 1B, 1A, 2A, which contradicts the schematic; the schematic is followed. The coil pairs are black/green and red/blue (check with a multimeter, approx. 1.5 Ω per coil); suggested order: black, green, red, blue. Swapping the polarity of one coil only reverses the direction. If the motor only hums, the coils are split: swap the middle two wires. The motors ran on 2026-12-20; no rewiring is needed.
- **Switches:** normally closed (NC), use contacts **C and NC** on the microswitch ([ADR 0019](adr/0019-kw4-endstop-switch.md)). Solder them to the signal and GND wires of the pigtail. **Remove the 5V contact and wire from the housing completely** (not just cut off): the 5 V pin has no fuse of its own, and a 5V wire that reaches the switch can be shorted to GND by the closed NC contact. On 2026-12-20 the board LED went out when the X endstop was plugged in; such a short is the inferred cause.
- **DIAG jumpers:** the jumpers under the drivers connect the TMC2209 DIAG outputs to the endstop pins for sensorless homing. With real switches they must be removed, at least for X and Y. Do this with power off, before the endstops are plugged in and before the first power-up.
- **Servo:** the 5 V come from the regulator on the board, a TPS5450 (TI, 5 A) per the schematic; the MG90S stall current of approx. 0.7 A is fine. The 5 V pin of the servo and endstop connectors has no fuse of its own (the 0.75 A fuse F1 is only in the USB VBUS line).
- **Driver current:** set over UART; `jog_ui.py` uses approx. 0.77 A run / 0.39 A hold. No fan for now. BTT recommends one on the drivers above 0.8 A, so a fan is needed if the current is raised above that (the old Yukon setting was 1.14 A).
- **Pigtails:** colours of bought JST-XH pigtails vary. Mark pin 1 on the housing and check the order against the table before soldering.

## 6. Diagram (top view, not to scale)

```
                       Belts (z 65..82) run across here
        Motor A                                     Motor B
       [######]                                    [######]
          |                                           |
   y=460  +--[Clip]---[Clip]=============[SKR Pico]==[Clip]--[Clip]--[Clip]
          |   x-185   x-140              Zone 100       x50    x120   x190
          |   (upper track z16 = motors,  lower track z4 = signals)
          |   [Y switch] x -225..-205, y 427..440 (cable to the rear over the top edge)
  Profile |
  left    |   Clip y395
  x -250  |
          |   Clip y345
          |
          |   Clip y290
          |   +-- chain-mount-y (y 200..262): cable exit to the lower clip track
          |   |
          |   Y chain (245 mm, on the table, x -278..-271)
          |   |
          |   left gantry bracket (arm = moving end)
          |   |  <- X endstop (cable approx. 60 mm)
          |   +=========== Gantry profile (cable ties around the profile, 3 pieces) ====
          |                                      X chain (290 mm) fixed at x=0
          |                                         |
          |                                      pen-carriage (servo, solder joint at the chain end)
          v y=0
```

Servo and X switch: carriage, X chain, gantry to the left, Y chain, left slot, back side, controller. The Y switch and the motors reach the back side directly.

## 7. Material for the BOM

**Replaces pos 17** (wire, heat-shrink tubing, cable ties, motor cable extension, plugs; the DC panel socket is dropped). Line 17 is dropped; the following positions take its place. The items are included in [bom.md](bom.md) (pos 34, 37, 38, 40, 43, and the clip hammer nuts and M5 × 10 screws inside pos 30 and 42). The table below is the cabling-only view with its own sums.

| Part | Specification | Qty | Price € | Sum € | Shop link | Status |
|---|---|---|---|---|---|---|
| Silicone wire 24 AWG, 1 m, black + red (RBS15722) | Two-core for motors, servo, both switches; cutting plan: 4 pieces of 2 m | 8 (1 m each) | 1.21 | 9.68 | [RB](https://www.roboter-bausatz.de/p/1-meter-silikonkabel-24-awg-flexibel-schwarz-rot) | read (tier 5-19) |
| JST-XH 2.54 pigtails, 4-pole × 2 + 3-pole × 3 + 2 spare (BOM pos 43) | Plugs at the SKR Pico: motors, switches, servo | 7 | approx. 1.20 | 8.40 | | estimated |
| Heat-shrink tubing assortment 8 × 1 m, 2 to 12 mm (RBS12223) | Solder joints, motor extension, servo | 1 | 2.59 | 2.59 | [RB](https://www.roboter-bausatz.de/p/8x-1m-schrumpfschlauch-sortiment-2mm-12mm) | read |
| Cable ties 200 × 2.5 mm, clear, 100 pieces | Gantry, strain relief, controller | 1 | 1.10 | 1.10 | [BB](https://www.berrybase.de/en/kabelbinder-uv-bestaendig-nylon-100-stueck/color-clear/masse-200x2-5mm) | read |
| Hammer nut M5, slot 6 | Cable clips (8 + 2 spare) | 10 | 0.20 | 2.00 | [RB](https://www.roboter-bausatz.de/p/m5-hammermutter-t-schlitz-nut-6) | read |
| Screw M5 × 10 | Cable clips; pos 20 has no spare | 10 | approx. 0.11 | 1.10 | | estimated |
| Wire end ferrules, assortment | Power lead in the POWER screw terminal | 1 | 3.00 | 3.00 | | estimated |
| Cable clip slot 6 (two tracks) | **Printed part** P16 (`cable-clip.stl`), PETG | 8 | 0 | 0 | | |
| **Sum** | | | | **27.87** | | read 15.37 + estimated 12.50 |

The total is in [bom.md](bom.md). Shipping does not change: RB is over €99, and BB is ordered anyway.

Not in the sum:
- **Drag chain pos 26:** [RB 7 × 7 mm, 1 m](https://www.roboter-bausatz.de/p/1-meter-schleppkette-zur-kabelfuehrung-7x7mm) is listed today at €5.49 ("from"); the BOM uses €6.00 estimated. The bending radius is **not stated** there, so R 18 is unchecked.
- **Tools:** soldering iron, side cutters and wire strippers are assumed.

## 8. Open points

1. **Controller:** connector positions come from the BTT STEP model and pin diagram, not from a real board. The controller zone of 100 mm per cable is an assumption.
2. **Rear left corner:** solved with the cable passage in the left motor mount (section 2.2, step 8). Check on the build whether 5 cores plus the motor cable fit comfortably under the motor.
3. **Motor cable:** length, connector and cross-section not stated on the shop page. Measure on arrival and adjust the extension (motor A 400 mm, motor B 550 mm are the target up to the controller). If the motors come with a JST-XH cable that is long enough, use it directly..
4. **Cable clip and cable exit:** designed on 2026-12-22 (`cad/cable-routing.py`, `cad/endstop-holder-y.py`), not yet printed or tested, not yet in the SolidCraft model (the controller mount has cable tie slots). Whether commercial cable clips for slot 6 fit was not checked.
5. **Metre goods:** whether "quantity 2" of the 1 m silicone wires is delivered as a continuous 2 m is not stated on the page. Otherwise there is no continuous piece for the servo (1.7 m) and switch X (1.05 m). Then use a 3-core metre cable, e.g. [connection cable 3 pin 22 AWG, 1 m (RBS15810)](https://www.roboter-bausatz.de/c/kabel/aderleitungen/), €0.79 (read), or ask the shop. Its flexibility for the chain is not checked.
6. **Pin order** of the JST-XH pigtails: the motor order follows the schematic, not the BTT pin diagram (section 5). Pigtail colours vary: check the order before soldering.
7. **Power supply lead:** measure the polarity before cutting off the plug and before connecting the controller.
8. **Wire colours:** the wire exists only in black + red. The two motor pairs and the three servo cores must be marked with heat-shrink rings or stickers.
9. **Servo reserve:** if the servo twitches, add an electrolytic capacitor at the servo (section 4).
10. The lengths in the overview are plan values. Before cutting, lay the chain stretched and in the end position and measure with a string.
