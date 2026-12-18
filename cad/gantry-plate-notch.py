"""Gantryplatten (P4): Kerbe vorn in der unteren Platte für den X-Wagen.

Der MGN12H-Wagen auf der X-Schiene reicht nach hinten bis y = 217 und nach oben
bis z = 61,5 (Schienenmitte 48 + 13,5, Gantry seit ADR 0029 1 mm höher). Die
untere Platte der Gantryplatten liegt bei y 212…248, z 58…63 (STL-Stand: z 57…62,
die STLs bleiben im alten Bezug, die Gantry hebt sie im Modell um 1 mm). Ab
|cx| ≈ 210 fuhr der Wagen deshalb gegen die Vorderkante der unteren Platte, im
normalen Betrieb bis cx = ±215 und beim Überlauf bis ±219 (Wagenende |x| = 241,7).

Kerbe durch die ganze Plattendicke: |x| 231,5…242,7, y 211…218 (1 mm Luft hinter
dem Wagen). Achse der Zahnrolle bei (±243, 223,6), Hülse Ø 8 und Mutterntasche
liegen dahinter und bleiben unberührt.

Aufruf: python3 gantry-plate-notch.py <alt-links.stl> <alt-rechts.stl> <neu-links.stl> <neu-rechts.stl>
Eingabe sind die Gantryplatten-STLs vor 2026-12-18.
Benötigt: pip install manifold3d trimesh
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

X0, X1 = 231.5, 242.7
Y0, Y1 = 211.0, 218.0
Z0, Z1 = 56.0, 63.0     # STL-Bezug (untere Platte z 57…62)


def to_manifold(path):
    t = trimesh.load(path)
    t.merge_vertices()
    m = m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                              tri_verts=np.asarray(t.faces, np.uint32)))
    assert m.status() == m3d.Error.NoError, m.status()
    return m


def kerbe(s):
    lo, hi = sorted((s * X0, s * X1))
    return m3d.Manifold.cube([hi - lo, Y1 - Y0, Z1 - Z0]).translate([lo, Y0, Z0])


def export(m, out):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    assert t.is_watertight
    t.export(out)
    print(out, 'Körper:', len(m.decompose()), 'Volumen cm3:', round(t.volume / 1000, 2))


if __name__ == '__main__':
    alt_l, alt_r, neu_l, neu_r = sys.argv[1:5]
    export(to_manifold(alt_l) - kerbe(-1), neu_l)
    export(to_manifold(alt_r) - kerbe(+1), neu_r)
