import json, warnings
warnings.filterwarnings("ignore")
import fitz
D = "U:/AB_Standardization/phase_a/"
data = json.load(open(D + "fp11_sheet.json"))
cell, pad, cols = 250, 30, 4
rows = (len(data) + cols - 1) // cols
doc = fitz.open(); page = doc.new_page(width=cols * cell, height=rows * cell + 30)
page.insert_text(fitz.Point(10, 18), "AB::BuildingFootprintGenerator::1.1 at defaults (100 x 100, corner 4) -- walls blue, "
                 "corners orange, courtyard dashed; Houdini Top view (+X right, +Z down = front)", fontsize=9)
for k, (lab, prims) in enumerate(data.items()):
    ox, oy = (k % cols) * cell, (k // cols) * cell + 24
    xs = [p[0] for pr in prims for p in pr["pts"]]; zs = [p[1] for pr in prims for p in pr["pts"]]
    mnx, mnz = min(xs), min(zs); sc = (cell - 2 * pad) / max(max(xs) - mnx, max(zs) - mnz)
    T = lambda p: fitz.Point(ox + pad + (p[0] - mnx) * sc, oy + pad + 12 + (p[1] - mnz) * sc)
    page.insert_text(fitz.Point(ox + 8, oy + 14), lab, fontsize=10)
    for pr in prims:
        col = (1, 0.45, 0.05) if pr["el"] == "corner" else (0.2, 0.45, 1)
        page.draw_polyline([T(p) for p in pr["pts"]], color=col, width=2.4 if pr["el"] == "corner" else 1.3,
                           dashes="[4 3] 0" if pr["hole"] else None)
        if pr["el"] == "wall" and len(prims) <= 40:
            m = T([(pr["pts"][0][0] + pr["pts"][-1][0]) / 2, (pr["pts"][0][1] + pr["pts"][-1][1]) / 2])
            page.insert_text(fitz.Point(m.x + 2, m.y - 2), pr["name"].replace("Court1_", "C1 ").replace("Wall_", "W"), fontsize=6, color=col)
page.get_pixmap(dpi=110).save(D + "fp11_sheet.png"); print("ok")
