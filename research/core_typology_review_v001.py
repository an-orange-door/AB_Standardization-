"""core_typology_review_v001.py -- adversarial checks on core_typology_v001.json and its check script.

Standard library only. Does NOT modify the files under review; mutated copies go to a temporary directory.
Run:  python -I core_typology_review_v001.py
Parts:
  1. mutation test of core_typology_check_v001.py (26 corruptions; reports CAUGHT / MISSED)
  2. independent completeness census (what the 40 % / 72 % are made of)
  3. distribution-centre rule against the OTHER buildings on the same spec sheets (rear-load included)
  4. the same rule through a single-ModuleWidth tool (grammar v003 J2 + structural limit 1)
  5. bowstring arithmetic
  6. Parker Morris: Park's net areas + Park's storage row vs the Wikipedia table the document calls a conflict
"""
import copy, json, math, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "core_typology_v001.json"
CHECK = HERE / "core_typology_check_v001.py"
base = json.loads(DATA.read_text(encoding="utf-8"))


def T(d, i):
    return next(t for t in d["types"] if t["id"] == i)


def H(d, i):
    return next(h for h in d["houses"] if h["id"] == i)


def MC(d, n):
    return next(c for c in d["module_checks"] if c["name"].startswith(n))


def swap(a, b, k):
    a[k], b[k] = b[k], a[k]


def rise_update(d):
    t = T(d, "bowstring_brick_warehouse")
    c = t["derived_checks"][0]
    r = 1.2
    c.update(radius_over_span=r, expect_rise_over_span=round(r - math.sqrt(r * r - .25), 4),
             expect_spring_angle_deg=round(math.degrees(math.asin(.5 / r)), 2))
    t["dimensions"]["roof_pitch_or_rise"]["min"] = c["expect_rise_over_span"]
    t["dimensions"]["roof_pitch_or_rise"]["max"] = c["expect_rise_over_span"]


FT_IN = {"745": "7'-5\"", "305": "3'-0\" x 5'-0\"", "600": "60'-0\"", "308": "3'-8\"", "306": "3'-6\""}
DC = "tiltup_distribution_center"

