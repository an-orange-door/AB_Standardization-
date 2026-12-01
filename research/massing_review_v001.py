#!/usr/bin/env python3
"""
massing_review_v001.py -- independent recomputation for massing_and_section_review_v001.md.

Reads massing_precedents_v001.json (does NOT import massing_check_v001.py) and recomputes:
  R1  data-level census from tier CONTENT (not from the declared data_level field)
  R2  setback fractions: the "two bands, nothing between 0.40 and 0.75" claim, sample size, drop-two
  R3  base : shaft : capital -- "fixed storey count, not proportion" (n, trend, drop-two)
  R4  Woolworth: equal window module + fixed corner zone reproduces BOTH tower widths
  R5  Empire State: "60 ft on all sides" vs LP-2000 "one-quarter the lot" at the 30th floor
  R6  Equitable: the "one bay = 24 ft" court width vs LP-1935 window counts
  R7  Seagram: are the blocks whole 27 ft 9 in bays (section 4.4 table says yes)
  R8  Flatiron: triangle inequality for the three published side sets
  R9  the grid invariants of check E cannot fail on pinch-free cell unions (random test)
  R10 fixed corner pieces + resample-at-max-width after a whole-bay setback (grammar v003 J1/J2)
  R11 OFFSET/TAPER on a non-convex plan: edges with a reflex end do not shrink
  R12 re-derivation of a sample of [derived] numbers
Pure standard library. Run:  python massing_review_v001.py
"""
import json, math, os, random, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "massing_precedents_v001.json")
data = json.load(open(PATH, encoding="utf-8"))

