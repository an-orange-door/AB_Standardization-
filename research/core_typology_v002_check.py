#!/usr/bin/env python3
"""core_typology_v002_check.py -- recompute every [v002] figure in core_typology_and_houses_v002.md.

Stdlib only. Run:  python -I core_typology_v002_check.py [core_typology_v002_additions.json]
House checks carry expect = match | conflict, so 'fixing' a recorded source conflict, or breaking a recorded
match, makes the script exit 1 (the v001 review found the house layer was otherwise unchecked).
"""
import itertools, json, math, sys
from pathlib import Path

PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "core_typology_v002_additions.json"
FT, IN = 0.3048, 0.0254
fails = []

def hdr(t): print("\n" + "=" * 76 + "\n" + t + "\n" + "=" * 76)
def val(n, x, u=""): print(f"  {n:<58} = {x:,.3f} {u}" if isinstance(x, float) else f"  {n:<58} = {x} {u}")
def ok(c, m):
    print(f"  [{'PASS' if c else 'FAIL'}] {m}")
    if not c: fails.append(m)

def main():
    d = json.loads(PATH.read_text(encoding="utf-8"))

    hdr("1. Lattices (section 1.12)")
    L = d["lattice"]; ken = L["ken_m"]
    val("ken / 6 ft - 1 (%)", 100 * (ken / (6 * FT) - 1))
    ok(abs(ken / (6 * FT) - 1) < 0.01, "ken within 1 % of 6 ft")
    val("half-ken - 3 ft (mm)", (ken / 2 - 3 * FT) * 1000)
    val("quarter-ken - 16 in (mm)", (ken / 4 - L["us_stud_in"] * IN) * 1000)
    ok(abs(ken / 4 - L["us_stud_in"] * IN) > 0.03, "16-in stud is NOT the quarter-ken (differs by > 30 mm)")
    sheet = [x * IN for x in L["us_sheet_in"]]; board = [ken / 2, ken]
    val("4x8 sheet / 3x6-shaku board, linear ratio", sheet[0] / board[0])
    b = L["us_brick"]
    val("US 4-in module in mm", b["module_in"] * 25.4)
    val("  vs 100 mm (%)", 100 * (b["module_in"] * 25.4 / b["metric_module_mm"] - 1))
    three = 3 * (b["specified_in"][1] + b["joint_in"])
    val("3 x (2-1/4 + 3/8) in", three, "in")
    ok(abs(three - b["coursing_3c_in"]) == 0.125, "'3C = 8 in' carries a 1/8-in rounding")
    for k, (a, c) in L["tatami_m"].items():
        val(f"tatami {k}: long/short", a / c)

    hdr("2. Bowstring R = L vs STRUCTURE 10-12 ft (section 1.1)")
    bw = d["bowstring"]
    for span in (50, 60, 75, 90, 100):
        val(f"span {span} ft: rise 0.134 L", span * (1 - math.sqrt(3) / 2), "ft")
    lo, hi = (h / (1 - math.sqrt(3) / 2) for h in bw["height_ft"])
    val("spans whose R = L rise is 10-12 ft", f"{lo:.0f}-{hi:.0f} ft")
    ok(bw["span_ft"][0] <= lo <= bw["span_ft"][1], "STRUCTURE's typical height falls inside its own span range under R = L")

    hdr("3. Distribution centre: depth = k x speed + n x column depth (section 1.6)")
    dc = d["dc_rule"]; sp = dc["speed_bay_ft"]
    for kind, k in (("cross_dock", 2), ("rear_load", 1)):
        for b_ in dc[kind]:
            n2 = (b_["depth"] - 2 * sp) / b_["col_d"]; n1 = (b_["depth"] - sp) / b_["col_d"]
            print(f"     {b_['name']:<16} depth {b_['depth']:>4}: k=2 -> n={n2:5.2f}  k=1 -> n={n1:5.2f}")
            n = n2 if k == 2 else n1
            ok(abs(n - round(n)) < 1e-9 and n >= 0, f"{b_['name']} integer under k={k}")
    for r in (dc["rear_load"]):
        n2 = (r["depth"] - 2 * sp) / r["col_d"]
        ok(abs(n2 - round(n2)) > 1e-9, f"{r['name']} FAILS k=2 (as the review says)")
    for e in dc["end_walls_single_modulewidth"]:
        # grammar J2: ModuleWidth is a MAXIMUM, so the count is the ceiling (rounding gave Key 360 a false pass)
        n = math.ceil(e["end_wall"] / e["module_w"]); w = e["end_wall"] / n
        print(f"     {e['name']:<10} end wall {e['end_wall']} with ModuleWidth {e['module_w']}: {n} x {w:.2f}  (source {e['source_bays'][0]} x {e['source_bays'][1]})")
        ok((n, round(w, 2)) != tuple(e["source_bays"]), f"{e['name']}: single ModuleWidth mis-bays the end wall")

    hdr("4. Parker Morris storage row (section 1.5)")
    pm = d["parker_morris"]
    tot = [round(a + b_, 1) for a, b_ in zip(pm["park_net_single_storey"], pm["park_storage"])]
    print("     Park net + storage:", tot); print("     Wikipedia:         ", pm["wikipedia"])
    ok(all(abs(a - b_) <= 0.2 for a, b_ in zip(tot, pm["wikipedia"])), "Park + storage = Wikipedia within 0.2 m2")
    val("4-person semi with storage", pm["semi_4p_net"] + 4.6, "m2")

    hdr("5. House checks with expect = match | conflict (sections 3.1-3.4)")
    for h in d["house_checks"]:
        if "parts_in" in h:
            got, want, tol = sum(h["parts_in"]), h["stated_in"], h["tol_in"]; unit = "in"
        else:
            got, want, tol = h["n"] * h["bay_ft"], h["measured_ft"], h["tol_ft"]; unit = "ft"
        state = "match" if abs(got - want) <= tol else "conflict"
        print(f"     {h['id']:<30} computed {got:8.3f} vs stated {want:8.3f} {unit} -> {state}")
        ok(state == h["expect"], f"{h['id']}: expected {h['expect']}")
    c = d["csh16_short_side"]
    sums = sorted({sum(p) for p in itertools.combinations_with_replacement(c["bay_options_ft"], c["bays"])})
    print(f"     CSH 16: {c['bays']} bays of {c['bay_options_ft']} ft can sum to {sums}; NR states {c['stated_ft']}")
    state = "match" if c["stated_ft"] in sums else "conflict"
    ok(state == c["expect"], f"CSH 16 short side: expected {c['expect']}")

    hdr("6. Japanese frontage rule (section 1.4) as a function")
    f = d["jp_frontage"]
    def buildable(frontage_m, road_m, designated_42_2=False):
        # art. 42-2: a designated existing road narrower than 4 m counts, with the lot line moved back
        road_ok = road_m >= f["min_road_m"] or designated_42_2
        return road_ok and frontage_m >= f["min_frontage_m"]
    def boundary_offset(road_m):
        return max(0.0, f["centreline_setback_m"] - road_m / 2)  # how far the lot line moves back
    for fr, rd, des in ((2.0, 4.0, False), (1.8, 6.0, False), (3.0, 3.6, False), (3.0, 3.6, True)):
        print(f"     frontage {fr} m on a {rd} m road (art.42-2 designated: {des}) -> buildable: {buildable(fr, rd, des)}")
    for rd in (2.7, 3.0, 3.6, 4.0):
        val(f"lot line set back on a {rd} m road", boundary_offset(rd), "m")

    hdr("7. Census (review counts)")
    cr = d["census_review"]
    val("types dimensional completeness (%)", 100 * cr["types_filled"] / cr["types_slots"])
    val("houses dimensional completeness (%)", 100 * cr["houses_filled"] / cr["houses_slots"])

    hdr("SUMMARY")
    print(f"  FAIL: {len(fails)}")
    for m in fails: print("    FAIL:", m)
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
