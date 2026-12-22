"""Corner caps: two-post top support for the four corner roller axles.

Replaces corner-bridge-left/-right at the rear and adds a cap at the front.
Model coordinates as in cad/desk-pen-plotter.sc, corner rollers raised by 1 mm
(ADR 0029): 2.0 mm stepped washer below the roller, 1.5 mm above it.

Usage: python3 corner-caps.py [output directory]
"""
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh

HOLE = 5.5      # M5 axle
HEAD = 9.5      # DIN 912 M5 head, Ø 8.5
INSERT = 4.0    # M3 threaded insert, as in the old corner bridges
INSERT_L = 7.0
ROLLER_R = 10.5  # roller flange Ø 18 plus 1.5 mm clearance
ROLLER_W = 9.0  # roller width over the inner rings: MEASURE before printing
TOP = 93.0
SEAT = 90.0     # underside of the screw head, same screws as the old bridges


def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cyl(x, y, d, z0, z1):
    return mf.Manifold.cylinder(z1 - z0, d / 2, d / 2, 96).translate((x, y, z0))


def rear_right():
    """Roller A at (255.6, 488), z 64.5...73.5. Belt B passes above it at x = 262."""
    ax, ay, floor = 255.6, 488.0, 61.0
    under = 66.0 + ROLLER_W                             # roller top + 1.5 mm washer
    inner = box(234, 259.6, 464, 492, floor, under) - cyl(ax, ay, 2 * ROLLER_R, floor, under)
    boss = box(234, 259.6, 464, 496, under, 85)    # stays inside belt B
    outer = box(267, 281, 464, 500, floor, 85)
    plate = box(234, 281, 464, 500, 85, TOP) - box(230, 267, 496, 501, 85, TOP)
    s = inner + (boss) + (outer) + (plate)
    s = s - cyl(ax, ay, HOLE, floor, TOP) - cyl(ax, ay, HEAD, SEAT, TOP)
    for x, y in ((274, 476), (243, 472)):          # existing hole, new hole
        s = s - cyl(x, y, INSERT, floor, floor + INSERT_L)
    return s


def rear_left():
    """Roller B at (-255.6, 512), z 75.5...84.5. Pulley A and belt A in front of it."""
    ax, ay, floor = -255.6, 512.0, 56.0
    under = 77.0 + ROLLER_W
    inner = box(-244.6, -231, 497, 516.5, floor, under)
    outer = box(-281, -267, 500, 521, floor, under)
    plate = box(-281, -231, 500, 521, under, TOP) + box(-262, -231, 497, 500, under, TOP)
    s = inner + (outer) + (plate)
    s = s - cyl(ax, ay, HOLE, floor, TOP) - cyl(ax, ay, HEAD, SEAT, TOP)
    for x, y in ((-274, 514), (-238, 512.8)):
        s = s - cyl(x, y, INSERT, floor, floor + INSERT_L)
    return s


def front(block_top, sign):
    """Hood over the idler block, open towards +y where the belt leaves.

    Post on the block, skirt in front of and beside it. Held by the axle screw
    (M5 x 25); the skirt takes the belt pull. Ø 6 hole: 4 mm hex key for the
    block screw, so the belt can be tensioned with the cap in place.
    """
    ax, ay, t = 255.6, 10.0, block_top
    under, top, seat = t + 3.5 + ROLLER_W, t + 21.5, t + 18.0
    s = box(230, 245.4, 0, 20, t, under)                       # post on the block
    s = s + box(230, 270, -5, -0.2, t - 8, under)         # front skirt
    s = s + box(264.2, 270, -5, 20, t - 8, t)             # side skirt
    s = s + box(266, 270, -5, 20, t, under)               # side wall, clear of the roller
    s = s + box(230, 270, -5, 20, under, top)
    s = s + box(230, 245.4, -0.2, 0, t, under)
    s = s - cyl(ax, ay, HOLE, t, top) - cyl(ax, ay, HEAD, seat, top)
    s = s - cyl(240, 10, 6.0, t, top)
    return s if sign > 0 else s.mirror((1, 0, 0))


PARTS = {
    "corner-cap-rear-right": rear_right,
    "corner-cap-rear-left": rear_left,
    "corner-cap-front-right": lambda: front(62.5, +1),
    "corner-cap-front-left": lambda: front(73.5, -1),
}

if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "print")
    out.mkdir(parents=True, exist_ok=True)
    for name, build in PARTS.items():
        solid = build()
        assert len(solid.decompose()) == 1, name
        m = solid.to_mesh()
        mesh = trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts))
        assert mesh.is_watertight, name
        mesh.export(out / f"{name}.stl")
        print(name, round(mesh.volume / 1000, 1), "cm3")
