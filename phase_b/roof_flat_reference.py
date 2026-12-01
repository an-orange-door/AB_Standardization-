"""roof_flat_reference.py -- Phase B1 reference for AB::Roof::1.0 (flat roof + parapet + deck).

Pure Python, double precision, no Houdini.   python roof_flat_reference.py

Every edge of the outline moves inward by ITS OWN distance (parapet thickness, or 0 for no parapet / an
abutment). Neighbouring edge lines are intersected; parallel neighbours with different distances give a jog.
The plan's gate numbers (roof_build_plan_v001.md S2 and 5.1) are typed below as PLAN and asserted against
this implementation, so the reference is itself checked before the HDA is checked against it.
"""
import math

T_DEFAULT, H_DEFAULT = 0.30, 1.10

def area2(P):
    return sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))

def on_segment(p, a, b, tol=1e-6):
    ab = (b[0] - a[0], b[1] - a[1]); l2 = ab[0] ** 2 + ab[1] ** 2
    u = max(0.0, min(1.0, ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / l2))
    return math.hypot(p[0] - a[0] - u * ab[0], p[1] - a[1] - u * ab[1]) < tol

def inside(p, rings):
    c = False
    for R in rings:
        for i in range(len(R)):
            a, b = R[i], R[(i + 1) % len(R)]
            if (a[1] > p[1]) != (b[1] > p[1]) and a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) > p[0]:
                c = not c
    return c

def roof_flat(loops, holes=(), T=T_DEFAULT, H=H_DEFAULT, mode=0, street=(), abut=()):
    """loops: point lists (x, z), any winding. holes: indices of the loops that are holes.
    street / abut: points lying ON the edges that are Street / Abutment."""
    out = {"deck_area": 0.0, "top_area": 0.0, "perimeter": 0.0, "edges": 0, "caps": 0, "parapet_edges": 0,
           "roof_edge": {}, "deck_edge": {}, "outline": [], "deck": []}
    a2sum = 0.0
    for li, L in enumerate(loops):
        P = [tuple(map(float, p)) for p in L]
        hole = li in holes
        if (area2(P) > 0) != hole:                  # house winding: outers negative, holes positive
            P = [P[0]] + P[:0:-1]
        n = len(P)
        E = []
        for i in range(n):
            a, b = P[i], P[(i + 1) % n]
            ln = math.hypot(b[0] - a[0], b[1] - a[1])
            d = ((b[0] - a[0]) / ln, (b[1] - a[1]) / ln)
            o = (-d[1], d[0])                       # (-dir.z, dir.x): away from the roof
            is_abut = any(on_segment(q, a, b) for q in abut)
            is_street = any(on_segment(q, a, b) for q in street)
            par = (not is_abut) and H > 0 and T > 0 and (mode == 0 or (mode == 1 and is_street))
            E.append({"a": a, "b": b, "d": d, "o": o, "len": ln, "abut": is_abut, "par": par, "t": T if par else 0.0})
        for i in range(n):
            e0, e1 = E[i - 1], E[i]
            a0 = (e0["a"][0] - e0["o"][0] * e0["t"], e0["a"][1] - e0["o"][1] * e0["t"])
            a1 = (e1["a"][0] - e1["o"][0] * e1["t"], e1["a"][1] - e1["o"][1] * e1["t"])
            den = e0["d"][0] * e1["d"][1] - e0["d"][1] * e1["d"][0]
            if abs(den) < 1e-12:
                e0["eb"] = (e1["a"][0] - e0["o"][0] * e0["t"], e1["a"][1] - e0["o"][1] * e0["t"])
                e1["sa"] = a1
            else:
                u = ((a1[0] - a0[0]) * e1["d"][1] - (a1[1] - a0[1]) * e1["d"][0]) / den
                x = (a0[0] + u * e0["d"][0], a0[1] + u * e0["d"][1])
                e0["eb"] = x; e1["sa"] = x
        ring = []
        for i in range(n):
            e, en, ep = E[i], E[(i + 1) % n], E[i - 1]
            ring.append(e["sa"])
            jog = math.hypot(e["eb"][0] - en["sa"][0], e["eb"][1] - en["sa"][1]) > 1e-9
            if jog:
                ring.append(e["eb"])
                out["deck_edge"]["Parapet"] = out["deck_edge"].get("Parapet", 0) + 1
            cls = "Abutment" if e["abut"] else ("Parapet" if e["par"] else "Open")
            out["deck_edge"][cls] = out["deck_edge"].get(cls, 0) + 1
            rcls = "Parapet" if e["par"] else ("Abutment" if e["abut"] else "Eave")
            out["roof_edge"][rcls] = out["roof_edge"].get(rcls, 0) + 1
            out["perimeter"] += e["len"]; out["edges"] += 1
            if e["par"]:
                out["parapet_edges"] += 1
                out["top_area"] += abs(area2([e["a"], e["b"], e["eb"], e["sa"]])) / 2
                out["caps"] += (not ep["par"]) + (not en["par"])
        a2sum += area2(ring)
        out["outline"].append(P); out["deck"].append(ring)
    out["deck_area"] = -a2sum / 2
    out["faces"] = 3 * out["parapet_edges"] + out["caps"]
    return out

