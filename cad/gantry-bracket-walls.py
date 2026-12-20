"""Gantryhalter (P3) neu: dickere Grundplatte, Anlagewand hinten, X-Endschalter integriert.

Probleme der alten Halter (4 mm Platte, Stand bis 2026-12-17):
- Senkschrauben M3 x 8 zum Y-Wagen ragten ~4,5 mm in den Wagen und
  stießen im Sackgewinde (MGN12H: M3, 3,5 mm tief) auf, bevor sie klemmten.
- Die zwei M5 zum Gantryprofil saßen nur 8 mm auseinander: zwei
  Hammermuttern passen so nicht nebeneinander in die Nut.
- Endschalterhalter X brauchte ein Gewinde in der Profil-Mittelbohrung,
  das die gelieferten Profile nicht haben.

Neu (Koordinaten wie im Gesamtmodell, Gantry bei gy = 226):
- Grundplatte 5 mm (z 33…38) statt 4 mm. Das Gantryprofil liegt dadurch
  1 mm höher (z 38…58), alles auf der Gantry wandert mit.
- M3 zum Y-Wagen: 4 Senkungen 90° (Ø 6,4) an der Oberseite, Ø 3,4 durch.
  M3 x 8 DIN 7991 schaut 3,0 mm unten heraus. Darüber Ø 6,6 freigeschnitten,
  damit der Inbus von oben durch Lippe und Wände passt.
- Vorn Lippe bis z 40,5 (unter der X-Schiene, die bei z 42 beginnt),
  hinten Anlagewand 6 mm bis z 57,5. Das Profil liegt zwischen beiden.
- Rückwand: M5 x 10 senkkopf + Hammermutter in die hintere Profilnut
  (rechts 1 x bei x = 241, links 2 x bei x = -240 / -220). Rechts endet die
  Wand bei x = 232, weil dort die Alu-Kettenablage (x ≤ 230) beginnt.
- Unten: 2 x M5 x 10 senkkopf von unten in die untere Nut, 15 mm Abstand
  (x = ±204 / ±219), innen neben dem Y-Wagen. Die Schraube ragt 5 mm in die
  Nut, wie bisher die M5 x 6 Flachkopf (4,9 mm).
- Links: Stirnwand x -256…-250 als Anschlag für das Profilende und
  Endschalter-Konsole wie bisher am Endschalterhalter X, 1 mm höher.
  Endschalterhalter X entfällt. Seit 2026-12-20 trägt die Konsole zwei
  glatte Stifte Ø 2,4 x 6 statt 2 x M2 mit Mutter; der Schalter wird
  aufgeschoben. Seit 2026-12-20 abends sitzt die Konsole 10 mm weiter rechts
  (x -253…-243, Stifte x -250,4, y 201,5 ± Lochabstand/2), der Schalter löst
  bei cx ~ -206 aus (vorher -216, Stiftschlitten stieß an den Y-Wagen).
- Links bleibt der Arm für das bewegte Ende der Y-Kette (2 x Ø 3,4).
- Hinterkante y = 252,5 links unverändert: sie löst den Y-Endschalter aus.

Korrektur 2026-12-18: Der X-Wagen (MGN12H, 27 breit, 10 tief: y 207…217,
z 34,5…61,5) fuhr am Profilende gegen die Vorderkante der Halter (Grundplatte
und Lippe ab y = 213). Im SolidCraft-Modell war der Wagen nur 5 mm tief
(y 207…212) modelliert, daher fiel es nicht auf. Jetzt:
- Wo der X-Wagen hinkommt (|x| ≤ 243,5; Wagenende bei cx = ±219 auf
  ±241,7), beginnt der Halter erst bei y = 218 (1 mm Luft). Lippe nur noch
  außen bei |x| 243,5…256.
- Die innere vordere M3 (|x| 230, y 220) entfällt, ihr Kopf läge im
  Fahrweg. Je Halter bleiben 3 × M3 × 8.

Aufruf: python3 gantry-bracket-walls.py <ausgabe-links.stl> <ausgabe-rechts.stl> [lochabstand]
Benötigt: pip install manifold3d trimesh
Druck: PETG, auf der Unterseite (z = 33) liegend, ohne Stützen.
"""
import sys
import numpy as np
import manifold3d as m3d
import trimesh