MUTATIONS = [
    ("Eames bay 7'-4in -> 7'-5in in the HOUSE record (grid + overall)",
     lambda d: (H(d, "eames_csh8")["grid"].update(module=FT_IN["745"]), H(d, "eames_csh8")["overall_dimensions"].update(bay=FT_IN["745"]))),
    ("swap CSH16 and CSH18 overall dimensions", lambda d: swap(H(d, "ellwood_csh16"), H(d, "ellwood_csh18"), "overall_dimensions")),
    ("swap clear heights Coastal 40 <-> Key 946x520 36", lambda d: swap(T(d, DC)["dc_examples"][0], T(d, DC)["dc_examples"][1], "clear_ft")),
    ("UK floor_area unit m2 -> sqft, value unchanged", lambda d: T(d, "uk_council_semi")["dimensions"]["floor_area"].update(unit="sqft")),
    ("cross-cultural Parker Morris 71.5 m2 -> 71.5 sqft",
     lambda d: next(a for a in d["cross_cultural"]["areas"] if a["label"].startswith("UK Parker")).update(unit="sqft")),
    ("Coastal depth 620 ft entered as 189 (metres)", lambda d: T(d, DC)["dc_examples"][0].update(depth_ft=189)),
    ("mark vertex_bowstring (read) unread", lambda d: d["sources"]["vertex_bowstring"].update(read=False)),
    ("mark tsukuba_51c (read) unread", lambda d: d["sources"]["tsukuba_51c"].update(read=False)),
    ("mark portblakely_snip (unread) read", lambda d: d["sources"]["portblakely_snip"].update(read=True)),
    ("relabel wiki_parkermorris as a read nomination", lambda d: d["sources"]["wiki_parkermorris"].update(kind="nomination", read=True)),
    ("min > max on DC plan_depth", lambda d: T(d, DC)["dimensions"]["plan_depth"].update(min=700)),
    ("delete source csh16_nr", lambda d: d["sources"].pop("csh16_nr")),
    ("delete source savills_isg", lambda d: d["sources"].pop("savills_isg")),
    ("Eames floor area 2,500 -> 25,000 sq ft", lambda d: H(d, "eames_csh8")["floor_area"].update(value=25000)),
    ("Jacobs grid 2x4 -> 3x5 ft", lambda d: H(d, "flw_jacobs1")["grid"].update(module=FT_IN["305"])),
    ("snippet record with its sources removed (Quonset plan_width)", lambda d: T(d, "quonset_hut")["dimensions"]["plan_width"].update(sources=[])),
    ("promote DC plan_width to 'finding' by typing n_examples=8", lambda d: T(d, DC)["dimensions"]["plan_width"].update(status="finding", n_examples=8)),
    ("Coastal speed bay 60 -> 85 (620 = 170 + 9x50, still integer)", lambda d: T(d, DC)["dc_examples"][0].update(speed=85)),
    ("Key 972x360 column depth 60 -> 40 (240 = 6x40, still integer)", lambda d: T(d, DC)["dc_examples"][2].update(col_d=40)),
    ("Lovell Beach length 58'-8in -> 60'-0in in the house record", lambda d: H(d, "schindler_lovell_beach")["overall_dimensions"].update(width=FT_IN["600"])),
    ("Schindler slab 3'-9in -> 3'-8in in the house record", lambda d: H(d, "schindler_kings_road")["overall_dimensions"].update(slab=FT_IN["308"])),
    ("bowstring R/L 1.0 -> 1.2 with the expected values updated to match", rise_update),
    ("empty shell {min:null,max:null} in an empty slot (bungalow court plan_width)",
     lambda d: T(d, "la_bungalow_court")["dimensions"].update(plan_width={"min": None, "max": None, "unit": "ft", "n_examples": 0,
                                                                           "status": "observation", "sources": [], "confidence": "UNVERIFIED", "note": ""})),
    ("house slot filled with the string 'not stated' (CSH 9 plan_type)", lambda d: H(d, "eames_saarinen_csh9").update(plan_type="not stated")),
    ("CSH16 grid 4'-0in -> 3'-6in in the house record", lambda d: H(d, "ellwood_csh16")["grid"].update(module=FT_IN["306"])),
    ("CONTROL (the author's kind): Eames module_check literal 7'-4in -> 7'-5in", lambda d: MC(d, "Eames residence").update(unit_len=FT_IN["745"])),
]

