"""test_tiers_37.py -- Phase B3 gate for the tiers in AB::DowntownBuilding::3.7. HEADLESS.

    hython U:/AB_Standardization/phase_b3/test_tiers_37.py

Every check names the defect that trips it. Expected terrace areas come from phase_b/roof_flat_reference.py (the
AB Roof reference); everything else from the tier parameters. Log: phase_b3/test_tiers_37.log
"""
import hou, sys, time, math, importlib.util
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
spec = importlib.util.spec_from_file_location("flat", "U:/AB_Standardization/phase_b/roof_flat_reference.py")
flat = importlib.util.module_from_spec(spec); spec.loader.exec_module(flat)

log, fails = [], 0
def say(s): log.append(s); print(s); sys.stdout.flush()
def chk(ok, msg):
    global fails
    say(("PASS " if ok else "FAIL ") + msg); fails += not ok
    return ok

install_library()
g = hou.node("/obj").createNode("geo", "tiers")

def make(**parms):
    n = g.createNode(NEW)
    for k, v in parms.items(): n.parm(k).set(v)
    return n

def tiers_of(n):
    """tier rectangles and heights straight from the parameters (independent of /TIER_CTRL)"""
    W, D, oz = float(n.parm("BuildingWidth").eval()), float(n.parm("BuildingDepth").eval()), 0.0
    y = float(n.parm("GF_FloorHeight").eval()); mh = n.parm("MidFloorHeight").eval()
    out = [dict(w=W, d=D, oz=0.0, base=y, floors=n.parm("NumOfFloor").eval())]
    for t in range(2, n.parm("NumTiers").eval() + 1):
        s, f, b = (n.parm(f"Tier{t}Setback{k}").eval() for k in ("Sides", "Front", "Back"))
        p = out[-1]
        out.append(dict(w=p["w"] - 2 * s, d=p["d"] - f - b, oz=p["oz"] + (b - f) / 2, base=p["base"] + p["floors"] * mh, floors=n.parm(f"Tier{t}Floors").eval()))
    for t in out: t["top"] = t["base"] + t["floors"] * mh
    return out

def rect(t): return [(-t["w"] / 2, t["oz"] - t["d"] / 2), (t["w"] / 2, t["oz"] - t["d"] / 2), (t["w"] / 2, t["oz"] + t["d"] / 2), (-t["w"] / 2, t["oz"] + t["d"] / 2)]

def zone_prims(geo, zone): return [p for p in geo.prims() if p.attribValue("name") == zone]
def pts_of(prims): return [v.point().position() for p in prims for v in p.vertices()]

def run_count(n, tier, group):
    """modules on a wall run, counted on the footprint the tool actually builds"""
    node = n.node("CreateBldBase/FootprintSquare" if tier == 1 else f"CreateBldBase/FootprintTier{tier}")
    geo = node.geometry()
    return len(geo.findPointGroup(group).points()) - 1 if geo.findPointGroup(group) else sum(len(p.vertices()) - 1 for p in geo.findPrimGroup(group).prims())

# ── A: three symmetric tiers, Centre ────────────────────────────────────────────────────────────────────
SM = dict(BuildingWidth=40, BuildingDepth=30, NumOfFloor=2)
t0 = time.time()
a = make(NumTiers=3, Tier2Floors=2, Tier3Floors=2, **SM)
geo = a.geometry(); pts1 = a.geometry(1)
say(f"-- A: 40 x 30, three tiers of 2 floors, setbacks 5 all round, Centre   (cook {time.time()-t0:.1f}s)")
T = tiers_of(a); mh = a.parm("MidFloorHeight").eval(); cd = a.parm("BldCornerDepth").eval()
chk(not a.errors(), f"A1 cooks without errors {str(a.errors())[-120:] if a.errors() else ''}")
ref = make(NumOfFloor=6, BuildingWidth=40, BuildingDepth=30); rgeo = ref.geometry()
chk(abs(geo.boundingBox().maxvec()[1] - rgeo.boundingBox().maxvec()[1]) < 1e-3,
    f"A2 same total height as a one-block building with the same six mid floors ({geo.boundingBox().maxvec()[1]:.2f} m)")
