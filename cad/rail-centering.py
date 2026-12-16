"""Zentrierung der Y-Schienen MGN12 auf den Seitenprofilen, an allen vier Ecken.

Die Schiene (12 mm breit, 8 mm hoch, y 30…430) soll mittig auf dem 2020-Profil
liegen (Schienenmitte x = ±240). Damit beide Schienen parallel sitzen, wird
jedes Schienenende seitlich gefasst:

- Vorn: Gabel am Umlenkblock (`idler-block-left/right.stl`). Zwei Wangen
  links/rechts der Schiene (y 29…46, z 20…26) und ein Steg über der Schiene
  (y 30…36, z 28,4…31). Der Schienenwagen kommt bei `gy` = 75 nur bis
  y ≈ 52,6. Der Block bleibt in y verschiebbar (Riemenspannung).
- Hinten: eigenes Teil `rail-end-rear.stl` (2 ×) in der oberen Nut hinter dem
  Schienenende, 1 × M5 x 10 Senk + Hammermutter, Feder in der Nutöffnung.
  Zwei flache Lippen (z 20…22) fassen die Schiene von y 416 bis 430. Der
  Wagen fährt bei `gy` = 407 bis y = 430 und hat unten ca. 3 mm Luft über dem
  Profil (MGN12H H1 = 3), deshalb nur 2 mm hoch.

Spalt Schiene–Gabel: GABEL = 12,2 mm (0,1 je Seite). Bei engem Druck
nacharbeiten oder GABEL anpassen.

Aufruf: python3 rail-centering.py <alt-umlenk-links.stl> <alt-umlenk-rechts.stl> <neu-links.stl> <neu-rechts.stl> <rail-end-rear.stl>
Eingabe sind die Umlenkblock-STL vor 2026-12-16. Benötigt: manifold3d, trimesh.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 64
XR = 240.0           # Schienenmitte |x|
P_TOP = 20.0         # Profiloberseite
R_H = 8.0            # Schienenhöhe MGN12
R_Y0, R_Y1 = 30.0, 430.0
GABEL = 12.2         # lichte Weite der Gabel
P_HALB = 10.0        # halbe Profilbreite


def to_manifold(path):
    t = trimesh.load(path)
    t.merge_vertices()
    m = m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                              tri_verts=np.asarray(t.faces, np.uint32)))
    assert m.status() == m3d.Error.NoError, m.status()
    return m


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def wangen(xc, y0, y1, z0, z1):
    g = GABEL / 2
    return (box(xc - P_HALB, xc - g, y0, y1, z0, z1) +
            box(xc + g, xc + P_HALB, y0, y1, z0, z1))


def gabel_vorn(teil, xc):
    teil = teil + wangen(xc, 29.0, 46.0, P_TOP, 26.0)
    # Steg über dem Schienenanfang; Wangen bis zum Steg hochziehen
    teil = teil + wangen(xc, R_Y0, 36.0, P_TOP, 31.0)
    teil = teil + box(xc - P_HALB, xc + P_HALB, R_Y0, 36.0, P_TOP + R_H + 0.4, 31.0)
    # Schiene freihalten (Sicherheit gegen Restgeometrie)
    teil = teil - box(xc - GABEL / 2, xc + GABEL / 2, R_Y0 - 0.5, 50.0, P_TOP - 1, P_TOP + R_H + 0.4)
    return teil


def endstueck_hinten():
    """Gebaut für x = 0 als Schienenmitte, y absolut."""
    y_anschlag = R_Y1 + 0.5
    t = box(-P_HALB, P_HALB, y_anschlag, 458.0, P_TOP, P_TOP + 6.0)
    t = t + box(-2.9, 2.9, y_anschlag + 0.5, 458.0, P_TOP - 1.5, P_TOP + 0.01)   # Feder
    t = t + wangen(0.0, 416.0, y_anschlag + 0.1, P_TOP, P_TOP + 2.0)
    # M5 x 10 Senk bei y = 445
    loch = m3d.Manifold.cylinder(20, 2.75, 2.75, SEG).translate([0, 445.0, P_TOP - 5])
    senk = m3d.Manifold.cylinder(2.6, 2.75, 5.35, SEG).translate([0, 445.0, P_TOP + 6.0 - 2.6])
    t = t - loch - senk - m3d.Manifold.cylinder(2, 5.35, 5.35, SEG).translate([0, 445.0, P_TOP + 6.0 - 0.01])
    # Kanten oben hinten leicht gefast wäre schön; bleibt eckig (einfacher Druck)
    return t


def export(teil, out):
    mesh = teil.to_mesh()
    tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    tm.export(out)
    print(out, "watertight:", tm.is_watertight, "volume mm3:", round(tm.volume, 1),
          "bbox:", tm.bounds.round(2).tolist())


if __name__ == "__main__":
    alt_l, alt_r, neu_l, neu_r, hinten = sys.argv[1:6]
    export(gabel_vorn(to_manifold(alt_l), -XR), neu_l)
    export(gabel_vorn(to_manifold(alt_r), +XR), neu_r)
    # Druck: auf der Oberseite liegend (Feder und Lippen nach oben)
    export(endstueck_hinten(), hinten)