SEG = 64
Z0 = 33.0            # Oberkante Y-Wagen
T = 5.0              # Grundplatte
ZP = Z0 + T          # Unterkante Gantryprofil (neu 38, vorher 37)
P_TOP = ZP + 20.0    # Oberkante Profil (58)
Y_F, Y_B = 213.0, 252.5      # Vorder-/Hinterkante Halter
PY0, PY1 = 220.0, 240.0      # Profil
SPIEL = 0.2
LIPPE_Z = 40.5       # X-Schiene beginnt bei z = 42
WAND_T = 6.0
WAND_TOP = P_TOP - 0.5
M3_D, M3_SENK_D, M3_FREI_D = 3.4, 6.4, 6.6
M5_D, M5_SENK_D = 5.5, 10.4
WAGEN_X = (230.0, 250.0)     # M3-Lochbild MGN12H (|x|)
WAGEN_Y = (220.0, 240.0)
X_WAGEN_FREI = 243.5         # X-Wagen fährt bis |x| = 241,7 (cx = ±219)
Y_WAGEN_FREI = 218.0         # X-Wagen reicht nach hinten bis y = 217
X_INNEN = 196.0
UNTEN_X = (204.0, 219.0)
# Endschalter (seit 2026-12-20, nachgemessen): 20 x 10 mm, Löcher Ø ~2,5
# (M2,5 geht durch), Lochmitte SW_LOCH_RAND von der Kontaktseite.
SW_LOCH_ABSTAND = float(sys.argv[3]) if len(sys.argv) > 3 else 9.5
SW_LOCH_RAND = 2.6
SW_STIFT_D = 2.4     # Schiebesitz im Ø 2,5-Loch
SW_STIFT_H = 6.0     # Schalter 6,4 dick: Stift endet knapp unter der Oberseite
SW_STIFT_FASE = 0.4
SW_Y = 201.5         # Mitte X-Schalter in y (Gehäuse y 191,5…211,5)


