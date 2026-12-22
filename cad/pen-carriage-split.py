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

Änderung 2026-12-19 (nach Probedruck):
- Platte am X-Wagen 9 statt 6 mm dick (wächst 3 mm nach vorn, y 198…207) mit
  90°-Senkungen für M3 x 12 Senkkopf (DIN 7991) statt der 2-mm-Flachsenkungen
  für Knopfschrauben. Unter dem Kopf bleiben ca. 7,1 mm, die Schraube ragt
  3,0 mm in den Wagen (Gewindetiefe MGN12H 3,5 mm).
- Deshalb sitzen Stiftmodul und Stifthalter 3 mm weiter vorn: Stiftmitte
  y = gy - 43. Der Halter (`pen-holder.stl`) wird nur verschoben.
- Riemenschlitze 3,0 statt 1,8 mm breit und 7,4 statt 6,8 mm hoch; die
  Zahnrillen bleiben, die Klemmschrauben ziehen die Backe zu.

Änderung 2026-12-21 (Probe mit echtem MG90S): Der Kabelabgang sitzt an der
oberen Stirnseite des Servokörpers (Welle unten bei z ≈ 86, Kabel oben), tief
im Fenster. Neu: Kabeldurchlass im oberen Rahmensteg, 4,6 mm breit, von der
Rückseite 8 mm tief nach vorn, nach oben offen. Die M2-Schrauben der Laschen
greifen weiter vorn und bleiben unberührt. Fenster 13,0 × 23,6 statt
12,6 × 23,2 mm (0,4 mm Luft je Seite).
Stiftbohrungen: gedruckt zu eng für den Pressitz, die Stahlstifte werden
eingeklebt. Laschen Ø 3,4 (Klebespalt 0,2 mm). Stifthalter seit 2026-12-22 eng
gedruckt mit Ø 2,8 und nach dem Druck mit einem 3,1-mm-Bohrer aufgebohrt
(Gleitsitz, ca. 0,05 mm Spiel je Seite statt 0,25 bei gedruckten Ø 3,5).

Druck: beide Teile auf der Fläche y = 201 liegend (Basis mit der Plattenvorderseite,
Modul mit der Rückseite nach unten), ohne Stützen.

Aufruf: python3 pen-carriage-split.py <alt-pen-carriage.stl> <pen-carriage.stl> <pen-module.stl> \
           [<alt-pen-holder.stl> <pen-holder.stl>]
Eingabe ist pen-carriage.stl vor 2026-12-16 (Stand ADR 0025) und pen-holder.stl
vor 2026-12-19, z. B.
  git show bb9db73:print/pen-carriage.stl | git lfs smudge > alt.stl
  git show bb9db73:print/pen-holder.stl | git lfs smudge > alt-halter.stl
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
SERVO_FENSTER_NEU = (10.3, 23.3, 78.6, 102.2)   # seit 2026-12-21: 0,4 mm Luft je Seite
KABEL = (14.5, 19.1, 8.0)   # x0, x1, Tiefe von der Rückseite (y) des Kabeldurchlasses oben
STIFTE_X, STIFTE_Y = (-17.5, 17.5), 196.0   # Achsen der Stahlstifte Ø 3 (vor der Verschiebung)
D_STIFT_LASCHE = 3.4     # seit 2026-12-21: Klebesitz statt Pressitz
D_STIFT_HALTER = 2.8     # seit 2026-12-22: eng gedruckt (Ø 2,8), nach dem Druck auf 3,1 aufbohren (Gleitsitz)
Z_TASCHE = 53.7         # Boden der Federtaschen im Stifthalter (Ø 4,4, bis zur Oberseite z 59)
Z_SACKLOCH_ENDE = 75.0   # Ende der oberen Sacklöcher (Tiefe unverändert)
# Freiraum für den Stift (seit 2026-12-17): Stiftmitte x = 0, y = 190, Halter nimmt Ø 8…12.
# Ohne ihn lief der Ø-10-Stift 3 mm in den oberen Block. Nur aus dem Rahmen geschnitten.
STIFT_X, STIFT_Y, STIFT_FREI_D, STIFT_Z = 0.0, 190.0, 14.0, (60.0, 112.0)