zones, rzones = {p.attribValue("name") for p in geo.prims()}, {p.attribValue("name") for p in rgeo.prims()}
chk(zones == rzones, f"A3 no zone name appears or disappears with tiers {sorted(zones ^ rzones) or ''}")
# roofs: two terraces (AB Roof reference, parapet 0.5) + the top roof by the existing rule (inset 0.5, sunk 1 m)
rp = sorted(zone_prims(geo, "RoofPlane"), key=lambda p: p.boundingBox().minvec()[1])
want = []
for i in (0, 1):
    r = flat.roof_flat(loops=[rect(T[i]), rect(T[i + 1])], holes=(1,), T=0.5, H=1.0,
                       abut=[((rect(T[i + 1])[k][0] + rect(T[i + 1])[(k + 1) % 4][0]) / 2, (rect(T[i + 1])[k][1] + rect(T[i + 1])[(k + 1) % 4][1]) / 2) for k in range(4)])
    want.append((T[i]["top"], r["deck_area"]))
top_y = T[2]["top"] + a.parm("TopFloorHeight").eval() + a.parm("TopHeight").eval() - 1.0
want.append((top_y, (T[2]["w"] - 1) * (T[2]["d"] - 1)))
got = [(round(p.boundingBox().minvec()[1], 3), round(p.intrinsicValue("measuredarea"), 3)) for p in rp]
chk(len(rp) == 3 and all(abs(gy - wy) < 1e-3 and abs(ga - wa) < 5e-3 for (gy, ga), (wy, wa) in zip(got, want)),
    f"A4 roofs: terrace on tier 1, terrace on tier 2, top roof -- (height, area) {got} == {[(round(y, 3), round(x, 3)) for y, x in want]}")
chk(all(p.normal()[1] > 0.99 for p in rp), "A5 every roof surface faces up")
par_y = sorted({round(q[1], 2) for q in pts_of(zone_prims(geo, "RoofParapet"))})
chk(par_y == sorted({T[0]["top"], T[0]["top"] + 1, T[1]["top"], T[1]["top"] + 1, top_y, top_y + 1}), f"A6 parapets 1 m high on both terraces and the top roof {par_y}")
# no terrace parapet stands against the tier above: no parapet point strictly inside the upper tier's rectangle
bad = [q for q in pts_of(zone_prims(geo, "RoofParapet")) for i in (0, 1) if abs(q[1] - T[i]["top"]) < 1.01
       and abs(q[0]) < T[i + 1]["w"] / 2 - 0.01 and abs(q[2] - T[i + 1]["oz"]) < T[i + 1]["d"] / 2 - 0.01]
chk(not bad, "A7 no terrace parapet inside the tier above")
# walls of each tier stand on that tier's rectangle
ok = True; why = ""
for i, t in enumerate(T):
    P = [q for q in pts_of(zone_prims(geo, "Walls")) if t["base"] + 0.6 < q[1] < t["top"] - 0.6]
    mx, mz = max(abs(q[0]) for q in P), max(abs(q[2] - t["oz"]) for q in P)
    if not (t["w"] / 2 - 0.01 <= mx <= t["w"] / 2 + 0.01 and t["d"] / 2 - 0.01 <= mz <= t["d"] / 2 + 0.01):
        ok = False; why += f" tier {i+1}: walls reach x {mx:.3f} z {mz:.3f}, want {t['w']/2} / {t['d']/2}"
chk(ok, f"A8 each tier's walls stand exactly on its own rectangle{why}")
ok = True; why = ""
for i, t in enumerate(T):
    P = [q for q in pts_of(zone_prims(geo, "Corners")) if t["base"] + 0.6 < q[1] < t["top"] - 0.6]
    mx = max(abs(q[0]) for q in P) if P else -1
    if not (t["w"] / 2 + cd - 0.3 <= mx <= t["w"] / 2 + cd + 0.3): ok = False; why += f" tier {i+1}: corner piers reach x {mx:.3f}, want about {t['w']/2 + cd}"
chk(ok, f"A9 corner piers on every tier{why}")
ok = True; why = ""
for i, t in enumerate(T):
    P = [q for q in pts_of(zone_prims(geo, "WindowGlass")) if t["base"] < q[1] < t["top"]]
    if not P: ok = False; why += f" tier {i+1}: no windows"; continue
    off = max(max(abs(q[0]) - t["w"] / 2, abs(q[2] - t["oz"]) - t["d"] / 2) for q in P)
    near = max(min(t["w"] / 2 - abs(q[0]), t["d"] / 2 - abs(q[2] - t["oz"])) for q in P)
    if off > 0.3 or near > 1.2: ok = False; why += f" tier {i+1}: glass {off:.2f} m outside / {near:.2f} m inside its wall plane"
