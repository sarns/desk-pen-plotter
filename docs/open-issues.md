# Open issues

State: 2026-12-12. Nothing is built. Every item below is open.

## Time-critical

- [ ] SKR Pico from tinytronics.nl (NL): check stock and delivery time before Christmas.
- [ ] PETG filament (BOM pos 25) is currently not available. Find an alternative before printing.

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

- [ ] Thread depth in the MGN12H carriage is not checked. Shorten M3 screws that are too long. Since 2026-12-17 the gantry brackets are 5 mm thick, so M3 × 8 countersunk sticks out 3.0 mm ([ADR 0029](./adr/0029-gantry-brackets-with-walls.md)).
- [ ] Gantry brackets ([ADR 0029](./adr/0029-gantry-brackets-with-walls.md)): decide whether to bring the corner rollers and motor pulleys up by 1 mm too ([design.md](./design.md#gantry-brackets)). Until then the Y belt runs in the CAD model (`Riemen_A2`, `_A5`, `_B2`, `_B5`) touch the lifted gantry roller flanges by 0.5 mm.
- [ ] Gantry plates: approx. 1.6 mm remain between web and roller, and 1.3 mm (left) or 2.3 mm (right) between web and belt. Measure the rollers first.
- [ ] Roller dimensions are assumed (width 9 mm, flange Ø 18 mm). Measure the purchased rollers before printing.
- [ ] Front idler rollers are supported on one side only. Whether the roller tilts and the belt wanders shows only after assembly. If so, add a bridge as at the rear.
- [ ] Corner bridges: the arm is a 5 mm thick PETG cantilever over approx. 20 mm. Its stiffness under belt tension is not calculated.
- [ ] Motor shaft length 20 to 24 mm. Calculated, only approx. 1 mm remains between the shaft of motor A (24 mm) and belt B.

## Pen carriage

- [ ] Servo and horn dimensions are assumed. The belt clamp with tooth grooves is untested. Print the carriage and pen holder first and test with the real parts.
- [ ] Two-part carriage ([ADR 0028](./adr/0028-two-part-pen-carriage.md)): the screwed joint of base and pen module is untested; the posts leave about 1.3 mm wall beside the lower M3 holes. Insert hole Ø 4.0 is not taken from the BN1052 datasheet, check it against the bought inserts. Update 2026-12-19 (9 mm plate, module 3 mm forward, belt slots 3.0 × 7.4 mm): not yet in `cad/desk-pen-plotter.sc`; check on the next print that the jaw still clamps the belt over the wider slot.
- [ ] Spring rate of the pen holder is estimated. Check the contact force on the built machine.

## Electronics and firmware

- [ ] Firmware is simulated on a PC only (homing, CoreXY, test square, travel limits).
- [ ] Values marked `CHECK` in `config.py` must be set on the machine: motor direction, motor current, servo end positions.
- [ ] Unknown whether `OkayStepper` can deliver the step rate of up to 3200 microsteps/s per motor without jerking.
- [ ] Firmware still targets the Pimoroni Yukon. Port to the SKR Pico: STEP/DIR stepper class (PIO), TMC2209 setup over UART (addresses X 0, Y 2), pins from [ADR 0024](./adr/0024-btt-skr-pico.md), start without buttons A/B.
- [ ] Driver current: either a fan on the TMC2209 drivers (BTT: above 0.8 A) or run current approx. 0.8 A. Not decided.
- [ ] 5 V regulator of the SKR Pico: current rating for the MG90S servo not checked (schematic `BTT SKR Pico V1.0-SCH.pdf`).
- [ ] SKR Pico: remove the X-DIAG and Y-DIAG jumpers before connecting the endstops.
- [ ] SKR Pico model: PCB in the STEP file is 0.62 mm thick, the real board probably 1.6 mm. Board hole Ø 2.7 (M2.5) taken from the model, not measured.
- [ ] JST-XH pigtails (BOM pos 43): price and wire colours not read; pin order to be checked before soldering.
- [ ] KW4-3Z-3 endstop: hole spacing 8.5 mm (measured by the user) or 9.5 mm (from the photo) not settled. Print `endstop-pin-test.stl` and regenerate the holders with the spacing that fits ([ADR 0030](./adr/0030-endstop-switch-on-pins.md)).
- [ ] SolidCraft master: endstop pins (ADR 0030) not yet in `desk-pen-plotter.sc`.

## Wiring and cable routing

- [ ] Cable clips for the slot (two tracks, see [wiring.md](./wiring.md)) are not modelled in CAD.
- [ ] Cable exit at `chain-mount-y` is missing in CAD.
- [ ] Eyelet at `endstop-holder-y` is missing in CAD.
- [ ] Drag chains: the envelopes are boxes, not a real chain model. Compare chain dimensions and bending radius with 7 × 7 mm / R 18 when buying. Otherwise adjust the holder heights.

## BOM and ordering

- [ ] Small parts from the last two CAD steps (BOM pos 26–30) are estimated only.
- [ ] Total cost approx. €337, of which approx. €63 is estimated, about €37 over budget ([bom.md](./bom.md)). TinyTronics shipping €9.94 incl. VAT assumed.
- [ ] The X rail must be at least approx. 484 mm long. A 450 mm rail is too short. The 500 mm rail is no longer available at roboter-bausatz.de, hence shop.bohrers.de.
- [ ] Nothing has been ordered, printed or built.
