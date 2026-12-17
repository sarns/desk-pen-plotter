"""Render docs/images/pen-carriage-split.png from print/pen-carriage.stl, pen-module.stl, pen-holder.stl.
Orthographic, flat shaded, z-buffer, dark feature edges. Usage: python3 cad/render-pen-carriage-split.py . docs/images/pen-carriage-split.png"""
import sys, numpy as np, trimesh
from PIL import Image, ImageDraw, ImageFont
R = sys.argv[1]; OUT = sys.argv[2]
SS = 2; W, H = 1860, 680; BG = np.array([244, 244, 244], float)
COL = {'pen-carriage': (205, 112, 45), 'pen-module': (62, 128, 84), 'pen-holder': (52, 96, 190)}
def load(n, off=(0, 0, 0)):
    t = trimesh.load(f'{R}/print/{n}.stl'); t.apply_translation(off); return n, t
def basis(az, el):
    a, e = np.radians(az), np.radians(el)
    d = np.array([np.cos(e) * np.sin(a), -np.cos(e) * np.cos(a), np.sin(e)])
    right = np.cross([0, 0, 1], d); right /= np.linalg.norm(right)
    return d, right, np.cross(d, right)
def panel(rgb, zb, meshes, az, el, x0, x1, scale):
    d, right, up = basis(az, el)
    light = 0.6 * d + 0.4 * np.array([-0.4, -0.3, 1.0]); light /= np.linalg.norm(light)
    allv = np.vstack([t.vertices for _, t in meshes]); c = (allv.min(0) + allv.max(0)) / 2
    cx, cy = (x0 + x1) / 2 * SS, (H / 2 + 22) * SS
    def proj(v):
        v = v - c
        return np.stack([cx + (v @ right) * scale * SS, cy - (v @ up) * scale * SS, v @ d], -1)
    edges = []
    for n, t in meshes:
        P = proj(t.vertices); tri = P[t.faces]; nrm = t.face_normals
        sh = 0.42 + 0.58 * np.clip(nrm @ light, 0, 1)
        col = np.array(COL[n], float)
        for i in np.nonzero(nrm @ d > 1e-9)[0]:
            p = tri[i]
            xmin, xmax = int(max(np.floor(p[:, 0].min()), x0 * SS)), int(min(np.ceil(p[:, 0].max()), x1 * SS - 1))
            ymin, ymax = int(max(np.floor(p[:, 1].min()), 0)), int(min(np.ceil(p[:, 1].max()), H * SS - 1))
            if xmax < xmin or ymax < ymin: continue
            xs, ys = np.meshgrid(np.arange(xmin, xmax + 1) + 0.5, np.arange(ymin, ymax + 1) + 0.5)
            (ax, ay, az_), (bx, by, bz), (qx, qy, qz) = p
            den = (by - qy) * (ax - qx) + (qx - bx) * (ay - qy)
            if abs(den) < 1e-12: continue
            l1 = ((by - qy) * (xs - qx) + (qx - bx) * (ys - qy)) / den
            l2 = ((qy - ay) * (xs - qx) + (ax - qx) * (ys - qy)) / den
            l3 = 1 - l1 - l2
            m = (l1 >= -1e-6) & (l2 >= -1e-6) & (l3 >= -1e-6)
            if not m.any(): continue
            z = l1 * az_ + l2 * bz + l3 * qz
            sub = zb[ymin:ymax + 1, xmin:xmax + 1]
            m &= z > sub
            sub[m] = z[m]
            rgb[ymin:ymax + 1, xmin:xmax + 1][m] = col * sh[i]
        # feature edges: dihedral > 25 deg with at least one face visible, plus silhouette
        fa = t.face_adjacency; ang = t.face_adjacency_angles
        vis = nrm @ d > 1e-9
        sel = ((ang > np.radians(25)) & (vis[fa[:, 0]] | vis[fa[:, 1]])) | (vis[fa[:, 0]] != vis[fa[:, 1]])
        for e in t.face_adjacency_edges[sel]: edges.append(P[e])
    return edges
def draw_edges(rgb, zb, edges):
    for (a, b) in edges:
        n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
        t = np.linspace(0, 1, n * 2)
        pts = a[None] + (b - a)[None] * t[:, None]
        xi = pts[:, 0].astype(int); yi = pts[:, 1].astype(int)
        ok = (xi >= 0) & (yi >= 0) & (xi < rgb.shape[1]) & (yi < rgb.shape[0])
        xi, yi, zz = xi[ok], yi[ok], pts[ok, 2]
        best = np.maximum.reduce([zb[np.clip(yi + dy, 0, rgb.shape[0] - 1), np.clip(xi + dx, 0, rgb.shape[1] - 1)]
                                  for dy in (-1, 0, 1) for dx in (-1, 0, 1)])
        v = zz >= best - 0.15
        rgb[yi[v], xi[v]] = rgb[yi[v], xi[v]] * 0.35
rgb = np.ones((H * SS, W * SS, 3)) * BG; zb = np.full((H * SS, W * SS), -1e9)
E = []
E += panel(rgb, zb, [load('pen-carriage', (0, 45, 0)), load('pen-module', (0, -10, 0)), load('pen-holder', (0, -10, 0))], -32, 24, 0, 620, 4.7)
E += panel(rgb, zb, [load('pen-carriage'), load('pen-module'), load('pen-holder')], -32, 24, 620, 1240, 4.7)
E += panel(rgb, zb, [load('pen-carriage')], 148, 24, 1240, 1860, 4.7)
draw_edges(rgb, zb, E)
img = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
dr = ImageDraw.Draw(img); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 21)
for x, s in [(15, 'Explosion: Basis + Stiftmodul + Halter'), (635, 'Zusammengebaut'), (1255, 'Basisschlitten allein (von hinten)')]:
    dr.text((x, 20), s, font=f, fill=(30, 30, 30))
img.save(OUT)
