#!/usr/bin/env python3
"""
massing_check_v001.py -- reproduces every [derived] figure in massing_and_section_v001.md
and checks massing_precedents_v001.json for internal consistency.

Pure Python 3 standard library. Run:
    python massing_check_v001.py [path/to/massing_precedents_v001.json]

Sections
  A. Consistency checks on the precedent tier tables
  B. Zoning envelopes as geometry (NYC 1916, NYC 1961, Chicago 1923)
  C. Polygon offset arithmetic (the SETBACK operator) incl. degenerate cases
  D. Precedent arithmetic (areas, bays, lease depths, coverage, floor heights)
  E. A tiny massing-program interpreter on a bay grid (three worked examples)

Tolerances are stated where used. Nothing here fetches anything; every input
number is either in the JSON or typed below next to the source tag it came from.
"""
import json, math, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "massing_precedents_v001.json")
FT = 0.3048
FAILS, WARNS = [], []

def hdr(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

def ok(cond, msg, warn=False):
    tag = "PASS" if cond else ("WARN" if warn else "FAIL")
    print(f"  [{tag}] {msg}")
    if not cond:
        (WARNS if warn else FAILS).append(msg)
    return cond

def val(name, x, unit="", note=""):
    s = f"{x:,.2f}" if isinstance(x, float) else f"{x}"
    print(f"  {name:<58} = {s} {unit}  {note}".rstrip())
    return x

# ---------------------------------------------------------------------------
# A. Consistency of the tier tables
# ---------------------------------------------------------------------------
HEIGHT_TOL = 0.10   # 10 %: lobbies, mechanical floors, parapets and roof-vs-top-floor
                    # datum differences are not resolvable from the sources read.
GROWTH_OPS = ("XFORM", "SHIFT", "BRIDGE", "CANTILEVER", "PROJECT")

def tier_area(t):
    if t.get("bbox_only"):
        return None            # outline known, carved court not dimensioned
    if t.get("area_sf") is not None:
        return t["area_sf"]
    if t.get("cells") is not None and t.get("_cell"):
        return t["cells"] * t["_cell"] ** 2
    if t.get("width") is not None and t.get("depth") is not None:
        return t["width"] * t["depth"]
    return None

def check_building(b):
    print(f"\n-- {b['name']} ({b['city']}, {b['year']})  level={b['data_level']}")
    tiers = b.get("tiers", [])
    if not tiers:
        ok(b["data_level"] in ("height_only", "floors_only", "partial"),
           f"no tiers -> data_level '{b['data_level']}' must not claim 'full'")
        print("     (no tier table: nothing further to check; NO tier dimensions asserted)")
        return
    # 1 floors contiguous
    tiers_sorted = sorted(tiers, key=lambda t: t["from_floor"])
    contiguous = True
    for a, c in zip(tiers_sorted, tiers_sorted[1:]):
        if c["from_floor"] != a["to_floor"] + 1:
            contiguous = False
            print(f"     gap/overlap between floors {a['to_floor']} and {c['from_floor']}")
    ok(all(t["from_floor"] <= t["to_floor"] for t in tiers), "every tier has from_floor <= to_floor")
    ok(contiguous, "tiers are contiguous (no gaps, no overlaps)")
    top = tiers_sorted[-1]["to_floor"]
    if b.get("floors"):
        ok(top == b["floors"], f"last tier ends at stated floor count ({top} vs {b['floors']})", warn=True)
    # 2 non-increasing area unless an operator allows growth
    cell = b.get("cell_ft")
    prev = None
    for t in tiers_sorted:
        t["_cell"] = cell
        a = tier_area(t)
        if a is None:
            continue
        grows = any(g in op.upper() for op in t.get("ops", []) for g in GROWTH_OPS)
        if prev is not None:
            ok(a <= prev[1] * 1.0001 or grows,
               f"floors {t['from_floor']}-{t['to_floor']}: area {a:,.0f} sf <= tier below {prev[1]:,.0f} sf"
               + (" (growth op declared)" if grows else ""))
        prev = (t, a)
    # 3 tiers fit in the lot (some orientation)
    lot = b.get("lot") or {}
    if lot.get("width") and lot.get("depth"):
        L = sorted([lot["width"], lot["depth"]])
        for t in tiers_sorted:
            if t.get("width") and t.get("depth"):
                T = sorted([t["width"], t["depth"]])
                ok(T[0] <= L[0] + 1e-6 and T[1] <= L[1] + 1e-6,
                   f"floors {t['from_floor']}-{t['to_floor']}: {t['width']}x{t['depth']} fits lot {lot['width']}x{lot['depth']}")
    # 4 height sum where every tier has a floor-to-floor
    if b.get("height_ft") and all(t.get("floor_to_floor") for t in tiers_sorted):
        s = sum((t["to_floor"] - t["from_floor"] + 1) * t["floor_to_floor"] for t in tiers_sorted)
        rel = abs(s - b["height_ft"]) / b["height_ft"]
        ok(rel <= HEIGHT_TOL, f"sum of tier heights {s:.0f} ft vs stated {b['height_ft']} ft "
                              f"(diff {100*rel:.1f} %, tolerance {100*HEIGHT_TOL:.0f} %)", warn=True)
    else:
        print("     height-sum check: NOT CHECKABLE (per-tier floor_to_floor not in sources)")
    # 5 declared data level matches content
    have_dims = [tier_area(t) is not None for t in tiers_sorted]
    some = any(have_dims) or any(t.get("bays_long") or t.get("court_width_bays") or t.get("width")
                                 for t in tiers_sorted)
    level = "full" if all(have_dims) else ("partial" if some else "floors_only")
    ok(b["data_level"] == level or (b["data_level"] == "partial" and level == "floors_only"),
       f"declared data_level '{b['data_level']}' consistent with content ('{level}')", warn=True)
    return level

def section_A(data):
    hdr("A. CONSISTENCY OF THE PRECEDENT TIER TABLES")
    counts = defaultdict(int)
    for b in data["buildings"]:
        check_building(b)
        counts[b["data_level"]] += 1
    print("\n  Data level census:")
    for k in ("full", "partial", "floors_only", "height_only"):
        print(f"    {k:<12} {counts[k]}")
    print(f"    {'TOTAL':<12} {sum(counts.values())}")
    return counts

# ---------------------------------------------------------------------------
# B. Zoning envelopes
# ---------------------------------------------------------------------------
def nyc1916_wall(W, m):
    """ZR1916 s.8 + s.9(a): street-wall height = m * W, W clamped to [50, 100] ft."""
    Wc = min(max(W, 50.0), 100.0)
    return m * Wc, Wc

NYC1916_SLOPE = {1.0: 2.0, 1.25: 2.5, 1.5: 3.0, 2.0: 4.0, 2.5: 5.0}  # ft added per ft set back (ZR1916 s.8 a-e)

def nyc1916_limit(x, W, m):
    """Height limit at horizontal distance x behind the street line."""
    h0, Wc = nyc1916_wall(W, m)
    return h0 + NYC1916_SLOPE[m] * x

def section_B():
    hdr("B. ZONING ENVELOPES AS GEOMETRY")
    print("\nB1. NYC 1916 (ZR1916 s.8): the five slopes all pass through the street CENTRE LINE")
    for m, s in NYC1916_SLOPE.items():
        # plane through (x=-W/2, h=0) and (x=0, h=mW) has slope mW/(W/2) = 2m
        ok(abs(s - 2 * m) < 1e-9, f"{m}x district: slope {s}:1 == 2*m = {2*m}:1  -> angle {math.degrees(math.atan(s)):.2f} deg")
    print("  Consequence: one rule, 'a plane from the street centre line through the top of a wall m*W high'.")
    print("  (LP1745 note 12 states the same construction in words.)")

    print("\nB2. Worked envelopes")
    for W, m in [(100, 1.5), (60, 2.0), (100, 2.0), (100, 2.5), (40, 1.0), (120, 2.0)]:
        h0, Wc = nyc1916_wall(W, m)
        val(f"W={W} ft (clamped {Wc:.0f}), {m}x: street wall", h0, "ft")
        val(f"   limit 20 ft behind street line", nyc1916_limit(20, W, m), "ft")
    ok(nyc1916_wall(100, 1.5)[0] == 150, "Barclay-Vesey: 1.5x district on a 100 ft street -> 150 ft wall (LP1745 note 12)")

    print("\nB3. 1916 tower rule (ZR1916 s.9(d)): above the level where the building covers <= 25 % of the lot,")
    print("    any height, if (setback from street line) + W/2 >= 75 ft; 4 in nearer per 1 % of lot width the wall is shorter")
    # s.9(a): streets < 50 ft are treated as 50 ft for everything; the 100 ft cap applies
    # "except for the purposes of paragraph d" -> the tower rule uses the actual width above 100.
    for W in (40, 50, 60, 80, 100, 120, 150):
        val(f"min tower setback from a {W} ft street", max(75 - max(W, 50) / 2, 0), "ft")
    # bonus example: tower wall 40 % of lot width -> 60 % shorter -> 60 * 4 in = 20 ft nearer
    val("tower wall at 40 % of lot width: allowed this much nearer", 60 * 4 / 12, "ft", "(60 pct x 4 in)")

    print("\nB4. Ferriss stage 1 (FERRISS1929 p.73): block 200 x 600 ft, 2x district")
    # streets: assume 60 ft side streets on the long faces, 100 ft avenues on the short faces [UNVERIFIED assumption]
    Ws, Wa = 60, 100
    h_long, _ = nyc1916_wall(Ws, 2.0)
    h_short, _ = nyc1916_wall(Wa, 2.0)
    ridge = nyc1916_limit(100, Ws, 2.0)
    val("street wall on 60 ft streets", h_long, "ft")
    val("street wall on 100 ft avenues", h_short, "ft")
    val("long-face planes meet over the block centre (x=100 ft) at", ridge, "ft")
    lot = 200 * 600
    val("tower area cap = 25 % of lot", 0.25 * lot, "sf")
    tw = 200 - 2 * max(75 - max(Ws, 50) / 2, 0)
    tl = 600 - 2 * max(75 - max(Wa, 50) / 2, 0)
    val("max tower rectangle inside the 75-ft rule", f"{tw:.0f} x {tl:.0f} = {tw*tl:,.0f} sf")
    val("-> area governs; tower length at full width", 0.25 * lot / tw, "ft")
    val("Ferriss stage-2 tower height cap (his number)", 1000, "ft")

    print("\nB5. 1916 area districts (ZR1916 ss.11-14): court / yard width per foot of height")
    rules = {"A court": 1, "B rear yard": 2, "B outer court": 1, "C rear yard": 3, "C outer court": 1.5,
             "C inner court": 2, "D rear yard": 4}
    for k, inch in rules.items():
        val(f"{k}: {inch} in/ft -> width at 120 ft / 300 ft high", f"{120*inch/12:.1f} / {300*inch/12:.1f}", "ft")

    print("\nB6. NYC 1961 (ZH1961 pp.18, 21): FAR + plaza bonus + 40 % tower coverage")
    base, cap_frac, bonus_per_sf = 15.0, 0.20, 10.0
    maxfar = base * (1 + cap_frac)
    plaza_frac = base * cap_frac / bonus_per_sf
    val("max FAR with full plaza bonus (FAR 15 district)", maxfar)
    val("plaza area needed for the full bonus, as fraction of lot", plaza_frac)
    val("floors if the tower covers 40 % of the lot", maxfar / 0.40)
    val("floors if the tower covers 25 % (1916-style slab)", maxfar / 0.25)
    for far, b in ((10, 6), (6, 4)):
        val(f"FAR {far} district: plaza fraction for +20 %", far * 0.2 / b)

    print("\nB7. Chicago 1923, 4th volume district (CHI1923 s.19, s.21(d))")
    val("street-line height", 198, "ft")
    val("limit 22 ft behind street line (3 ft per ft)", 198 + 3 * 22, "ft", "-> equals the 264 ft cap")
    val("cubage cap = lot area x 216 ft -> 'average height'", 216, "ft")
    val("  equivalent FAR at 12 ft per storey [assumption]", 216 / 12)
    val("tower volume cap = 1/6 of permitted volume, as average height", 216 / 6, "ft")
    val("  -> tower height above the block if it covers 25 % of the lot", 216 / 6 / 0.25, "ft")
    print("  Chicago caps VOLUME (a proto-FAR); New York 1916 caps only the ENVELOPE.")

    print("\nB8. Los Angeles height limit (WP): 150 ft and 13 storeys")
    val("implied average storey height", 150 / 13, "ft")

# ---------------------------------------------------------------------------
# C. Polygon offset (SETBACK) arithmetic
# ---------------------------------------------------------------------------
def offset_polygon(P, d):
    """Inward offset of a CCW convex polygon P with per-edge distances d[i] (edge i = P[i]->P[i+1])."""
    n = len(P)
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L            # left normal = inward for CCW
        lines.append((nx, ny, nx * x0 + ny * y0 + d[i]))
    Q = []
    for i in range(n):
        a1, b1, c1 = lines[i - 1]
        a2, b2, c2 = lines[i]
        det = a1 * b2 - a2 * b1
        Q.append(((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det))
    return Q

def edge_lengths(P):
    return [math.dist(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]

def interior_angles(P):
    n = len(P); out = []
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        v1 = (a[0] - b[0], a[1] - b[1]); v2 = (c[0] - b[0], c[1] - b[1])
        cross = v1[0] * v2[1] - v1[1] * v2[0]
        ang = math.degrees(math.atan2(abs(cross), v1[0] * v2[0] + v1[1] * v2[1]))
        # CCW polygon: convex vertex when turning left, i.e. cross(v_in, v_out) > 0
        vin = (b[0] - a[0], b[1] - a[1]); vout = (c[0] - b[0], c[1] - b[1])
        turn = vin[0] * vout[1] - vin[1] * vout[0]
        out.append(ang if turn > 0 else 360 - ang)
    return out

def section_C():
    hdr("C. THE SETBACK OPERATOR: POLYGON OFFSET ARITHMETIC")
    print("\nC1. Edge shortening at a vertex of interior angle a, own offset d1, neighbour offset d2:")
    print("      delta = (d2 + d1 cos a) / sin a     ; uniform d: delta = d * cot(a/2)")
    for a in (90, 270, 135, 45, 23.5):
        r = math.radians(a)
        val(f"a = {a} deg, uniform d = 10 ft: shortening at this end", 10 / math.tan(r / 2), "ft",
            "(negative = lengthens)")
    print("\nC2. Check the closed form against a direct line-intersection offset (Flatiron triangle, WP sides)")
    # right triangle: legs 197.5 (Fifth Ave) and 86 (22nd St); hypotenuse ~ Broadway
    T = [(0.0, 0.0), (86.0, 0.0), (0.0, 197.5)]   # CCW: 22nd St along +x, Fifth along +y
    Ls = edge_lengths(T); A = interior_angles(T)
    val("Flatiron hypotenuse from the two legs", Ls[1], "ft", "(WP gives 214.5 for Broadway)")
    ok(abs(Ls[1] - 214.5) < 1.5, "WP's three sides are consistent with a right triangle (within 1.5 ft)")
    val("apex angle at the north point (Fifth/Broadway)", A[2], "deg")
    val("angle at 22nd/Broadway", A[1], "deg")
    nrhp = (85, 200, 300)
    ok(nrhp[0] + nrhp[1] > nrhp[2], "NRHP sides 85/200/300 satisfy the triangle inequality", warn=True)
    for d in (5, 10, 20):
        Q = offset_polygon(T, [d, d, d])
        Lq = edge_lengths(Q)
        pred = [Ls[i] - d / math.tan(math.radians(A[i]) / 2) - d / math.tan(math.radians(A[(i + 1) % 3]) / 2)
                for i in range(3)]
        ok(all(abs(Lq[i] - pred[i]) < 1e-6 for i in range(3)),
           f"inset {d} ft: direct {['%.2f' % x for x in Lq]} == closed form")
    # collapse time of a triangle = inradius
    s = sum(Ls) / 2; area = 0.5 * 86 * 197.5
    val("triangle collapses to a point at inset = inradius", area / s, "ft")
    print("  Module consequence: with a hypothetical 10 ft bay the inset edges are NOT whole bays:")
    Q = offset_polygon(T, [10, 10, 10])
    for L in edge_lengths(Q):
        print(f"     edge {L:7.2f} ft = {L/10:5.2f} bays  (remainder {L % 10:5.2f} ft -> corner closer)")

    print("\nC3. Rectilinear rule (90 / 270 deg corners): convex end shortens by the neighbour's offset,")
    print("    reflex end lengthens by it. A wing narrower than 2d vanishes (split/edge event).")
    for w, d in ((60, 20), (60, 30), (60, 35)):
        print(f"     wing {w} ft wide, inset {d} ft per side -> remaining {max(w - 2*d, 0)} ft"
              + ("  (COLLAPSES)" if w - 2 * d <= 0 else ""))

# ---------------------------------------------------------------------------
# D. Precedent arithmetic
# ---------------------------------------------------------------------------
def section_D(data):
    hdr("D. PRECEDENT ARITHMETIC")
    B = {b["id"]: b for b in data["buildings"]}

    print("\nD1. Empire State: does '60 ft on all sides' agree with the bay counts?")
    for depth in (200, 187):
        w = 425 - 120; d = depth - 120
        val(f"lot 425 x {depth}: tower at floor 6", f"{w} x {d}")
        val("   implied bay width, long face (15 bays)", w / 15, "ft")
        val("   implied bay width, short face (9 bays)", d / 9, "ft")
    ratio = ((425 - 120) / 15) / ((200 - 120) / 9)
    val("ratio of implied bay widths long/short", ratio)
    ok(ratio < 1.5, "ESB: '60 ft on all sides' + equal bays gives similar bay widths on both faces", warn=True)
    val("ESB: 'tower = one quarter the lot' at the 30th floor (425 x 200 / 4)", 425 * 200 / 4, "sf")
    print("  Bay-count parity (LP2000): short faces 9 -> 7 -> 6 -> 5, long faces 15 -> 11 -> 9")
    for a, b in ((9, 7), (7, 6), (6, 5), (15, 11), (11, 9)):
        ok((a - b) % 2 == 0, f"{a} -> {b}: symmetric whole-bay removal possible", warn=True)
    print("  -> parity breaks at 7->6->5: the 'bays' there are not equal symmetric units (LPC: strips are")
    print("     single, paired and triple). A module must be a SEQUENCE, not a width.")

    print("\nD2. Woolworth tower (LP1273): windows 2-3-2 (7) -> 1-3-1 (5) at the 45th")
    val("plan loss per side, 84 -> 69", (84 - 69) / 2, "ft")
    val("average window module below (84 / 7)", 84 / 7, "ft")
    val("average window module above (69 / 5)", 69 / 5, "ft")
    print("  -> one window removed per outer bay, but 7.5 ft != 12 ft: piers/windows are not uniform.")
    val("50th-floor change 69x71 -> 69x61 (one face only)", 71 - 61, "ft")

    print("\nD3. Equitable (LP1935)")
    sides = B["equitable"]["lot"]["sides_ft"]
    approx = (sides["Broadway"] + sides["Nassau"]) / 2 * (sides["Cedar"] + sides["Pine"]) / 2
    val("lot area, mean-width x mean-length approximation", approx, "sf")
    ok(abs(approx - 48000) / 48000 < 0.05, "within 5 % of LPC's 48,000 sf")
    val("Broadway bay width (168 / 7)", 168 / 7, "ft")
    val("Cedar bay width (310 / 18)", 310 / 18, "ft")
    val("H light court = 1 Broadway bay ~", 168 / 7, "ft wide  [derived; depth not read]")
    val("average storey height 545 / 40", 545 / 40, "ft")

    print("\nD4. Barclay-Vesey (LP1745)")
    val("210 x 250 parallelogram envelope", 210 * 250, "sf", "(LPC states 52,000 sf)")
    ok(abs(210 * 250 - 52000) / 52000 < 0.02, "within 2 %")
    val("tower 108 x 116 as share of site", 108 * 116 / 52000)
    val("150 ft street wall / 10 floors to first setback", 150 / 10, "ft per floor (incl. mezzanine)")

    print("\nD5. Willis (WP): tube areas")
    for n, a in ((9, 52000), (7, 41420), (5, 30170)):
        val(f"{n} tubes: stated {a:,} - n x 75^2", a - n * 75 * 75, "sf",
            f"({100*(a - n*75*75)/a:.1f} % of stated)")
    print("  -> a near-constant ~1,400-2,000 sf excess: stated areas include something beyond the 75 ft cells")
    print("     (exterior wall / column zone). Cell model good to ~4-6 %.")

    print("\nD6. Lease-depth evidence (one rule, five buildings)")
    val("30 Rock: slab depth 103 - 2 x 27 ft daylight band = core zone", 103 - 2 * 27, "ft")
    val("30 Rock: with LPC's 27.5 ft", 103 - 2 * 27.5, "ft")
    val("Lever: slab 53 ft = single-loaded? 53 - 27.5", 53 - 27.5, "ft  (core at the end, LP1277)")
    val("American Radiator: tower 63 ft, 25 ft rule -> centre zone", 63 - 2 * 25, "ft")
    val("Empire State: 28 ft perimeter band (LP2000)", 28, "ft")

    print("\nD7. Coverage")
    lot = 200 * 192
    val("Lever: slab 53 x 180 / (200 x 192 rectangle approximation)", 53 * 180 / lot)
    ok(abs(53 * 180 / lot - 0.25) < 0.02, "Lever slab ~ 25 % of lot (LP1277 says exactly 25 %)")
    seag_lot = 200 * (295 + 302) / 2
    val("Seagram lot ~ 200 x mean(295, 302)", seag_lot, "sf")
    val("Seagram slab 95 x 145 / lot", 95 * 145 / seag_lot)
    val("Seagram slab+bustle+wings / lot", (95 * 145 + 90 * 85 + 90 * 200) / seag_lot)
    val("Seagram structural bay / module (27'-9\" / 4'-7.5\")", 27.75 / 4.625, "modules per bay")
    val("Seagram slab long side / bay", 145 / 27.75, "bays")
    val("Seagram slab short side / bay", 95 / 27.75, "bays")
    val("30 Rock: tower 103 x 327 / plot 200 x 670", 103 * 327 / (200 * 670))
    val("30 Rock: base 200 x 535 / plot", 200 * 535 / (200 * 670))
    val("American Radiator tower 79 x 63 / lot 77 x 98", 79 * 63 / (77 * 98))
    val("Guaranty lot 116 x 93 (WP: 10,790 sf)", 116 * 93, "sf")
    val("Guaranty bay widths 116/7, 93/6", f"{116/7:.2f}, {93/6:.2f}", "ft")
    val("Chicago standard lot width (100 ft court = 'four standard lots')", 100 / 4, "ft")

    print("\nD8. Average floor-to-floor from (top occupied floor height) / (top floor number - 1)")
    rows = []
    for b in data["buildings"]:
        if b.get("top_floor_height_ft") and b.get("top_floor_number"):
            f = b["top_floor_height_ft"] / (b["top_floor_number"] - 1)
            rows.append((b["year"], b["name"], f))
    for y, n, f in sorted(rows):
        val(f"{y} {n}", f, "ft", f"({f*FT:.2f} m)")
    print("  Crude (includes lobbies and plant). Simple height/floors for buildings without a top-floor figure:")
    for b in data["buildings"]:
        if b.get("height_ft") and b.get("floors") and not b.get("top_floor_height_ft"):
            val(f"{b['year']} {b['name']} {b['height_ft']}/{b['floors']}", b["height_ft"] / b["floors"], "ft")
    val("Haussmann: ground + entresol = 20 m - 5 x 2.92 m", 20 - 5 * 2.92, "m")
    val("Lever: 24 x 12 ft vs 307 ft stated", 24 * 12, "ft")

    print("\nD9. Base : shaft : capital (in storeys) as built")
    tri = {"Wainwright (NRHP)": (2, 7, 1), "Guaranty (NRHP reading)": (1, 11, 1),
           "Flatiron (NRHP, excl. penthouse)": (5, 12, 4), "Equitable (LPC ornament bands)": (6, 25, 7),
           "Empire State (LPC base; office shaft; exec+obs)": (5, 75, 6)}
    for k, (a, s, c) in tri.items():
        n = a + s + c
        print(f"     {k:<48} {a}:{s}:{c}  -> {a/n:.2f} : {s/n:.2f} : {c/n:.2f}")

    print("\nD10. Setback floors as a fraction of the top floor")
    sb = {"Empire State (LP2000)": ([5, 21, 25, 30, 72, 81, 85], 86),
          "Chrysler (LP0992)": ([4, 16, 24, 27, 31, 59], 77),
          "Barclay-Vesey (LP1745)": ([10, 17], 32),
          "American Radiator (WP)": ([4, 12, 17, 22, 23], 23),
          "Woolworth (LP1273)": ([30, 45, 50], 55),
          "Willis (WP)": ([50, 66, 90], 108),
          "Daily News S face (LP1049)": ([7, 13, 27, 33], 36)}
    firsts = []
    for k, (fl, top) in sb.items():
        fr = [f / top for f in fl]
        firsts.append(fr[0])
        print(f"     {k:<30} " + " ".join(f"{x:.2f}" for x in fr))
    val("first setback, min / median / max fraction",
        f"{min(firsts):.2f} / {sorted(firsts)[len(firsts)//2]:.2f} / {max(firsts):.2f}")

    print("\nD11. Daily News (LP1049 bays, WP 9 ft per window)")
    val("two-bay setback", 2 * 9.0, "ft"); val("ten-bay setback", 10 * 9.0, "ft")
    print("\nD12. Turning Torso (WP)")
    val("twist per segment boundary (90 deg over 8 boundaries)", 90 / 8, "deg")
    val("9 segments x 5 storeys", 9 * 5, "storeys vs 54 floors stated")
    print("\nD13. Unit conversions used in the JSON")
    val("Carbide & Carbon 153.32 m", 153.32 / FT, "ft"); val("Turning Torso 190 m", 190 / FT, "ft")
    val("Haussmann 2.92 m", 2.92 / FT, "ft")

# ---------------------------------------------------------------------------
# E. Massing-program interpreter on a bay grid
# ---------------------------------------------------------------------------
def rect_cells(nx, ny):
    return {(i, j) for i in range(nx) for j in range(ny)}

def classify(cells):
    """Boundary of a union of unit cells: walls (in cells), convex and reflex corners.
    Assumes no diagonal pinch points (true for every program below)."""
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
    walls, convex, reflex = [], 0, 0
    for loop in loops:
        n = len(loop)
        dirs = [(loop[(k + 1) % n][0] - loop[k][0], loop[(k + 1) % n][1] - loop[k][1]) for k in range(n)]
        corners = [k for k in range(n) if dirs[k - 1] != dirs[k]]
        for idx, k in enumerate(corners):
            a, b = dirs[k - 1], dirs[k]
            turn = a[0] * b[1] - a[1] * b[0]
            convex += turn > 0; reflex += turn < 0
            nxt = corners[(idx + 1) % len(corners)]
            walls.append((nxt - k) % n or n)
    return walls, convex, reflex, len(loops)

def drop(cells, names, grid):
    return cells - {grid[n] for n in names}

def run_program(name, prog, cell_w, cell_d, unit="ft"):
    print(f"\n-- program: {name}  (cell {cell_w} x {cell_d} {unit})")
    cells = None
    for t in prog:
        op = t["op"]
        if op == "RECT":
            cells = rect_cells(*t["n"])
        elif op == "DROP":
            cells = drop(cells, t["cells"], t["grid"])
        elif op == "INSET":   # per-side whole-cell inset: n = (W, E, S, N)
            w, e, s, nn = t["n"]
            xs = [c[0] for c in cells]; ys = [c[1] for c in cells]
            cells = {c for c in cells if min(xs) + w <= c[0] <= max(xs) - e and min(ys) + s <= c[1] <= max(ys) - nn}
        walls, cv, rf, nl = classify(cells)
        xs = [c[0] for c in cells]; ys = [c[1] for c in cells]
        bw = (max(xs) - min(xs) + 1) * cell_w; bd = (max(ys) - min(ys) + 1) * cell_d
        print(f"   floors {t['floors'][0]:>3}-{t['floors'][1]:<3} {op:<6} cells={len(cells):>3}  "
              f"bbox {bw:.0f} x {bd:.0f} {unit}  area {len(cells)*cell_w*cell_d:>8,.0f} {unit}^2  "
              f"corners {cv} convex / {rf} reflex  walls(cells) {sorted(walls)}")
        ok(cv - rf == 4 * nl, "   convex - reflex == 4 per loop (rectilinear turning number)")
        ok(min(walls) >= 1, "   shortest wall >= 1 module (guaranteed by construction)")
        if "expect" in t:
            e = t["expect"]
            ok((bw, bd) == (e[0], e[1]), f"   bbox matches tier table {e[0]} x {e[1]}")
    return cells

def section_E():
    hdr("E. MASSING PROGRAMS ON A BAY GRID (three worked examples)")
    # E1 Willis: 3x3 grid of 75 ft tubes. grid names: rows S..N, cols W..E
    g = {"SW": (0, 0), "S": (1, 0), "SE": (2, 0), "W": (0, 1), "C": (1, 1), "E": (2, 1),
         "NW": (0, 2), "N": (1, 2), "NE": (2, 2)}
    willis = [
        {"floors": (1, 50), "op": "RECT", "n": (3, 3), "expect": (225, 225)},
        {"floors": (51, 66), "op": "DROP", "cells": ["NW", "SE"], "grid": g, "expect": (225, 225)},
        {"floors": (67, 90), "op": "DROP", "cells": ["NE", "SW"], "grid": g, "expect": (225, 225)},
        {"floors": (91, 108), "op": "DROP", "cells": ["N", "E", "S"], "grid": g, "expect": (150, 75)},
    ]
    run_program("Willis Tower (WP tube terminations)", willis, 75, 75)

    # E2 Lever House: 2-storey podium on the lot, slab PLACEd; grid = 1 ft for the placement check
    print("\n-- program: Lever House (LP1277 + WP)")
    lot = (200, 192); slab = (180, 53); setback_54th = 40
    ok(slab[0] <= lot[1] and setback_54th + slab[1] <= lot[0],
       "slab 180 x 53 placed 40 ft off 54th St fits inside the 200 x 192 lot rectangle")
    val("   slab coverage of the lot rectangle", slab[0] * slab[1] / (lot[0] * lot[1]))
    val("   floors 3-21 office + 22-24 mechanical at 12 ft", 22 * 12, "ft above floor 3 datum")

    # E3 Empire State as bay counts: (long, short) per tier; INSET removes whole bays per side
    print("\n-- program: Empire State (LP2000 bay counts; widths unknown, so cells = bays)")
    esb = [
        {"floors": (6, 21), "op": "RECT", "n": (15, 9)},
        {"floors": (22, 25), "op": "INSET", "n": (2, 2, 0, 0)},
        {"floors": (26, 30), "op": "INSET", "n": (0, 0, 1, 1)},
        {"floors": (31, 72), "op": "INSET", "n": (1, 1, 0, 0)},
    ]
    cells = run_program("ESB symmetric part", esb, 1, 1, unit="bays")
    print("   floors 73-85: 7 -> 6 -> 5 bays on the short faces cannot be produced by symmetric whole-bay")
    print("   INSET (parity). The generator needs either an asymmetric INSET or a bay SEQUENCE per face.")

def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    print(f"massing_check_v001  --  {PATH}")
    print(f"buildings in file: {len(data['buildings'])}")
    counts = section_A(data)
    section_B()
    section_C()
    section_D(data)
    section_E()
    hdr("SUMMARY")
    print(f"  precedents: {sum(counts.values())}  full={counts['full']}  partial={counts['partial']}  "
          f"floors_only={counts['floors_only']}  height_only={counts['height_only']}")
    print(f"  FAIL: {len(FAILS)}   WARN: {len(WARNS)}  (every WARN is a source conflict or counting-convention")
    print("  difference surfaced on purpose; each is discussed in massing_and_section_v001.md section 9)")
    for w in WARNS:
        print("    WARN:", w)
    for f_ in FAILS:
        print("    FAIL:", f_)
    return 1 if FAILS else 0

if __name__ == "__main__":
    sys.exit(main())