chk(ok, f"A10 windows on every tier, in that tier's wall planes{why}")
# trims: one line at the top of every storey of tiers 2 and 3, on that tier's outline
trim = pts_of(zone_prims(geo, "BuildingTrim"))
ok = True; why = ""
for i in (1, 2):
    for f in range(1, T[i]["floors"] + 1):
        lvl = T[i]["base"] + f * mh
        P = [q for q in trim if abs(q[1] - lvl) < 0.4]
        mx = max(abs(q[0]) for q in P) if P else -1
        if not (T[i]["w"] / 2 <= mx <= T[i]["w"] / 2 + 1.5): ok = False; why += f" tier {i+1} level {lvl}: trim reaches x {mx:.2f}, want just outside {T[i]['w']/2}"
chk(ok, f"A11 a trim line at the top of every storey of tiers 2 and 3, on that tier's outline{why}")
cor = pts_of(zone_prims(geo, "TF_Cornice")); mx = max(abs(q[0]) for q in cor)
chk(T[2]["w"] / 2 <= mx <= T[2]["w"] / 2 + 3.0, f"A12 the top cornice follows the highest tier (reaches x {mx:.2f}; tier 3 wall at {T[2]['w']/2}, tier 1 at {T[0]['w']/2})")
# roof prop points (output 2): the top roof is built by the existing chain, so a 60 x 50 building whose top tier is
# 40 x 30 must publish exactly the points of a one-block 40 x 30 building, in plan
big = make(NumTiers=3, Tier2Floors=1, Tier3Floors=1, BuildingWidth=60, BuildingDepth=50, NumOfFloor=1)
bp = sorted((round(p.position()[0], 3), round(p.position()[2], 3)) for p in big.geometry(1).points())
rpts = sorted((round(p.position()[0], 3), round(p.position()[2], 3)) for p in ref.geometry(1).points())
ys = [p.position()[1] for p in big.geometry(1).points()]
chk(len(bp) > 0 and bp == rpts and min(ys) > tiers_of(big)[2]["top"],
    f"A13 output 2 (roof prop points): {len(bp)} points, the same plan positions as a one-block building with the top tier's footprint, at the top roof")
big.destroy()
c = a.node("TIER_CTRL")
ok = True; why = ""
for t in (1, 2, 3):
    for ax, grp in (("x", "WallFront"), ("z", "WallLeft")):
        want_n, got_n = int(c.parm(f"t{t}_n{ax}").eval()), run_count(a, t, grp)
        if want_n != got_n: ok = False; why += f" tier {t} {grp}: built {got_n}, TIER_CTRL says {want_n}"
chk(ok, f"A14 module counts on the built footprints equal /TIER_CTRL (tier 1 checks the count formula against the existing resample){why}")
a.destroy(); ref.destroy()

# ── B: the Centre parity rule, on the footprints only (fast) ───────────────────────────────────────────
say("-- B: Centre parity rule, 54 x 64 defaults, side setbacks swept 0 .. 12 m")
b = make(NumTiers=3)
c = b.node("TIER_CTRL"); mod = b.parm("BaseModSize").eval(); corner = b.parm("BldCornerSize").eval()
ok_par = ok_w = ok_rec = ok_min = True; changed = 0; why = ""
for mode in (0, 1):
    b.parm("TierAlignment").set(mode)
    for s2 in [x * 0.5 for x in range(0, 13)]:
        for s3 in (0.0, 1.5, 2.5, 4.0):
            b.parm("Tier2SetbackSides").set(s2); b.parm("Tier3SetbackSides").set(s3)
            b.parm("Tier2SetbackFront").set(s2 * 0.5); b.parm("Tier3SetbackBack").set(s3)
            n_ = {t: {ax: int(c.parm(f"t{t}_n{ax}").eval()) for ax in "xz"} for t in (1, 2, 3)}
            dim = {t: {"x": c.parm(f"t{t}_w").eval(), "z": c.parm(f"t{t}_d").eval()} for t in (1, 2, 3)}
            for t in (2, 3):
                for ax in "xz":
                    run = dim[t][ax] - 2 * corner
                    natural = math.ceil(run / mod - 1e-6)
                    if run / n_[t][ax] > mod + 1e-6: ok_w = False; why += f" [width {run / n_[t][ax]:.3f} > {mod}]"
                    if mode == 0:
                        if n_[t][ax] % 2 != n_[t - 1][ax] % 2: ok_par = False; why += f" [mode 0 s2={s2} s3={s3} tier {t} {ax}: {n_[t][ax]} over {n_[t-1][ax]}]"
                        if n_[t][ax] not in (natural, natural + 1): ok_min = False
                        changed += n_[t][ax] != natural
                    elif n_[t][ax] != natural: ok_rec = False; why += f" [mode 1 tier {t} {ax}: {n_[t][ax]} != {natural}]"