def box(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def zyl_z(x, y, z0, z1, d):
    return m3d.Manifold.cylinder(z1 - z0, d / 2, d / 2, SEG).translate([x, y, z0])


def senk_oben(x, y, z_top, d_loch, d_senk, z_unten):
    """Durchgangsloch mit 90°-Senkung an der Oberseite z_top."""
    h = (d_senk - d_loch) / 2
    loch = zyl_z(x, y, z_unten - 1, z_top + 1, d_loch)
    kegel = m3d.Manifold.cylinder(h + 0.01, d_loch / 2, d_senk / 2 + 0.01, SEG).translate([x, y, z_top - h])
    return loch + kegel


def senk_unten(x, y, z_bot, d_loch, d_senk, z_oben):
    h = (d_senk - d_loch) / 2
    loch = zyl_z(x, y, z_bot - 1, z_oben + 1, d_loch)
    kegel = m3d.Manifold.cylinder(h + 0.01, d_senk / 2 + 0.01, d_loch / 2, SEG).translate([x, y, z_bot - 0.01])
    return loch + kegel


def senk_y(x, z, y_aussen, d_loch, d_senk, y_innen):
    """Loch in Y-Richtung, Senkung an der Rückseite y_aussen (Kopf hinten)."""
    h = (d_senk - d_loch) / 2
    loch = m3d.Manifold.cylinder(y_aussen - y_innen + 2, d_loch / 2, d_loch / 2, SEG)
    loch = loch.rotate([-90, 0, 0]).translate([x, y_innen - 1, z])
    kegel = m3d.Manifold.cylinder(h + 0.01, d_loch / 2, d_senk / 2 + 0.01, SEG)
    kegel = kegel.rotate([-90, 0, 0]).translate([x, y_aussen - h, z])
    return loch + kegel


def halter_rechts():
    """Rechter Halter (x > 0). Der linke entsteht gespiegelt plus Extras."""
    return halter(+1)


def halter(s):
    xa, xi = 256.0, X_INNEN          # außen / innen (Betrag)
    def bx(a, b, *r):                 # Box mit Beträgen in x
        lo, hi = sorted((s * a, s * b))
        return box(lo, hi, *r)

    k = bx(xi, xa, Y_WAGEN_FREI, Y_B, Z0, ZP)                         # Grundplatte
    k += bx(X_WAGEN_FREI, xa, Y_F, Y_WAGEN_FREI, Z0, ZP)              # vorn nur außerhalb des X-Wagens
    k += bx(X_WAGEN_FREI, xa, Y_F, PY0 - SPIEL, ZP, LIPPE_Z)          # Lippe vorn, nur außen
    w0 = 232.0 if s > 0 else 212.0
    k += bx(w0, xa, PY1 + SPIEL, PY1 + WAND_T, ZP, WAND_TOP)          # Rückwand

    loecher = []
    for x in WAGEN_X:
        for y in WAGEN_Y:
            if y < 230 and x < X_WAGEN_FREI:
                continue            # Kopf läge im Fahrweg des X-Wagens
            loecher.append(senk_oben(s * x, y, ZP, M3_D, M3_SENK_D, Z0))
            loecher.append(zyl_z(s * x, y, ZP - 0.01, P_TOP + 5, M3_FREI_D))
    for x in UNTEN_X:
        loecher.append(senk_unten(s * x, 230.0, Z0, M5_D, M5_SENK_D, ZP))
    wand_x = (241.0,) if s > 0 else (240.0, 220.0)
    for x in wand_x:
        loecher.append(senk_y(s * x, ZP + 10.0, PY1 + WAND_T, M5_D, M5_SENK_D, PY1))
    return k, loecher


def halter_links():
    k, loecher = halter(-1)
    # Stirnwand als Anschlag für das Profilende (x = -250)
    k += box(-256.0, -250.0, 216.0, PY1 + WAND_T, ZP, WAND_TOP)
    # Arm für das bewegte Ende der Y-Kette (wie bisher)
    k += box(-282.0, -255.0, 240.5, Y_B, Z0, Z0 + 6.0)
    for y in (243.5, 249.5):
        loecher.append(zyl_z(-274.5, y, Z0 - 1, Z0 + 7, M3_D))
    # Endschalter-Konsole (bisher Endschalterhalter X, jetzt 1 mm höher)
    ks0, ks1 = 37.5 + 1.0, 41.0 + 1.0
    # Seit 2026-12-20 abends 10 mm weiter rechts (x -253…-243): vorher fuhr der
    # Stiftschlitten gegen den Y-Wagen, bevor der Schalter auslöste. Oben nur
    # bis y 211,5, weil rechts von x -250 ab y 212 die X-Schiene (z >= 42) liegt.
    k += box(-253.0, -243.0, SW_Y - 10.0, SW_Y + 10.0, ks0, ks1)
    k += box(-253.0, -243.0, SW_Y - 10.0, 218.0, Z0, ks0)              # Fuß bis aufs Druckbett
    # Seit 2026-12-20 zwei Stifte statt 2 x M2: der Schalter wird aufgeschoben.
    # Kontaktseite außen (x -253), Hebel zum Schlitten (x -243…-240).
    stifte = endschalter_stifte(-253.0 + SW_LOCH_RAND, SW_Y, ks1)
    return k, loecher, stifte


def endschalter_stifte(x, y_mitte, z_top):
    """Zwei glatte Stifte (Achse z) im Lochabstand des Schalters, Achse in y."""
    h, f = SW_STIFT_H, SW_STIFT_FASE
    r = SW_STIFT_D / 2
    st = None
    for dy in (-SW_LOCH_ABSTAND / 2, SW_LOCH_ABSTAND / 2):
        p = m3d.Manifold.cylinder(h - f, r, r, SEG).translate([x, y_mitte + dy, z_top - 0.01])
        p += m3d.Manifold.cylinder(f + 0.01, r, r - f, SEG).translate([x, y_mitte + dy, z_top + h - f - 0.02])
        st = p if st is None else st + p
    return st


def bauen(k, loecher, dazu=None):
    for l in loecher:
        k -= l
    if dazu is not None:
        k += dazu
    return k


def speichern(m, pfad):
    mesh = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))
    assert t.is_watertight
    t.export(pfad)
    print(pfad, np.round(t.bounds, 2).tolist(), round(t.volume / 1000, 1), 'cm3')


if __name__ == '__main__':
    links = bauen(*halter_links())
    rechts = bauen(*halter(+1))
    speichern(links, sys.argv[1])
    speichern(rechts, sys.argv[2])
