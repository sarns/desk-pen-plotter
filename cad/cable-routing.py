"""Kabelführung: Nutclip (P16), Kettenhalter Y mit Kabelausgang (P10) und
Schalterhalter Y mit Öse (P9, Öse steht in cad/endstop-holder-y.py).

Kabelclip (cable-clip.stl, 8 x gleich):
- Zwei Bahnen auf der Außenseite des Profils: unten Signale (z 1,7…7),
  oben Motoren (z 13…18,3), je 5,3 x 5 mm licht. Steg dazwischen 6 mm.
- Schraubauge z 5,5…14,5, 6 mm dick, M5 x 10 + Hammermutter (Pos. 30).
  Schraubenkopf (DIN 912) steht bis 11 mm vor, erlaubt sind 12.
- Feder 5,8 x 1,5 in der Nutöffnung neben der Hammermutter, damit sich der
  Clip nicht dreht. In z symmetrisch: um 180° gedreht zeigt der Haken zur
  anderen Seite.
- Kabel einlegen, Clip darüber schieben, festschrauben.
- Lokales Bezugssystem: x längs des Profils, Schraube bei x = 0, y = 0
  Profilfläche, y nach außen, z = 0 Unterkante Profil.

Kettenhalter Y (chain-mount-y.stl):
- Bisheriger Winkel unverändert (Grundplatte x -282…-250, y 232…262, z 0…3;
  Wand x -253…-250, z 0…20; 2 x M5 bei y 240 / 254, z 10; 2 x M3 für das
  Kettenende bei x -274,5, y 241 / 248).
- Die offene Seite des festen Kettenendes (y = 237) zeigt nach vorn, die Kabel
  müssen aber nach hinten. Die Grundplatte ist deshalb nach vorn bis y = 200
  verlängert: Zugentlastung bei y = 230 (Kabelbinder durch zwei Schlitze, Rille
  an der Unterseite), Umlenkpfosten Ø 16 bei (-265, 216) mit Außenwand (Biegeradius
  der Kabelmitte ca. 10 mm), zweite Zugentlastung bei y = 259 am Ausgang.
  Dann frei zur unteren Bahn des ersten Clips. Kanal um den Pfosten 5,5 mm breit.

Aufruf: python3 cable-routing.py [Ausgabeordner]
Benötigt: pip install manifold3d trimesh numpy
Druck: PETG. Clip stehend auf der Stirnseite des Hakens, Kettenhalter auf der
Grundplatte, beide ohne Stützen.
"""
import os
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 96


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def zyl_z(x, y, z0, z1, d):
    return m3d.Manifold.cylinder(z1 - z0, d / 2, d / 2, SEG).translate([x, y, z0])


# ---------------------------------------------------------------- Kabelclip
AUGE_X = 6.0            # Auge x -6…6
HAKEN_L = 12.0          # Haken x 6…18
AUGE_Y = 6.0            # Klemmdicke unter dem Schraubenkopf
BAHN_Y, DACH = 5.0, 1.6
Z_RAND, LIPPE = 0.5, 1.2
STEG = (7.0, 13.0)
AUGE_Z = (5.5, 14.5)
FEDER = (7.1, 12.9, 1.5)
LUFT = 0.3              # Lippe endet 0,3 mm vor dem Profil


def clip():
    x0, x1 = AUGE_X, AUGE_X + HAKEN_L
    zu, zo = Z_RAND, 20.0 - Z_RAND
    k = box(x0, x1, 0, BAHN_Y + DACH, *STEG)
    k += box(x0, x1, BAHN_Y, BAHN_Y + DACH, zu, zo)
    k += box(x0, x1, LUFT, BAHN_Y + DACH, zu, zu + LIPPE)
    k += box(x0, x1, LUFT, BAHN_Y + DACH, zo - LIPPE, zo)
    # Auge, geht unter 45° in den schmaleren Steg über (Druck ohne Stützen)
    d = STEG[0] - AUGE_Z[0]
    umriss = [(-AUGE_X, AUGE_Z[0]), (x0 - d, AUGE_Z[0]), (x0 + 0.01, STEG[0]),
              (x0 + 0.01, STEG[1]), (x0 - d, AUGE_Z[1]), (-AUGE_X, AUGE_Z[1])]
    q = m3d.CrossSection([[(x, -z) for x, z in umriss][::-1]])
    k += q.extrude(AUGE_Y).rotate([-90, 0, 0])
    k += box(x0 + 1.0, x1, -FEDER[2], 0.01, FEDER[0], FEDER[1])
    k -= m3d.Manifold.cylinder(30, 2.75, 2.75, SEG).rotate([-90, 0, 0]).translate([0, -10, 10])
    return k


# ---------------------------------------------------------- Kettenhalter Y
PFOSTEN = (-265.0, 216.0, 16.0)
KANAL = 5.5
VORN = 200.0


def binderschlitze(k, x, y, halb):
    """Zwei Schlitze 1,8 x 3,4 links/rechts vom Kabel, Rille 1,5 tief unten."""
    for s in (-1, 1):
        k -= box(x + s * halb - 0.9, x + s * halb + 0.9, y - 1.7, y + 1.7, -1, 4)
    return k - box(x - halb - 0.9, x + halb + 0.9, y - 1.7, y + 1.7, -1, 1.5)


def kettenhalter():
    k = box(-282, -250, 232, 262, 0, 3) + box(-253, -250, 232, 262, 0, 20)
    k += box(-282, -250.3, VORN, 232.01, 0, 3)
    for y in (240.0, 254.0):
        k -= m3d.Manifold.cylinder(10, 2.75, 2.75, SEG).rotate([0, 90, 0]).translate([-256, y, 10])
    for y in (241.0, 248.0):
        k -= zyl_z(-274.5, y, -1, 4, 3.4)
    px, py, pd = PFOSTEN
    k += zyl_z(px, py, 2.9, 10, pd)
    ri = pd / 2 + KANAL
    wand = zyl_z(px, py, 2.9, 10, 2 * (ri + 1.6)) - zyl_z(px, py, 0, 11, 2 * ri)
    k += wand ^ box(-300, -250.3, VORN, py, 0, 20)
    k = binderschlitze(k, -274.5, 230.0, 3.6)
    k = binderschlitze(k, -262.0, 259.0, 3.8)
    return k


def speichern(m, pfad):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    assert t.is_watertight and len(m.decompose()) == 1, (t.is_watertight, len(m.decompose()))
    t.export(pfad)
    print(pfad, np.round(t.bounds, 2).tolist(), round(t.volume / 1000, 2), 'cm3')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    speichern(clip(), os.path.join(out, 'cable-clip.stl'))
    speichern(kettenhalter(), os.path.join(out, 'chain-mount-y.stl'))