print("=" * 78)
print("1. MUTATION TEST of core_typology_check_v001.py")
caught = 0
with tempfile.TemporaryDirectory() as tmp:
    for i, (name, f) in enumerate(MUTATIONS, 1):
        d = copy.deepcopy(base)
        f(d)
        p = Path(tmp) / f"m{i:02d}.json"
        p.write_text(json.dumps(d), encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", str(CHECK), str(p)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        caught += r.returncode != 0
        census = [ln.strip() for ln in r.stdout.splitlines() if "slots filled" in ln]
        tail = "" if r.returncode else "   [" + "; ".join(census) + "]"
        print(f"   {'CAUGHT' if r.returncode else 'MISSED'}  {i:02d} {name}{tail}")
print(f"   caught {caught} of {len(MUTATIONS)}")

print("=" * 78)
print("2. CENSUS RECOUNT")
S = base["census_slots"]
nT = len(base["types"])
dims = [(t["id"], s, t["dimensions"][s]) for t in base["types"] for s in S["type_dimension_slots"] if t["dimensions"].get(s)]
lists = sum(1 for t in base["types"] for s in S["type_list_slots"] if t.get(s))
print(f"   type dimension slots filled: {len(dims)}/{nT * 11} = {100 * len(dims) / (nT * 11):.1f} %")
print(f"   type list slots filled (period, regions, constraints, invariants, free params): {lists}/{nT * 5}")
print(f"   so the reported 'types 40 %' = ({len(dims)} + {lists}) / {nT * 16}")
measured = [x for x in dims if x[2]["status"] == "observation" and x[2]["n_examples"] >= 1]
print(f"   dimension slots holding a value from a measured building (observation, n >= 1): "
      f"{len(measured)}/{nT * 11} = {100 * len(measured) / (nT * 11):.1f} %")
MISSLOT = {("tiltup_distribution_center", "wall_module"): "panel THICKNESS in the wall-module slot",
           ("la_dingbat", "storey_or_clear_height"): "storey COUNT in a height slot",
           ("big_box_power_center", "floor_area"): "whole power-centre GLA, not one box",
           ("uk_council_semi", "storey_or_clear_height"): "c.1880 byelaw room height on a 1918-61 type",
           ("jp_postwar_minimum_dwelling", "wall_module"): "the national unit of length, not a measured module"}
for (tid, s), why in MISSLOT.items():
    print(f"   counted as filled but not the slot's quantity: {tid}.{s} - {why}")
free = sum(1 for h in base["houses"] if h.get("sources"))
dfill = sum(1 for h in base["houses"] for s in ("grid", "overall_dimensions", "floor_area")
            if h.get(s) and (s != "grid" or h["grid"].get("module")))
print(f"   houses: 'sources' is one of the 10 slots and is filled in {free}/16 records by construction; "
      f"dimensional slots (grid, overall_dimensions, floor_area) filled {dfill}/48 = {100 * dfill / 48:.0f} %")

print("=" * 78)
print("3. DC RULE vs OTHER BUILDINGS ON THE SAME SHEETS (read 2026-11-30)")
other = [("CTC Bldg 5 (bro_ctc)", 1008, 470, 56, 50, 60, "cross-dock"),
         ("Double Branch Bldg E (bro_pasco)", 2480, 620, 56, 50, 60, "cross-dock"),
         ("Double Branch Bldg D (bro_pasco)", 780, 160, 52, 50, 60, "rear-load"),
         ("Double Branch Bldg B (bro_pasco; grid assumed as D)", 780, 260, 52, 50, 60, "rear-load")]
for name, W, D, cw, cd, sp, load in other:
    n2 = (D - 2 * sp) / cd
    n1 = (D - sp) / cd
    print(f"   {name:52s} {load:10s} depth=2*speed+n*bay: n={n2:5.2f} {'ok' if n2 == int(n2) and n2 > 0 else 'FAIL'}"
          f" | depth=1*speed+n*bay: n={n1:5.2f} {'ok' if n1 == int(n1) else 'FAIL'} | W/col={W / cw:5.2f}")
print("   chance a depth that is a multiple of 10 ft fits 120 + n*50 by accident: 1 in 5; 120 + n*60: 1 in 6")

print("=" * 78)
print("4. THE FIVE DCs THROUGH ONE ModuleWidth (J2 'equal modules no wider than the maximum'; J limit 1 'one module width per building')")
for e in T(base, DC)["dc_examples"]:
    mw = e["col_w"]
    end_run = e["depth_ft"] - 2 * e["speed"]
    n = math.ceil(end_run / mw - 1e-9)
    ok = abs(end_run / n - e["col_d"]) < 1e-6
    print(f"   {e['name']:28s} ModuleWidth={mw}: end-wall run {end_run} ft -> {n} x {end_run / n:.2f} ft "
          f"(source: {end_run // e['col_d']} x {e['col_d']} ft)  {'ok' if ok else 'WRONG'}")

print("=" * 78)
print("5. BOWSTRING")
print(f"   R = L: rise/L = 1 - sqrt(3)/2 = {1 - math.sqrt(3) / 2:.5f}; spring angle asin(0.5) = {math.degrees(math.asin(.5)):.2f} deg")
for rr in (0.75, 1.2, 1.5):
    print(f"   R = {rr} L: rise/L = {rr - math.sqrt(rr * rr - .25):.4f}, spring {math.degrees(math.asin(.5 / rr)):.1f} deg")

print("=" * 78)
print("6. PARKER MORRIS single-storey house: Park net + Park storage row vs the Wikipedia table")
park = [29.7, 44.6, 56.7, 66.8, 75.2, 83.6]
store = [2.8, 3.5, 4.1, 4.6, 4.6, 4.6]
wiki = [32.5, 48.3, 60.9, 71.5, 79.9, 88.2]
for p, (a, s, w) in enumerate(zip(park, store, wiki), 1):
    print(f"   {p}p: {a} + {s} = {a + s:.1f}  vs Wikipedia {w}  (diff {w - a - s:+.1f})")