D_DURCH = 3.4         # M3 Durchgang

# Platte am X-Wagen (seit 2026-12-19)
VOR = 3.0             # Platte wächst nach vorn; Modul und Halter rücken mit
Y_PLATTE_HINTEN = 207.0
PLATTE_UMRISS = [(-34.0, 34.0, 29.0, 62.0), (-29.0, 29.0, 62.0, 108.0)]   # x0, x1, z0, z1
WAGEN_SCHRAUBEN = [(-10.0, 37.0), (10.0, 37.0), (-10.0, 57.0), (10.0, 57.0)]
SENK_D, SENK_TIEF = 6.4, 0.2   # Senkung 90°, Kopf (DIN 7991 M3, dk 6,0) 0,2 mm versenkt
EINSATZ_TIEF = 6.5

# Riemenschlitze (seit 2026-12-19): vordere Wand mit Zahnrillen bei y 229,1 bleibt,
# Backe von 230,9 auf 232,1 zurück (Schlitz 3,0 mm), Höhe je Ebene ±0,3 mm.
SCHLITZ_Y = (229.1, 232.1)
SCHLITZ_Z = [(64.3, 71.7), (75.3, 82.7)]   # vorher 64,6…71,4 und 75,6…82,4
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


def senkung(x, z, y_front):
    r0 = SENK_D / 2
    tief = r0 - D_DURCH / 2            # 90°: Tiefe = Radiusdifferenz
    zyl = bohrung_y(x, z, SENK_D, y_front - 1, y_front + SENK_TIEF)
    kegel = (m3d.Manifold.cylinder(tief, r0, D_DURCH / 2, SEG)
             .rotate([-90, 0, 0]).translate([x, y_front + SENK_TIEF, z]))
    return zyl + kegel


def basis(alt):
    y_vorn = Y_TEIL - VOR
    b = alt ^ box(-60, 60, Y_TEIL, 300, 0, 150)
    # Platte nach vorn verdicken; alte Flachsenkungen werden dabei zugefüllt
    for x0, x1, z0, z1 in PLATTE_UMRISS:
        b = b + box(x0, x1, y_vorn, Y_PLATTE_HINTEN, z0, z1)
    for x, z in WAGEN_SCHRAUBEN:
        b = b - bohrung_y(x, z, D_DURCH, y_vorn - 1, Y_PLATTE_HINTEN + 1) - senkung(x, z, y_vorn)
    for x, z in SCHRAUBEN:
        b = b - bohrung_y(x, z, D_EINSATZ, y_vorn - 1, y_vorn + EINSATZ_TIEF)
    for z0, z1 in SCHLITZ_Z:
        b = b - box(-20, 20, SCHLITZ_Y[0], SCHLITZ_Y[1], z0, z1)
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
    x0, x1, z0, z1 = SERVO_FENSTER_NEU
    m = m - box(x0, x1, 180.0, Y_TEIL + 1, z0, z1)
    for xs in STIFTE_X:
        m = m - (m3d.Manifold.cylinder(Z_SACKLOCH_ENDE - (Z_UNTEN - 1), D_STIFT_LASCHE / 2,
                                       D_STIFT_LASCHE / 2, SEG).translate([xs, STIFTE_Y, Z_UNTEN - 1]))
    k0, k1, kt = KABEL
    m = m - box(k0, k1, Y_TEIL - kt, Y_TEIL + 1, z1 - 0.3, Z_OBEN + 1)
    return m.translate([0, -VOR, 0])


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
    if len(sys.argv) > 5:
        h = to_manifold(sys.argv[4])
        for xs in STIFTE_X:
            # alte Ø-3,2-Bohrung unterhalb der Federtasche (z 35…53,7) füllen, dann eng neu bohren
            h = h + (m3d.Manifold.cylinder(Z_TASCHE - 35.0, 1.8, 1.8, SEG)
                     .translate([xs, STIFTE_Y, 35.0]))
            h = h - (m3d.Manifold.cylinder(30.0, D_STIFT_HALTER / 2, D_STIFT_HALTER / 2, SEG)
                     .translate([xs, STIFTE_Y, 33.0]))
        export(h.translate([0, -VOR, 0]), sys.argv[5])
