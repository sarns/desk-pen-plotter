"""Bohrlehre für die Stirnverschraubung der Rahmenecken (2020, Nut 6).

Laut docs/design.md (Rahmen): Seitenprofil 10 mm vom Ende mittig quer
mit Ø 5,5 durchbohren, M5 x 30 (DIN 912) von außen in das Kerngewinde
des Front-/Rückprofils. Je Seitenprofil 2 Löcher, zusammen 4.

Die Lehre wird über das Profilende geschoben bis zum Anschlag (Boden).
Zwei Federn greifen in die Nuten quer zur Bohrrichtung und zentrieren.
Zwei Bohrbuchsen (gegenüber) führen den Bohrer 10 mm vom Profilende.

Erzeugt drill-jig-2020.stl. Benötigt: pip install manifold3d trimesh
Druck: PETG, Boden auf dem Bett, ohne Stützen.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

# --- Parameter (mm) -------------------------------------------------------
P20      = 20.0    # Profilquerschnitt
SPIEL    = 0.2     # Spiel je Seite in der Tasche
WAND     = 4.0     # Wandstärke der Hülse
BODEN    = 4.0     # Anschlag am Profilende
HUELSE   = 30.0    # Länge der Hülse über dem Anschlag
LOCH_Z   = 10.0    # Lochmitte ab Profilende (design.md)
BOHR_D   = 5.6     # Führungsloch (Bohrer Ø 5,5; gedruckte Löcher fallen eher klein aus)
BUCHSE_D = 12.0    # Außendurchmesser Bohrbuchse
BUCHSE_L = 8.0     # Überstand der Buchse über die Hülsenwand
NUT_B    = 5.8     # Federbreite (Nutöffnung 6,2)
NUT_T    = 1.3     # Federtiefe in die Nut
FENSTER  = 8.0     # Sichtloch im Anschlag (Anlage prüfen, Späne)
SEG      = 96

innen = P20 + 2 * SPIEL
aussen = innen + 2 * WAND
hoehe = BODEN + HUELSE
zl = BODEN + LOCH_Z

def box(sx, sy, sz, cx=0, cy=0, z0=0):
    return m3d.Manifold.cube([sx, sy, sz]).translate([cx - sx / 2, cy - sy / 2, z0])

def zyl_x(d, x0, x1, z):
    c = m3d.Manifold.cylinder(x1 - x0, d / 2, d / 2, SEG)   # entlang +Z
    return c.rotate([0, 90, 0]).translate([x0, 0, z])        # jetzt entlang +X

def zyl_z(d, z0, z1):
    return m3d.Manifold.cylinder(z1 - z0, d / 2, d / 2, SEG).translate([0, 0, z0])

teil = box(aussen, aussen, hoehe)
teil -= box(innen, innen, HUELSE + 1, z0=BODEN)
# Federn in den Nuten der Seiten quer zur Bohrrichtung (±Y)
for s in (1, -1):
    tiefe = SPIEL + NUT_T
    teil += box(NUT_B, tiefe, HUELSE, cy=s * (innen / 2 - tiefe / 2), z0=BODEN)
# Bohrbuchsen beidseitig (±X)
xb = aussen / 2 + BUCHSE_L
for s in (1, -1):
    x0, x1 = sorted((s * (aussen / 2 - 1), s * xb))
    teil += zyl_x(BUCHSE_D, x0, x1, zl)
# Führungsloch durchgehend, Sichtloch im Anschlag
teil -= zyl_x(BOHR_D, -xb - 1, xb + 1, zl)
teil -= zyl_z(FENSTER, -1, BODEN + 1)

mesh = teil.to_mesh()
tm = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
out = sys.argv[1] if len(sys.argv) > 1 else "drill-jig-2020.stl"
tm.export(out)
print(out, "watertight:", tm.is_watertight, "volume mm3:", round(tm.volume, 1),
      "bbox:", tm.bounds.round(2).tolist())
