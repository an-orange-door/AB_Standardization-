"""draw_sheet.py -- draw outline_classify_sheet.json to outline_classify_sheet.png (PyMuPDF)."""
import json, math, warnings
warnings.filterwarnings("ignore")
import fitz
D = "U:/AB_Standardization/phase_a/"
data = json.load(open(D + "outline_classify_sheet.json"))
cell, pad, cols = 300, 34, 4
rows = (len(data) + cols - 1) // cols
doc = fitz.open(); page = doc.new_page(width=cols * cell, height=rows * cell + 30)
page.insert_text(fitz.Point(10, 18), "AB::OutlineClassify::1.0 -- edge numbers (blue), outward normals (green ticks), "
                 "corners: black convex / red REFLEX, start corner ringed. Holes dashed. Oriented like Houdini Top view (+X right, +Z down).", fontsize=9)
for k, (name, r) in enumerate(data.items()):
    ox, oy = (k % cols) * cell, (k // cols) * cell + 24
    xs = [p for e in r["edges"] for p in (e["a"][0], e["b"][0])]; zs = [p for e in r["edges"] for p in (e["a"][1], e["b"][1])]
    mnx, mxx, mnz, mxz = min(xs), max(xs), min(zs), max(zs)
    sc = (cell - 2 * pad) / max(mxx - mnx, mxz - mnz)
    T = lambda p: fitz.Point(ox + pad + (p[0] - mnx) * sc, oy + pad + 14 + (p[1] - mnz) * sc)   # +Z DOWN, as in Houdini's Top view
    page.insert_text(fitz.Point(ox + 8, oy + 14), f"{name}   area {r['area']:.1f}", fontsize=10)
    for e in r["edges"]:
        a, b = T(e["a"]), T(e["b"])
        page.draw_line(a, b, color=(0.2, 0.45, 1), width=1.6, dashes="[4 3] 0" if e["hole"] else None)
        m = fitz.Point((a.x + b.x) / 2, (a.y + b.y) / 2)
        page.draw_line(m, fitz.Point(m.x + e["out"][0] * 10, m.y + e["out"][1] * 10), color=(0, 0.6, 0.2), width=1.2)
        lab = f"{e['i']}" + (f" {e['role']}" if e["role"] not in ("Exterior",) else "")
        page.insert_text(fitz.Point(m.x - e["out"][0] * 14 - 4, m.y - e["out"][1] * 14 + 3), lab, fontsize=7, color=(0.2, 0.45, 1))
    for c in r["corners"]:
        p = T(c["p"])
        col = (0.85, 0, 0) if c["cvx"] == -1 else (0, 0, 0)
        page.draw_circle(p, 2.4, color=col, fill=col)
        if c["i"] == 1:
            page.draw_circle(p, 5.5, color=(0.9, 0.5, 0), width=1.2)
page.get_pixmap(dpi=110).save(D + "outline_classify_sheet.png")
print("ok")
