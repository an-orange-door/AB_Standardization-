import json, sys, warnings
warnings.filterwarnings("ignore")
import fitz
tag, title = sys.argv[1], sys.argv[2]
src = open("U:/AB_Standardization/phase_b3/draw_preview.py", encoding="utf-8").read().split("W, H = 1500, 2050")[0].replace('data = json.load(open(D + "preview_geo.json"))', 'data = {}')
ns = {}; exec(src, ns); ns["COL"]["DoorFrameMetal"] = (0.20, 0.20, 0.22)
geo = json.load(open(f"U:/AB_Standardization/phase_b3/preview_geo_{tag}.json"))[tag]
doc = fitz.open(); page = doc.new_page(width=1500, height=1450)
page.insert_text(fitz.Point(20, 28), title, fontsize=13)
for r, th, ph in ((fitz.Rect(10, 40, 750, 730), 30, 24), (fitz.Rect(760, 40, 1490, 730), 200, 24), (fitz.Rect(10, 740, 750, 1440), 0, 0), (fitz.Rect(760, 740, 1490, 1440), 0, 89)):
    ns["draw"](page, r, geo, th, ph)
page.get_pixmap(dpi=96).save(f"U:/AB_Standardization/phase_b3/preview_{tag}.png"); print("ok")