chk(ok_par, f"B1 Centre: every wall has the same odd / even module count as the wall below{why[:300] if not ok_par else ''}")
chk(ok_min and changed > 0, f"B2 Centre adds at most one module to match, and did so on {changed} walls of the sweep (the rule is exercised)")
chk(ok_w, f"B3 no module is wider than Base Module Size in either mode{why[:200] if not ok_w else ''}")
chk(ok_rec, f"B4 Recompose Per Tier: every wall takes its own natural count{why[:200] if not ok_rec else ''}")
# geometry: with equal side setbacks the centre line is a pier (even counts) or a window (odd counts) on every tier
for s2, label in ((2.5, "odd run made even"), (5.0, "even stays even")):
    b.parm("TierAlignment").set(0); b.parm("Tier2SetbackSides").set(s2); b.parm("Tier3SetbackSides").set(2.5)
    b.parm("Tier2SetbackFront").set(5); b.parm("Tier3SetbackBack").set(5)
    has = []
    for t in (1, 2, 3):
        node = b.node("CreateBldBase/FootprintSquare" if t == 1 else f"CreateBldBase/T{t}_FOOTPRINT")
        gg = node.geometry()
        grp = gg.findPrimGroup("WallFront")
        xs = sorted({round(v.point().position()[0], 4) for p in grp.prims() for v in p.vertices()})
        has.append(any(abs(x) < 1e-3 for x in xs))
        cnt = len(xs) - 1
        if cnt != int(c.parm(f"t{t}_nx").eval()): has.append("count mismatch")
    chk(len(set(has)) == 1, f"B5 front walls, side setback {s2} ({label}): a module joint sits on the centre line on all tiers or on none {has}")
b.destroy()

# ── C: street-front setback only (flush sides and back), two tiers ─────────────────────────────────────
t0 = time.time()
cset = make(NumTiers=2, Tier2Floors=2, Tier2SetbackFront=6, Tier2SetbackBack=0, Tier2SetbackSides=0, **SM)
geo = cset.geometry()
say(f"-- C: front setback 6 m only, two tiers   (cook {time.time()-t0:.1f}s)")
T = tiers_of(cset)
rp = sorted(zone_prims(geo, "RoofPlane"), key=lambda p: p.boundingBox().minvec()[1])
strip = flat.roof_flat(loops=[[(-20, 9), (20, 9), (20, 15), (-20, 15)]], T=0.5, H=1.0, abut=[(0, 9)])
bb = rp[0].boundingBox() if rp else None
chk(not cset.errors() and len(rp) == 2 and abs(rp[0].intrinsicValue("measuredarea") - strip["deck_area"]) < 5e-3
    and abs(bb.minvec()[2] - 9) < 1e-3 and abs(bb.maxvec()[2] - 14.5) < 1e-3,
    f"C1 one terrace strip across the FRONT (+Z): {rp[0].intrinsicValue('measuredarea') if rp else None:.3f} m2 == {strip['deck_area']:.3f}, z 9 .. 14.5; parapet returns at both ends")
P = [q for q in pts_of(zone_prims(geo, "Walls")) if T[1]["base"] + 0.6 < q[1] < T[1]["top"] - 0.6]
chk(abs(min(q[2] for q in P) + 15) < 0.01 and abs(max(q[2] for q in P) - 9) < 0.01 and abs(max(abs(q[0]) for q in P) - 20) < 0.01,
    "C2 tier 2 is flush with the back and side walls and 6 m back from the front")
cset.destroy()

