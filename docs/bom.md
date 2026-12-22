# Bill of materials

State: 2026-12-22 (the parts have been ordered and the plotter is built; quantities and prices unchanged: controller changed to the BTT SKR Pico on 2026-12-12, the rest since 2026-12-10). This file is the single source of truth for quantities, shops and prices. All prices include VAT. Status "read" means the price was on the linked product page on 2026-12-10 (price tier for 1-4 pieces, or configurator). "estimated" means the price is a guess.

Shop codes: **RB** = roboter-bausatz.de, **AV** = alu-verkauf.de, **BB** = berrybase.de, **TT** = tinytronics.nl (shipped from the Netherlands), **BO** = shop.bohrers.de, **WIBTEC** = wib-tec.de (Traunstein). The Pimoroni shop (PI) is no longer used.

Note "not in stock": the price was read, but the page showed "no longer available". Look for a replacement. The price is then only a guide.

Position numbers are kept stable. Positions 12, 16, 17, 31, 32, 35, 36 and 39 are unused. Positions are listed by group, not strictly in numeric order. For the reasoning behind parts and screw lengths see [design.md](design.md) and the [ADRs](adr/README.md). Wiring details and cable lengths are in [wiring.md](wiring.md).

The exploded view below labels the parts with these position numbers; printed parts are labelled P1–P13, P8 is dropped (see [Printed parts](#printed-parts)). A3 PDF: [exploded-overview.pdf](exploded-overview.pdf).

![Exploded view with BOM positions](images/exploded-overview.png)

## Mechanics

| Pos | Part | Specification | Qty | Shop | Price € | Sum € | Source | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | Aluminium profile 2020, slot 6, sides + front/rear | 4 × 460 mm, silver anodised, cut to length (€3.13 each) | 4 | AV | 3.13 | 12.52 | [AV configurator](https://alu-verkauf.de/en/products/aluminium-profile-profil-8s106b2020?sku=S106B2020&laenge=460&menge=4) | read |
| 2 | Aluminium profile 2020, slot 6, gantry | 1 × 500 mm (€5.77/m) | 1 | AV | 3.36 | 3.36 | [AV configurator](https://alu-verkauf.de/en/products/aluminium-profile-profil-8s106b2020?sku=S106B2020&laenge=500) | read |
| 3 | Linear guide MGN12H 400 mm | Rail + 1 carriage; according to the shop stiffer to move than HIWIN, origin not stated (stock: 12 pieces) | 2 | BO | 23.00 | 46.00 | [BO](https://shop.bohrers.de/linearfuehrung-400mm-mgn12h.html) | read |
| 4 | Linear guide MGN12H 500 mm | Rail + 1 carriage; as pos 3, at least approx. 484 mm needed (stock: 14 pieces) | 1 | BO | 27.00 | 27.00 | [BO](https://shop.bohrers.de/linearfuehrung-400mm-mgn12h-556.html) | read |
| 5 | Hammer nut M5, slot 6 (motor mounts 3 each, idler blocks 2 each, rear rail end pieces 1 each) | Can be turned into the slot afterwards; the €0.20 tier from 10 pieces applies together with pos 30 (35 pieces) | 12 | RB | 0.20 | 2.40 | [RB](https://www.roboter-bausatz.de/p/m5-hammermutter-t-schlitz-nut-6) | read |

Rails: see [ADR 0003](adr/0003-belt-drive-linear-rails.md). Hammer nuts: see [ADR 0020](adr/0020-hammer-nuts.md).

## Drive

| Pos | Part | Specification | Qty | Shop | Price € | Sum € | Source | Status |
|---|---|---|---|---|---|---|---|---|
| 6 | NEMA17 17HS4417 (ACT) | 40 mm, 1.7 A, shaft 24 mm, open cable ends | 2 | RB | 14.78 | 29.56 | [RB](https://www.roboter-bausatz.de/p/act-nema-17-schrittmotor-17hs4417-2.6v-1.7a-40mm) | read |
| 7 | GT2 belt 6 mm, open, fibre-reinforced | Sold by the metre, 5 m (tier from 5 pieces: €1.62/m) | 5 | RB | 1.62 | 8.10 | [RB](https://www.roboter-bausatz.de/p/yourdroid-gt2-zahnriemen-offen-6mm-1-meter-faserverstaerkt) | read |
| 8 | Pulley GT2 20T, 5 mm bore, 6 mm belt | Aluminium | 2 | RB | 1.55 | 3.10 | [RB](https://www.roboter-bausatz.de/p/gt2-riemenscheibe-20-zaehne-5mm-bohrung-fuer-6mm-riemen) | read |
| 9 | Toothed idler 20T, 5 mm bore | With dual ball bearing (tier from 5: €1.71) | 6 | RB | 1.71 | 10.26 | [RB](https://www.roboter-bausatz.de/p/gt2-riemenscheibe-20-zaehne-5mm-bohrung-mit-dual-kugellager) | read |
| 10 | Smooth idler, 5 mm bore, 6 mm belt | "Flat belt pulley"; outer diameter not stated, the design assumes Ø 12 | 2 | RB | 2.63 | 5.26 | [RB](https://www.roboter-bausatz.de/p/gt2-zahnriemen-flachriemenscheibe-5mm) | read |

## Electronics

| Pos | Part | Specification | Qty | Shop | Price € | Sum € | Source | Status |
|---|---|---|---|---|---|---|---|---|
| 11 | BTT SKR Pico V1.0 | RP2040, 4 × TMC2209 (UART), 12/24 V screw terminal, USB-C, 85 × 56 mm; price read on 2026-12-11 in the controller comparison | 1 | TT | 28.25 | 28.25 | [TT](https://www.tinytronics.nl/en/development-boards/3d-printing/bigtreetech-skr-pico-v1.0-3d-printer-motherboard) | read |
| 13 | Power supply 12 V / 3 A | DC 5.5 × 2.1 mm | 1 | RB | 9.55 | 9.55 | [RB](https://www.roboter-bausatz.de/p/yourdroid-netzteil-12v-3a-5-5x2-1mm-dc-stecker) | read |
| 14 | Servo MG90S (Tower Pro) | Metal gears | 1 | RB | 10.95 | 10.95 | [RB](https://www.roboter-bausatz.de/p/tower-pro-mg90s-digitaler-micro-servo-mit-metallgetriebe) | read |
| 15 | Endstop switch KW4-3Z-3 | 20 × 10 × 6.4 mm, holes Ø 2.5 off-centre (spacing 9.5 mm, see ADR 0030), pushed onto printed pins, metal lever, SPDT (NC usable); fits the switch holders. The earlier miniature switch (12 × 6 × 6 mm) did not fit | 2 | RB | 0.86 | 1.72 | [RB](https://www.roboter-bausatz.de/p/kw4-3z-3-mechanischer-endschalter) | read |
| 34 | Silicone wire 24 AWG, 1 m, black + red (RBS15722) | Motors, servo, switches (tier 5-19 pieces) | 8 | RB | 1.21 | 9.68 | [RB](https://www.roboter-bausatz.de/p/1-meter-silikonkabel-24-awg-flexibel-schwarz-rot) | read |
| 37 | Heat-shrink tubing assortment 8 × 1 m (RBS12223) | Solder joints | 1 | RB | 2.59 | 2.59 | [RB](https://www.roboter-bausatz.de/p/8x-1m-schrumpfschlauch-sortiment-2mm-12mm) | read |
| 38 | Cable ties 200 × 2.5 mm, 100 pieces | Gantry, strain relief | 1 | BB | 1.10 | 1.10 | [BB](https://www.berrybase.de/en/kabelbinder-uv-bestaendig-nylon-100-stueck/color-clear/masse-200x2-5mm) | read |
| 40 | Wire end ferrules, assortment (0.25 mm² and the size of the power supply lead) | Power supply lead in the POWER screw terminal of the SKR Pico | 1 | | 3.00 | 3.00 | | estimated |
| 41 | Compression spring, wire 0.3, outer Ø 4, length 18 mm | Contact pressure of the pen holder, 2 + spare (or an assortment) | 1 | | 2.00 | 2.00 | | estimated |
| 42 | Screws M2.5 × 8 self-tapping (4), M5 × 10 (12) | Controller mount (board holes Ø 2.7 per the STEP model), cable clips | 1 | | 3.00 | 3.00 | | estimated |
| 43 | JST-XH 2.54 pigtail cables, female housing with approx. 15-20 cm wire | 4-pole × 2 (motors) + 3-pole × 3 (endstops X/Y, servo), + 2 spare; soldered to the motor, switch and servo wires. Sold e.g. by [Funduino](https://funduino.com/en/products/steckkabel-jst-xh2-54mm-4p-weiblich-20cm) or [BerryBase](https://www.berrybase.de/en/cable-with-jst-xh-2.54mm-connector-awg26-20cm); price not read | 7 | | 1.20 | 8.40 | | estimated |
| 33 | Bracket 20 × 20 slot 6 (S206WS20A) | All four inner frame corners; according to the product image 2 screws and 2 hammer nuts per set, dimensions not stated; M5 × 30 from pos 20 | 4 | AV | 2.20 | 8.80 | [AV](https://alu-verkauf.de/en/products/s206ws20a) | read |

Controller: see [ADR 0024](adr/0024-btt-skr-pico.md) (replaces [ADR 0004](adr/0004-pimoroni-yukon.md) and [ADR 0013](adr/0013-yukon-slot-assignment.md)). Switches: see [ADR 0019](adr/0019-kw4-endstop-switch.md). Frame brackets: see [ADR 0017](adr/0017-standard-corner-brackets.md). Soldered servo cable: see [ADR 0022](adr/0022-soldered-servo-cable.md).

Pos 11 is the whole controller since 2026-12-12. The Yukon positions are dropped: Yukon host (old pos 11, €29.69), 2 stepper modules (pos 12, €30.82), Quad Servo Regulated (pos 16, €15.41), Quad Servo Direct (pos 31, €5.89) and the XT30 cable (pos 32, €4.70), together €86.51 plus approx. €10 shipping from the UK. The Dupont cable (pos 36) is dropped too: motors, switches and servo now plug into JST-XH connectors (pos 43). The power supply lead goes into a screw terminal with ferrules (pos 40). Connector plan: [wiring.md](wiring.md#5-skr-pico-connections). The DC socket (formerly pos 39) stays dropped (see [ADR 0023](adr/0023-yukon-mount-no-dc-jack.md)). The RC servo extension (formerly pos 35) is no longer available; the servo cable is soldered to the wire from pos 34 instead (see [ADR 0022](adr/0022-soldered-servo-cable.md)).

## Fastening

| Pos | Part | Specification | Qty | Shop | Price € | Sum € | Source | Status |
|---|---|---|---|---|---|---|---|---|
| 18 | Slot nut M3, slot 6 (hammer nut) | MGN12 rails, 25 mm pitch, every 2nd hole: 8 + 8 + 10 = 26, +2 spare (tier from 5: €0.40) | 28 | RB | 0.40 | 11.20 | [RB](https://roboter-bausatz.de/p/m3-hammermutter-t-schlitz) | read |
| 19 | Slot nut M4, slot 6 | Gantry plates (design: M4) | 4 | RB | 0.65 | 2.60 | [RB](https://www.roboter-bausatz.de/p/nutenstein-m4-fuer-2020-v-slot-aluminiumprofile-nut-6) | read |
| 20 | Countersunk hex socket screw assortment | M4/M5/M6 in 10-30 mm with 70 nuts and washers each; only M4 × 10 countersunk (gantry plates), M5 × 10 countersunk (motor mounts 6, rear rail end pieces 2, gantry brackets 7) and M5 nuts and washers are needed from it. Roller axles and frame corners need cap head screws, see pos 21 | 1 | RB | 15.35 | 15.35 | [RB](https://www.roboter-bausatz.de/p/sortiment-senkkopf-innensechskantschrauben-585-teile) | read |
| 21 | Screws: M3 × 8 (countersunk 8, cap head approx. 30 for rails), M5 × 10 cap head (4, idler blocks), M5 × 8 cap head (2, chain mount Y), M5 × 6 (5: pan head 2 for endstop Y, cap head 3 for aluminium bracket), cap head DIN 912 M5 × 30 (8: frame corners 4, gantry rollers 4), M5 × 16 (2, front rollers) | Not in the assortment of pos 20 | 1 | | 8.50 | 8.50 | | estimated |
| 22 | Threaded insert M5 brass (Bossard BN1052, 9.5 mm) | Corner roller axles 4 + 2 spare (gantry now with nut) | 6 | BB | 0.28 | 1.68 | [BB](https://www.berrybase.de/en/bossard-bn1052-gewindeeinsatz-messing-m5-laenge-9-5mm) | read |
| 23 | Threaded insert M3 brass (Bossard BN1052, 5.8 mm) | Carriage base for the pen module (5, [ADR 0028](adr/0028-two-part-pen-carriage.md)); €0.13 read, but out of stock; alternative: RB assortment 200 pieces €10.61 | 1 | | 2.00 | 2.00 | [BB](https://www.berrybase.de/en/bossard-bn1052-gewindeeinsatz-messing-m3-laenge-5-8mm) | estimated |
| 24 | Washers 1 mm / 1.5 mm | Corner rollers, gantry rollers | 1 | | 2.00 | 2.00 | | estimated |
| 24a | Spacer sleeve aluminium 8 × 5.3 × 12 mm + shim DIN 988 5 × 10 × 0.5 | Optional, replaced by printed P15. 5 sleeves: 4 gantry rollers + 1 rear right corner roller (`Dist_Bruecke_HR`); model length 12.5 = 12 mm sleeve + 0.5 mm shim; after raising the corners by 1 mm (ADR 0029) the rear right one needs 11.5 = 12 mm sleeve, no shim, filed 0.5 mm (or 10 mm sleeve + 1.5 mm washer). Not printed. | 0 | WIBTEC | 1.19 | 0.00 | [WIBTEC](https://wib-tec.de/Distanzhuelsen/Aluminium/Distanzhuelse-8x53x12-Aluminium) | read |

Screw lengths and why pos 20 does not cover them: see [ADR 0021](adr/0021-din912-screw-lengths.md).

## Consumables

| Pos | Part | Specification | Qty | Shop | Price € | Sum € | Source | Status |
|---|---|---|---|---|---|---|---|---|
| 25 | PETG 1.75 mm, 1 kg (Sunlu, grey) | Approx. 0.5 kg used, the rest is left over | 1 | RB | 12.95 | 12.95 | [RB](https://www.roboter-bausatz.de/p/sunlu-petg-filament-grey-1.75mm-1kg) | read, not in stock |

## Addendum: pen carriage, corner bridges, cable routing

These positions came from CAD steps after the first price research. Only pos 30 is a read price (same article as pos 5). The rest is estimated.

| Pos | Part | Specification | Qty | Shop | Price € | Sum € | Source | Status |
|---|---|---|---|---|---|---|---|---|
| 26 | Drag chain | 7 × 7 mm, bending radius 18 mm, 1 m (X approx. 0.29 m, Y approx. 0.25 m) | 1 | | 6.00 | 6.00 | | estimated |
| 27 | Aluminium angle | 20 × 20 × 2 mm, 250 mm | 1 | | 3.00 | 3.00 | | estimated |
| 28 | Small parts carriage/chains | Steel pin Ø 3 × 45 (2, standard length, not shortened), M2 × 8 (2), M3 countersunk × 12 DIN 7991 (4, carriage base to X carriage), M3 countersunk × 8 DIN 7991 (6, gantry brackets), M3 × 8/10/12 (19, of which 5 × M3 × 12 for the pen module), M4 × 16 (1) | 1 | | 6.00 | 6.00 | | estimated |
| 29 | Cap head screws DIN 912 M5 × 25, M5 × 35, spacer sleeve (see pos 24a), washer 1.5 mm | Corner bridges | 1 | | 1.00 | 1.00 | | estimated |
| 30 | Hammer nut M5, slot 6 | Gantry brackets 7, endstop Y 2, aluminium angle 3, chain mount Y 2, controller mount 2, cable clips 8 (frame brackets: included in the set, pos 33) | 24 | RB | 0.20 | 4.80 | [RB](https://www.roboter-bausatz.de/p/m5-hammermutter-t-schlitz-nut-6) | read |

## Totals per shop

Shipping: RB €4.45 flat rate below €99, free from €99 ([shipping and payment](https://www.roboter-bausatz.de/c/information/versand-und-zahlung/)). AV: shipping within Germany "from €6.95" (GLS/DHL, configurator page; surcharge for length 460/500 mm not shown). BB: flat rate not found, "free from €200"; €4.90 assumed (estimated). TT: DPD to Germany €8.35 excl. VAT according to the [delivery information](https://www.tinytronics.nl/en/delivery-information) (read 2026-12-11), €9.94 with 19 % VAT assumed (estimated). BO: "free shipping by DHL parcel from €50 goods value (Germany only)" ([shipping](https://shop.bohrers.de/info/Versand-und-Zahlungsbedingungen.html), page dated 2018).

| Shop | Goods read € | Goods estimated € | Shipping € | Sum € |
|---|---|---|---|---|
| roboter-bausatz.de (pos 5-10, 13-15, 18-20, 25, 30, 34, 37) | 140.07 | 0.00 | 0.00 (goods value over €99) | 140.07 |
| shop.bohrers.de (pos 3, 4) | 73.00 | 0.00 | 0.00 (goods value over €50) | 73.00 |
| alu-verkauf.de (pos 1, 2, 33) | 24.68 | 0.00 | 6.95 (read, "from") | 31.63 |
| berrybase.de (pos 22, 38) | 2.78 | 0.00 | 4.90 (estimated) | 7.68 |
| tinytronics.nl (pos 11) | 28.25 | 0.00 | 9.94 (estimated) | 38.19 |
| no shop (pos 21, 23, 24, 26-29, 40-43) | 0.00 | 44.90 | 0.00 | 44.90 |
| **Total** | **268.78** | **44.90** | **6.95 read + 14.84 estimated** | **335.47** |

Split of the total: read 268.78 + 6.95 shipping = €275.73; estimated 44.90 + 14.84 = €59.74. Of the read part, €12.95 (pos 25) is a read price for an article that is currently not in stock.

The list comes to approx. €335, about €35 over the budget of €300 (with the Yukon it was approx. €389).

## Possible savings

- **Controller:** done; the SKR Pico replaced the Yukon and saves approx. €52 overall (see [ADR 0024](adr/0024-btt-skr-pico.md)).
- **Rails (pos 3, 4):** now €73 at Bohrers instead of €103.07 at RB. Three customer reviews there (2019/20) complain about rough running; test-run the carriage on the rail after unpacking. AliExpress prices could not be read (no product page reachable by tool), so there are no figures. For clone rails from there, plan 4-8 weeks delivery time.
- **Servo MG90S (pos 14):** €10.95 at RB; at AliExpress/eBay typically much less (not read).
- **Motors:** BerryBase lists 17HS4417L20P1-X2 for €12.90 ([BB](https://www.berrybase.de/en/act-motor-nema17-stepper-motor-17hs4417l20p1-x2-1.80-step-angle-0.4-nm-holding-torque-1.7a)), stock "1 piece"; buying there saves no shipping, saving only approx. €3.80 for both.
- **PETG:** if filament is already available, pos 25 (€12.95) is not needed.
- **Screw assortment (pos 20, €15.35):** for a small need, single parts from a hardware store or a screw dealer may be cheaper (not checked).
- **Bundling:** a total RB order over €99 saves the flat rate; the BB order (€10.40 incl. shipping) is only worth it if the M5 inserts cannot be had elsewhere.

## Printed parts

No purchase needed. The 16 parts are printed in PETG from pos 25 (approx. 0.5 kg). What each part does: [design.md](design.md). The label column is the one used in the [exploded view](#bill-of-materials).

| Label | Files |
|---|---|
| P1 | [pen-carriage](../print/pen-carriage.stl) (carriage base) |
| P2 | [pen-holder](../print/pen-holder.stl) |
| P3 | [gantry-bracket-left](../print/gantry-bracket-left.stl), [gantry-bracket-right](../print/gantry-bracket-right.stl) |
| P4 | [gantry-plate-left](../print/gantry-plate-left.stl), [gantry-plate-right](../print/gantry-plate-right.stl) |
| P5 | [motor-mount-left](../print/motor-mount-left.stl), [motor-mount-right](../print/motor-mount-right.stl) |
| P6 | [idler-block-left](../print/idler-block-left.stl), [idler-block-right](../print/idler-block-right.stl) |
| P7 | [corner-bridge-left](../print/corner-bridge-left.stl), [corner-bridge-right](../print/corner-bridge-right.stl) |
| P8 | dropped 2026-12-17: the X switch sits on the left gantry bracket ([ADR 0029](adr/0029-gantry-brackets-with-walls.md)) |
| P9 | [endstop-holder-y](../print/endstop-holder-y.stl) |
| P10 | [chain-mount-y](../print/chain-mount-y.stl) |
| P11 | [controller-mount](../print/controller-mount.stl) |
| P12 | [rail-end-rear](../print/rail-end-rear.stl) (print 2) |
| P13 | [pen-module](../print/pen-module.stl) (lugs and servo frame, screwed to P1) |
| P14 | [idler-washer-1.0mm](../print/idler-washer-1.0mm.stl) (print 4), [idler-washer-1.5mm](../print/idler-washer-1.5mm.stl) (print 4), [idler-washer-2.0mm](../print/idler-washer-2.0mm.stl) (print 4) and [idler-washer-0.5mm](../print/idler-washer-0.5mm.stl) (print 1) for raising the corners by 1 mm; stepped washers for the front and rear toothed rollers |
| P15 | [spacer-sleeve-12.5mm](../print/spacer-sleeve-12.5mm.stl) (print 5: 4 gantry rollers + rear right corner roller), [spacer-sleeve-11.5mm](../print/spacer-sleeve-11.5mm.stl) (rear right, only after raising the corners by 1 mm, ADR 0029); spacer sleeves Ø 8 / 5.3 with collar Ø 6.4 × 0.5 towards the roller, replace pos 24a |
| P16 | [cable-clip](../print/cable-clip.stl) (print 8), two-track cable clip for slot 6, each with M5 × 10 and hammer nut (pos 30) |
| P17 | [pen-flexure](../print/pen-flexure.stl), [pen-flexure-shim](../print/pen-flexure-shim.stl); leaf spring pen holder, mounted instead of P2 and P13. Needs 4 × M3 × 12 DIN 912, 1 × M4 × 16 with nut M4, 2 × M2 × 8; no steel pins and no springs (pos 41). See [pen-flexure.md](pen-flexure.md). Not in the exploded view |
| P18 | **Draft, not tested, not part of the build yet:** [corner-cap-rear-right](../print/corner-cap-rear-right.stl), [corner-cap-rear-left](../print/corner-cap-rear-left.stl) (instead of P7), [corner-cap-front-right](../print/corner-cap-front-right.stl), [corner-cap-front-left](../print/corner-cap-front-left.stl). Needs 4 threaded inserts M3 and 4 × M3 × 10, at the front 2 × M5 × 25 instead of M5 × 16. See [corner-caps.md](corner-caps.md). Not in the exploded view |

