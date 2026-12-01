import json, warnings
warnings.filterwarnings("ignore")
import fitz
D = "U:/AB_Standardization/phase_b/"
d = json.load(open(D + "regions_sheet.json"))
W, pad = 620, 40
doc = fitz.open(); page = doc.new_page(width=W, height=470)
page.insert_text(fitz.Point(10, 18), "AB::RoofRegions::1.0 -> AB::Roof::1.0, three tiers: podium 30 x 20 (roof at 10 m), setback 22 x 16 flush at the rear (40 m), "
                 "tower 10 x 8 (80 m)", fontsize=8)
page.insert_text(fitz.Point(10, 30), "Top view, +Z down = front. Decks grey (darker = higher), parapets orange (0.3 m, to scale). No parapet against a wall above.", fontsize=8)
sc = (W - 2 * pad) / 30.0
Tm = lambda p: fitz.Point(pad + p[0] * sc, 50 + p[1] * sc)
for poly in sorted(d["deck"], key=lambda q: q[-1]):
    g = 0.88 - 0.14 * poly[-1]
    page.draw_polyline([Tm(p) for p in poly[:-1]] + [Tm(poly[0])], color=(0.3, 0.3, 0.3), fill=(g, g + 0.02, g + 0.04), width=0.5)
for poly in d["top"]:
    page.draw_polyline([Tm(p) for p in poly] + [Tm(poly[0])], color=(0.91, 0.40, 0.07), fill=(0.91, 0.40, 0.07), width=0.4)
page.get_pixmap(dpi=120).save(D + "regions_sheet.png"); print("ok")
