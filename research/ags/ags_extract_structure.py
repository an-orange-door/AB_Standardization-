"""ags_extract_structure.py -- structure of Architectural Graphic Standards, Student Edition (12th ed.), for the map pass.

    python ags_extract_structure.py

Writes ags_structure.json: per PDF page -> printed page number, running head, headings (by font size), figure/table
captions, text length, count of vector drawing items, count of images. No page content is copied beyond headings and
caption titles; this file is a working index, not for publication.
"""
import fitz, json, re, glob, sys
sys.stdout.reconfigure(encoding="utf-8")
f = glob.glob("U:/Research/GraphicStandards/*.pdf")[0]
d = fitz.open(f)
out = {"toc": d.get_toc(), "pages": []}
for i in range(d.page_count):
    pg = d[i]
    spans = []
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            txt = " ".join(s["text"] for s in l["spans"]).strip()
            if not txt: continue
            size = max(s["size"] for s in l["spans"]); bold = any("Bold" in s["font"] or "Black" in s["font"] for s in l["spans"])
            spans.append((round(size, 1), bold, txt, round(l["bbox"][1])))
    sizes = sorted({s[0] for s in spans}, reverse=True)
    body = max(set(s[0] for s in spans), key=lambda z: sum(len(t[2]) for t in spans if t[0] == z)) if spans else 0
    heads = [(s[0], s[2]) for s in spans if s[0] > body + 0.9 and len(s[2]) < 90 and re.search(r"[A-Za-z]{3}", s[2])]
    caps = [s[2] for s in spans if re.match(r"^(\d{1,2}\.\d{1,3}[a-z]?\b|TABLE\s|Table\s|FIGURE\s|Figure\s)", s[2]) and len(s[2]) < 140]
    upper = [s[2] for s in spans if s[2].isupper() and 4 < len(s[2]) < 70 and re.search(r"[A-Z]{4}", s[2])]
    try: nd = len(pg.get_drawings())
    except Exception: nd = -1
    out["pages"].append({"pdf": i + 1, "label": pg.get_label() if hasattr(pg, "get_label") else "", "body": body, "heads": heads[:14],
                         "caps": caps[:40], "upper": upper[:40], "chars": sum(len(s[2]) for s in spans), "draw": nd, "img": len(pg.get_images())})
    if i % 100 == 0: print("page", i + 1); sys.stdout.flush()
json.dump(out, open("ags_structure.json", "w", encoding="utf-8"), ensure_ascii=False)
print("done", len(out["pages"]))
