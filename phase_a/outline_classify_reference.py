"""outline_classify_reference.py -- pure-Python reference for AB::OutlineClassify::1.0 (Phase A1).

Independent of the VEX: same SPEC (roof_build_plan_v001.md s2.4, s3.1), separate code. Writes the expected
output for every test case to outline_classify_expected.json, which the Houdini test compares against.

    python outline_classify_reference.py

Conventions (from footprint_classify.vex / roof_reference_v001.py):
  shoelace area2 on (x,z); OUTER loops negative ("CCW from above"), HOLES positive;
  edge_out = (-d.z, d.x) points out of the material; convex corner turns negative;
  start vertex = nearest the loop's bbox minimum; loops ordered outers-then-holes by start (x, z).
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))

def area2(P):
    n = len(P)
    return sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))

def unit(v):
    L = math.hypot(*v)
    return (v[0] / L, v[1] / L)

def inside(q, L):
    c = False
    for i in range(len(L)):
        (x1, z1), (x2, z2) = L[i], L[(i + 1) % len(L)]
        if (z1 > q[1]) != (z2 > q[1]):
            if x1 + (q[1] - z1) * (x2 - x1) / (z2 - z1) > q[0]:
                c = not c
    return c

def segx(a, b, c, d):
    d1 = (d[0]-c[0])*(a[1]-c[1]) - (d[1]-c[1])*(a[0]-c[0])
    d2 = (d[0]-c[0])*(b[1]-c[1]) - (d[1]-c[1])*(b[0]-c[0])
    d3 = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    d4 = (b[0]-a[0])*(d[1]-a[1]) - (b[1]-a[1])*(d[0]-a[0])
    return ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)) and abs(d1) > 1e-12 and abs(d2) > 1e-12

def classify(loops, roles=None, dissolve=True, coll_deg=0.01, derive_street=False, front=(0.0, 1.0)):
    """loops: list of [(x,z),...]; roles: parallel list of per-vertex role strings (edge i -> i+1) or None."""
    roles = roles or [[""] * len(L) for L in loops]
    data = []
    for L, R in zip(loops, roles):
        P, Rr = [tuple(map(float, p)) for p in L], list(R)
        if len(P) < 3:
            raise ValueError("fewer than 3 points")
        for i in range(len(P)):
            if math.dist(P[i], P[(i + 1) % len(P)]) < 1e-5:
                raise ValueError("duplicate consecutive points")
        if dissolve:
            changed = True
            while changed and len(P) > 3:
                changed = False
                m = len(P)
                for i in range(m):
                    a, b, c = P[i - 1], P[i], P[(i + 1) % m]
                    d1, d2 = unit((b[0]-a[0], b[1]-a[1])), unit((c[0]-b[0], c[1]-b[1]))
                    ang = math.degrees(math.acos(max(-1, min(1, d1[0]*d2[0] + d1[1]*d2[1]))))
                    if ang <= coll_deg and Rr[i - 1] == Rr[i]:
                        del P[i]; del Rr[i]; changed = True; break
        data.append((P, Rr))
    # self / cross intersection
    for li, (P, _) in enumerate(data):
        m = len(P)
        for i in range(m):
            for j in range(i + 2, m):
                if i == 0 and j == m - 1:
                    continue
                if segx(P[i], P[(i+1) % m], P[j], P[(j+1) % m]):
                    raise ValueError("self-intersection")
        for lk in range(li + 1, len(data)):
            Q = data[lk][0]
            for i in range(m):
                for j in range(len(Q)):
                    if segx(P[i], P[(i+1) % m], Q[j], Q[(j+1) % len(Q)]):
                        raise ValueError("loops cross")
    holes = [sum(inside(P[0], data[k][0]) for k in range(len(data)) if k != li) % 2
             for li, (P, _) in enumerate(data)]
    out_loops, total = [], 0.0
    for (P, R), hole in zip(data, holes):
        m = len(P)
        a2 = area2(P)
        if (not hole and a2 > 0) or (hole and a2 < 0):
            rP = [P[0]] + P[:0:-1]
            rR = []
            for j in range(m):
                a, b = rP[j], rP[(j + 1) % m]
                i = next(i for i in range(m) if P[i] == b and P[(i + 1) % m] == a)
                rR.append(R[i])
            P, R, a2 = rP, rR, -a2
        total += a2
        lx, lz = min(p[0] for p in P), min(p[1] for p in P)
        best, st = 1e30, 0
        for i, p in enumerate(P):
            d = (p[0]-lx)**2 + (p[1]-lz)**2
            if d < best - 1e-9:
                best, st = d, i
        P, R = P[st:] + P[:st], R[st:] + R[:st]
        out_loops.append((hole, P, R))
    out_loops.sort(key=lambda t: (t[0], t[1][0][0], t[1][0][1]))
    res = {"outline_area": total / 2.0, "loops": []}
    cos45 = math.cos(math.radians(45))
    fl = math.hypot(*front); fdir = (front[0]/fl, front[1]/fl)
    for lid, (hole, P, R) in enumerate(out_loops):
        m = len(P)
        corners, edges = [], []
        for i in range(m):
            prev, cur, nxt = P[i - 1], P[i], P[(i + 1) % m]
            din, dout = unit((cur[0]-prev[0], cur[1]-prev[1])), unit((nxt[0]-cur[0], nxt[1]-cur[1]))
            turn = din[0]*dout[1] - din[1]*dout[0]
            interior = math.degrees(math.acos(max(-1, min(1, -(din[0]*dout[0] + din[1]*dout[1])))))
            if turn > 0:
                interior = 360 - interior
            cvx = 0 if abs(turn) < 1e-9 else (1 if turn < 0 else -1)
            if cvx == 0:
                interior = 180.0
            corners.append({"index": i + 1, "p": cur, "angle": interior, "convex": cvx})
        for i in range(m):
            a, b = P[i], P[(i + 1) % m]
            d = unit((b[0]-a[0], b[1]-a[1]))
            out = (-d[1], d[0])
            role = R[i] or ("Street" if derive_street and out[0]*fdir[0] + out[1]*fdir[1] > cos45 else "Exterior")
            edges.append({"index": i + 1, "a": a, "b": b, "length": math.dist(a, b), "dir": d, "out": out,
                          "role": role})
        res["loops"].append({"loop_id": lid, "is_hole": hole, "corners": corners, "edges": edges})
    return res

# --------------------------------------------------------------------------------------------- cases
CASES = {
    "RECT":         dict(loops=[[(0, 0), (12, 0), (12, 8), (0, 8)]]),
    "L":            dict(loops=[[(0, 0), (32, 0), (32, 20), (16, 20), (16, 44), (0, 44)]]),
    "U":            dict(loops=[[(0, 0), (30, 0), (30, 20), (20, 20), (20, 8), (10, 8), (10, 20), (0, 20)]]),
    "T":            dict(loops=[[(0, 0), (24, 0), (24, 8), (16, 8), (16, 26), (8, 26), (8, 8), (0, 8)]]),
    "QUAD":         dict(loops=[[(0, 0), (14, 0), (12, 9), (1, 7)]]),
    "COLLINEAR":    dict(loops=[[(0, 0), (6, 0), (12, 0), (12, 8), (0, 8)]]),
    "COLLINEAR_KEEP": dict(loops=[[(0, 0), (6, 0), (12, 0), (12, 8), (0, 8)]], dissolve=False),
    "RECT_CW_VEX":  dict(loops=[[(0, 0), (0, 60), (100, 60), (100, 0)]]),
    "ABSTRACT_CCW": dict(loops=[[(0, 0), (100, 0), (100, 60), (0, 60)]]),
    "COURTYARD":    dict(loops=[[(0, 0), (40, 0), (40, 30), (0, 30)], [(10, 10), (30, 10), (30, 20), (10, 20)]]),
    "TWO_TOWERS":   dict(loops=[[(50, 0), (60, 0), (60, 10), (50, 10)], [(0, 0), (10, 0), (10, 10), (0, 10)]]),
    # role transport: roles authored on an abstract-CCW (must be reversed) rectangle, edge (0,0)->(100,0) = Street
    "ROLE_REVERSAL": dict(loops=[[(0, 0), (100, 0), (100, 60), (0, 60)]],
                          roles=[["Street", "Party", "Rear", "Party2"]]),
    # start-vertex normalisation: same shapes, input starting at a different vertex
    "RECT_START_ROTATED": dict(loops=[[(12, 8), (0, 8), (0, 0), (12, 0)]]),
    "L_START_ROTATED":    dict(loops=[[(16, 44), (0, 44), (0, 0), (32, 0), (32, 20), (16, 20)]]),
    "DERIVE_STREET": dict(loops=[[(0, 0), (12, 0), (12, 8), (0, 8)]], derive_street=True),
}
MALFORMED = {
    "duplicate pt": [[(0, 0), (100, 0), (100, 0), (100, 60), (0, 60)]],
    "bowtie":       [[(0, 0), (100, 0), (0, 60), (100, 60)]],
    "two points":   [[(0, 0), (100, 0)]],
    "crossing loops": [[(0, 0), (40, 0), (40, 30), (0, 30)], [(30, 10), (60, 10), (60, 20), (30, 20)]],
    # non-planar and open are built in Houdini (they cannot be expressed as 2D loops)
}

def main():
    exp = {"cases": {}, "malformed": {}}
    print("case            loops  edges  area     angle-sum check   reflex")
    for name, c in CASES.items():
        r = classify(c["loops"], c.get("roles"), c.get("dissolve", True), derive_street=c.get("derive_street", False))
        exp["cases"][name] = {"input": c, "expected": r}
        for L in r["loops"]:
            n = len(L["corners"]); s = sum(k["angle"] for k in L["corners"])
            want = (n - 2) * 180 if not L["is_hole"] else (n + 2) * 180
            assert abs(s - want) < 1e-6, (name, s, want)
        ne = sum(len(L["edges"]) for L in r["loops"])
        refl = sum(1 for L in r["loops"] for k in L["corners"] if k["convex"] == -1)
        print(f"{name:15s} {len(r['loops']):5d} {ne:6d} {r['outline_area']:9.2f}   ok            {refl}")
    rr = exp["cases"]["ROLE_REVERSAL"]["expected"]["loops"][0]["edges"]
    street = [e for e in rr if e["role"] == "Street"][0]
    assert {tuple(street["a"]), tuple(street["b"])} == {(0.0, 0.0), (100.0, 0.0)}, "role must stay on its physical edge"
    print("ROLE_REVERSAL: 'Street' stays on the physical edge (0,0)-(100,0) after reversal  ok")
    for name, loops in MALFORMED.items():
        try:
            classify(loops)
            raise SystemExit(f"MALFORMED '{name}' was accepted")
        except ValueError as e:
            exp["malformed"][name] = {"loops": loops, "error": str(e)}
            print(f"malformed {name:15s} rejected: {e}")
    json.dump(exp, open(os.path.join(HERE, "outline_classify_expected.json"), "w"), indent=1)
    print("wrote outline_classify_expected.json")

if __name__ == "__main__":
    main()
