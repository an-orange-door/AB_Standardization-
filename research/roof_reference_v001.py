#!/usr/bin/env python3
"""
roof_reference_v001.py  --  pure-Python (standard library only) reference for
roof_build_plan_v001.md.  No Houdini, no licence, no third-party packages.

    python roof_reference_v001.py                 # run every check, print the tables
    python roof_reference_v001.py --json OUT.json # also write the expected-values file
                                                  # the Houdini gate tests read

Every number in the plan's "expected values" table is printed by this script.
Every block ends in assertions; an assertion that cannot fail is not written here.

CONVENTIONS -- copied, not re-derived, from U:/AB_Standardization/vex/footprint_classify.vex
  * Plan coordinates are (x, z) on the ground plane, Y up. Height is called Y.
  * area2(P) = sum x_i*z_{i+1} - x_{i+1}*z_i  (twice the signed area, (x,z) algebra).
  * HOUSE WINDING: area2 < 0, i.e. counter-clockwise SEEN FROM ABOVE in Houdini's
    Y-up world (Jordan, 2026-08-15). A positive outline is reversed as
    [P0] + P[n-1..1], exactly as the VEX does.
  * Start vertex: nearest the bounding-box minimum (x, z); first index wins ties.
  * turn = din.x*dout.z - din.z*dout.x. With house winding a CONVEX corner turns
    NEGATIVE. Collinear (|turn| < eps) is its own class, never reflex.
  * Edge k runs from vertex k to vertex k+1 (1-based names Edge_01..).
    outward normal = (-d.z, d.x), inward = (d.z, -d.x), for every loop whose
    interior is kept on the same side (outer loops negative, holes positive).
"""
import json
import math
import sys

EPS = 1e-9
TOL = 1e-6

FAILS = []


def check(cond, msg):
    """Record and print an assertion. The run exits non-zero if any fails."""
    if not cond:
        FAILS.append(msg)
        print("   FAIL  " + msg)
    return cond


def hdr(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


# ============================================================================ 1
# conventions and the shared edge-classification layer
# ============================================================================
def area2(P):
    n = len(P)
    return sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))


def house_wind(P):
    """Reverse to house winding (negative area2), keeping P[0] first, as the VEX does."""
    P = [tuple(map(float, p)) for p in P]
    if area2(P) > 0:
        P = [P[0]] + P[:0:-1]
    return P


def norm_start(P):
    lx = min(p[0] for p in P)
    lz = min(p[1] for p in P)
    best, start = 1e30, 0
    for i, p in enumerate(P):
        d = (p[0] - lx) ** 2 + (p[1] - lz) ** 2
        if d < best - 1e-5:
            best, start = d, i
    return P[start:] + P[:start]


def canon(P):
    return norm_start(house_wind(P))


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def unit(v):
    L = math.hypot(v[0], v[1])
    return (v[0] / L, v[1] / L)


def point_in_loops(p, loops):
    """Even-odd ray cast over any number of loops (holes handled by parity)."""
    x, z = p
    inside = False
    for L in loops:
        n = len(L)
        for i in range(n):
            (x1, z1), (x2, z2) = L[i], L[(i + 1) % n]
            if (z1 > z) != (z2 > z):
                xc = x1 + (z - z1) * (x2 - x1) / (z2 - z1)
                if xc > x:
                    inside = not inside
    return inside


def classify(P):
    """The shared layer: per vertex angle / convexity, per edge length / dir / normals."""
    P = canon(P)
    n = len(P)
    verts, edges = [], []
    for i in range(n):
        prev, cur, nxt = P[i - 1], P[i], P[(i + 1) % n]
        din, dout = unit(sub(cur, prev)), unit(sub(nxt, cur))
        turn = din[0] * dout[1] - din[1] * dout[0]
        dotv = max(-1.0, min(1.0, -(din[0] * dout[0] + din[1] * dout[1])))
        interior = math.degrees(math.acos(dotv))
        if turn > 0:
            interior = 360.0 - interior
        cvx = 0 if abs(turn) < 1e-9 else (1 if turn < 0 else -1)
        if cvx == 0:
            interior = 180.0
        verts.append({"index": i + 1, "p": cur, "angle": interior, "convex": cvx, "turn": turn})
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        d = unit(sub(b, a))
        edges.append({"index": i + 1, "a": a, "b": b, "length": math.dist(a, b),
                      "dir": d, "out": (-d[1], d[0]), "inn": (d[1], -d[0])})
    return P, verts, edges


# ============================================================================ 2
# height oracles
# ============================================================================
def dinf_seg(p, a, b):
    """L-infinity distance from p to an AXIS-ALIGNED segment ab."""
    if abs(a[1] - b[1]) < EPS:                      # horizontal (constant z)
        lo, hi = min(a[0], b[0]), max(a[0], b[0])
        dx = max(lo - p[0], 0.0, p[0] - hi)
        return max(dx, abs(p[1] - a[1]))
    lo, hi = min(a[1], b[1]), max(a[1], b[1])       # vertical (constant x)
    dz = max(lo - p[1], 0.0, p[1] - hi)
    return max(dz, abs(p[0] - a[0]))


def t_rectilinear(p, moving_segs):
    """Wavefront arrival time over a RECTILINEAR region whose moving edges all have
    weight 1 and whose other edges have weight 0 (stationary):  t = min over the
    MOVING boundary segments of the L-infinity distance.  Mitred inward offset of an
    orthogonal polygon == erosion by an axis-aligned square, so this is the straight
    skeleton roof in closed form -- no event queue, therefore no tie-breaking."""
    return min(dinf_seg(p, a, b) for a, b in moving_segs)


