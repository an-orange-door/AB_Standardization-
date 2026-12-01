"""draw_preview.py -- painter's-algorithm picture of the buildings exported by export_preview.py (no Houdini)."""
import json, math, warnings
warnings.filterwarnings("ignore")
import fitz
D = "U:/AB_Standardization/phase_b3/"
data = json.load(open(D + "preview_geo.json"))
COL = {"Walls": (0.80, 0.77, 0.70), "Corners": (0.70, 0.67, 0.61), "BuildingTrim": (0.92, 0.90, 0.84), "TF_Cornice": (0.92, 0.90, 0.84),
       "RoofPlane": (0.42, 0.44, 0.47), "RoofParapet": (0.63, 0.62, 0.59), "WindowGlass": (0.30, 0.46, 0.68), "WinCasement": (0.28, 0.28, 0.30),
       "DoorGlass": (0.25, 0.40, 0.60), "GF_SolidBays": (0.74, 0.71, 0.65)}
TITLES = {"A_three_tiers_centre": "Three tiers, 5 m setbacks all round, Centre alignment",
          "B_front_setback_only": "Three tiers, 8 m setbacks on the street front only (flush sides and back)",
          "C_one_block_as_3_6": "Tiers = 1: one block, identical to 3.6 (same 14 mid floors)"}
def view(th, ph):
    th, ph = math.radians(th), math.radians(ph)
    c = (math.sin(th) * math.cos(ph), math.sin(ph), math.cos(th) * math.cos(ph))
    r = (math.cos(th), 0.0, -math.sin(th))
    u = (-math.sin(th) * math.sin(ph), math.cos(ph), -math.cos(th) * math.sin(ph))
    return c, r, u
LIGHT = (0.35, 0.80, 0.50)
def draw(page, rectf, geo, th, ph):
    c, r, u = view(th, ph)
    P = geo["P"]
    S = [(p[0] * r[0] + p[2] * r[2], p[0] * u[0] + p[1] * u[1] + p[2] * u[2], p[0] * c[0] + p[1] * c[1] + p[2] * c[2]) for p in P]
    xs, ys = [s[0] for s in S], [s[1] for s in S]
    sc = min((rectf.width - 20) / (max(xs) - min(xs)), (rectf.height - 20) / (max(ys) - min(ys)))
    ox = rectf.x0 + (rectf.width - (max(xs) - min(xs)) * sc) / 2 - min(xs) * sc
    oy = rectf.y1 - 10 + min(ys) * sc
    items = []
    for poly in geo["polys"]:
        idx = poly[1:]
        if len(idx) < 3: continue
        a, b, d = P[idx[0]], P[idx[1]], P[idx[2]]
        e1 = (b[0] - a[0], b[1] - a[1], b[2] - a[2]); e2 = (d[0] - a[0], d[1] - a[1], d[2] - a[2])
        n = (e2[1] * e1[2] - e2[2] * e1[1], e2[2] * e1[0] - e2[0] * e1[2], e2[0] * e1[1] - e2[1] * e1[0])     # Houdini: cross(p2-p0, p1-p0)
        ln = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2) or 1.0
        n = (n[0] / ln, n[1] / ln, n[2] / ln)
        facing = n[0] * c[0] + n[1] * c[1] + n[2] * c[2]
        if facing < -0.05 and poly[0] not in ("WindowGlass", "DoorGlass"): continue          # back faces
        shade = 0.55 + 0.45 * max(0.0, abs(n[0] * LIGHT[0]) * 0.6 + max(n[1], 0) * LIGHT[1] + max(n[2], 0) * LIGHT[2] + max(n[0], 0) * 0.25)
        depth = sum(S[i][2] for i in idx) / len(idx)
        items.append((depth, poly[0], idx, min(shade, 1.0)))
    items.sort(key=lambda t: t[0])
    sh = page.new_shape()
    for depth, zone, idx, shade in items:
        col = tuple(min(1.0, k * shade) for k in COL[zone])
        pts = [fitz.Point(ox + S[i][0] * sc, oy - S[i][1] * sc) for i in idx]
        sh.draw_polyline(pts + [pts[0]])
        sh.finish(color=tuple(k * 0.75 for k in col), fill=col, width=0.05)
    sh.commit()
W, H = 1500, 2050
doc = fitz.open(); page = doc.new_page(width=W, height=H)
page.insert_text(fitz.Point(20, 30), "AB::DowntownBuilding::3.7 -- tiers (headless build, 54 x 64 m footprint, drawn from the tool's own polygons; doors and window frames omitted)", fontsize=13)
for row, name in enumerate(data):
    y0 = 50 + row * 665
    page.insert_text(fitz.Point(20, y0 + 16), TITLES[name], fontsize=13)
    draw(page, fitz.Rect(10, y0 + 22, 760, y0 + 655), data[name], 38, 22)       # from the front right, above
    draw(page, fitz.Rect(770, y0 + 22, 1490, y0 + 655), data[name], 0, 0)       # front elevation (+Z)
page.get_pixmap(dpi=96).save(D + "preview_tiers.png"); print("ok")
