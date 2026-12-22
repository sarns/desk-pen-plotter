"""Stifthalter-Alternative mit Blattfedern (ADR 0031): ein Teil statt Halter + Stahlstifte + Federn.

`pen-flexure.stl` ersetzt pen-module.stl (P13) und pen-holder.stl (P2) und wird auf
dieselbe Platte (pen-carriage.stl, P1) geschraubt. Der Stiftblock hängt an zwei
0,8 mm dicken, 42 mm langen Blattfedern (Parallelführung). Nichts gleitet, also kann
nichts verkeilen. Der Anpressdruck kommt aus der Durchbiegung der Blätter.

`pen-flexure-shim.stl`: 1-mm-Unterlage zwischen Platte und Modul. Sie hält die
beweglichen Teile 1 mm von der Platte weg, damit das Modul flach gedruckt werden kann.

Koordinaten wie print/pen-carriage.stl (cx = 0): x quer, y nach hinten, z oben.
Plattenvorderseite y = 198. Im SolidCraft-Modell liegt alles 1 mm höher (gz).

Druck: Rückseite (y = 197) auf das Bett, ohne Stützen. STL ist schon so gedreht.
Aufruf: python3 pen-flexure.py <print-ordner> [<ordner für STEP in Einbaulage>]
Benötigt: cadquery.
"""
import sys
import cadquery as cq

Y_PLATTE = 198.0
SHIM = 1.0
YR = Y_PLATTE - SHIM            # Rückseite des Moduls
YV = 173.0                      # Vorderseite Blattfedern, Pfosten, Säule

# Blattfedern: links am Pfosten (fest), rechts an der Säule (beweglich)
T = 0.8                         # Dicke = 2 Linien mit 0,4er-Düse
X_L, X_R = -19.0, 23.0          # Einspannungen, freie Länge 42
Z_BLATT = (32.0, 65.4)          # Unterkanten
R_WURZEL = 1.5
X_PFOSTEN, Y_STUFE = -22.5, 191.5

# Platte: Gewindeeinsätze in P1, die benutzt werden (x, z). (26, 42) bleibt frei.
SCHRAUBEN = [(-26.0, 42.0), (-22.0, 80.0), (-22.0, 100.0), (-13.0, 100.0)]
D_KOPF, Y_KOPF = 6.2, 191.5     # M3 x 12 DIN 912: 5,5 mm im Einsatz

# Servo MG90S, Lage x/z wie in pen-module.stl (Welle bei x 16,7 / z 86)
FENSTER = (10.3, 23.3, 78.6, 102.2)
Y_SERVO = 181.0                 # Auflage der Laschen, 17 mm bis zur Platte
KABEL = (14.5, 19.1)
M2 = [(16.8, 76.4), (16.8, 104.4)]
X_SERVO_ENDE = 23.3             # Rahmen rechts offen, dort läuft der Mitnehmer

# Mitnehmer: das Horn zeigt nach rechts und drückt von unten gegen Z_HAKEN
X_WAND, X_AUSSEN = 25.0, 29.0
Z_HAKEN = 87.0
Y_WAND, Y_HAKEN = 174.0, 160.0

# Stiftaufnahme
Y_V = 194.07                    # Scheitel des 90°-V, Ø-10-Stift sitzt bei y = 187
Y_V_VORN = 179.0
Z_BLOCK = (37.5, 56.5)            # oben 8,9 mm Luft zum Blatt, dort kommt die Mutter hinein
Y_BLOCK = 170.0
Z_KLEMME = 47.0


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def zyl_y(x, z, d, y0, y1):
    return (cq.Workplane("XZ", origin=(0, y0, 0)).center(x, z).circle(d / 2)
            .extrude(-(y1 - y0)))


def prisma_z(punkte, z0, z1):
    return cq.Workplane("XY", origin=(0, 0, z0)).polyline(punkte).close().extrude(z1 - z0)


def blatt(z):
    b = box(X_L - 1, X_R + 1, YV, YR, z, z + T)
    # Übergänge an den Einspannungen (nehmen die Kerbspannung)
    for x, sx in ((X_L, 1), (X_R, -1)):
        for zk, sz in ((z + T, 1), (z, -1)):
            r = R_WURZEL
            ecke = box(min(x, x + sx * r), max(x, x + sx * r), YV, YR, min(zk, zk + sz * r), max(zk, zk + sz * r))
            b = b.union(ecke.cut(zyl_y(x + sx * r, zk + sz * r, 2 * r, YV - 1, YR + 1)))
    # Durchgang für den Stift in Blattmitte, dort ist das Biegemoment fast null
    loch = (prisma_z([(-4, 194.2), (4, 194.2), (8.3, 189.9), (8.3, 182.5), (4, 178.2),
                      (-4, 178.2), (-8.3, 182.5), (-8.3, 189.9)], z - 1, z + T + 1).edges("|Z").fillet(2.0))
    return b.cut(loch)


