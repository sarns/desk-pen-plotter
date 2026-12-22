# Corner caps for the four corner roller axles

> **Draft, not tested yet.** Designed 2026-12-22. Nothing has been printed or fitted. The machine still has the corner bridges ([ADR 0012](./adr/0012-corner-bridges.md)).

![Corner caps](./images/corner-caps.png)

Each cap holds the M5 roller axle at the top, as the block or motor mount does at the bottom. At the rear the caps replace `corner-bridge-left` and `corner-bridge-right`. At the front they are new. Motor mounts and idler blocks stay.

Reason: the rear right corner roller flexes under load, and its threaded insert sits crooked (seen on the machine on 2026-12-22).

The caps are made for corner rollers raised by 1 mm ([design.md](./design.md#gantry-brackets)): 2.0 mm stepped washer below the roller, 1.5 mm above it. Both motor pulleys must then sit 1 mm higher too.

## Measure before printing

Roller width over the inner rings. 9.0 mm is assumed. If it differs, change `ROLLER_W` in `cad/corner-caps.py` and run `python3 cad/corner-caps.py print`. Otherwise the cap clamps wrongly or the roller has play.

## Printing

PETG, top face down on the bed, at least 5 walls. Print and test only the rear right cap first.

| File | Volume | Axle screw (DIN 912) |
|---|---|---|
| `corner-cap-rear-right.stl` | 39.5 cm³ | M5 × 35, as before |
| `corner-cap-rear-left.stl` | 24.3 cm³ | M5 × 25, as before |
| `corner-cap-front-right.stl`, `corner-cap-front-left.stl` | 17.8 cm³ each | M5 × 25 instead of M5 × 16 |

## Fitting at the rear

1. Melt two M3 threaded inserts into the underside of each cap (hole Ø 4.0).
2. Slacken the belt, remove the old bridge, fit the roller with the 2.0 mm washer below and 1.5 mm above. The long sleeve at the rear right is no longer needed.
3. Screw the cap on at the existing hole with M3 × 10 from below, insert the M5 axle and set the cap straight.
4. Transfer the centre of the second hole from the cap to the motor mount, remove the cap and drill Ø 3.4 through the 5 mm plate. Position in the model: rear right x 243 / y 472, rear left x -238 / y 512.8.
5. Tighten both M3 × 10, then the M5 axle. The roller must turn freely.

## Fitting at the front

Push the cap over the block from above. Its skirt rests against the front and the outer side of the block. Only the axle screw holds it. A 4 mm hex key reaches the block screw through the Ø 6 hole, so the belt can be tensioned with the cap in place.

After fitting, move slowly to both front corners by hand. In the model the leaf spring pen holder comes within about 2 mm of the caps at the foremost position and outermost X (earlier pen holder: 11 mm). Servo and horn are not included.

## Calculation, rear right

Voxel FEM, 1 mm resolution, PETG 1700 MPa, 35 N pull on the roller (2 × 25 N around the corner). Screws are assumed tight.

| Case | Roller displacement | Tilt |
|---|---|---|
| old bridge, insert firm | 0.07 mm | 0.13° |
| old bridge, insert loose | 0.09 mm | 0.20° |
| cap, insert firm | 0.06 mm | 0.09° |
| cap, insert loose | 0.065 mm | 0.09° |

The rest comes almost entirely from the motor mount: with a rigid mount, 0.005 mm (old bridge) and 0.003 mm (cap) remain. The 5 mm arm of the old bridge is therefore not the weak point.

Rear left and front are not calculated. Clearance to rollers, belts, motors and mounts was checked in the CAD model at all four corners; the smallest gap to belts and rollers is about 1.2 mm.

## Straightening a crooked insert without printing (rear right)

1. Slacken the belt, remove axle screw, bridge and roller.
2. Turn a long M5 screw into the insert as a handle.
3. Heat the insert briefly with a soldering iron beside the screw until it just moves. Do not press down: the insert sits in only 6.5 mm of plastic and the hole is open at the bottom.
4. Set the screw upright in X and Y with a square and hold it until everything is cold.
5. If the insert is not firm afterwards, glue it in with epoxy. Keep the thread free of resin.
