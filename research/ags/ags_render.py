"""ags_render.py -- render pages of the Graphic Standards PDF for reading. Working images only: never commit or publish.

    python ags_render.py sheets              all content pages (pdf 20-663) as 2 x 2 contact sheets -> _sheets/
    python ags_render.py page 324 [dpi]      one page at reading resolution -> _pages/p324.png
"""
import fitz, glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
d = fitz.open(glob.glob("U:/Research/GraphicStandards/*.pdf")[0])
def sheet(first, dpi=84):
    pages = [p for p in range(first, first + 4) if p <= 663]
    pix = [d[p - 1].get_pixmap(dpi=dpi) for p in pages]
    w, h = max(x.width for x in pix), max(x.height for x in pix)
    out = fitz.open(); pg = out.new_page(width=2 * w + 30, height=2 * h + 50)
    for k, (p, x) in enumerate(zip(pages, pix)):
        ox, oy = 10 + (k % 2) * (w + 10), 26 + (k // 2) * (h + 24)
        pg.insert_image(fitz.Rect(ox, oy, ox + x.width, oy + x.height), pixmap=x)
        pg.insert_text(fitz.Point(ox, oy - 5), f"pdf page {p}   (printed page {p - 19})", fontsize=12, color=(0.8, 0, 0))
    os.makedirs(os.path.join(HERE, "_sheets"), exist_ok=True)
    name = os.path.join(HERE, "_sheets", f"sheet_{pages[0]:03d}_{pages[-1]:03d}.png")
    pg.get_pixmap(dpi=72).save(name); return name
if sys.argv[1] == "sheets":
    first = int(sys.argv[2]) if len(sys.argv) > 2 else 20; last = int(sys.argv[3]) if len(sys.argv) > 3 else 663
    for f in range(first, last + 1, 4): print(sheet(f)); sys.stdout.flush()
elif sys.argv[1] == "page":
    p = int(sys.argv[2]); dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 110
    os.makedirs(os.path.join(HERE, "_pages"), exist_ok=True)
    name = os.path.join(HERE, "_pages", f"p{p:03d}.png"); d[p - 1].get_pixmap(dpi=dpi).save(name); print(name)
