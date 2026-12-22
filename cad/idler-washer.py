"""Stufenscheibe für die Zahnrad-Umlenkrollen (Pos. 9) auf der M5-Achse.

Die Rolle soll sich drehen, obwohl die M5-Schraube fest in den Gewindeeinsatz
gezogen ist. Dazu darf nur der Innenring der Lager geklemmt werden. Die
Scheibe hat deshalb einen schmalen Bund (Ø BUND_D), der allein am Innenring
anliegt, und eine breitere Basis, die auf dem Block bzw. unter dem
Schraubenkopf (DIN 912 M5, Kopf Ø 8,5) liegt. Die Basis steht um BUND_H vom
Lager ab und berührt weder Deckscheibe, Außenring noch Rollenflansch.

Annahme Lager: 2 × MR105ZZ (5 × 10 × 4), Innenring außen ca. Ø 6,5 bis 7.
Die Shop-Seite nennt kein Lager; vor dem Druck an der Rolle nachmessen und
BUND_D knapp unter den Innenring-Außendurchmesser setzen.

Je Rolle zwei Scheiben: eine zwischen Block und Rolle, eine unter dem
Schraubenkopf, Bund jeweils zur Rolle. Dazu mittelfeste Schraubensicherung.

Aufruf: python3 idler-washer.py [Ausgabeordner]
Benötigt: pip install manifold3d trimesh numpy
Druck: PETG, Bund nach oben, 0,1-mm-Schichten (0,2 geht auch), 100 % Füllung.
"""
import os
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 128
LOCH_D = 5.3        # M5 mit Spiel; gedruckt fällt es eher kleiner aus
BUND_D = 6.4        # Anlage nur am Innenring
BUND_H = 0.5        # Abstand der Basis zum Lager
BASIS_D = 9.0       # trägt den Schraubenkopf (Ø 8,5), kleiner als Lager-Ø 10
GESAMT = (0.5, 1.0, 1.5, 2.0)   # Gesamtdicken; 1,0 ersetzt die 1-mm-Scheibe am Umlenkblock


def zyl(d, z0, z1):
    return m3d.Manifold.cylinder(z1 - z0, d / 2, d / 2, SEG).translate([0, 0, z0])


def scheibe(gesamt):
    basis = gesamt - BUND_H
    if basis < 0.01:    # 0,5 mm: nur der Bund, für hinten links oben nach dem Anheben der Ecken
        return zyl(BUND_D, 0, gesamt) - zyl(LOCH_D, -1, gesamt + 1)
    teil = zyl(BASIS_D, 0, basis) + zyl(BUND_D, basis - 0.01, gesamt)
    return teil - zyl(LOCH_D, -1, gesamt + 1)


out = sys.argv[1] if len(sys.argv) > 1 else "."
for g in GESAMT:
    mesh = scheibe(g).to_mesh()
    tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    pfad = os.path.join(out, f"idler-washer-{g:.1f}mm.stl")
    tm.export(pfad)
    print(pfad, "watertight:", tm.is_watertight, "bbox:", tm.bounds.round(2).tolist())
