"""Gedruckte Distanzhülse für die Gantry-Rollen und die hintere rechte Eckrolle.

Ersetzt die gekaufte Hülse 8 / 5,3 × 12,5 mm (CAD: Dist_o_Rolle_GR_A,
Dist_u_Rolle_GR_B, Dist_o_Rolle_GL_A, Dist_u_Rolle_GL_B, Dist_Bruecke_HR).
Wie bei der Stufenscheibe (cad/idler-washer.py) berührt die Hülse die Rolle
nur mit einem schmalen Bund (Ø BUND_D) am Lager-Innenring, damit die Rolle
bei fest angezogener M5-Achse frei dreht. Das andere Ende liegt flach an der
Gantryplatte bzw. der Eckbrücke.

Längen:
  12,5 mm  4 × Gantry-Rollen + 1 × hinten rechts (Stand Modell)
  11,5 mm  hinten rechts, wenn die Ecken nach ADR 0029 um 1 mm angehoben werden

Aufruf: python3 spacer-sleeve.py [Ausgabeordner]
Benötigt: pip install manifold3d trimesh numpy
Druck: PETG, stehend mit Bund nach oben, 0,1-mm-Schichten, 100 % Füllung
(Wand nur 1,35 mm, also ohnehin voll), keine Stützen.
"""
import os
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 128
AUSSEN_D = 8.0      # wie die Kaufhülse
LOCH_D = 5.3        # M5 mit Spiel; gedruckt fällt es eher kleiner aus
BUND_D = 6.4        # Anlage nur am Innenring (wie idler-washer.py)
BUND_H = 0.5
LAENGEN = (12.5, 11.5)   # Gesamtlänge inkl. Bund


def zyl(d, z0, z1):
    return m3d.Manifold.cylinder(z1 - z0, d / 2, d / 2, SEG).translate([0, 0, z0])


def huelse(laenge):
    koerper = laenge - BUND_H
    teil = zyl(AUSSEN_D, 0, koerper) + zyl(BUND_D, koerper - 0.01, laenge)
    return teil - zyl(LOCH_D, -1, laenge + 1)


out = sys.argv[1] if len(sys.argv) > 1 else "."
for l in LAENGEN:
    mesh = huelse(l).to_mesh()
    tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    pfad = os.path.join(out, f"spacer-sleeve-{l:.1f}mm.stl")
    tm.export(pfad)
    print(pfad, "watertight:", tm.is_watertight, "bbox:", tm.bounds.round(2).tolist())
