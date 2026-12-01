"""draw_roof_demo.py -- one picture explaining AB Roof and AB Roof Regions, from roof_demo_geo.json (no Houdini)."""
import json, math, warnings
warnings.filterwarnings("ignore")
import fitz
D = "U:/AB_Standardization/phase_b/"
G = json.load(open(D + "roof_demo_geo.json"))
ZONE = {"Roof": (0.55, 0.57, 0.60), "Parapet": (0.86, 0.83, 0.76), "Walls": (0.80, 0.78, 0.73)}
EDGE = {"Parapet": (0.93, 0.42, 0.05), "Perimeter": (0.93, 0.42, 0.05), "Abutment": (0.10, 0.45, 1.0), "Eave": (0.15, 0.65, 0.25),
        "Open": (0.15, 0.65, 0.25), "PartyWall": (0.6, 0.2, 0.7), "": (0.3, 0.3, 0.3)}
def view(th, ph):
    th, ph = math.radians(th), math.radians(ph)
    c = (math.sin(th) * math.cos(ph), math.sin(ph), math.cos(th) * math.cos(ph))
    return c, (math.cos(th), 0.0, -math.sin(th)), (-math.sin(th) * math.sin(ph), math.cos(ph), -math.cos(th) * math.sin(ph))
def panel(page, rect, layers, th=35, ph=28, title="", sub=""):
    """layers: list of (geo, mode) with mode 'faces' | 'lines' | 'outline'"""
    c, r, u = view(th, ph)
    allp = [p for geo, _ in layers for p in geo["P"]]
    S = lambda p: (p[0] * r[0] + p[2] * r[2], p[0] * u[0] + p[1] * u[1] + p[2] * u[2])
    xs, ys = [S(p)[0] for p in allp], [S(p)[1] for p in allp]
    top = 34 if sub else 20
    sc = min((rect.width - 24) / max(max(xs) - min(xs), 1e-6), (rect.height - top - 14) / max(max(ys) - min(ys), 1e-6))
    ox = rect.x0 + (rect.width - (max(xs) - min(xs)) * sc) / 2 - min(xs) * sc
    oy = rect.y1 - 8 + min(ys) * sc
    T = lambda p: fitz.Point(ox + S(p)[0] * sc, oy - S(p)[1] * sc)
    page.draw_rect(rect, color=(0.82, 0.82, 0.82), width=0.6)
    page.insert_text(fitz.Point(rect.x0 + 6, rect.y0 + 14), title, fontsize=10.5)
    if sub: page.insert_text(fitz.Point(rect.x0 + 6, rect.y0 + 27), sub, fontsize=8.2, color=(0.3, 0.3, 0.3))
    items = []
    for geo, mode in layers:
        P = geo["P"]
        for pr in geo["prims"]:
            v = pr["v"]
            depth = sum(P[i][0] * c[0] + P[i][1] * c[1] + P[i][2] * c[2] for i in v) / len(v)
            if mode == "faces" and len(v) >= 3 and pr.get("name") in ZONE:
                a, b, d = P[v[0]], P[v[1]], P[v[2]]
                e1 = [b[k] - a[k] for k in range(3)]; e2 = [d[k] - a[k] for k in range(3)]
                n = (e2[1] * e1[2] - e2[2] * e1[1], e2[2] * e1[0] - e2[0] * e1[2], e2[0] * e1[1] - e2[1] * e1[0])
                ln = math.sqrt(sum(k * k for k in n)) or 1.0; n = [k / ln for k in n]
                if n[0] * c[0] + n[1] * c[1] + n[2] * c[2] < -0.02: continue
                shade = 0.62 + 0.38 * min(1.0, max(n[1], 0) * 0.9 + max(n[2], 0) * 0.45 + abs(n[0]) * 0.25)
                items.append((depth, "f", [P[i] for i in v], tuple(k * shade for k in ZONE[pr["name"]])))
            elif mode == "lines":
                cls = pr.get("roof_edge") or pr.get("deck_edge") or pr.get("region_edge") or ""
                if len(v) == 2: items.append((depth + 0.5, "l", [P[i] for i in v], EDGE.get(cls, EDGE[""])))
                elif len(v) > 2: items.append((depth - 0.2, "f", [P[i] for i in v], (0.80, 0.83, 0.87)))     # the deck face
            elif mode == "outline":
                items.append((depth, "o", [P[i] for i in v], (0.2, 0.2, 0.2)))
    sh = page.new_shape()
    for depth, kind, pts, col in sorted(items, key=lambda t: t[0]):
        q = [T(p) for p in pts]
        if kind == "f": sh.draw_polyline(q + [q[0]]); sh.finish(color=tuple(k * 0.7 for k in col), fill=col, width=0.25)
        elif kind == "l": sh.draw_line(q[0], q[1]); sh.finish(color=col, width=2.6)
        else: sh.draw_polyline(q + [q[0]]); sh.finish(color=col, width=1.6)
    sh.commit()
    return T