RECT = [(0, 0), (12, 0), (12, 8), (0, 8)]
CASES = {
    # name: (kwargs, PLAN deck area or None, where the plan number comes from)
    "RECT":   (dict(loops=[RECT]), 84.36, "S2"),
    "L":      (dict(loops=[[(0, 0), (32, 0), (32, 20), (16, 20), (16, 44), (0, 44)]]), 978.76, "S2"),
    "U":      (dict(loops=[[(0, 0), (30, 0), (30, 20), (20, 20), (20, 8), (10, 8), (10, 20), (0, 20)]]), 443.16, "S2"),
    "T":      (dict(loops=[[(0, 0), (24, 0), (24, 8), (16, 8), (16, 26), (8, 26), (8, 8), (0, 8)]]), 306.36, "S2"),
    "QUAD":   (dict(loops=[[(0, 0), (14, 0), (12, 9), (1, 7)]]), 88.426122, "S2"),
    # open courtyard: parapet round the hole too. 29.4*19.4 - 10.6*6.6
    "COURT":  (dict(loops=[[(0, 0), (30, 0), (30, 20), (0, 20)], [(10, 7), (20, 7), (20, 13), (10, 13)]], holes=(1,)),
               29.4 * 19.4 - 10.6 * 6.6, "hand"),
    # setback terrace round a centred tower: the tower's walls are abutments (plan 5.1 RING)
    "RING":   (dict(loops=[[(0, 0), (30, 0), (30, 20), (0, 20)], [(10, 7), (20, 7), (20, 13), (10, 13)]], holes=(1,),
                    abut=[(15, 7), (15, 13), (10, 10), (20, 10)]), 510.36, "5.1"),
    "STRIP10": (dict(loops=[[(0, 0), (30, 0), (30, 3.048), (0, 3.048)]], abut=[(15, 3.048)]), 80.7912, "5.1"),
    "STRIP15": (dict(loops=[[(0, 0), (30, 0), (30, 4.572), (0, 4.572)]], abut=[(15, 4.572)]), 125.5968, "5.1"),
    # review finding 4: tower wall carries on a podium wall -> Abutment and Perimeter COLLINEAR at (16,20)
    "LJOG":   (dict(loops=[[(0, 0), (32, 0), (32, 20), (16, 20), (0, 20)]], abut=[(8, 20)]),
               31.4 * 19.4 + 15.7 * 0.3, "hand"),
    "STREET": (dict(loops=[RECT], mode=1, street=[(6, 8)]), 12 * 7.7, "hand"),
    "NONE":   (dict(loops=[RECT], mode=2), 96.0, "hand"),
}
# largest circle touching three deck edges (see the VEX): hand values
CLEARANCE = {"RECT": 3.7, "STRIP10": (3.048 - 0.3) / 2, "COURT": 4.7, "RING": 4.85, "NONE": 4.0}

def main():
    bad = 0
    for name, (kw, plan, src) in CASES.items():
        r = roof_flat(**kw)
        ok = abs(r["deck_area"] - plan) < 1e-6
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {name:8s} deck {r['deck_area']:.6f}  plan({src}) {plan:.6f}  "
              f"parapet top {r['top_area']:.4f}  faces {r['faces']}  roof_edge {r['roof_edge']}  deck_edge {r['deck_edge']}")
    # all-parapet outlines: the parapet's top is exactly outline minus deck
    for name in ("RECT", "L", "U", "T", "QUAD", "COURT"):
        r = roof_flat(**CASES[name][0])
        A = -sum(area2(P) for P in r["outline"]) / 2
        ok = abs(r["top_area"] - (A - r["deck_area"])) < 1e-9
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {name:8s} parapet top area == outline - deck ({A - r['deck_area']:.6f})")
    print("ALL PASS" if not bad else f"{bad} FAILED")
    return bad

if __name__ == "__main__":
    raise SystemExit(main())
