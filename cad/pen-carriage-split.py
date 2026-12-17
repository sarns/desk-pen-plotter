"""Stiftschlitten zweiteilig: Basisschlitten + Stiftmodul (ADR 0028).

Der bisherige einteilige `pen-carriage.stl` (P1) wird in der Ebene y = 201
geteilt, das ist die Vorderseite der 6-mm-Platte am X-Wagen:

- `pen-carriage.stl` (P1, jetzt Basisschlitten): alles ab y = 201 nach hinten, also
  Platte am X-Wagen (4 × M3, 20 × 20), Arm, Riemenklemmturm und Kettenplatte.
  Damit lässt sich die XY-Bewegung ohne Stift, Servo und Federn in Betrieb
  nehmen. Neu: 5 Löcher Ø 4,0 durch die Platte für Gewindeeinsätze M3
  (BOM Pos. 23, 5,8 mm lang, von vorn eingeschmolzen, bündig).
- `pen-module.stl` (P13, Stiftmodul): alles vor y = 201, also untere und obere
  Laschen für die Stahlstifte und die Servoaufnahme, ergänzt um einen Rahmen
  in derselben Tiefe (y 192…201), der die Teile verbindet:
  zwei Pfosten x ±(23…29), z 29…69 neben dem Stifthalter (der reicht bis
  x ±22) und einen oberen Block x -29…29, z 69…107 um das Servofenster herum.
  Im Block ein Freiraum Ø 14 um die Stiftachse (x 0, y 190), damit der
  Stift (Ø 8…12) nicht am Block ansteht (seit 2026-12-17).
  Es wird von vorn mit 5 × M3 × 12 (DIN 912) in die Einsätze geschraubt.

Lage der Stiftmitte, Laschen, Stiftbohrungen und Servofenster ändern sich nicht
(Teilungsebene = alte Plattenvorderseite). Die Stahlstift-Montage nach ADR 0016 /
0025 bleibt; das Modul wird vorher am Tisch komplett bestückt und dann als
Einheit angeschraubt. Die Schrauben des X-Wagens (Senkungen bei x ±10,
z 37/57) bleiben frei zugänglich.

Koordinaten wie im SolidCraft-Modell bei cx = 0 (Stiftmitte y = gy - 40).

Druck: beide Teile auf der Fläche y = 201 liegend (Basis mit der Plattenvorderseite,
Modul mit der Rückseite nach unten), ohne Stützen.

Aufruf: python3 pen-carriage-split.py <alt-pen-carriage.stl> <pen-carriage.stl> <pen-module.stl>
Eingabe ist pen-carriage.stl vor 2026-12-16 (Stand ADR 0025), z. B.
  git show bb9db73:print/pen-carriage.stl | git lfs smudge > alt.stl
Benötigt: manifold3d, trimesh.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 48
Y_TEIL = 201.0        # Teilungsebene = Vorderseite der Platte am X-Wagen
Y_VORN = 192.0        # Vorderseite der Laschen
X_HALTER = 22.0       # Stifthalter reicht bis x = ±22
X_PFOSTEN = (23.0, 29.0)
Z_UNTEN, Z_LASCHE_OBEN, Z_OBEN = 29.0, 69.0, 107.0
SERVO_FENSTER = (10.5, 23.1, 78.8, 102.0)   # x0, x1, z0, z1 (bleibt frei)
# Freiraum für den Stift (seit 2026-12-17): Stiftmitte x = 0, y = 190, Halter nimmt Ø 8…12.
# Ohne ihn lief der Ø-10-Stift 3 mm in den oberen Block. Nur aus dem Rahmen geschnitten.
STIFT_X, STIFT_Y, STIFT_FREI_D, STIFT_Z = 0.0, 190.0, 14.0, (60.0, 112.0)

D_DURCH = 3.4         # M3 Durchgang
D_EINSATZ = 4.0       # Bohrung für Gewindeeinsatz M3 (BN1052, 5,8 mm)

# (x, z) der Verbindungsschrauben M3 x 12, Achse in y
SCHRAUBEN = [(-26.0, 42.0), (26.0, 42.0),     # Pfosten unten
             (-22.0, 80.0), (-22.0, 100.0), (-13.0, 100.0)]  # oberer Block (bis 2026-12-17: -3, im Stift)


def to_manifold(path):
    t = trimesh.load(path)
    t.merge_vertices()
    m = m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                              tri_verts=np.asarray(t.faces, np.uint32)))
    assert m.status() == m3d.Error.NoError, m.status()
    return m


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def bohrung_y(x, z, d, y0, y1):
    """Zylinder entlang +y von y0 bis y1."""
    return (m3d.Manifold.cylinder(y1 - y0, d / 2, d / 2, SEG)
            .rotate([-90, 0, 0]).translate([x, y0, z]))


def basis(alt):
    b = alt ^ box(-60, 60, Y_TEIL, 300, 0, 150)
    for x, z in SCHRAUBEN:
        b = b - bohrung_y(x, z, D_EINSATZ, Y_TEIL - 1, Y_TEIL + 6.5)
    return b


def modul(alt):
    vorn = alt ^ box(-60, 60, 150, Y_TEIL, 0, 150)
    a, b = X_PFOSTEN
    rahmen = (box(-b, -a, Y_VORN, Y_TEIL, Z_UNTEN, Z_LASCHE_OBEN) +
              box(a, b, Y_VORN, Y_TEIL, Z_UNTEN, Z_LASCHE_OBEN) +
              box(-b, b, Y_VORN, Y_TEIL, Z_LASCHE_OBEN, Z_OBEN))
    # Wo die alten Teile (Laschen mit Stiftbohrungen, Servorahmen) liegen,
    # bleibt deren Geometrie unverändert: dort den Rahmen aussparen.
    for x0, x1, z0, z1 in [(-23.0, -13.5, 69.0, 75.5), (13.5, 23.0, 69.0, 75.5),
                           (8.2, 25.4, 74.0, 107.0)]:
        rahmen = rahmen - box(x0, x1, Y_VORN - 1, Y_TEIL + 1, z0, z1)
    z0, z1 = STIFT_Z
    rahmen = rahmen - (m3d.Manifold.cylinder(z1 - z0, STIFT_FREI_D / 2, STIFT_FREI_D / 2, SEG)
                       .translate([STIFT_X, STIFT_Y, z0]))
    m = vorn + rahmen
    for x, z in SCHRAUBEN:
        m = m - bohrung_y(x, z, D_DURCH, Y_VORN - 1, Y_TEIL + 1)
    return m


def export(teil, out):
    mesh = teil.to_mesh()
    tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    tm.export(out)
    print(out, "watertight:", tm.is_watertight, "Körper:", len(teil.decompose()),
          "Volumen mm3:", round(tm.volume, 1), "bbox:", tm.bounds.round(2).tolist())


if __name__ == "__main__":
    alt_pfad, basis_pfad, modul_pfad = sys.argv[1:4]
    alt = to_manifold(alt_pfad)
    export(basis(alt), basis_pfad)
    export(modul(alt), modul_pfad)