# ── D, E: every tier flush; setbacks too large ────────────────────────────────────────────────────────
d = make(NumTiers=2, Tier2Floors=1, Tier2SetbackFront=0, Tier2SetbackBack=0, Tier2SetbackSides=0, **SM)
geo = d.geometry()
chk(not d.errors() and len(zone_prims(geo, "RoofPlane")) == 1, f"D1 all setbacks 0: cooks, one roof, no terrace {str(d.errors())[-100:] if d.errors() else ''}")
d.destroy()
e = make(NumTiers=2, Tier2SetbackSides=18, **SM)
try: e.cook(force=True)
except hou.OperationFailed: pass
chk("too small" in str(e.errors()), f"E1 setbacks that leave no room for a wall are refused with a clear message: ...{str(e.errors())[-110:]}")
e.destroy()
# ── F: packed output with window instances (needs Unreal materials, as in 3.6) ────────────────────────
f = make(NumTiers=3, Tier2Floors=2, Tier3Floors=2, Pack=1, MaterialStyle=1, **SM)
fu = make(NumTiers=3, Tier2Floors=2, Tier3Floors=2, MaterialStyle=1, **SM)
try: fg = f.geometry()
except Exception: fg = None
glass = len(zone_prims(fu.geometry(), "WindowGlass"))
packed = [p for p in fg.prims() if p.type() == hou.primType.PackedGeometry] if fg else []
inst = [p for p in packed if p.attribValue("name") == "WindowGlass"] if packed and fg.findPrimAttrib("name") else []
chk(fg is not None and not f.errors() and len(packed) > 0 and len(packed) == len(fg.prims()),
    f"F1 three tiers pack: {len(packed)} packed prims, nothing left unpacked {str(f.errors())[-100:] if f.errors() else ''}")
top = max((p.vertices()[0].point().position()[1] for p in packed), default=0)
chk(len(packed) > glass > 0 and top > tiers_of(fu)[2]["base"], f"F2 one window instance per glass pane ({glass} panes unpacked; {len(packed)} packed prims), up to the top tier (y {top:.1f})")
f.destroy(); fu.destroy()
# ── G: Building Shape U (3.6 listed it but built Arced Corner) ─────────────────────────────────────────
t0 = time.time()
u = make(BuildingShape=3, NumOfFloor=2, NumTiers=3)
ug = u.geometry()
say(f"-- G: Building Shape U, 54 x 64, court 0.4 x 0.5, tiers set to 3 (must be ignored)   (cook {time.time()-t0:.1f}s)")
W, Dp, cwid, cdep = 54.0, 64.0, 0.4 * 54, 0.5 * 64
want_roof = (W * Dp - cwid * cdep) - (2 * (W + Dp) + 2 * cdep) * 0.5 + (6 - 2) * 0.25       # A - P t + (convex - reflex) t^2, t = 0.5
rp = zone_prims(ug, "RoofPlane")
chk(not u.errors() and len(rp) == 1 and abs(rp[0].intrinsicValue("measuredarea") - want_roof) < 0.01,
    f"G1 U cooks; one roof of {rp[0].intrinsicValue('measuredarea') if rp else 0:.2f} m2 == the U outline inset by the parapet ({want_roof:.2f}); tiers ignored")
gl = pts_of(zone_prims(ug, "WindowGlass"))
side = sum(1 for q in gl if cwid / 2 - 0.3 < abs(q[0]) < cwid / 2 + 1.0 and q[2] > 1)
back = sum(1 for q in gl if abs(q[0]) < cwid / 2 - 1 and -1 < q[2] < 1)
chk(side > 0 and back > 0, f"G2 windows on the court's side walls ({side} glass points) and on its back wall ({back})")
wl = pts_of(zone_prims(ug, "Walls"))
chk(not any(abs(q[0]) < cwid / 2 - 0.05 and q[2] > 0.05 for q in wl), "G3 no wall stands inside the court")
u.parm("U_CourtWidth").set(0.6); u.parm("U_CourtDepth").set(0.3)
ug = u.geometry(); rp = zone_prims(ug, "RoofPlane")
want2 = (W * Dp - 0.6 * W * 0.3 * Dp) - (2 * (W + Dp) + 2 * 0.3 * Dp) * 0.5 + 1.0
chk(not u.errors() and abs(rp[0].intrinsicValue("measuredarea") - want2) < 0.01, f"G4 U Court Width / Depth drive the court ({rp[0].intrinsicValue('measuredarea'):.2f} == {want2:.2f})")
u.destroy()
# ── H: ground floor by side of the building ────────────────────────────────────────────────────────────
LW = "Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/"
def bays(n): return tuple(len(n.node(LW + nm).geometry().prims()) for nm in ("WindowWallsOut", "DoorWallsOut", "SolidWallsOut"))
def door_bays(n): return [tuple(round(c, 2) for c in p.boundingBox().center()) for p in n.node(LW + "DoorWallsOut").geometry().prims()]
h = make(NumOfFloor=1)
say("-- H: ground floor layout, 54 x 64 defaults (44 bays: 10 front, 10 back, 12 per side)")
chk(bays(h) == (8, 5, 31), f"H1 defaults: 8 shop windows, 5 doors, 31 solid bays (windows, doors, solid) = {bays(h)}")
db = door_bays(h)
front = [c for c in db if abs(c[2] - 32) < 0.01]; back = [c for c in db if abs(c[2] + 32) < 0.01]
left = [c for c in db if abs(c[0] + 27) < 0.01]; right = [c for c in db if abs(c[0] - 27) < 0.01]
mod_x, mod_z = 48 / 10, 58 / 12
chk(len(front) == 2 and sorted(round(c[0], 2) for c in front) == [round(-mod_x / 2, 2), round(mod_x / 2, 2)], f"H2 two front doors side by side on the centre line {front}")
chk(len(back) == 1 and len(left) == 1 and len(right) == 1 and abs(back[0][0]) <= mod_x and abs(left[0][2]) <= mod_z and abs(right[0][2]) <= mod_z,
    f"H3 one door in the middle of the back and of each side (back {back}, left {left}, right {right})")