W, H = 1560, 1420
doc = fitz.open(); page = doc.new_page(width=W, height=H)
page.insert_text(fitz.Point(18, 28), "How the roof tools work  (AB Roof 1.0 and AB Roof Regions 1.0; drawn from the tools' own output in RoofTools_Demo_v001.hip)", fontsize=14)
def legend(x, y, entries):
    for i, (lab, col) in enumerate(entries):
        page.draw_line(fitz.Point(x + i * 190, y), fitz.Point(x + i * 190 + 26, y), color=col, width=3)
        page.insert_text(fitz.Point(x + i * 190 + 32, y + 3.5), lab, fontsize=8.5)
y = 44; h = 400; w = 380
page.insert_text(fitz.Point(18, y + 14), "1.  One outline  ->  AB Roof  ->  three outputs", fontsize=12)
panel(page, fitz.Rect(10, y + 22, 10 + w, y + h), [(G["1_outline"], "outline")], 0, 89.9, "IN: a closed outline", "at the height of the roof (an L, 40 x 30 m, at 24 m)")
panel(page, fitz.Rect(20 + w, y + 22, 20 + 2 * w, y + h), [(G["1_surfaces"], "faces")], 35, 32, "OUTPUT 1: Roof Surfaces", "deck = zone Roof, parapet = zone Parapet (render this)")
panel(page, fitz.Rect(30 + 2 * w, y + 22, 30 + 3 * w, y + h), [(G["1_edges"], "lines")], 0, 89.9, "OUTPUT 2: Roof Edges", "one line per edge, with its class (for trim tools)")
panel(page, fitz.Rect(40 + 3 * w, y + 22, 40 + 4 * w, y + h), [(G["1_decks"], "lines")], 0, 89.9, "OUTPUT 3: Roof Decks", "the walkable deck and its boundary (for dressing)")
y += h + 14
page.insert_text(fitz.Point(18, y + 14), "2.  Parapet Edges = Street Edges Only  (AB Outline Classify marks the +Z edge as Street)", fontsize=12)
panel(page, fitz.Rect(10, y + 22, 10 + 2 * w + 10, y + h), [(G["2_surfaces"], "faces")], 30, 30, "Roof Surfaces", "a parapet on the street side only, with square ends; the deck shrinks only there")
panel(page, fitz.Rect(30 + 2 * w, y + 22, 40 + 4 * w, y + h), [(G["2_decks"], "lines")], 0, 89.9, "Roof Decks, plan", "orange = parapet, green = open edge (a dressing tool would put a guard rail here)")
y += h + 14
page.insert_text(fitz.Point(18, y + 14), "3.  A stack of tiers  ->  AB Roof Regions  ->  AB Roof", fontsize=12)
T = panel(page, fitz.Rect(10, y + 22, 10 + w, y + h + 40), [(G["3_tiers"], "outline")], 0, 89.9, "IN: one rectangle per tier", "each with a tier number and the height of its roof")
for pr in G["3_tiers"]["prims"]:
    P = [G["3_tiers"]["P"][i] for i in pr["v"]]
    q = T([min(p[0] for p in P) + 0.8, 0, max(p[2] for p in P) - 1.2])
    page.insert_text(q, f"tier {pr['tier']}", fontsize=8.5, color=(0.2, 0.2, 0.6))
panel(page, fitz.Rect(20 + w, y + 22, 30 + 2 * w + w // 2, y + h + 40), [(G["3_walls"], "faces"), (G["3_regions"], "lines")], 38, 26,
      "AB Roof Regions: what is open to the sky", "orange = Perimeter (edge of the building), blue = Abutment (against the wall above); walls shown for context")
panel(page, fitz.Rect(40 + 2 * w + w // 2, y + 22, 40 + 4 * w, y + h + 40), [(G["3_walls"], "faces"), (G["3_surfaces"], "faces")], 38, 26,
      "AB Roof on those regions", "top roof and both terraces: parapets on open edges, none against a wall above")
legend(24, H - 16, [("Parapet / Perimeter", EDGE["Parapet"]), ("Abutment (wall above)", EDGE["Abutment"]), ("Eave / Open (no parapet)", EDGE["Eave"])])
page.get_pixmap(dpi=100).save(D + "roof_tools_explained.png"); print("ok")
