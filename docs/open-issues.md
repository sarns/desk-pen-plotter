# Open issues

State: 2026-12-22. The plotter is built, runs grblHAL and made its first drawing on 2026-12-22. Every item below is open.

## Frame

- [ ] Frame brackets S206WS20A: dimensions and scope of delivery are not on the shop page, the model assumes them ([design.md](./design.md#frame-corners)). Measure after purchase. Before the first drawing check that the pen stays clear in the front corners at `gy` = 75. Otherwise raise `Y_MIN` in `config.py`.
- [ ] Slot nuts are simplified as boxes with a 3.6 mm deep chamber. The screw lengths apply to flat slot nuts for slot 6. Check the height when buying.
- [ ] Fit of the slot nuts from roboter-bausatz.de: the M4 nuts are listed for "V-Slot", and a review says the M3 hammer nuts did not fit the shop's profiles. The profile comes from alu-verkauf.de. Order a few extra and test before assembly.
- [ ] Fit of the hammer nuts in the AV profiles ([ADR 0020](./adr/0020-hammer-nuts.md)) is not tested.
- [ ] Rail centring: fork gap 12.2 mm and the 2 mm lips under the carriage (about 1 mm clearance) are not tested. Print one rear end piece first and check against rail and carriage.
- [ ] Gantry plates collide with the X carriage at the ends of X travel: the lower plate's front lip (|x| 232…267, y 212…220, top of the profile) is in the path of the MGN12H carriage (y 207…217, 3.5 mm above the profile top) from |`cx`| ≈ 209.3. CAD interference about 100 mm³ at `cx` = ±215, 170 mm³ at ±219, both sides, every `gy`. Found 2026-12-18 once the carriage was modelled 10 mm deep. Proposed fix: notch the lip at |x| 231…243.5 (removes about 0.3 cm³ per plate, the plate stays one piece); reprint both plates. Until then keep X travel within ±209.
- [ ] At `cx` = ±219 (carriage on the hard stop) and `gy` = 75 the pen touches the front corner brackets (`Winkel_VL`/`_VR` and their screws, about 30 mm³); at ±215 it is clear.
- [ ] Gantry plates: the two M4 slot nuts sit 0.5 mm apart. That holds for slot nuts up to 10 mm long, longer ones do not fit.

## Motion

- [ ] Belt jump: during the A4 test drawing on 2026-12-22 the belt jumped in places. The cause is unknown (belt tooth on the pulley or lost motor steps). Next test: a drawing with control crosses that are traced again after each section, and watch the motor pulleys.
- [ ] Travel limits: X 0 to 392 and Y -322 to 0 are set on the board (`$130=395`, `$131=325`; measured free to X 397 and Y -327 on 2026-12-22). Drive once slowly to all four edges and check that nothing touches. A3 landscape needs 420 mm in X and does not fit. In CAD the X carriage hits the gantry plate at |`cx`| ≈ 209.3, approx. 415 mm from the switch; why the real travel is approx. 15 mm less is unexplained.
- [ ] Thread depth in the MGN12H carriage is not checked. Shorten M3 screws that are too long. Since 2026-12-17 the gantry brackets are 5 mm thick, so M3 × 8 countersunk sticks out 3.0 mm ([ADR 0029](./adr/0029-gantry-brackets-with-walls.md)).
- [ ] Gantry brackets ([ADR 0029](./adr/0029-gantry-brackets-with-walls.md)): decide whether to bring the corner rollers and motor pulleys up by 1 mm too ([design.md](./design.md#gantry-brackets)). Until then the Y belt runs in the CAD model (`Riemen_A2`, `_A5`, `_B2`, `_B5`) touch the lifted gantry roller flanges by 0.5 mm.
- [ ] Gantry plates: approx. 1.6 mm remain between web and roller, and 1.3 mm (left) or 2.3 mm (right) between web and belt. Measure the rollers first.
- [ ] Roller dimensions are assumed (width 9 mm, flange Ø 18 mm). Measure the purchased rollers before printing.
- [ ] Front idler rollers are supported on one side only. Whether the roller tilts and the belt wanders shows only after assembly. If so, add a bridge as at the rear. A cap for this is drafted ([corner-caps.md](./corner-caps.md)), not tested.
- [ ] Rear right corner roller flexes under load (seen on the machine on 2026-12-22). Its threaded insert sits crooked, which is the most likely cause; the 5 mm arm of the corner bridge is not the weak point by calculation. Straighten the insert, or fit the drafted caps ([corner-caps.md](./corner-caps.md)). The caps are not printed or tested; measure the roller width first (9.0 mm assumed).
- [ ] Motor shaft length 20 to 24 mm. Calculated, only approx. 1 mm remains between the shaft of motor A (24 mm) and belt B.

## Pen carriage

- [ ] Servo and horn dimensions are assumed. The belt clamp with tooth grooves is untested. Print the carriage and pen holder first and test with the real parts.
- [ ] Two-part carriage ([ADR 0028](./adr/0028-two-part-pen-carriage.md)): the screwed joint of base and pen module is untested; the posts leave about 1.3 mm wall beside the lower M3 holes. Insert hole Ø 4.0 is not taken from the BN1052 datasheet, check it against the bought inserts. Update 2026-12-19 (9 mm plate, module 3 mm forward, belt slots 3.0 × 7.4 mm): check on the next print that the jaw still clamps the belt over the wider slot. Update 2026-12-21 (servo cable slot, window 13.0 × 23.6, pins glued in Ø 3.4, holder printed Ø 2.8, drilled to 3.1): test with the real servo.
- [ ] Leaf spring pen holder ([guide](./pen-flexure.md), mounted 2026-12-22): contact force and fatigue life of the leaves are not measured, and it is not in the SolidCraft master. PETG creeps, so leave the pen down in breaks. Next version: cable slot at the shaft end of the servo, more clearance between column and servo frame. The points about pen module, steel pins and springs apply to the earlier holder.
- [ ] Later: gain travel in X and Y with an optimised pen holder (goal: A3 landscape, 420 mm in X). Only after everything else has been tested, so that parts are not printed several times. How much travel it gives is not known yet.
- [ ] Spring rate of the pen holder is estimated. Check the contact force on the built machine.

## Electronics and firmware

- [ ] First drawing: measure the 60 mm square (sides 60.0 mm, diagonals 84.9 mm) and correct the steps per mm or the squareness if needed.
- [ ] SKR Pico: remove the X-DIAG and Y-DIAG jumpers before connecting the endstops.
- [ ] SKR Pico model: PCB in the STEP file is 0.62 mm thick, the real board probably 1.6 mm. Board hole Ø 2.7 (M2.5) taken from the model, not measured.
- [ ] Drawing tools: no result is recorded yet for a sheet from the [Strava plotter](./strava-plot.md), the [map plotter](./map-plot.md) or for the [overall drawing](../firmware/examples/overall-drawing-a4.gcode).
- [ ] JST-XH pigtails (BOM pos 43): price and wire colours not read.

## Wiring and cable routing

- [ ] Cable clips, cable exit at `chain-mount-y` and eyelet at `endstop-holder-y` (2026-12-22) are designed but not printed or tested. Print one clip first and check that the key fits the slot and the M5 × 10 grips the hammer nut.
- [ ] The same three parts are Python scripts only; the SolidCraft master and the STEP file still show the old `chain-mount-y` and `endstop-holder-y` and no clips.
- [ ] Drag chains: the envelopes are boxes, not a real chain model. Compare chain dimensions and bending radius with 7 × 7 mm / R 18 when buying. Otherwise adjust the holder heights.

## BOM and ordering

- [ ] Small parts from the last two CAD steps (BOM pos 26–30) are estimated only.
- [ ] Total cost approx. €335, of which approx. €60 is estimated, about €35 over budget ([bom.md](./bom.md)). TinyTronics shipping €9.94 incl. VAT assumed.