hg = h.geometry()
chk(not h.errors() and len(zone_prims(hg, "DoorGlass")) == 2 * 5, f"H4 the building cooks with 5 doors ({len(zone_prims(hg, 'DoorGlass'))} door glass panes, 2 per door)")
# solid bays are whole walls: on the left side wall plane, below the lower-wall height, wall area ~ 11 of 12 bays
low = h.parm("GF_LowerWallHeight").eval()
area = sum(p.intrinsicValue("measuredarea") for p in zone_prims(hg, "Walls")
           if all(abs(v.point().position()[0] + 27) < 1e-3 and v.point().position()[1] <= low + 1e-3 for v in p.vertices()))
chk(abs(area - 11 * mod_z * low) < 0.6 or area > 11 * mod_z * low, f"H5 the 11 solid bays of the left side are complete walls ({area:.2f} m2 on the wall plane; 11 bays = {11 * mod_z * low:.2f})")
zones_new = {p.attribValue("name") for p in hg.prims()}
h.parm("GF_Layout").set(0)
chk(bays(h) == (8, 36, 34), f"H6 As 3.6: a door in every side and back bay, as 3.6 routes them {bays(h)}")
zones_old = {p.attribValue("name") for p in h.geometry().prims()}
chk(zones_new == zones_old, f"H7 the new layout adds or removes no zone name {sorted(zones_new ^ zones_old) or ''}")
h.parm("GF_Layout").set(1); h.parm("GF_SideWindows").set(0.5); h.parm("GF_BackWindows").set(1.0)
chk(bays(h) == (8 + 2 * 6 + 9, 5, 2 * 5), f"H8 Side Windows 0.5 and Back Windows 1: 6 of 11 bays per side and all 9 back bays become windows {bays(h)}")
h.parm("GF_SideDoors").set(3); h.parm("GF_BackDoors").set(2); h.parm("GF_FrontDoors").set(4); h.parm("GF_SideWindows").set(0); h.parm("GF_BackWindows").set(0)
db = door_bays(h); lz = sorted(c[2] for c in db if abs(c[0] + 27) < 0.01)
chk(bays(h)[1] == 4 + 3 + 3 + 2 and len(lz) == 3 and abs((lz[1] - lz[0]) - (lz[2] - lz[1])) < 0.05, f"H9 4 front, 3 per side, 2 back doors; side doors evenly spaced {lz}")
h.parm("GF_SideDoors").set(0); h.parm("GF_BackDoors").set(0); h.parm("GF_FrontDoors").set(0)
hg = h.geometry()
h.parm("SolidBaysOn").set(1); h.parm("GF_SideDoors").set(1); h.parm("GF_BackDoors").set(1); h.parm("GF_FrontDoors").set(2)
sb = bays(h); dsb = door_bays(h)
chk(sb[1] == 5 and sum(1 for c in dsb if abs(c[2] - 32) < 0.01) == 2, f"H9b Solid Bays On (every other bay removed): still one run per wall, 5 doors {sb}")
h.parm("SolidBaysOn").set(0); h.parm("GF_SideDoors").set(0); h.parm("GF_BackDoors").set(0); h.parm("GF_FrontDoors").set(0)
hg = h.geometry()
chk(not h.errors() and bays(h) == (10, 0, 34) and len(zone_prims(hg, "DoorGlass")) == 0, f"H10 no doors at all still cooks {bays(h)} {str(h.errors())[-80:] if h.errors() else ''}")
h.destroy()
hu = make(BuildingShape=3, NumOfFloor=1)
db = door_bays(hu)
court_back = [c for c in db if abs(c[2]) < 0.01 and abs(c[0]) < 10.8]
chk(len(court_back) == 2 and len(db) == 5 and not hu.errors() and hu.geometry() is not None, f"H11 on a U the entrance is at the back of the court; one door per outer side and back ({len(db)} door bays: {db})")
hu.destroy()
hc = make(NumOfFloor=1)
rect_in = g.createNode("add", "in_rect")
rect_in.parm("points").set(4); rect_in.parm("stdswitcher1").set(1); rect_in.parm("switcher1").set(1); rect_in.parm("closedall").set(1)
for i, (x, z) in enumerate(((-15, -10), (-15, 10), (15, 10), (15, -10))):
    rect_in.parm(f"usept{i}").set(1); rect_in.parm(f"pt{i}x").set(x); rect_in.parm(f"pt{i}z").set(z)
