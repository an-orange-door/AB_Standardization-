import json, warnings
warnings.filterwarnings("ignore")
import fitz
D = "U:/AB_Standardization/phase_b/"
data = json.load(open(D + "roof_sheet.json"))
cell, pad, cols = 250, 30, 4
rows = (len(data) + cols - 1) // cols
doc = fitz.open(); page = doc.new_page(width=cols * cell, height=rows * cell + 30)
page.insert_text(fitz.Point(10, 18), "AB::Roof::1.0 on AB::BuildingFootprintGenerator::1.1 outlines (100 x 100; Rounded omitted, see chain log; parapet 0.3 m, line thickened "
                 "so it shows) -- deck grey, parapet orange; Top view (+X right, +Z down = front)", fontsize=8)
for k, (lab, d) in enumerate(data.items()):
    ox, oy = (k % cols) * cell, (k // cols) * cell + 24
    pts = [p for poly in d["top"] + d["deck"] for p in poly]
    mnx, mnz = min(p[0] for p in pts), min(p[1] for p in pts)
    sc = (cell - 2 * pad) / max(max(p[0] for p in pts) - mnx, max(p[1] for p in pts) - mnz)
    T = lambda p: fitz.Point(ox + pad + (p[0] - mnx) * sc, oy + pad + 12 + (p[1] - mnz) * sc)
    page.insert_text(fitz.Point(ox + 8, oy + 14), f"{lab}   deck {d['area']:.1f} m2", fontsize=9)
    for poly in d["deck"]:
        page.draw_polyline([T(p) for p in poly] + [T(poly[0])], color=(0.35, 0.35, 0.35), fill=(0.82, 0.84, 0.86), width=0.6)
    for poly in d["top"]:
        page.draw_polyline([T(p) for p in poly] + [T(poly[0])], color=(0.91, 0.40, 0.07), fill=(0.91, 0.40, 0.07), width=2.2)
page.get_pixmap(dpi=110).save(D + "roof_sheet.png"); print("ok")
