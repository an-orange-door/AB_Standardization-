"""core_typology_check_v001.py -- validate core_typology_v001.json, count completeness, recompute derived values.

Standard library only. Run:  python -I core_typology_check_v001.py [path/to/core_typology_v001.json]

Every check below compares a value recomputed here against a value RECORDED in the JSON (or against a rule
about the JSON's own marks), so each one fails if the data changes. There is no check that cannot fail:
  - provenance rules fail if a 'cited' value leans on an unread or Wikipedia source, or a 'snippet' value
    lists only sources the author read;
  - arithmetic checks fail if a recorded module, total or conversion is wrong;
  - module checks carry an 'expect' of match OR conflict, so a documented source conflict that stops being a
    conflict (or a match that breaks) is reported as a failure.
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "core_typology_v001.json"

FT = 0.3048
SHAKU_M = 10.0 / 33.0          # Meiji definition: 1 shaku = 10/33 m
TSUBO_M2 = (6 * SHAKU_M) ** 2  # 1 ken x 1 ken
SQFT_M2 = FT * FT
CONF = {"derived", "cited", "snippet", "trade", "UNVERIFIED"}
UNITS = {"ft", "in", "m", "mm", "shaku", "tsubo", "sqft", "m2", "ratio", "count", "jo", "deg"}
STATUS = {"observation", "finding", "standard", "derived"}

failures = []
notes = []


def fail(msg):
    failures.append(msg)


def parse_ftin(s):
    """'5'-1.5"' or '78'-9"' or '4'-0"' -> feet (float)."""
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)'\s*-?\s*(\d+(?:\.\d+)?)?\"?\s*", s)
    if not m:
        raise ValueError(f"cannot parse ft-in: {s!r}")
    return float(m.group(1)) + (float(m.group(2)) if m.group(2) else 0.0) / 12.0


def to_si(value, unit):
    return {"ft": value * FT, "in": value * FT / 12, "m": value, "mm": value / 1000.0,
            "shaku": value * SHAKU_M, "tsubo": value * TSUBO_M2, "sqft": value * SQFT_M2,
            "m2": value}.get(unit)


def fmt_ftin(ft):
    whole = int(ft)
    inches = (ft - whole) * 12
    return f"{whole}'-{inches:.3g}\""


data = json.loads(PATH.read_text(encoding="utf-8"))
sources = data["sources"]
slots = data["census_slots"]

# ---------------------------------------------------------------- 1. validation
print("=" * 78)
print("1. VALIDATION")


def check_provenance(where, conf, srcs):
    if conf not in CONF:
        fail(f"{where}: unknown confidence {conf!r}")
        return
    for s in srcs:
        if s not in sources:
            fail(f"{where}: unknown source id {s!r}")
    known = [sources[s] for s in srcs if s in sources]
    if conf == "cited":
        if not known:
            fail(f"{where}: 'cited' with no source")
        if known and not any(k["read"] and k["kind"] != "wikipedia" for k in known):
            fail(f"{where}: 'cited' but no listed source was read (or only Wikipedia)")
    if conf == "snippet" and known and all(k["read"] for k in known):
        fail(f"{where}: 'snippet' but every listed source was read - mark should be cited/trade")
    if conf == "trade" and known and not any(k["read"] for k in known):
        fail(f"{where}: 'trade' but no listed source was read")
    if conf == "UNVERIFIED" and srcs:
        notes.append(f"{where}: UNVERIFIED but lists sources {srcs}")


n_dims = 0
for t in data["types"]:
    tid = t["id"]
    for key in ("id", "name", "period", "regions", "governing_constraints", "dimensions", "invariants", "free_parameters"):
        if key not in t:
            fail(f"type {tid}: missing key {key}")
    for slot in slots["type_dimension_slots"]:
        if slot not in t["dimensions"]:
            fail(f"type {tid}: dimension slot {slot} absent (must be present, null if unread)")
    for name, d in t["dimensions"].items():
        if d is None:
            continue
        n_dims += 1
        where = f"type {tid}.{name}"
        if d["unit"] not in UNITS:
            fail(f"{where}: unknown unit {d['unit']}")
        if d["min"] is not None and d["max"] is not None and d["min"] > d["max"]:
            fail(f"{where}: min > max")
        if not isinstance(d["n_examples"], int) or d["n_examples"] < 0:
            fail(f"{where}: n_examples must be a non-negative int")
        if d.get("status") not in STATUS:
            fail(f"{where}: status {d.get('status')!r} not in {STATUS}")
        if d.get("status") == "finding" and d["n_examples"] < 8:
            fail(f"{where}: status 'finding' from n={d['n_examples']} (< 8) - must be 'observation'")
        if d.get("status") == "observation" and d["n_examples"] == 0 and d["confidence"] != "derived":
            notes.append(f"{where}: observation with n_examples=0 (a single stated average or a code value)")
        check_provenance(where, d["confidence"], d["sources"])
    for lst in ("governing_constraints", "invariants"):
        for i, r in enumerate(t[lst]):
            check_provenance(f"type {tid}.{lst}[{i}]", r["confidence"], r["sources"])
    for i, r in enumerate(t["free_parameters"]):
        check_provenance(f"type {tid}.free_parameters[{i}]", r["confidence"], r["sources"])

for h in data["houses"]:
    for s in h["sources"]:
        if s not in sources:
            fail(f"house {h['id']}: unknown source {s}")
    g = h.get("grid")
    if g and g.get("module"):
        check_provenance(f"house {h['id']}.grid", g["confidence"], g["sources"])

print(f"   types: {len(data['types'])}   houses: {len(data['houses'])}   sources: {len(sources)}   "
      f"filled dimension records checked: {n_dims}")
unread = sorted(k for k, v in sources.items() if not v["read"])
print(f"   sources NOT read (snippet / summary only): {len(unread)} -> {', '.join(unread)}")

# ---------------------------------------------------------------- 2. census
print("=" * 78)
print("2. COMPLETENESS CENSUS (counted from content; null or empty = unfilled)")
tot_f = tot_s = 0
print(f"   {'type':32s} dims(11)  lists(5)  extras  total")
for t in data["types"]:
    dfill = sum(1 for s in slots["type_dimension_slots"] if t["dimensions"].get(s) is not None)
    lfill = sum(1 for s in slots["type_list_slots"] if t.get(s))
    extras = sum(1 for k, v in t["dimensions"].items() if k not in slots["type_dimension_slots"] and v is not None)
    tot_f += dfill + lfill
    tot_s += len(slots["type_dimension_slots"]) + len(slots["type_list_slots"])
    print(f"   {t['id']:32s} {dfill:2d}/11     {lfill}/5      {extras:2d}     {dfill + lfill:2d}/16")
print(f"   TYPES: {tot_f}/{tot_s} standard slots filled ({100 * tot_f / tot_s:.0f}%)")

hf = hs = 0
print(f"   {'house':26s} filled/10   missing")
for h in data["houses"]:
    miss = []
    for s in slots["house_slots"]:
        v = h.get(s)
        if s == "grid":
            v = v and v.get("module")
        if v in (None, [], "", {}):
            miss.append(s)
    f = len(slots["house_slots"]) - len(miss)
    hf += f
    hs += len(slots["house_slots"])
    print(f"   {h['id']:26s} {f:2d}/10      {', '.join(miss)}")
print(f"   HOUSES: {hf}/{hs} slots filled ({100 * hf / hs:.0f}%)")

conf_count = {}
for t in data["types"]:
    for d in t["dimensions"].values():
        if d:
            conf_count[d["confidence"]] = conf_count.get(d["confidence"], 0) + 1
print(f"   dimension records by confidence: {dict(sorted(conf_count.items()))}")

# ---------------------------------------------------------------- 3. recomputation
print("=" * 78)
print("3. RECOMPUTED VALUES")

types = {t["id"]: t for t in data["types"]}

# 3a bowstring rise
for t in data["types"]:
    for c in t.get("derived_checks", []):
        if c["kind"] == "bowstring_rise":
            r = c["radius_over_span"]
            rise = r - math.sqrt(r * r - 0.25)
            ang = math.degrees(math.asin(0.5 / r))
            ok = abs(rise - c["expect_rise_over_span"]) < 0.0005 and abs(ang - c["expect_spring_angle_deg"]) < 0.05
            print(f"   bowstring R/L={r}: rise/span = {rise:.4f}, spring angle = {ang:.2f} deg  "
                  f"-> rise for 50/100/120 ft spans = {50 * rise:.1f}/{100 * rise:.1f}/{120 * rise:.1f} ft  "
                  f"[{'ok' if ok else 'FAIL'}]")
            if not ok:
                fail("bowstring rise/angle mismatch")
            recorded = t["dimensions"]["roof_pitch_or_rise"]["min"]
            if abs(recorded - rise) > 0.0005:
                fail(f"bowstring roof_pitch_or_rise recorded {recorded} != {rise:.4f}")
        elif c["kind"] == "shaku_to_mm":
            mm = c["shaku"] * SHAKU_M * 1000
            ok = abs(mm - c["expect_mm"]) <= c["tol_mm"]
            print(f"   {c['shaku']} shaku = {mm:.1f} mm (recorded {c['expect_mm']}) [{'ok' if ok else 'FAIL'}]")
            if not ok:
                fail(f"shaku conversion {c}")
        elif c["kind"] == "tsubo_m2":
            ok = abs(TSUBO_M2 - c["expect_m2"]) <= c["tol"]
            print(f"   1 tsubo = (6 shaku)^2 = {TSUBO_M2:.4f} m2 (JAANUS {c['expect_m2']}) [{'ok' if ok else 'FAIL'}]")
            if not ok:
                fail("tsubo")

# danchi-ma in shaku (no source gives a shaku value; reported, not checked)
print(f"   danchi-ma 850 x 1700 mm = {0.85 / SHAKU_M:.3f} x {1.7 / SHAKU_M:.3f} shaku (reported only)")

# 3b distribution centres
print("   distribution centres:")
print(f"   {'name':28s} area-chk  depth=2*speed+n*bay  width=n*bay+2*end  sqft/door  ft facade/door")
spd = []
for e in types["tiltup_distribution_center"]["dc_examples"]:
    area = e["width_ft"] * e["depth_ft"]
    area_ok = abs(area - e["sqft"]) / e["sqft"] < 0.01
    nd = (e["depth_ft"] - 2 * e["speed"]) / e["col_d"]
    depth_ok = abs(nd - round(nd)) < 1e-9 and nd > 0
    width_calc = e["n_col_w"] * e["col_w"] + 2 * e["end_w"]
    width_ok = width_calc == e["width_ft"]
    per_door = e["sqft"] / e["dock_doors"]
    facade = 2 * e["width_ft"] / e["dock_doors"]
    spd.append(per_door)
    print(f"   {e['name']:28s} {'ok' if area_ok else 'FAIL':8s}  {nd:4.1f} bays {'ok' if depth_ok else 'FAIL':4s}"
          f"         {width_calc:5d} {'ok' if width_ok else 'FAIL':4s}     {per_door:7.0f}   {facade:5.1f}")
    for ok, what in ((area_ok, "area"), (depth_ok, "depth"), (width_ok, "width")):
        if not ok:
            fail(f"DC {e['name']}: {what} does not reproduce")
print(f"   dock doors: one per {min(spd):.0f}-{max(spd):.0f} sq ft "
      f"({10000 / max(spd):.2f}-{10000 / min(spd):.2f} per 10,000 sq ft), n={len(spd)} - an observation")
rows = types["tiltup_distribution_center"]["clear_height_by_decade_toronto"]["rows"]
n_tor = sum(r[2] for r in rows)
wmean = sum(r[1] * r[2] for r in rows) / n_tor
print(f"   Toronto clear heights (Savills): n={n_tor} buildings; 1970s {rows[0][1]} ft -> {rows[-1][0]} {rows[-1][1]} ft; "
      f"ratio {rows[-1][1] / rows[0][1]:.2f}x; sample-weighted mean {wmean:.1f} ft")
if not rows[-1][1] / rows[0][1] > 2.0:
    fail("Savills 'more than doubled' does not hold on the recorded table")

# 3c module checks
print("   module checks (expect = what the sources say; a change in either direction fails):")
for c in data["module_checks"]:
    if c["op"] == "integer_multiple":
        a, b = parse_ftin(c["a"]), parse_ftin(c["b"])
        q = a / b
        got = "match" if abs(q - round(q)) < 1e-9 else "conflict"
        detail = f"{c['a']} / {c['b']} = {q:.4f}"
    elif c["op"] == "sum_equals":
        s = sum(parse_ftin(p) for p in c["parts"])
        tot = parse_ftin(c["total"])
        got = "match" if abs(s - tot) < 1 / 96 else "conflict"
        detail = f"sum = {fmt_ftin(s)} vs {c['total']} (diff {12 * (s - tot):+.3f} in)"
    elif c["op"] == "count_times":
        s = c["count"] * parse_ftin(c["unit_len"])
        tot = parse_ftin(c["total"])
        got = "match" if abs(s - tot) < 1 / 96 else "conflict"
        detail = f"{c['count']} x {c['unit_len']} = {fmt_ftin(s)} vs {c['total']} (diff {12 * (s - tot):+.2f} in)"
    else:
        fail(f"unknown op {c['op']}")
        continue
    ok = got == c["expect"]
    print(f"   [{'ok' if ok else 'FAIL'}] {c['name']}: {detail} -> {got} (expected {c['expect']})")
    if not ok:
        fail(f"module check {c['name']}: got {got}, expected {c['expect']}")

# 3d unit conversions for the house grids
print("   house grid modules in SI:")
for h in data["houses"]:
    g = h.get("grid") or {}
    mod = g.get("module")
    if mod and g.get("unit") == "ft-in":
        first = re.match(r"\d+'-[\d.]+\"", mod)
        if first:
            ft = parse_ftin(first.group(0))
            print(f"   {h['id']:24s} {mod:28s} = {ft * FT:.4f} m = {ft * FT / SHAKU_M:.3f} shaku")

# 3e cross-cultural
print("=" * 78)
print("4. CROSS-CULTURAL COMPARISON (recomputed in SI)")
for a in data["cross_cultural"]["areas"]:
    m2 = to_si(a["value"], a["unit"])
    print(f"   {a['label']:40s} {a['value']:>8} {a['unit']:5s} = {m2:6.1f} m2   [{a['confidence']}]")
us = [to_si(a["value"], a["unit"]) for a in data["cross_cultural"]["areas"] if a["label"].startswith("US")]
jp = [to_si(a["value"], a["unit"]) for a in data["cross_cultural"]["areas"] if a["label"].startswith("JP")]
uk = [to_si(a["value"], a["unit"]) for a in data["cross_cultural"]["areas"] if a["label"].startswith("UK")]
print(f"   US range {min(us):.1f}-{max(us):.1f} m2; UK {min(uk):.1f}-{max(uk):.1f} m2; JP {min(jp):.1f}-{max(jp):.1f} m2;"
      f" JP/US median ratio {sorted(jp)[len(jp) // 2] / sorted(us)[len(us) // 2]:.2f}")
if not max(jp) < min(us):
    fail("expected every JP minimum-dwelling area below every US example (the text says so)")
for L in data["cross_cultural"]["lengths"]:
    if "value_shaku" in L:
        m = L["value_shaku"] * SHAKU_M
        print(f"   {L['label']:40s} {L['value_shaku']} shaku = {m:.4f} m = {m / FT:.3f} ft")
    else:
        ft = parse_ftin(L["value"])
        print(f"   {L['label']:40s} {L['value']:>8} = {ft * FT:.3f} m")
ken = 6 * SHAKU_M
four = 4 * FT
vdl = parse_ftin("3'-3\"") * FT
print(f"   ken / 4-ft module = {ken / four:.3f}; ken / Neutra 3'-3\" = {ken / vdl:.3f}; 3'-3\" = {vdl:.4f} m (vs 1 m: {vdl - 1:+.4f})")

# ---------------------------------------------------------------- summary
print("=" * 78)
for n in notes:
    print("   note:", n)
if failures:
    print(f"FAILURES: {len(failures)}")
    for f in failures:
        print("   FAIL:", f)
    sys.exit(1)
print("ALL CHECKS PASSED (0 failures)")