hc.setInput(0, rect_in)
bc = bays(hc); db = door_bays(hc)
chk(not hc.errors() and hc.geometry() is not None and bc[1] == 5 and sum(1 for c in db if abs(c[2] - 10) < 0.01) == 2,
    f"H12 curve input (30 x 20 rectangle): the same layout, entrance on the +Z wall {bc}")
hc.destroy()
# ── I: mouldings face out on every shape; no stray colour; the round building ─────────────────────────
say("-- I: mouldings and the Circular shape (30 x 24, Use Color off)")
def poly_inside(q, P):
    c = False
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        if (a[2] > q[2]) != (b[2] > q[2]) and a[0] + (q[2] - a[2]) * (b[0] - a[0]) / (b[2] - a[2]) > q[0]: c = not c
    return c
def cornice_outward(n):
    """share of the top cornice's upright faces whose front is on the street side of the trim line"""
    geo = n.geometry(); tl = n.node("CreateBldBase/BuildingTrimLineOut").geometry()
    outline = [v.point().position() for v in tl.prims()[0].vertices()]
    tot = out = 0
    for p in zone_prims(geo, "TF_Cornice"):
        for u in range(1, 16):
            for v in range(1, 6):
                nn, c = p.normalAt(u / 16.0, v / 6.0), p.positionAt(u / 16.0, v / 6.0)
                if abs(nn[1]) > 0.7: continue
                h = hou.Vector3(nn[0], 0, nn[2]).normalized()
                fwd, back = poly_inside(c + h * 0.02, outline), poly_inside(c - h * 0.02, outline)
                if fwd == back: fwd, back = poly_inside(c + h * 2.0, outline), poly_inside(c - h * 2.0, outline)
                if fwd == back: continue
                tot += 1; out += (back and not fwd)
    return out / tot if tot else -1, geo
res = {}
for shp, lab in ((0, "Square"), (1, "L"), (2, "Arced Corner"), (3, "U"), (4, "Circular")):
    m = make(BuildingShape=shp, NumOfFloor=1, UseColor=0, BuildingWidth=30, BuildingDepth=24)
    share, mg = cornice_outward(m)
    stray = [z for z in ("BuildingTrim", "TF_Cornice") if mg.findPrimAttrib("Cd") and any(p.attribValue("Cd")[0] > 0.9 and p.attribValue("Cd")[1] < 0.1 for p in zone_prims(mg, z))]
    res[lab] = (round(share, 3), stray, str(m.errors())[-80:] if m.errors() else "")
    m.destroy()
chk(all(v[0] > 0.99 and not v[2] for v in res.values()), f"I1 the top cornice faces out on every shape (share of faces: { {k: v[0] for k, v in res.items()} }); L and U were inside out")
chk(not any(v[1] for v in res.values()), f"I2 with Use Color off no moulding carries the red corner colour { {k: v[1] for k, v in res.items() if v[1]} or ''}")
r = make(BuildingShape=4, NumOfFloor=1)
rg = r.geometry(); dia = r.parm("BuildingDiameter").eval()
tot = out = 0.0
for p in zone_prims(rg, "Walls"):
    if p.type() != hou.primType.Polygon: continue
    nn = p.normal(); c = p.boundingBox().center()
    if abs(nn[1]) > 0.5: continue
    a = p.intrinsicValue("measuredarea"); tot += a; out += a * (nn.dot(hou.Vector3(c[0], 0, c[2])) > 0)
