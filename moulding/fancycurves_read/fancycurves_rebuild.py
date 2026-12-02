"""Rebuild three FancyCurves 2.0 shapes from a few parameters and check them against the points
read from the asset (fancycurves_read.json). Pure Python, no Houdini.

    python U:/AB_Standardization/moulding/fancycurves_read/fancycurves_rebuild.py

Exit 0 only if every check passes. Writes fancycurves_rebuild.svg (asset points as dots, rebuild as lines).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import moulding_grammar as mg  # noqa: E402

D = json.load(open(os.path.join(HERE, "fancycurves_read.json")))
T = D["targets"]
C1 = "CreateColumnCurves/CreateColumnCurve_01"
C2 = "CreateColumnCurves/CreateColumnCurve_02"
M1 = "CreateDoorTrim/MoldingStyle_01"
FAILS = []


def check(name, ok, detail=""):
    print("%s  %s  %s" % ("PASS" if ok else "FAIL", name, detail))
    if not ok:
        FAILS.append(name)


def step(t, s, axes):
    g = T[t]["step_geo"][s]
    a, b = axes
    return [[(g["points"][i][a], g["points"][i][b]) for i in p["verts"]] for p in g["prims"]]


def seg_dist(p, a, b):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L))
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


def poly_dist(p, poly, closed=False):
    n = len(poly)
    rng = range(n if closed else n - 1)
    return min(seg_dist(p, poly[i], poly[(i + 1) % n]) for i in rng)


def match_sets(a, b, tol):
    """Every point of a has a partner in b and the reverse. Returns the worst gap."""
    worst = 0.0
    for src, dst in ((a, b), (b, a)):
        for p in src:
            worst = max(worst, min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in dst))
    return worst, worst <= tol


def unique(pts, tol=1e-5):
    out = []
    for p in pts:
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > tol for q in out):
            out.append(p)
    return out


def rot(p, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (p[0] * c - p[1] * s, p[0] * s + p[1] * c)


# ─────────────────────────────────────────────────────────────────────────────
# 1. Column 01: the outline of a core circle with n round lobes (a clustered pier plan)
# ─────────────────────────────────────────────────────────────────────────────
def lobed_ring(n, core_r, lobe_r, lobe_d, segs=48, phase=0.0):
    """Outline of the union of a core circle and n lobe circles whose centres sit lobe_d from the middle.
    Closed, counter-clockwise, one point list. Requires the lobes to cross the core circle."""
    # where a lobe circle crosses the core circle, measured from the lobe axis
    x = (lobe_d ** 2 + core_r ** 2 - lobe_r ** 2) / (2 * lobe_d)
    if abs(x) >= core_r:
        raise ValueError("lobes do not cross the core circle")
    half = math.acos(x / core_r)                      # half-angle of a lobe, seen from the middle
    y = core_r * math.sin(half)
    lobe_half = math.atan2(y, x - lobe_d)             # same crossing, seen from the lobe centre
    pts = []
    for k in range(n):
        a0 = phase + 2 * math.pi * k / n
        cx, cy = lobe_d * math.cos(a0), lobe_d * math.sin(a0)
        for i in range(segs + 1):                     # the lobe, from its right crossing round to its left
            a = a0 - lobe_half + 2 * lobe_half * i / segs
            pts.append((cx + lobe_r * math.cos(a), cy + lobe_r * math.sin(a)))
        gap0, gap1 = a0 + half, a0 + 2 * math.pi / n - half
        gsegs = max(2, int(round(segs * (gap1 - gap0) / (2 * lobe_half))))
        for i in range(1, gsegs):                     # the core arc to the next lobe
            a = gap0 + (gap1 - gap0) * i / gsegs
            pts.append((core_r * math.cos(a), core_r * math.sin(a)))
    return pts


col1_ideal = lobed_ring(4, 0.115, 0.07, 0.125, segs=200)
# before the asset's join/normalise: the lobes straight from the circle, and the pieces after resampling
lobes_raw = [p for pr in step(C1, "OutsideCurves", (0, 2)) for p in pr]
core_raw = [p for pr in step(C1, "InsideCurves", (0, 2)) for p in pr]
worst = max(poly_dist(p, col1_ideal, True) for p in lobes_raw + core_raw)
check("column 01: every raw arc point lies on the lobed-ring outline", worst < 1.5e-3, "worst %.5f (ring is 0.39 across)" % worst)
col1_pieces = step(C1, "merge1", (0, 2))
worst = max(poly_dist(p, col1_ideal, True) for pr in col1_pieces for p in pr)
check("column 01: resampled pieces stay on the outline", worst < 1.5e-3, "worst %.5f" % worst)
out1 = T[C1]["subnet_output"]
check("column 01: the asset outputs 8 open pieces, not one closed curve (a finding, recorded)",
      out1["nprims"] == 8 and not any(p.get("closed") for p in out1["prims"]), "%d prims" % out1["nprims"])

# ─────────────────────────────────────────────────────────────────────────────
# 2. Column 02: three nested plans
# ─────────────────────────────────────────────────────────────────────────────
def lobed_square(half, lobe_r, divs):
    """Square of half-side `half` with a half-round of radius lobe_r centred on each side. Closed."""
    arm = [(half, half), (lobe_r, half)]
    arm += [(lobe_r * math.cos(math.pi * i / divs), half + lobe_r * math.sin(math.pi * i / divs)) for i in range(1, divs)]
    arm += [(-lobe_r, half)]
    pts = []
    for k in range(4):
        pts += [rot(p, 90 * k) for p in arm]
    return pts


def arc_quatrefoil(r, centre_d, start_deg, sweep_deg, divs, n=4):
    """n equal arcs, each centred centre_d from the middle, joined end to start by short straights. Closed."""
    arm = [(r * math.cos(math.radians(start_deg + sweep_deg * i / divs)),
            centre_d + r * math.sin(math.radians(start_deg + sweep_deg * i / divs))) for i in range(divs + 1)]
    pts = []
    for k in range(n):
        pts += [rot(p, 360.0 * k / n) for p in arm]
    return pts


def regular_polygon(n, circum_r, start_deg):
    return [(circum_r * math.cos(math.radians(start_deg + 360.0 * i / n)),
             circum_r * math.sin(math.radians(start_deg + 360.0 * i / n))) for i in range(n)]


shaft_asset = step(C2, "main_col_curve", (0, 1))[0]
shaft = lobed_square(2.0, 1.0, 16)
gap, ok = match_sets(unique(shaft_asset), shaft, 2e-4)
check("column 02 shaft: same point set as a lobed square (half-side 2, lobe radius 1, 16 divisions)", ok,
      "worst gap %.6f; asset %d points, %d unique; rebuild %d" % (gap, len(shaft_asset), len(unique(shaft_asset)), len(shaft)))
backtracks = sum(1 for i in range(len(shaft_asset) - 2)
                 if math.hypot(shaft_asset[i][0] - shaft_asset[i + 2][0], shaft_asset[i][1] - shaft_asset[i + 2][1]) < 1e-5)
check("column 02 shaft: the asset curve doubles back on itself (a finding, recorded)", backtracks > 0,
      "%d places where the curve goes out and straight back; curve is open" % backtracks)

base1_asset = step(C2, "base1", (0, 1))[0]
base1 = arc_quatrefoil(1.24 * 0.4 * 4.68, 0.29 * 4.68, 20.0, 130.0, 12)
gap, ok = match_sets(base1_asset, base1, 2e-4)
check("column 02 inner base: four 130-degree arcs", ok, "worst gap %.6f, %d points" % (gap, len(base1)))

base2_asset = step(C2, "base2", (0, 1))[0]
base2 = regular_polygon(8, 1.24 * 3.82 * 0.925, 22.0)
gap, ok = match_sets(base2_asset, base2, 2e-4)
check("column 02 outer base: regular octagon turned 22 degrees (not 22.5)", ok, "worst gap %.6f" % gap)
gap_sym, _ = match_sets(base2_asset, regular_polygon(8, 1.24 * 3.82 * 0.925, 22.5), 0)
print("      a true 22.5-degree octagon would differ from the asset by %.4f (of 8.1 across)" % gap_sym)

size = max(p[0] for p in base2) - min(p[0] for p in base2)
out2 = T[C2]["subnet_output"]
norm = [(p[0] / size, p[1] / size) for p in shaft + base1 + base2]
asset2 = [(p[0], p[1]) for p in out2["points"]]
gap, ok = match_sets(unique(asset2), norm, 1e-4)
check("column 02: final output = the three plans divided by the octagon's width", ok, "worst gap %.6f, width %.5f" % (gap, size))

# ─────────────────────────────────────────────────────────────────────────────
# 3. Door trim, Molding Style 01: a grammar row
# ─────────────────────────────────────────────────────────────────────────────
def bead_on(dx, dy, sweep=180.0, segs=mg.SEGS):
    """A round whose flat side (chord) runs from the entry point to (dx, dy), instead of along the face.
    sweep is the arc in degrees: 180 is a true half-round, more than 180 is slightly undercut.
    It bulges to the outside (the right of the direction of travel when X points away from the wall)."""
    half = math.radians(sweep) / 2.0
    chord = math.hypot(dx, dy)
    r = chord / (2.0 * math.sin(half))
    # centre sits on the inside of the chord by r*cos(half) (negative = past the chord, for sweeps over 180)
    ux, uy = dx / chord, dy / chord
    off = r * math.cos(half)
    cx, cy = dx / 2.0 - uy * off, dy / 2.0 + ux * off
    a0 = math.atan2(-cy, -cx)
    return [(cx + r * math.cos(a0 + 2 * half * i / segs), cy + r * math.sin(a0 + 2 * half * i / segs))
            for i in range(1, segs + 1)]


mg.ELEMENTS["bead_on"] = bead_on

P = {k: D["top_parms"][k]["eval"] for k in ("scale", "scale2", "scale3", "ncy", "return_height", "return_len", "center_main_width")}
TILT = 38.070389235469364          # the hand-set rotation on transform13, read from the asset
SWEEP = 180.9                      # circle1's end angle, read from the asset
chord = 2 * P["scale"] * math.sin(math.radians(SWEEP / 2))
CHORD_ANG = TILT - (SWEEP - 180.0) / 2
row = " ".join([
    "line(%g,0) line(0,.1) line(.1,0) line(0,.1) line(.05,0) line(0,.1)" % P["center_main_width"],
    "bead_on(%.6f,%.6f,%g)" % (chord * math.sin(math.radians(CHORD_ANG)), chord * math.cos(math.radians(CHORD_ANG)), SWEEP),
    "bead(%g,%g)" % (P["scale2"], 2 * P["scale2"]),
    "line(%g,0) line(0,%g)" % (P["return_height"], P["return_len"]),
    " ".join(["bead(%g,%g)" % (P["scale3"], 2 * P["scale3"])] * int(P["ncy"])),
])
print("      door trim row (X = across the face from the centre line, Y = depth):")
print("      " + row)
half_ideal = mg.build(row, segs=96)
# asset half profile: asset x runs negative with depth, asset z runs negative across the face
half_asset = [(-p[1], -p[0]) for p in step(M1, "join1", (0, 2))[0]]
dists = [poly_dist(p, half_ideal) for p in half_asset]
worst = max(dists)
n_off = sum(1 for d in dists if d > 1e-3)
check("door trim: every asset point lies on the grammar row's curve", worst < 2e-3,
      "worst %.5f (profile is 1.58 deep); %d of %d points are more than 0.001 off" % (worst, n_off, len(dists)))
ex = (max(p[0] for p in half_ideal), max(p[1] for p in half_ideal))
ax = (max(p[0] for p in half_asset), max(p[1] for p in half_asset))
check("door trim: same overall size", abs(ex[0] - ax[0]) < 1e-3 and abs(ex[1] - ax[1]) < 1e-3,
      "row %.4f x %.4f, asset %.4f x %.4f (half width x depth)" % (ex[0], ex[1], ax[0], ax[1]))
outm = T[M1]["subnet_output"]
full = [(p[0], p[1]) for p in outm["points"]]
sym = max(min(math.hypot(p[0] - q[0], p[1] + q[1]) for q in full) for p in full)
check("door trim: the full asset curve is the half mirrored about its centre line", sym < 1e-5 and outm["npoints"] == 2 * len(half_asset),
      "%d points, mirror gap %.6f" % (outm["npoints"], sym))


# ─────────────────────────────────────────────────────────────────────────────
# picture
# ─────────────────────────────────────────────────────────────────────────────
def panel(x0, title, lines, dots, scale, closed):
    s = ['<text x="%d" y="30" font-family="sans-serif" font-size="18">%s</text>' % (x0 - 230, title)]
    for ln, cl in zip(lines, closed):
        d = " ".join("%.2f,%.2f" % (x0 + p[0] * scale, 300 - p[1] * scale) for p in ln)
        s.append('<%s points="%s" fill="none" stroke="#c0392b" stroke-width="1.6"/>' % ("polygon" if cl else "polyline", d))
    for p in dots:
        s.append('<circle cx="%.2f" cy="%.2f" r="2.2" fill="#1f2d3d"/>' % (x0 + p[0] * scale, 300 - p[1] * scale))
    return "\n".join(s)


svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="2100" height="620" viewBox="0 0 2100 620">',
       '<rect width="2100" height="620" fill="white"/>',
       panel(260, "Column 01: lobed ring", [col1_ideal], [p for pr in col1_pieces for p in pr], 1150, [True]),
       panel(790, "Column 02: three nested plans", [shaft, base1, base2], shaft_asset + base1_asset + base2_asset, 56, [True, True, True]),
       panel(1250, "Door trim style 01: half profile", [[(p[1], p[0]) for p in half_ideal]],
             [(p[1], p[0]) for p in half_asset], 330, [False]),
       '<text x="30" y="600" font-family="sans-serif" font-size="15">dots = points read from the asset; red = rebuilt from parameters</text>',
       "</svg>"]
open(os.path.join(HERE, "fancycurves_rebuild.svg"), "w").write("\n".join(svg))

print("\n%d failed" % len(FAILS) if FAILS else "\nall checks pass")
sys.exit(1 if FAILS else 0)