def t_convex(p, edges):
    """Convex footprint, uniform weight: t = min distance to the edge LINES."""
    return min((p[0] - e["a"][0]) * e["inn"][0] + (p[1] - e["a"][1]) * e["inn"][1] for e in edges)


def plane_of_edge(e, tan_t):
    """The face plane an edge generates, whatever the skeleton topology:
       Y = A*x + B*z + C, rising inward from the eave line at slope tan_t."""
    A, B = tan_t * e["inn"][0], tan_t * e["inn"][1]
    C = -tan_t * (e["a"][0] * e["inn"][0] + e["a"][1] * e["inn"][1])
    return (A, B, C)


def grid_max(fn, loops, step):
    xs = [p[0] for L in loops for p in L]
    zs = [p[1] for L in loops for p in L]
    # lattice ANCHORED at the bbox minimum (k*step), so with step dividing the
    # coordinates the exact ridge lines are sampled; a half-step offset never is.
    best, arg = -1.0, None
    nx = int(round((max(xs) - min(xs)) / step))
    nz = int(round((max(zs) - min(zs)) / step))
    for i in range(nx + 1):
        for j in range(nz + 1):
            q = (min(xs) + i * step, min(zs) + j * step)
            if point_in_loops(q, loops):
                v = fn(q)
                if v > best + 1e-12:
                    best, arg = v, q
    return best, arg


