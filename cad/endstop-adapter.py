"""Adapterplatte: Endschalter auf zwei Stiften auf den ALTEN Haltern (mit zwei
Löchern im Abstand 9,5 mm), damit die alten Teile nicht neu gedruckt werden
müssen (2026-12-20, ADR 0030).

Die Platte (2,5 mm) liegt auf der alten Konsole und wird mit 2 x M3 x 6
DIN 7991 (Senkkopf) von oben in die alten Löcher geschraubt (Ø 2,2: die M3
schneidet sich ins PETG). Oben trägt sie die zwei Stifte Ø 2,4 x 6.

Warum die Stifte versetzt sind: Die Schalterlöcher liegen 2,6 mm von der
Kontaktseite, die alten Löcher mittig unter dem Schalter. Stifte und
Schraubenköpfe lägen dann nur ~2 mm auseinander. Deshalb sitzt der Schalter
um eine halbe Teilung (4,75 mm) längs verschoben: ein Stift genau zwischen
den Schrauben, der andere außen.

- X (alte Konsole am linken Gantryhalter, x -263…-253, Oberkante z 42,
  Löcher x -258, y 204 ± 4,75): seit 2026-12-20 abends sitzt der Schalter
  10 mm weiter rechts (x -253…-243, y 191,5…211,5, z 44,5…50,9), weil der
  Stiftschlitten vorher gegen den Y-Wagen fuhr, bevor der Schalter auslöste.
  Der Schalter liegt damit neben der Konsole auf einem 10 mm langen
  Ausleger der Platte; Schrauben und Stifte kommen sich nicht mehr in die
  Quere, der Längsversatz entfällt. 2,5 mm nach vorn, weil die X-Schiene
  rechts von x -250 bei y 212 beginnt. Hebel bei x -243…-240; die linke
  Kante der Schlittenplatte (y 198…207, x = cx - 34) löst bei cx ~ -206 aus
  statt -216. Keine Rippe unter dem Ausleger: flach druckbar, 2,5 mm reichen.
  Rechts von x -250 bleibt die Platte bei y <= 211,5 (X-Schiene ab y 212).
- Y (alter endstop-holder-y, Konsole x -226…-204, Oberkante z 31,8, Löcher
  x -215 ± 4,75, y 434,5): Schalter x -229,75…-209,75, y 425,5…435,5,
  z 34,3…40,7. 4 mm nach vorn versetzt, damit die Kontaktfahnen (4 mm) nicht
  gegen die Wand (y 440) stoßen. Der Y-Schalter löst dadurch ~4 mm früher aus.

Aufruf: python3 endstop-adapter.py <x.stl> <y.stl> [lochabstand]
Druck: flach auf der Unterseite, Stifte nach oben, ohne Stützen.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 64
AB = float(sys.argv[3]) if len(sys.argv) > 3 else 9.5
T = 2.5
STIFT_D, STIFT_H, FASE = 2.4, 6.0, 0.4
M3_D, M3_SENK_D = 3.2, 6.4
Y_SCHALTER_X = 201.5     # Mitte X-Schalter; Gehäuse y 191,5…211,5 (X-Schiene ab y 212)


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def stift(x, y, z):
    r = STIFT_D / 2
    p = m3d.Manifold.cylinder(STIFT_H - FASE, r, r, SEG).translate([x, y, z - 0.01])
    return p + m3d.Manifold.cylinder(FASE + 0.01, r, r - FASE, SEG).translate([x, y, z + STIFT_H - FASE - 0.02])


def senkloch(x, y, z0):
    h = (M3_SENK_D - M3_D) / 2
    loch = m3d.Manifold.cylinder(T + 2, M3_D / 2, M3_D / 2, SEG).translate([x, y, z0 - 1])
    kegel = m3d.Manifold.cylinder(h + 0.01, M3_D / 2, M3_SENK_D / 2 + 0.01, SEG).translate([x, y, z0 + T - h])
    return loch + kegel


def adapter_x():
    z0, xl, yl = 42.0, -258.0, 204.0          # alte Konsole
    k = box(-263.0, -250.0, yl - AB / 2 - 3.5, yl + AB / 2 + 3.5, z0, z0 + T)
    k += box(-253.0, -243.0, 191.5, 211.5, z0, z0 + T)            # Ausleger
    for dy in (-AB / 2, AB / 2):
        k -= senkloch(xl, yl + dy, z0)
    xs = -253.0 + 2.6                          # Kontaktseite bei x -253
    for dy in (-AB / 2, AB / 2):
        k += stift(xs, Y_SCHALTER_X + dy, z0 + T)
    return k


def adapter_y():
    z0, xl, yl = 31.8, -215.0, 434.5          # alte Konsole
    k = box(-230.0, -204.0, 425.0, yl + 3.5, z0, z0 + T)
    for dx in (-AB / 2, AB / 2):
        k -= senkloch(xl + dx, yl, z0)
    ys = 435.5 - 2.6                           # Kontaktseite bei y 435,5
    for x in (xl - AB, xl):                    # halbe Teilung nach außen
        k += stift(x, ys, z0 + T)
    return k


def speichern(m, pfad):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    assert t.is_watertight
    t.export(pfad)
    print(pfad, np.round(t.bounds, 2).tolist(), round(t.volume / 1000, 2), 'cm3')


if __name__ == '__main__':
    speichern(adapter_x(), sys.argv[1])
    speichern(adapter_y(), sys.argv[2])
