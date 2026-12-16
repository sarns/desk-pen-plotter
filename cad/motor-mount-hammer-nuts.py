"""Motorhalter: Eckwange mit Hammermuttern statt Schraube in die Profil-Mittelbohrung.

Die gelieferten 2020-Profile haben in der Mittelbohrung kein Gewinde. Bisher
saß je Motorhalter eine Senkschraube M5 x 12 in der Stirnfläche des
Seitenprofils (x = ±240, z = 10). Dieses Skript baut die bestehenden STL um:

- Loch in der Stirnfläche wird geschlossen.
- Neue Eckwange greift um die hintere Rahmenecke und liegt außen am
  Seitenprofil an (6 mm dick, y 417…460, z 0…20, zur Flanschwand hin auf
  z = 40 hochgezogen). Zwei Senkschrauben M5 x 10 + Hammermutter M5 Nut 6 in
  der äußeren Nut bei y = 436 und y = 424.
- Feder 5,8 x 1,5 mm in der Nutöffnung (y 417…443) richtet die Wange aus.
- Freistich Ø 11 bei y = 450, z = 10 für den Kopf der Eckschraube
  M5 x 30 (Rahmen-Stirnverschraubung); der Inbus bleibt erreichbar.
- Links: Kabeldurchlass 8 x 7 mm in der Flanschwand wandert von
  x -258…-250 nach x -266…-258, damit das Signalbündel außen an der Wange
  vorbeiläuft.
- Die Schraube in der hinteren Nut des Rückprofils (x = ±215) bleibt.

Eingabe sind die STL-Stände vor dieser Änderung (Commit vor 2026-12-16).
Aufruf: python3 motor-mount-hammer-nuts.py <alt-links.stl> <alt-rechts.stl> <neu-links.stl> <neu-rechts.stl>
Benötigt: pip install manifold3d trimesh
Druck wie bisher: PETG, mit Stützen.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 96
P_AUSSEN = 250.0     # Außenfläche Seitenprofil |x|
Y_STIRN = 460.0      # Profilenden / Vorderseite Flanschwand
WAND = 6.0           # Dicke Eckwange (Regel ADR 0021: 6 + 4 = M5 x 10)
Y_VORN = 417.0       # Vorderkante Eckwange
H_WANGE = 20.0       # Wangenhöhe = Profilhöhe
H_STEG = 40.0        # Hochzug an der Flanschwand
L_STEG = 12.0        # Länge des Hochzugs (bis y = 448)
Z_NUT = 10.0         # Nutmitte
Y_SCHRAUBEN = (436.0, 424.0)
LOCH_D = 5.5
SENK_D = 10.4        # Senkung 90°
Y_ECKSCHRAUBE = 450.0
FREI_D = 11.0        # Kopf DIN 912 M5: Ø 8,5 x 5
FEDER_B, FEDER_T = 5.8, 1.5
FEDER_Y = (417.0, 443.0)


def to_manifold(path):
    t = trimesh.load(path)
    t.merge_vertices()
    mesh = m3d.Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                    tri_verts=np.asarray(t.faces, np.uint32))
    m = m3d.Manifold(mesh)
    assert m.status() == m3d.Error.NoError, m.status()
    return m


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def zyl_x(d0, d1, x0, x1, y, z):
    """Zylinder/Kegel entlang +x von x0 (Ø d0) nach x1 (Ø d1)."""
    c = m3d.Manifold.cylinder(x1 - x0, d0 / 2, d1 / 2, SEG)
    return c.rotate([0, 90, 0]).translate([x0, y, z])


def zyl_y(d, y0, y1, x, z):
    c = m3d.Manifold.cylinder(y1 - y0, d / 2, d / 2, SEG)
    return c.rotate([-90, 0, 0]).translate([x, y0, z])


def umbau(teil, s, links):
    """s = -1 links, +1 rechts. Geometrie wird für +x gebaut und gespiegelt."""
    def sp(k):  # Spiegeln an x = 0 für die linke Seite
        return k.mirror([1, 0, 0]) if s < 0 else k

    # 1) Stirnloch schließen (Wanddicke y 460…466)
    teil = teil + sp(zyl_y(11.0, Y_STIRN, Y_STIRN + 6.0, 240.0, Z_NUT))

    # 2) Kabeldurchlass links verlegen
    if links:
        teil = teil + box(-258.0, -250.0, Y_STIRN, 468.2, 0.0, 7.2)
        teil = teil - box(-266.0, -258.0, Y_STIRN - 1, 480.0, -1.0, 7.0)

    # 3) Eckwange (für rechts gebaut: x 250…256)
    xa, xb = P_AUSSEN, P_AUSSEN + WAND
    wange = box(xa, xb, Y_VORN, Y_STIRN + 0.5, 0.0, H_WANGE)
    steg = _hochzug(xa, xb)
    wange = wange + steg
    # Feder in der Nutöffnung
    wange = wange + box(xa - FEDER_T, xa + 0.5, FEDER_Y[0], FEDER_Y[1],
                        Z_NUT - FEDER_B / 2, Z_NUT + FEDER_B / 2)
    teil = teil + sp(wange)

    # Bohrungen erst nach der Vereinigung
    for y in Y_SCHRAUBEN:
        teil = teil - sp(zyl_x(LOCH_D, LOCH_D, xa - FEDER_T - 1, xb + 1, y, Z_NUT))
        # 90°-Senkung von außen, Ø SENK_D an der Außenfläche
        tief = (SENK_D - LOCH_D) / 2
        teil = teil - sp(zyl_x(LOCH_D, SENK_D, xb - tief, xb, y, Z_NUT))
        teil = teil - sp(zyl_x(SENK_D, SENK_D, xb, xb + 2, y, Z_NUT))
    teil = teil - sp(zyl_x(FREI_D, FREI_D, xa - 1, xb + 1, Y_ECKSCHRAUBE, Z_NUT))
    return teil


def _hochzug(xa, xb):
    """Dreieckiger Hochzug: an der Flanschwand z = 40, bei y = 448 auf z = 20."""
    y1 = Y_STIRN + 0.5
    pts = []
    for x in (xa, xb):
        pts += [(x, y1, H_WANGE - 0.5), (x, y1 - L_STEG - 0.5, H_WANGE - 0.5), (x, y1, H_STEG)]
    return m3d.Manifold.hull_points(pts)


def export(teil, out):
    mesh = teil.to_mesh()
    tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    tm.export(out)
    print(out, "watertight:", tm.is_watertight, "volume mm3:", round(tm.volume, 1),
          "bbox:", tm.bounds.round(2).tolist())


if __name__ == "__main__":
    alt_l, alt_r, neu_l, neu_r = sys.argv[1:5]
    export(umbau(to_manifold(alt_l), -1, True), neu_l)
    export(umbau(to_manifold(alt_r), +1, False), neu_r)