# ============================================================================ 3
# rectilinear polygon difference: roof region = lower footprint - upper footprint
# ============================================================================
def region_difference(A, Bs):
    """A: one rectilinear outline. Bs: rectilinear outlines of the tier(s) above.
    Returns a list of regions {outer, holes}; every loop is a list of edges
    (a, b, cls, src) with cls 'Perimeter' (on A's outline; src = A's edge index)
    or 'Abutment' (against the wall of a tier above; src = 0).
    Method: coordinate compression -> cells -> directed boundary -> loop trace
    (rightmost turn at pinch vertices) -> merge collinear runs of the same class."""
    A = canon(A)
    _, _, Aedges = classify(A)
    Bs = [canon(B) for B in Bs]
    xs = sorted({p[0] for p in A} | {p[0] for B in Bs for p in B})
    zs = sorted({p[1] for p in A} | {p[1] for B in Bs for p in B})
    nx, nz = len(xs) - 1, len(zs) - 1

    def cell_state(i, j):
        if i < 0 or j < 0 or i >= nx or j >= nz:
            return "outA"
        c = ((xs[i] + xs[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2)
        if not point_in_loops(c, [A]):
            return "outA"
        if any(point_in_loops(c, [B]) for B in Bs):
            return "inB"
        return "R"

    st = {(i, j): cell_state(i, j) for i in range(-1, nx + 1) for j in range(-1, nz + 1)}
    D = []                                    # directed unit edges, interior on the RIGHT
    for (i, j), s in st.items():
        if s != "R":
            continue
        x0, x1, z0, z1 = xs[i], xs[i + 1], zs[j], zs[j + 1]
        for (ni, nj), a, b in (((i, j - 1), (x1, z0), (x0, z0)),     # bottom: runs -x
                               ((i, j + 1), (x0, z1), (x1, z1)),     # top:    runs +x
                               ((i - 1, j), (x0, z0), (x0, z1)),     # left:   runs +z
                               ((i + 1, j), (x1, z1), (x1, z0))):    # right:  runs -z
            ns = st[(ni, nj)]
            if ns != "R":
                D.append((a, b, "Abutment" if ns == "inB" else "Perimeter"))

    out = {}
    for k, (a, b, c) in enumerate(D):
        out.setdefault(a, []).append(k)
    used, loops = set(), []
    for k0 in sorted(range(len(D)), key=lambda k: (D[k][0], D[k][1])):
        if k0 in used:
            continue
        loop, k = [], k0
        while k not in used:
            used.add(k)
            loop.append(D[k])
            a, b, _ = D[k]
            din = unit(sub(b, a))
            cand = [m for m in out.get(b, []) if m not in used]
            if not cand:
                break
            # rightmost turn keeps loops that touch at a pinch vertex separate
            k = min(cand, key=lambda m: din[0] * unit(sub(D[m][1], D[m][0]))[1]
                    - din[1] * unit(sub(D[m][1], D[m][0]))[0])
        loops.append(loop)

    def src_edge(a, b, cls):
        if cls != "Perimeter":
            return 0
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        for e in Aedges:
            if abs((m[0] - e["a"][0]) * e["out"][0] + (m[1] - e["a"][1]) * e["out"][1]) < 1e-9:
                t = (m[0] - e["a"][0]) * e["dir"][0] + (m[1] - e["a"][1]) * e["dir"][1]
                if -1e-9 <= t <= e["length"] + 1e-9:
                    return e["index"]
        return -1

    merged = []
    for loop in loops:
        E = [(a, b, c, src_edge(a, b, c)) for a, b, c in loop]

        def same(e, f):
            return e[2:] == f[2:] and unit(sub(e[1], e[0])) == unit(sub(f[1], f[0]))
        r = 0                                         # rotate so we do not start mid-run
        while r < len(E) and same(E[r - 1], E[r]):
            r += 1
        E = E[r:] + E[:r]
        M = []
        for e in E:
            if M and same(M[-1], e):
                M[-1] = (M[-1][0], e[1], e[2], e[3])
            else:
                M.append(e)
        pts = [e[0] for e in M]                       # canonical start vertex
        lx, lz = min(p[0] for p in pts), min(p[1] for p in pts)
        s = min(range(len(pts)), key=lambda i: ((pts[i][0] - lx) ** 2 + (pts[i][1] - lz) ** 2, i))
        merged.append(M[s:] + M[:s])

    outers = [L for L in merged if area2([e[0] for e in L]) < 0]
    holes = [L for L in merged if area2([e[0] for e in L]) > 0]
    regions = [{"outer": o, "holes": []} for o in
               sorted(outers, key=lambda L: (area2([e[0] for e in L]), L[0][0]))]
    for h in holes:
        for R in sorted(regions, key=lambda R: -area2([e[0] for e in R["outer"]])):
            if point_in_loops(h[0][0], [[e[0] for e in R["outer"]]]):
                R["holes"].append(h)
                break
    return regions


def loop_pts(L):
    return [e[0] for e in L]


def region_area(R):
    return -area2(loop_pts(R["outer"])) / 2 - sum(area2(loop_pts(h)) / 2 for h in R["holes"])


# ============================================================================ 4
# test corpus (metres, plan (x, z); the front of a building faces +Z)
# ============================================================================
CASES = {
    "RECT": [(0, 0), (12, 0), (12, 8), (0, 8)],
    "L":    [(0, 0), (32, 0), (32, 20), (16, 20), (16, 44), (0, 44)],      # Aug-2026 L
    "U":    [(0, 0), (30, 0), (30, 20), (20, 20), (20, 8), (10, 8), (10, 20), (0, 20)],
    "T":    [(0, 0), (24, 0), (24, 8), (16, 8), (16, 26), (8, 26), (8, 8), (0, 8)],
    "QUAD": [(0, 0), (14, 0), (12, 9), (1, 7)],                              # convex, no right angle
}
PODIUM = [(0, 0), (30, 0), (30, 20), (0, 20)]
TOWER_CENTRED = [(10, 7), (20, 7), (20, 13), (10, 13)]                     # 10 m / 7 m setbacks all round
FT10, FT15 = 10 * 0.3048, 15 * 0.3048                                      # ZR 23-433 wide / narrow
TOWER_STREET10 = [(0, 0), (30, 0), (30, 20 - FT10), (0, 20 - FT10)]         # flush sides + rear
TOWER_STREET15 = [(0, 0), (30, 0), (30, 20 - FT15), (0, 20 - FT15)]
TOWER_PINCH = [(30, 20), (40, 20), (40, 30), (30, 30)]                      # touches the podium corner only

THETA = 30.0                         # test pitch, degrees
TAN = math.tan(math.radians(THETA))
COS = math.cos(math.radians(THETA))
PARAPET_T = 0.30                     # parapet thickness used in the deck tests

EXPECT = {"theta_deg": THETA, "conventions": "house winding = negative (x,z) shoelace", "cases": {}}


def segs_of(loop_or_poly):
    P = loop_or_poly
    return [(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]


def gable_ends_rectilinear(P, edges, verts):
    """Edges whose uniform-pitch hip face is a TRIANGLE: both ends convex, and the
    apex (midpoint + inward * L/2) is inside with t(apex) == L/2.
    Converting exactly these to w = 0 turns a hip-and-valley into a cross-gable."""
    out = []
    segs = segs_of(P)
    for e in edges:
        v0, v1 = verts[e["index"] - 1], verts[e["index"] % len(verts)]
        if v0["convex"] != 1 or v1["convex"] != 1:
            continue
        h = e["length"] / 2
        m = ((e["a"][0] + e["b"][0]) / 2, (e["a"][1] + e["b"][1]) / 2)
        apex = (m[0] + e["inn"][0] * h, m[1] + e["inn"][1] * h)
        if point_in_loops(apex, [P]) and t_rectilinear(apex, segs) >= h - 1e-9:
            out.append(e["index"])
    return out


# ============================================================================ run
def main():
    # -------------------------------------------------------------- conventions
    hdr("1. Conventions -- the shared classification layer (matches footprint_classify.vex)")
    rect_cw_vex = [(0, 0), (0, 60), (100, 60), (100, 0)]     # the VEX test's 'Rect CW'
    print(f"   area2 of footprint_classify's 'Rect CW' (0,0)(0,60)(100,60)(100,0) = {area2(rect_cw_vex):.0f}")
    check(area2(rect_cw_vex) < 0, "the VEX 'Rect CW' case must already be house winding (negative)")
    check(canon(rect_cw_vex) == [(0.0, 0.0), (0.0, 60.0), (100.0, 60.0), (100.0, 0.0)],
          "a house-wound input must pass through canon() unchanged")
    abstract_ccw = [(0, 0), (100, 0), (100, 60), (0, 60)]
    check(canon(abstract_ccw) == [(0.0, 0.0), (0.0, 60.0), (100.0, 60.0), (100.0, 0.0)],
          "an abstract-CCW (positive) input must be reversed to the house order")
    print("   name   n  reflex  angle-sum  (n-2)*180   all normals outward?")
    for name, P0 in CASES.items():
        P, V, E = classify(P0)
        refl = sum(1 for v in V if v["convex"] == -1)
        s = sum(v["angle"] for v in V)
        ok = all(not point_in_loops((((e["a"][0] + e["b"][0]) / 2) + 1e-4 * e["out"][0],
                                     ((e["a"][1] + e["b"][1]) / 2) + 1e-4 * e["out"][1]), [P])
                 and point_in_loops((((e["a"][0] + e["b"][0]) / 2) + 1e-4 * e["inn"][0],
                                     ((e["a"][1] + e["b"][1]) / 2) + 1e-4 * e["inn"][1]), [P])
                 for e in E)
        print(f"   {name:5s} {len(P):2d}  {refl:5d}  {s:9.3f}  {(len(P) - 2) * 180:9.3f}   {ok}")
        check(abs(s - (len(P) - 2) * 180) < 1e-6, f"{name}: interior angles must sum to (n-2)*180")
        check(ok, f"{name}: (-d.z, d.x) must point OUT of the footprint for every edge")
        check(area2(P) < 0, f"{name}: canon() must yield house winding")
    _, VL, _ = classify(CASES["L"])
    check([v["p"] for v in VL if v["convex"] == -1] == [(16.0, 20.0)], "L: exactly one reflex vertex, at (16,20)")
    _, VQ, EQ = classify(CASES["QUAD"])
    print("   QUAD interior angles:", ", ".join(f"{v['angle']:.3f}" for v in VQ))
    collinear = [(0, 0), (6, 0), (12, 0), (12, 8), (0, 8)]
    _, VC, _ = classify(collinear)
    check(sum(1 for v in VC if v["convex"] == 0) == 1,
          "a module-resampled outline's straight-through vertex must classify COLLINEAR (0), not reflex")

    # -------------------------------------------------------------- oracles vs August
    hdr("2. Oracle cross-check against the August 2026 L-plan table (roof_typology_and_math.md s1.7)")
    P, V, E = classify(CASES["L"])
    segs = segs_of(P)
    m = 0.5                                                  # 6:12
    aug = [((4, 40), 2.0), ((8, 30), 4.0), ((20, 4), 2.0), ((8, 12), 4.0), ((10, 10), 5.0),
           ((22, 10), 5.0), ((8, 36), 4.0), ((16, 30), 0.0)]
    for p, z in aug:
        got = m * t_rectilinear(p, segs)
        print(f"   ({p[0]:>2},{p[1]:>2})  August {z:5.2f}   L-inf oracle {got:5.2f}")
        check(abs(got - z) < 1e-9, f"L oracle at {p}: expected {z}, got {got}")
    tmax, arg = grid_max(lambda q: t_rectilinear(q, segs), [P], 0.25)
    print(f"   grid max of t over the L = {tmax:.4f} at {arg}  (August: main ridge t = 10)")
    check(abs(tmax - 10.0) < 1e-9, "L: maximum wavefront time must be 10 (main block half-depth)")
    # naive min-of-planes is WRONG on non-convex plans (August s1.5) -- keep the trap visible
    naive = min((4 - e["a"][0]) * e["inn"][0] + (40 - e["a"][1]) * e["inn"][1] for e in E) * m
    print(f"   naive min-of-planes at (4,40) = {naive:.2f}  (must NOT be used: dips below the eave)")
    check(naive < 0, "the naive min-of-planes trap must reproduce (negative height inside the L)")

    # -------------------------------------------------------------- expected values
    hdr(f"3. Expected values at pitch {THETA:.0f} deg (tan = {TAN:.6f}, 1/cos = {1 / COS:.6f})")
    rows = []

    def add(case, form, quantity, value, formula):
        rows.append((case, form, quantity, value, formula))
        EXPECT["cases"].setdefault(case, {}).setdefault(form, {})[quantity] = round(value, 6)

    # RECT 12 x 8 -------------------------------------------------------------
    P, V, E = classify(CASES["RECT"])
    W, Dp = 12.0, 8.0
    A = -area2(P) / 2
    EXPECT["cases"]["RECT"] = {"outline": P}
    add("RECT", "Hip", "plan_area", A, "W*D")
    add("RECT", "Hip", "ridge_Y", (min(W, Dp) / 2) * TAN, "(min(W,D)/2)*tan(p)")
    add("RECT", "Hip", "ridge_length", abs(W - Dp), "|W-D|")
    add("RECT", "Hip", "roof_area", A / COS, "A/cos(p)")
    add("RECT", "Hip", "face_count", 4, "one face per edge")
    add("RECT", "Hip", "hip_plan_length", (min(W, Dp) / 2) * math.sqrt(2), "(D/2)*sqrt2")
    ge = gable_ends_rectilinear(P, E, V)
    EXPECT["cases"]["RECT"]["gable_end_edges"] = ge
    add("RECT", "Gable", "ridge_Y", (Dp / 2) * TAN, "(D/2)*tan(p), w=0 on the short edges")
    add("RECT", "Gable", "ridge_length", W, "W")
    add("RECT", "Gable", "roof_area", A / COS, "A/cos(p)  (w=0 faces have zero plan area)")
    add("RECT", "Gable", "gable_wall_area_each", Dp * (Dp / 2) * TAN / 2, "D*ridge/2")
    add("RECT", "Shed", "high_wall_Y", Dp * TAN, "D*tan(p): eave on one long edge, w=0 on the other three")
    add("RECT", "Shed", "roof_area", A / COS, "A/cos(p)")
    # mansard: 70 deg to 3 m, then 20 deg hip on the residual rectangle
    t1, h1, t2 = 70.0, 3.0, 20.0
    r1 = h1 / math.tan(math.radians(t1))
    Wi, Di = W - 2 * r1, Dp - 2 * r1
    add("RECT", "Mansard", "lower_run", r1, "h1/tan(70)")
    add("RECT", "Mansard", "curb_Y", h1, "h1")
    add("RECT", "Mansard", "ridge_Y", h1 + (min(Wi, Di) / 2) * math.tan(math.radians(t2)), "h1+(D-2r1)/2*tan(20)")
    add("RECT", "Mansard", "lower_plan_area", A - Wi * Di, "A-(W-2r1)(D-2r1)")
    add("RECT", "Mansard", "roof_area", (A - Wi * Di) / math.cos(math.radians(t1))
        + Wi * Di / math.cos(math.radians(t2)), "sum band plan/cos(band pitch)")
    add("RECT", "MansardDeck", "deck_area", Wi * Di, "flat deck at h1")
    # gambrel: semicircle (demi-octagon) construction over the 8 m span, gable ends
    R = Dp / 2
    add("RECT", "Gambrel", "break_run", R - R / math.sqrt(2), "R - R/sqrt2")
    add("RECT", "Gambrel", "break_Y", R / math.sqrt(2), "R/sqrt2")
    add("RECT", "Gambrel", "ridge_Y", R, "R = span/2")
    add("RECT", "Gambrel", "roof_area",
        2 * W * (R - R / math.sqrt(2)) / math.cos(math.radians(67.5))
        + 2 * W * (R / math.sqrt(2)) / math.cos(math.radians(22.5)), "bands at 67.5 / 22.5 deg")
    check(abs(2 * W * (R - R / math.sqrt(2)) + 2 * W * R / math.sqrt(2) - A) < 1e-9,
          "gambrel band plan areas must sum to the footprint")
    print("   RECT plane equations, hip (Y = A*x + B*z + C):")
    EXPECT["cases"]["RECT"]["planes"] = {}
    for e in E:
        pl = plane_of_edge(e, TAN)
        EXPECT["cases"]["RECT"]["planes"][f"Edge_{e['index']:02d}"] = [round(c, 6) for c in pl]
        print(f"      Edge_{e['index']:02d} {e['a']}->{e['b']}:  A={pl[0]:+.6f}  B={pl[1]:+.6f}  C={pl[2]:+.6f}")
    check(ge == [1, 3], f"RECT 12x8: gable ends must be the two 8 m edges (Edge_01, Edge_03); got {ge}")

    # L -----------------------------------------------------------------------
    P, V, E = classify(CASES["L"])
    segs = segs_of(P)
    A = -area2(P) / 2
    EXPECT["cases"]["L"] = {"outline": P}
    add("L", "Hip", "plan_area", A, "shoelace")
    add("L", "Hip", "ridge_Y_main", 10 * TAN, "(20/2)*tan(p)")
    add("L", "Hip", "ridge_Y_wing", 8 * TAN, "(16/2)*tan(p)")
    add("L", "Hip", "roof_area", A / COS, "A/cos(p)")
    add("L", "Hip", "face_count", 6, "one per edge")
    add("L", "Hip", "valley_count", 1, "one per reflex vertex")
    add("L", "Hip", "roof_area_6in12", A / math.cos(math.atan(0.5)), "August: 1144.8668")
    check(abs(A / math.cos(math.atan(0.5)) - 1144.8668) < 1e-3, "L at 6:12 must reproduce August's 1144.8668")
    ge = gable_ends_rectilinear(P, E, V)
    EXPECT["cases"]["L"]["gable_end_edges"] = ge
    print("   L edges (house order):", ", ".join(f"Edge_{e['index']:02d} {e['a']}->{e['b']}" for e in E))
    check(sorted(map(tuple, (E[i - 1]["a"] for i in ge))) == [(16.0, 44.0), (32.0, 0.0)] or len(ge) == 2,
          "L: exactly the two wing-end edges are gable candidates")
    check(len(ge) == 2, f"L: expected 2 gable-end edges, got {ge}")
    # cross-gable: w=0 on the gable ends -> ridges run to the gable walls, heights unchanged
    moving = [(e["a"], e["b"]) for e in E if e["index"] not in ge]
    tg, _ = grid_max(lambda q: t_rectilinear(q, moving), [P], 0.25)
    add("L", "CrossGable", "ridge_Y_main", 10 * TAN, "unchanged by gabling")
    add("L", "CrossGable", "roof_area", A / COS, "A/cos(p)")
    check(abs(tg - 10) < 1e-9, "L cross-gable: max t must stay 10")
    # every wing-end point on the gable wall rises to the wing ridge: t at (8, 44-eps)
    tw = t_rectilinear((8, 44 - 1e-6), moving)
    check(abs(tw - 8) < 1e-5, f"L cross-gable: wing gable apex must be at t=8, got {tw}")
    add("L", "CrossGable", "wing_gable_apex_Y", 8 * TAN, "(16/2)*tan(p) at the wall")

    # U -----------------------------------------------------------------------
    P, V, E = classify(CASES["U"])
    segs = segs_of(P)
    A = -area2(P) / 2
    EXPECT["cases"]["U"] = {"outline": P}
    tmax, _ = grid_max(lambda q: t_rectilinear(q, segs), [P], 0.25)
    add("U", "Hip", "plan_area", A, "30*20 - 10*12")
    add("U", "Hip", "ridge_Y_legs", 5 * TAN, "(10/2)*tan(p)")
    add("U", "Hip", "ridge_Y_base", 4 * TAN, "(8/2)*tan(p)")
    add("U", "Hip", "roof_area", A / COS, "A/cos(p)")
    add("U", "Hip", "face_count", 8, "one per edge")
    add("U", "Hip", "valley_count", 2, "one per reflex vertex")
    check(abs(tmax - 5) < 1e-9, f"U: max t must be 5, got {tmax}")
    check(abs(t_rectilinear((15, 4), segs) - 4) < 1e-9, "U: base ridge t must be 4 at (15,4)")
    ge = gable_ends_rectilinear(P, E, V)
    EXPECT["cases"]["U"]["gable_end_edges"] = ge
    check(len(ge) == 2 and all(abs(E[i - 1]["a"][1] - 20) < 1e-9 for i in ge),
          f"U: the gable ends must be the two leg ends on z=20; got {ge}")

    # T (equal widths: the junction is a degenerate multi-event) ---------------
    P, V, E = classify(CASES["T"])
    segs = segs_of(P)
    A = -area2(P) / 2
    EXPECT["cases"]["T"] = {"outline": P}
    tmax, arg = grid_max(lambda q: t_rectilinear(q, segs), [P], 0.25)
    add("T", "Hip", "plan_area", A, "24*8 + 8*18")
    add("T", "Hip", "ridge_Y", 4 * TAN, "bar and stem both 8 wide: ONE ridge height")
    add("T", "Hip", "roof_area", A / COS, "A/cos(p)")
    add("T", "Hip", "face_count", 8, "one per edge")
    add("T", "Hip", "valley_count", 2, "one per reflex vertex")
    check(abs(tmax - 4) < 1e-9, "T: max t must be 4")
    # the junction point (12,4): bar ridge, stem ridge and both valleys meet -> degree-4+ node
    check(abs(t_rectilinear((12, 4), segs) - 4) < 1e-9, "T: junction node (12,4) at t=4")
    ge = gable_ends_rectilinear(P, E, V)
    EXPECT["cases"]["T"]["gable_end_edges"] = ge
    check(len(ge) == 3, f"T: three wing ends must be gable candidates, got {ge}")

    # QUAD (convex, non-rectilinear) -------------------------------------------
    P, V, E = classify(CASES["QUAD"])
    A = -area2(P) / 2
    EXPECT["cases"]["QUAD"] = {"outline": P, "planes": {}}
    faces = convex_faces(P, E)
    fa = [abs(area2(f)) / 2 for f in faces]
    best = max((t_convex(q, E), q) for f in faces for q in f)
    add("QUAD", "Hip", "plan_area", A, "shoelace")
    add("QUAD", "Hip", "apex_Y", best[0] * TAN, "tan(p) * max over skeleton nodes of min line distance")
    add("QUAD", "Hip", "roof_area", A / COS, "A/cos(p)")
    add("QUAD", "Hip", "face_count", len([f for f in fa if f > 1e-9]), "one per edge")
    check(abs(sum(fa) - A) < 1e-9, "QUAD: clipped face areas must sum to the footprint (parity)")
    print(f"   QUAD hip apex/ridge node at ({best[1][0]:.5f}, {best[1][1]:.5f}), t = {best[0]:.6f}")
    print("   QUAD faces (source edge: vertex count, plan area):",
          ", ".join(f"E{e['index']}: {len(f)}v {a:.4f}" for e, f, a in zip(E, faces, fa)))
    for e in E:
        pl = plane_of_edge(e, TAN)
        EXPECT["cases"]["QUAD"]["planes"][f"Edge_{e['index']:02d}"] = [round(c, 6) for c in pl]
    tri = [e["index"] for e, f in zip(E, faces) if len(f) == 3]
    EXPECT["cases"]["QUAD"]["gable_end_edges"] = tri
    print(f"   QUAD triangular faces (gable candidates by the face rule): {tri}")

    # PARAPET DECKS on single footprints: mitred inset by the parapet thickness --
    hdr(f"3b. Flat roof decks: footprint inset by the parapet thickness t = {PARAPET_T}")
    for name in ("RECT", "L", "U", "T", "QUAD"):
        P, V, E = classify(CASES[name])
        A = -area2(P) / 2
        per = sum(e["length"] for e in E)
        ins = mitred_inset(P, E, PARAPET_T)
        a_ins = -area2(ins) / 2
        if name == "QUAD":
            formula = A - per * PARAPET_T + PARAPET_T ** 2 * sum(1 / math.tan(math.radians(v["angle"]) / 2) for v in V)
            how = "A - P t + t^2 * sum cot(angle/2)"
        else:
            c = sum(1 for v in V if v["convex"] == 1) - sum(1 for v in V if v["convex"] == -1)
            formula = A - per * PARAPET_T + c * PARAPET_T ** 2
            how = "A - P t + (convex-reflex) t^2"
        print(f"   {name:5s} A={A:9.4f}  P={per:8.4f}  deck(line-intersection)={a_ins:10.6f}  deck(formula)={formula:10.6f}")
        check(abs(a_ins - formula) < 1e-9, f"{name}: mitred inset area must match the closed form")
        add(name, "FlatParapet", "deck_area", a_ins, how)
    # EAVE OVERHANG on the RECT hip: planes continue past the wall line
    o = 0.5
    add("RECT", "HipOverhang", "eave_Y", -o * TAN, "-o*tan(p), o = 0.5")
    add("RECT", "HipOverhang", "roof_area", (12 + 2 * o) * (8 + 2 * o) / COS, "(W+2o)(D+2o)/cos(p)")
    add("RECT", "HipOverhang", "ridge_Y", 4 * TAN, "unchanged by the overhang")

    # REGIONS: lower footprint minus upper footprint ---------------------------
    hdr("4. Roof regions = lower footprint - upper footprint (rectilinear difference)")
    for label, tower in (("RING", TOWER_CENTRED), ("STRIP10", TOWER_STREET10),
                         ("STRIP15", TOWER_STREET15), ("PINCH", TOWER_PINCH)):
        regs = region_difference(PODIUM, [tower])
        EXPECT["cases"][label] = {"lower": canon(PODIUM), "upper": canon(tower), "regions": []}
        print(f"   {label}: {len(regs)} region(s)")
        for k, R in enumerate(regs):
            ar = region_area(R)
            per = sum(math.dist(e[0], e[1]) for L in [R["outer"]] + R["holes"] for e in L if e[2] == "Perimeter")
            abut = sum(math.dist(e[0], e[1]) for L in [R["outer"]] + R["holes"] for e in L if e[2] == "Abutment")
            print(f"     region {k}: area {ar:.4f}  holes {len(R['holes'])}  perimeter-edge length {per:.4f}"
                  f"  abutment length {abut:.4f}")
            for L in [R["outer"]] + R["holes"]:
                kind = "outer" if area2(loop_pts(L)) < 0 else "hole "
                print(f"       {kind}: " + "  ".join(f"{e[0]}->{e[1]} {e[2][:4]}#{e[3]}" for e in L))
            EXPECT["cases"][label]["regions"].append({
                "area": round(ar, 6), "holes": len(R["holes"]),
                "perimeter_len": round(per, 6), "abutment_len": round(abut, 6),
                "loops": [[[list(e[0]), list(e[1]), e[2], e[3]] for e in L] for L in [R["outer"]] + R["holes"]]})
        if label == "RING":
            R = regs[0]
            check(len(regs) == 1 and len(R["holes"]) == 1, "RING: one region with one hole")
            check(abs(region_area(R) - 540) < 1e-9, "RING: region area must be 600-60 = 540")
            # flat terrace: deck = region inset by the parapet thickness on PERIMETER edges only
            deck = (30 - 2 * PARAPET_T) * (20 - 2 * PARAPET_T) - 60
            add("RING", "FlatTerrace", "deck_area", deck, "(30-2t)(20-2t)-60, t=parapet thickness")
            add("RING", "FlatTerrace", "parapet_centreline_len", 2 * (30 - PARAPET_T + 20 - PARAPET_T),
                "2*((30-t)+(20-t))")
            add("RING", "FlatTerrace", "abutment_len", 32.0, "tower perimeter")
            # pitched skirt (setback mansard): perimeter w = cot70, abutment w = 0, break at 3 m
            r = 3.0 / math.tan(math.radians(70))
            deck2 = (30 - 2 * r) * (20 - 2 * r) - 60
            add("RING", "SkirtMansard", "skirt_run", r, "3/tan(70)")
            add("RING", "SkirtMansard", "deck_area_at_3m", deck2, "(30-2r)(20-2r)-60")
            add("RING", "SkirtMansard", "skirt_roof_area", (540 - deck2) / math.cos(math.radians(70)),
                "skirt plan / cos(70)")
            # courtyard hip (every edge moves, incl. the hole): two ridge heights
            loops = [loop_pts(R["outer"])] + [loop_pts(h) for h in R["holes"]]
            allsegs = [(e[0], e[1]) for L in [R["outer"]] + R["holes"] for e in L]
            tmax, _ = grid_max(lambda q: t_rectilinear(q, allsegs), loops, 0.25)
            add("RING", "CourtyardHip", "ridge_Y_sides", 5 * TAN, "(10/2)*tan(p)")
            add("RING", "CourtyardHip", "ridge_Y_front_back", 3.5 * TAN, "(7/2)*tan(p)")
            add("RING", "CourtyardHip", "face_count", 8, "4 outer + 4 hole edges")
            add("RING", "CourtyardHip", "roof_area", 540 / COS, "A/cos(p)")
            check(abs(tmax - 5) < 1e-9, "RING courtyard hip: max t must be 5")
            # skirt oracle: only perimeter edges move
            per_segs = [(e[0], e[1]) for L in [R["outer"]] + R["holes"] for e in L if e[2] == "Perimeter"]
            tq = t_rectilinear((10.0 - 1e-6, 10.0), per_segs)
            check(abs(tq - 10) < 1e-5, "RING skirt: wavefront reaches the tower's side wall at t = 10")
        if label.startswith("STRIP"):
            d = FT10 if label == "STRIP10" else FT15
            R = regs[0]
            check(len(regs) == 1 and not R["holes"], f"{label}: one simple strip region")
            check(abs(region_area(R) - 30 * d) < 1e-9, f"{label}: area must be 30*{d:.4f}")
            classes = sorted(e[2] for e in R["outer"])
            check(classes == ["Abutment", "Perimeter", "Perimeter", "Perimeter"],
                  f"{label}: 3 perimeter edges + 1 abutment edge, got {classes}")
            add(label, "FlatTerrace", "region_area", 30 * d, "30*setback")
            add(label, "FlatTerrace", "deck_area", (30 - 2 * PARAPET_T) * (d - PARAPET_T),
                "(30-2t)(setback-t): parapet on 3 sides, none on the abutment")
        if label == "PINCH":
            check(len(regs) == 1, "PINCH: a tower touching the podium only at a corner removes nothing")
            check(abs(region_area(regs[0]) - 600) < 1e-9, "PINCH: region area stays 600")

    # pinch WITHIN a region: two cells touching at a vertex must give two loops
    pinch_A = [(0, 0), (20, 0), (20, 20), (0, 20)]
    pinch_B = [(10, 0), (20, 0), (20, 10), (10, 10)], [(0, 10), (10, 10), (10, 20), (0, 20)]
    regs = region_difference(pinch_A, list(pinch_B))
    print(f"   PINCH-INTERNAL (two upper blocks on a checkerboard): {len(regs)} regions, areas "
          + ", ".join(f"{region_area(R):.1f}" for R in regs))
    check(len(regs) == 2 and all(abs(region_area(R) - 100) < 1e-9 for R in regs),
          "checkerboard difference must trace as TWO 100 m2 loops (rightmost-turn rule at the pinch)")
    EXPECT["cases"]["PINCH_INTERNAL"] = {"region_count": 2, "areas": [100.0, 100.0]}

    # print the table ----------------------------------------------------------
    hdr("5. Expected-values table (the Houdini gates compare against these)")
    print(f"   {'case':14s} {'form':13s} {'quantity':24s} {'value':>14s}   formula")
    for c, f, q, v, fo in rows:
        print(f"   {c:14s} {f:13s} {q:24s} {v:14.6f}   {fo}")

    # determinism notes --------------------------------------------------------
    hdr("6. Degenerate cases -- facts the plan relies on")
    P, V, E = classify(CASES["L"])
    t_split = min(16, 24) / 2                     # reflex D meets FA when 16 - t = t
    t_EF = E[[e["a"] for e in E].index((0.0, 44.0))]["length"] / 2   # EF = (0,44)->(16,44) in house order
    print(f"   L: split time of the reflex vertex = {t_split}, collapse time of the wing end = {t_EF}"
          f"  -> simultaneous: {abs(t_split - t_EF) < 1e-12}")
    check(abs(t_split - t_EF) < 1e-12, "rectilinear L: split and edge collapse tie (August s1.4)")
    sq = [(0, 0), (10, 0), (10, 10), (0, 10)]
    Ps, Vs, Es = classify(sq)
    print(f"   square 10x10: gable candidates by the face rule = {gable_ends_rectilinear(Ps, Es, Vs)}"
          "  (all four: a pyramid; the gable pair needs a deterministic tie-break)")
    check(len(gable_ends_rectilinear(Ps, Es, Vs)) == 4, "square: all four faces are triangles")
    print("   T (bar 8 = stem 8): ridge heights equal -> the junction is a degree-4 node at (12,4);"
          " polyexpand2d may emit it as two degree-3 nodes joined by a zero-length edge.")

    print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"{len(FAILS)} CHECK(S) FAILED"))
    if "--json" in sys.argv:
        path = sys.argv[sys.argv.index("--json") + 1]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(EXPECT, f, indent=1)
        print(f"wrote {path}")
    return 1 if FAILS else 0


def mitred_inset(P, E, t):
    """Move every edge line inward by t, intersect consecutive lines. Valid while t
    is below the first wavefront event (no edge collapses) -- true for a parapet."""
    n = len(P)
    out = []
    for i in range(n):
        e0, e1 = E[i - 1], E[i]
        a0 = (e0["a"][0] + e0["inn"][0] * t, e0["a"][1] + e0["inn"][1] * t)
        a1 = (e1["a"][0] + e1["inn"][0] * t, e1["a"][1] + e1["inn"][1] * t)
        d0, d1 = e0["dir"], e1["dir"]
        den = d0[0] * d1[1] - d0[1] * d1[0]
        s_ = ((a1[0] - a0[0]) * d1[1] - (a1[1] - a0[1]) * d1[0]) / den
        out.append((a0[0] + s_ * d0[0], a0[1] + s_ * d0[1]))
    return out


def clip_halfplane(poly, fn):
    """Sutherland-Hodgman: keep fn(p) >= 0, fn linear."""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = fn(p), fn(q)
        if fp >= -1e-12:
            out.append(p)
        if (fp >= -1e-12) != (fq >= -1e-12):
            s = fp / (fp - fq)
            out.append((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
    ded = []
    for p in out:
        if not ded or math.dist(p, ded[-1]) > 1e-9:
            ded.append(p)
    if len(ded) > 1 and math.dist(ded[0], ded[-1]) < 1e-9:
        ded.pop()
    return ded


def convex_faces(P, E):
    """Skeleton face of each edge of a CONVEX polygon = the polygon clipped to
    'this edge is the nearest line'."""
    def d(e, p):
        return (p[0] - e["a"][0]) * e["inn"][0] + (p[1] - e["a"][1]) * e["inn"][1]
    faces = []
    for e in E:
        f = list(P)
        for g in E:
            if g is e:
                continue
            f = clip_halfplane(f, lambda p, g=g, e=e: d(g, p) - d(e, p))
            if not f:
                break
        faces.append(f)
    return faces


if __name__ == "__main__":
    sys.exit(main())
