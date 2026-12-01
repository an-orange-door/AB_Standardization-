import json, warnings
warnings.filterwarnings("ignore")
import fitz
src = open("U:/AB_Standardization/phase_b3/draw_preview.py", encoding="utf-8").read().split("W, H = 1500, 2050")[0].replace('data = json.load(open(D + "preview_geo.json"))', 'data = {}')
ns = {}; exec(src, ns)
ns["COL"].update({"ValveBody": (0.78, 0.13, 0.10), "ValveStem": (0.62, 0.60, 0.55), "ValveHandwheel": (0.16, 0.16, 0.17), "ValveBolts": (0.50, 0.50, 0.52)})
G = json.load(open("U:/AB_Standardization/valve_tool/gate_valve_draft_geo.json"))
doc = fitz.open(); page = doc.new_page(width=1500, height=1180)
page.insert_text(fitz.Point(16, 24), "Gate valve, FIRST DRAFT (OS&Y, flanged) -- sizes from the catalog; body, chest, bonnet, yoke and wheel proportions are ratios to tune", fontsize=12)
cells = [("6 in closed", 30, 14, "6 in, closed: side and above"), ("6 in closed", 0, 0, "6 in, closed: side elevation (pipe runs left to right)"),
         ("6 in closed", 90, 0, "6 in, closed: end elevation (looking along the pipe)"), ("6 in open", 30, 14, "6 in, OPEN: the stem rises by the catalog travel"),
         ("4 in closed", 30, 14, "4 in, closed"), ("10 in closed", 30, 14, "10 in, closed (12 flange bolts)")]
for k, (key, th, ph, lab) in enumerate(cells):
    r = fitz.Rect(10 + (k % 3) * 496, 40 + (k // 3) * 568, 500 + (k % 3) * 496, 600 + (k // 3) * 568)
    page.insert_text(fitz.Point(r.x0 + 6, r.y0 + 12), lab, fontsize=10)
    ns["draw"](page, fitz.Rect(r.x0, r.y0 + 16, r.x1, r.y1), G[key], th, ph)
page.get_pixmap(dpi=96).save("U:/AB_Standardization/valve_tool/gate_valve_draft.png"); print("ok")