sq = make(NumOfFloor=1); sg = sq.geometry(); t2 = o2 = 0.0
for p in zone_prims(sg, "Walls"):
    if p.type() != hou.primType.Polygon: continue
    nn = p.normal(); c = p.boundingBox().center()
    if abs(nn[1]) > 0.5: continue
    a = p.intrinsicValue("measuredarea"); t2 += a; o2 += a * (nn.dot(hou.Vector3(c[0], 0, c[2])) > 0)
sq.destroy()
chk(not r.errors() and out / tot > 0.85 and abs(out / tot - o2 / t2) < 0.1, f"I3 Circular cooks and its walls face out like Square's ({out / tot:.2f} of wall area; Square {o2 / t2:.2f}; inside-out would be near 0)")
bb = rg.boundingBox(); rp = zone_prims(rg, "RoofPlane")
chk(abs(bb.sizevec()[0] - bb.sizevec()[2]) < 0.5 and dia <= bb.sizevec()[0] <= dia + 5 and len(rp) == 1 and abs(rp[0].intrinsicValue("measuredarea") - math.pi * (dia / 2 - 0.5) ** 2) < 0.03 * math.pi * (dia / 2) ** 2,
    f"I4 Circular is round: {bb.sizevec()[0]:.1f} x {bb.sizevec()[2]:.1f} m for diameter {dia}; roof {rp[0].intrinsicValue('measuredarea') if rp else 0:.0f} m2 (a disc inset 0.5 = {math.pi * (dia / 2 - 0.5) ** 2:.0f})")
db = door_bays(r)
front = [c for c in db if c[2] > dia / 2 * 0.9]; back = [c for c in db if c[2] < -dia / 2 * 0.9]; sides = [c for c in db if abs(c[0]) > dia / 2 * 0.9]
chk(len(db) == 5 and len(front) == 2 and len(back) == 1 and len(sides) == 2 and len(zone_prims(rg, "DoorGlass")) == 10 and bays(r)[2] == 0,
    f"I5 round building: 2 doors at the front, 1 at the back, 1 each side, built on the curved bays; no solid bays ({len(db)} door bays)")
for dval in (55, 47):                       # other diameters give other bay counts: the doors must not depend on a bay facing exactly forward
    r.parm("BuildingDiameter").set(dval); db = door_bays(r)
    chk(len(db) == 5 and sum(1 for c in db if c[2] > dval / 2 * 0.85) == 2, f"I6 diameter {dval}: still 5 doors, 2 at the front")
r.destroy()
# ── J: nothing rides out on the building that the Square shape does not carry ──────────────────────────
say("-- J: attributes on the output, every shape against Square (30 x 24)")
def attr_set(n):
    gg = n.geometry(0)
    return (sorted(a.name() for a in gg.globalAttribs()), sorted(a.name() for a in gg.pointAttribs()),
            sorted(a.name() for a in gg.primAttribs()), sorted(a.name() for a in gg.vertexAttribs()), sorted(x.name() for x in gg.primGroups()),
            sorted(a.name() for a in n.geometry(1).globalAttribs()))
base_attrs = None; diffs = {}
for shp, lab in ((0, "Square"), (1, "L"), (2, "Arced Corner"), (3, "U"), (4, "Circular")):
    m = make(BuildingShape=shp, NumOfFloor=1, BuildingWidth=30, BuildingDepth=24)
    at = attr_set(m)
    if base_attrs is None: base_attrs = at
    elif at != base_attrs: diffs[lab] = [sorted(set(x) ^ set(y)) for x, y in zip(at, base_attrs)]
    m.destroy()
# output 2 (roof prop points) is compared on its detail attributes only: its point data depends on the roof's size
chk(not diffs and base_attrs[0] == [] and base_attrs[5] == [], f"J1 every shape's building output carries the same attributes and groups as Square's, and no detail attributes on either output {diffs or ''}")
say(f"RESULT: {'PASS' if not fails else 'FAIL'} ({fails} failing)")
open("U:/AB_Standardization/phase_b3/test_tiers_37.log", "w").write("\n".join(log) + "\n")