def hdr(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

def fmt(xs):
    return " ".join("%.3f" % x for x in xs)

# ---------------------------------------------------------------- R1 census
hdr("R1. Census from tier content")
def dims(t):
    if t.get("bbox_only"): return False
    if t.get("area_sf") is not None: return True
    if t.get("cells") is not None: return True
    return t.get("width") is not None and t.get("depth") is not None
def bays(t):
    return any(t.get(k) for k in ("bays_long", "bays_short", "court_width_bays", "bays"))
def level(b):
    T = b.get("tiers") or []
    if not T: return "no_tiers"
    if all(dims(t) for t in T): return "full"
    if any(dims(t) or bays(t) or t.get("width") for t in T): return "partial"
    return "floors_only"
cnt = {}
for b in data["buildings"]:
    L = level(b); cnt[L] = cnt.get(L, 0) + 1
    T = b.get("tiers") or []; nd = sum(dims(t) for t in T)
    dl = b["data_level"]
    ok = dl == L or (dl == "height_only" and L == "no_tiers")
    print("  %-20s declared %-12s content %-12s dimensioned tiers %d/%d%s"
          % (b["id"], dl, L, nd, len(T), "" if ok else "  <-- MISMATCH"))
print("  content census:", cnt)
print("  declared census:", {k: sum(1 for b in data["buildings"] if b["data_level"] == k)
                            for k in ("full", "partial", "floors_only", "height_only")})

# ---------------------------------------------------------------- R2 setbacks
hdr("R2. Setback fractions (the document D10 inputs, plus source variants)")
D10 = {"ESB": ([5, 21, 25, 30, 72, 81, 85], 86), "Chrysler": ([4, 16, 24, 27, 31, 59], 77),
       "Barclay-Vesey": ([10, 17], 32), "AmRadiator": ([4, 12, 17, 22, 23], 23),
       "Woolworth": ([30, 45, 50], 55), "Willis": ([50, 66, 90], 108), "DailyNews_S": ([7, 13, 27, 33], 36)}
allv, gap = [], []
for k, (fl, top) in D10.items():
    fr = [f / top for f in fl]; allv += fr
    g = [round(x, 3) for x in fr if 0.40 < x < 0.75]; gap += g
    print("  %-14s %s   in (0.40,0.75): %s" % (k, fmt(fr), g))
nb = sum(1 for k, (fl, top) in D10.items() if any(0.40 < f / top < 0.75 for f in fl))
print("  values: %d from %d buildings; inside the supposedly empty gap: %d values from %d buildings"
      % (len(allv), len(D10), len(gap), nb))
def med_first(d):
    return st.median(fl[0] / top for fl, top in d.values())
print("  first-setback median (document inputs): %.3f" % med_first(D10))
v = dict(D10); v["Chrysler"] = ([16, 24, 27, 31, 59], 77)
print("  ... Chrysler first setback at 16 (LP-0992: through the first setback at the sixteenth story): %.3f" % med_first(v))
v2 = dict(v); v2["AmRadiator"] = ([15, 17, 22, 23], 23)
print("  ... and American Radiator per LP-0878 (rises fifteen stories before setbacks): %.3f" % med_first(v2))
v3 = dict(v2); v3["Woolworth"] = ([30, 45, 50], 60)
print("  ... and Woolworth on the JSON own floor count (60): %.3f" % med_first(v3))
for drop in (("ESB", "Chrysler"), ("Willis", "Woolworth")):
    d = {k: x for k, x in D10.items() if k not in drop}
    g = sum(1 for fl, top in d.values() for f in fl if 0.40 < f / top < 0.75)
    print("  drop %s: median first %.3f, n=%d, values still in the gap %d" % (drop, med_first(d), len(d), g))
ny16 = {k: D10[k] for k in ("ESB", "Chrysler", "Barclay-Vesey", "AmRadiator", "DailyNews_S")}
g = sum(1 for fl, top in ny16.values() for f in fl if 0.40 < f / top < 0.75)
print("  1916-New-York buildings only (n=5): values in the gap %d" % g)

# ---------------------------------------------------------------- R3 base/shaft/capital
hdr("R3. Base : shaft : capital (document section 4.2 inputs)")
tri = {"Wainwright": (2, 7, 1), "Guaranty": (1, 11, 1), "Flatiron": (5, 12, 4), "Equitable": (6, 25, 7), "ESB": (5, 75, 6)}
H = [sum(x) for x in tri.values()]; base = [x[0] for x in tri.values()]; cap = [x[2] for x in tri.values()]
def rank(a):
    s = sorted(a); return [(s.index(x) + (len(s) - s[::-1].index(x) - 1)) / 2 + 1 for x in a]
def spearman(a, b):
    ra, rb = rank(a), rank(b); ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return num / math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
print("  n = %d; storeys %s; base storeys %s; capital storeys %s" % (len(tri), H, base, cap))
print("  Spearman(base storeys, total storeys)    = %+.2f   (a fixed count predicts ~0)" % spearman(base, H))
print("  Spearman(capital storeys, total storeys) = %+.2f" % spearman(cap, H))
print("  base fractions %s" % [round(b / h, 2) for b, h in zip(base, H)])
fr = [b / h for b, h in zip(base, H)][1:4]
print("  drop Wainwright + ESB: base fractions %s (n=3, no trend either way)" % [round(x, 2) for x in fr])

# ---------------------------------------------------------------- R4 Woolworth
hdr("R4. Woolworth (LP-1273: 84x86 -> 69x71 at the 45th; windows 2-3-2 -> 1-3-1 on all four sides)")
for a, b in ((84, 69), (86, 71)):
    w = (a - b) / 2; c2 = a - 7 * w
    print("  %d -> %d: equal window module w = %.2f ft, both corner zones together %.2f ft; %.2f + 5 x %.2f = %.2f == %d"
          % (a, b, w, c2, c2, w, c2 + 5 * w, b))
print("  => both faces are reproduced EXACTLY by equal 7.5 ft window modules + fixed corner zones,")
print("     i.e. by the existing tool mechanics (fixed corner pieces + equal modules).")
print("  the document average module 84/7 = %.1f ft folds the corner piers in; it is not a module." % (84 / 7))
print("  50th-floor step 71 -> 61 = 10 ft = %.2f modules: NOT whole (WP: octagonal above the 50th)" % (10 / 7.5))

# ---------------------------------------------------------------- R5 ESB
hdr("R5. Empire State: 60 ft deep on all sides (WP citing Reynolds) vs LP-2000 one-quarter the lot at the 30th")
for W, D in ((425, 200), (424, 187)):
    f6 = (W - 120) * (D - 120); q = W * D / 4; eq = f6 * (11 / 15) * (7 / 9)
    print("  lot %dx%d: floor-6 plate %d sf (%.2f of lot); quarter lot %.0f sf; 26-30 plate if bays equal per face %.0f sf (%.2f of lot)"
          % (W, D, f6, f6 / (W * D), q, eq, eq / (W * D)))
need = 21250 / (11 / 15 * 7 / 9)
print("  for a quarter-lot plate at the 30th, the 15x9-bay floor-6 plate must be about %.0f sf (%.2f of the lot)" % (need, need / 85000))

# ---------------------------------------------------------------- R6 Equitable
hdr("R6. Equitable court (LP-1935: each wing three bays of PAIRED windows; seventh bay has FIVE window openings)")
win = 3 * 2 + 5 + 3 * 2
print("  windows across a Broadway shaft face = %d; uniform window module -> link bay = 168 x 5/%d = %.1f ft, not 168/7 = %.1f ft"
      % (win, win, 168 * 5 / win, 168 / 7))

# ---------------------------------------------------------------- R7 Seagram
hdr("R7. Seagram blocks on the 27.75 ft column grid (section 4.4 says whole blocks on the grid)")
for n, (w, d) in {"slab": (145, 95), "bustle": (90, 85), "wings": (200, 90)}.items():
    print("  %-6s %d x %d ft = %.2f x %.2f bays" % (n, w, d, w / 27.75, d / 27.75))

# ---------------------------------------------------------------- R8 Flatiron
hdr("R8. Flatiron side sets")
sets = [("NRHP form (85/200/300)", (85, 200, 300)),
        ("WP site, citing LPC 1989 p.296 (86/197.5/214.5)", (86, 197.5, 214.5)),
        ("WP storeys above ground, Landau and Condit (87/173/190)", (87, 173, 190))]
for name, s in sets:
    a, b, c = sorted(s)
    print("  %-56s a+b-c = %+7.1f (%s); hyp from the two short sides %.1f"
          % (name, a + b - c, "OK" if a + b > c else "VIOLATES", math.hypot(a, b)))

# ---------------------------------------------------------------- R9 tautology
hdr("R9. Grid invariants on 2000 random pinch-free polyominoes (boundary trace re-implemented)")
def classify(cells):
    E = {}
    for (i, j) in cells:
        if (i, j - 1) not in cells: E[(i, j)] = (i + 1, j)
        if (i + 1, j) not in cells: E[(i + 1, j)] = (i + 1, j + 1)
        if (i, j + 1) not in cells: E[(i + 1, j + 1)] = (i, j + 1)
        if (i - 1, j) not in cells: E[(i, j + 1)] = (i, j)
    loops, seen = [], set()
    for s in E:
        if s in seen: continue
        loop, p = [], s
        while p not in seen:
            seen.add(p); loop.append(p); p = E[p]
        loops.append(loop)
    walls, cv, rf = [], 0, 0
    for loop in loops:
        n = len(loop)
        dirs = [(loop[(k + 1) % n][0] - loop[k][0], loop[(k + 1) % n][1] - loop[k][1]) for k in range(n)]
        cs = [k for k in range(n) if dirs[k - 1] != dirs[k]]
        for idx, k in enumerate(cs):
            a, b = dirs[k - 1], dirs[k]; t = a[0] * b[1] - a[1] * b[0]; cv += t > 0; rf += t < 0
            walls.append((cs[(idx + 1) % len(cs)] - k) % n or n)
    return walls, cv, rf, len(loops)
def pinch(c):
    return any(((i + 1, j + 1) in c and (i + 1, j) not in c and (i, j + 1) not in c) or
               ((i + 1, j - 1) in c and (i + 1, j) not in c and (i, j - 1) not in c) for (i, j) in c)
random.seed(1); tested = fails = 0
while tested < 2000:
    c = {(0, 0)}
    for _ in range(random.randint(1, 25)):
        i, j = random.choice(sorted(c)); di, dj = random.choice(((1, 0), (-1, 0), (0, 1), (0, -1))); c.add((i + di, j + dj))
    if pinch(c): continue
    w, cv, rf, nl = classify(c); tested += 1
    if not (min(w) >= 1 and cv - rf == 4 * (1 - (nl - 1))): fails += 1
print("  tested %d; invariant failures %d" % (tested, fails))
print("  => both invariants hold for EVERY pinch-free union of cells; passing them says nothing about a building.")
print("  diagonal pinch (0,0)+(1,1) ->", classify({(0, 0), (1, 1)}), " (not rejected: traced as 2 loops, 7 convex)")

# ---------------------------------------------------------------- R10 corners + resample
hdr("R10. Fixed corner pieces + resample at a maximum width, after whole-bay setbacks (grammar v003 J1/J2)")
u, c = 6.0, 1.0
for n in (7, 5, 3):
    run = n * u - 2 * c; k = math.ceil(run / u - 1e-9)
    print("  wall of %d bays (%.0f m), 2 x %.0f m corner pieces inside it -> run %.0f m -> %d modules of %.3f m"
          % (n, n * u, c, run, k, run / k))
print("  => with corner pieces inside the bay grid every whole-bay setback changes the module width on the")
print("     shortened wall, so window columns stop lining up with the tier below.")

# ---------------------------------------------------------------- R11 offset of an L plan
hdr("R11. Uniform inset d of an L plan 100x100 with a 60x60 notch (reflex vertex at (40,40))")
for d in (0, 5, 10, 19.9, 20):
    print("  d=%5.1f: long outer edges %6.1f  arm-end edges %5.1f  inner (reflex-ended) edges %5.1f"
          % (d, 100 - 2 * d, 40 - 2 * d, 60.0))
print("  => edges with one convex and one reflex end keep their length; arm ends vanish at d = 20 (edge event).")

# ---------------------------------------------------------------- R12 derived numbers
hdr("R12. Re-derived numbers")
chk = [("1961 max FAR 15 x 1.2", 15 * 1.2, 18), ("plaza fraction 3/10", 3 / 10, 0.30),
       ("storeys at 40 pct coverage 18/0.4", 18 / 0.4, 45), ("FAR-10 plaza fraction 2/6", 2 / 6, 0.333),
       ("Chicago 198 + 3 x 22", 198 + 3 * 22, 264), ("Chicago tower 216/6/0.25", 216 / 6 / 0.25, 144),
       ("Lever 53x180/(200x192)", 53 * 180 / (200 * 192), 0.248), ("Barclay-Vesey 108x116/52000", 108 * 116 / 52000, 0.241),
       ("30 Rock 103x327/(200x670)", 103 * 327 / (200 * 670), 0.251), ("Haussmann 20 - 5 x 2.92", 20 - 5 * 2.92, 5.40),
       ("ESB 1224/101", 1224 / 101, 12.12), ("Willis 1354/107", 1354 / 107, 12.65), ("Chrysler 899/76", 899 / 76, 11.83),
       ("Flatiron hyp from 86, 197.5", math.hypot(86, 197.5), 215.4),
       ("Flatiron apex atan(86/197.5)", math.degrees(math.atan(86 / 197.5)), 23.5),
       ("1916 2x plane angle atan(4)", math.degrees(math.atan(4)), 75.96), ("Ferriss ridge 120 + 4 x 100", 120 + 4 * 100, 520),
       ("ESB 60-ft long-face bay 305/15", 305 / 15, 20.3), ("ESB 60-ft short-face bay 80/9", 80 / 9, 8.9),
       ("Willis excess 52000 - 9 x 75**2", 52000 - 9 * 75 ** 2, 1375), ("Woolworth (84-69)/2", (84 - 69) / 2, 7.5)]
for n, got, doc in chk:
    print("  %-36s recomputed %10.3f   document %-8s %s"
          % (n, got, doc, "OK" if abs(got - doc) <= 0.006 * max(1, abs(doc)) else "DIFF"))
print("  ESB on real floors: 86th-floor observatory about 1,050 ft / 85 = %.2f ft (document divides by the 102 mast floors)" % (1050 / 85))
