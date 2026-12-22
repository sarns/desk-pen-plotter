"""Endschalterhalter Y (P9) mit zwei Stiften statt 2 x M2 mit Mutter.

Bisher (SolidCraft-Körper Endschalterhalter_Y, Stand 2026-12-19):
- Fuß auf dem hinteren Profil: x -228…-203, y 440…456, z 20…24,5,
  2 x M5 x 6 Flachkopf (ISO 7380) + Hammermutter bei x -222 / -209, y 450,
  Ø 5,3 mit Senkung Ø 9,5 ab z 21,3 (1,2 mm Kunststoff unter dem Kopf).
- Wand y 440…444, z 20…40.
- Konsole x -226…-204 (neu volle Breite -228…-203, damit sie beim Druck
  auf der Stirnseite aufliegt), y 429,5…440, z 28,3…31,8, darauf der Schalter (z 31,8…38,2),
  2 x M2 bei x -220 / -210, y 434,5 (Lochabstand 10, Löcher mittig im
  Gehäuse angenommen).

Neu (2026-12-20, Schalter nachgemessen): 20 x 10 mm, Löcher Ø ~2,5 (M2,5 geht
durch), die Löcher sitzen nicht mittig, sondern ~2,6 mm von der Seite mit
den drei Kontaktfahnen (4 mm lang). Hebel zeigt nach vorn (-y) zum linken
Gantryhalter, die Kontaktfahnen nach hinten in die Wand.
- Zwei glatte Stifte Ø 2,4 x 6 auf der Konsole, Schalter wird aufgeschoben.
  Lage: y = 439,5 - 2,6 = 436,9, x = -215,5 ± Lochabstand/2. Das Gehäuse
  liegt wie bisher bei y 429,5…439,5, der Auslösepunkt bleibt gleich.
- Die Kontaktfahnen (y 439,5…443,5) stießen bisher gegen die Wand. Die Wand
  bekommt über der Konsole einen Ausschnitt x -226…-205, z 31,8…40, durch den
  Fahnen und Litzen nach hinten gehen.
- Sonst unverändert.

Öse (2026-12-22): Lasche x -203…-193, y 440…444, z 20…32 als Verlängerung der
Wand. Zwei Schlitze 1,8 x 3,4 bei x -201,1 / -194,9 für einen Kabelbinder
200 x 2,5. Er hält das Schalterkabel, bevor es über die Profilkante in die
untere Bahn der Rückseite geht. Der linke Motorhalter endet bei x = -205.

Aufruf: python3 endstop-holder-y.py <ausgabe.stl> [lochabstand]
        python3 endstop-holder-y.py --test <ausgabe.stl>   (Passprobe 9,5 / 8,5)
Benötigt: pip install manifold3d trimesh
Druck: PETG, auf der Stirnseite x = -228 stehend (Profil ist in x konstant),
ohne Stützen. Die Stifte liegen dann waagerecht und brechen nicht an einer
Schichtgrenze ab.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 64
X0, X1 = -228.0, -203.0
OESE_X1 = -193.0
LOCH_ABSTAND = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] != '--test' else 9.5
LOCH_RAND = 2.6          # Lochmitte bis Kontaktseite
STIFT_D, STIFT_H, FASE = 2.4, 6.0, 0.4
KONSOLE_Z = 31.8
SCHALTER_HINTEN = 439.5  # Kontaktseite des Gehäuses


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def zyl_z(x, y, z0, z1, d):
    return m3d.Manifold.cylinder(z1 - z0, d / 2, d / 2, SEG).translate([x, y, z0])


def stift(x, y, z):
    r = STIFT_D / 2
    p = m3d.Manifold.cylinder(STIFT_H - FASE, r, r, SEG).translate([x, y, z - 0.01])
    return p + m3d.Manifold.cylinder(FASE + 0.01, r, r - FASE, SEG).translate([x, y, z + STIFT_H - FASE - 0.02])


def halter():
    k = box(X0, X1, 440.0, 456.0, 20.0, 24.5)            # Fuß
    k += box(X0, X1, 440.0, 444.0, 20.0, 40.0)           # Wand
    k += box(X0, X1, 429.5, 440.0, 28.3, KONSOLE_Z)      # Konsole, jetzt volle Breite (Druck auf der Stirnseite)
    for x in (-222.0, -209.0):
        k -= zyl_z(x, 450.0, 19.0, 25.5, 5.3)
        k -= zyl_z(x, 450.0, 21.3, 25.5, 9.5)
    k -= box(-226.0, -205.0, 439.0, 445.0, KONSOLE_Z, 41.0)  # Durchgang Kontaktfahnen
    k += box(X1 - 0.01, OESE_X1, 440.0, 444.0, 20.0, 32.0)   # Öse für den Kabelbinder
    for x in (-201.1, -194.9):
        k -= box(x - 0.9, x + 0.9, 439.0, 445.0, 25.3, 28.7)
    xm, ys = (X0 + X1) / 2, SCHALTER_HINTEN - LOCH_RAND
    for dx in (-LOCH_ABSTAND / 2, LOCH_ABSTAND / 2):
        k += stift(xm + dx, ys, KONSOLE_Z)
    return k


def passprobe():
    """Platte 26 x 30 x 2 mit je einem Stiftpaar 9,5 (vorn) und 8,5 (hinten,
    Kerbe an der Kante). Der Schalter passt auf das Paar mit dem richtigen Abstand."""
    k = box(0, 26, 0, 30, 0, 2)
    k -= box(12, 14, 29, 31, -1, 3)                       # Kerbe = 8,5
    for y, ab in ((8.0, 9.5), (23.0, 8.5)):
        for dx in (-ab / 2, ab / 2):
            k += stift(13 + dx, y, 2.0)
    return k


def speichern(m, pfad):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    assert t.is_watertight
    t.export(pfad)
    print(pfad, np.round(t.bounds, 2).tolist(), round(t.volume / 1000, 2), 'cm3')


if __name__ == '__main__':
    if sys.argv[1] == '--test':
        speichern(passprobe(), sys.argv[2])
    else:
        speichern(halter(), sys.argv[1])