def fest():
    # Pfosten vorn nur bis X_PFOSTEN breit, sonst stößt er vorn links an die Eckbrücke
    p = box(-29, X_L, Y_STUFE, YR, 29, 74)
    p = p.union(box(X_PFOSTEN, X_L, YV, YR, 29, 74))
    p = p.union(box(-29, 8.2, 187, YR, 74, 107))
    p = p.union(box(8.2, X_SERVO_ENDE, Y_SERVO, YR, 74, 107))
    p = p.cut(box(-8.0, 8.0, 150, 193.5, 73, 108))                 # Freiraum Stift, vorn offen
    x0, x1, z0, z1 = FENSTER
    p = p.cut(box(x0, x1 + 1, 150, YR + 1, z0, z1))
    p = p.cut(box(KABEL[0], KABEL[1], YR - 8, YR + 1, z1 - 0.3, 108))
    for x, z in M2:
        p = p.cut(zyl_y(x, z, 1.7, Y_SERVO - 1, Y_SERVO + 7.5))
    for x, z in SCHRAUBEN:
        p = p.cut(zyl_y(x, z, 3.4, 150, YR + 1)).cut(zyl_y(x, z, D_KOPF, 150, Y_KOPF))
    return p


def beweglich():
    s = box(X_R, X_AUSSEN, YV, YR, 30.5, 67.5)                      # Säule
    s = s.union(box(X_WAND, X_AUSSEN, Y_WAND, YR, 60, 97))         # Wand neben dem Servo
    s = s.union(box(X_WAND, X_AUSSEN, Y_HAKEN, YR, Z_HAKEN, 97))    # Haken vor der Wand
    s = s.union(prisma_z([(X_WAND, 170.5), (23.5, 169.0), (23.5, Y_HAKEN), (X_WAND, Y_HAKEN)], Z_HAKEN, 97))
    z0, z1 = Z_BLOCK
    b = prisma_z([(-12.5, YR), (12.5, YR), (12.5, 175), (7.5, Y_BLOCK), (-7.5, Y_BLOCK), (-12.5, 175)], z0, z1)
    b = b.union(box(12, X_R + 1, YV + 4, YR, z0, z1))
    a = Y_V - Y_V_VORN
    ys = Y_V - 8.49                                                # Mitte der Raute
    e = 8.49 - (ys - Y_V_VORN)
    b = b.cut(prisma_z([(0, Y_V), (8.49, ys), (e, Y_V_VORN), (-e, Y_V_VORN), (-8.49, ys)], z0 - 1, z1 + 1))
    b = b.cut(zyl_y(0, Z_KLEMME, 4.5, Y_BLOCK - 1, Y_V_VORN + 1))
    b = b.cut(box(-3.6, 3.6, 173.7, 177.1, Z_KLEMME - 4.2, z1 + 1))   # Mutter M4 von oben
    return s.union(b)


def modul():
    m = fest().union(beweglich())
    for z in Z_BLATT:
        m = m.union(blatt(z))
    return m


def unterlage():
    u = box(-29, X_L, YR, Y_PLATTE, 29, 74)
    u = u.union(box(-29, X_SERVO_ENDE, YR, Y_PLATTE, 74, 107))
    x0, x1, z0, z1 = FENSTER
    u = u.cut(box(x0, x1 + 1, YR - 1, Y_PLATTE + 1, z0, z1))
    u = u.cut(box(KABEL[0], x1 + 1, YR - 1, Y_PLATTE + 1, z1 - 1, 108))
    for x, z in SCHRAUBEN:
        u = u.cut(zyl_y(x, z, 3.4, YR - 1, Y_PLATTE + 1))
    return u


def drucklage(teil, y_bett):
    """Rückseite aufs Bett: y nach unten, z wird Tiefe."""
    return teil.translate((0, -y_bett, 0)).rotate((0, 0, 0), (1, 0, 0), -90)


if __name__ == "__main__":
    ziel = sys.argv[1]
    for name, teil, y in (("pen-flexure", modul(), YR), ("pen-flexure-shim", unterlage(), Y_PLATTE)):
        v = teil.val()
        print(name, "Körper:", teil.solids().size(), "gültig:", v.isValid(), "Volumen mm3:", round(v.Volume(), 1))
        d = drucklage(teil, y)
        bb = d.val().BoundingBox()
        print("  Drucklage z:", round(bb.zmin, 2), "...", round(bb.zmax, 2))
        cq.exporters.export(d, f"{ziel}/{name}.stl", tolerance=0.02, angularTolerance=0.1)
        if len(sys.argv) > 2:
            cq.exporters.export(teil, f"{sys.argv[2]}/{name}.step")
