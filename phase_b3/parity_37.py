"""parity_37.py -- AB::DowntownBuilding::3.7 with Tiers = 1 (and wherever tiers do not apply) must equal 3.6.

    hython U:/AB_Standardization/phase_b3/parity_37.py

Compares both outputs: point / prim counts, bounds, prim count per zone, attribute and group names, and a
checksum of every point position (rounded to 1 mm). Log: phase_b3/parity_37.log
"""
import hou, sys, time, json
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
log = []
def say(s): log.append(s); print(s); sys.stdout.flush()
install_library()
g = hou.node("/obj").createNode("geo", "parity")
SMALL = dict(BuildingWidth=30, BuildingDepth=24, NumOfFloor=2, GF_FloorHeight=10)
T3 = dict(NumTiers=3, Tier2Floors=2, Tier3Floors=2)
CASES = [  # (label, parms for both, parms for 3.7 only, curve input?)
    ("defaults", {}, {}, False),
    ("Modern style", dict(BuildingStyle=1, **SMALL), {}, False),
    # L: the top cornice faced inwards in 3.6 (rendered black). 3.7 turns it out, so L must differ from 3.6.
    ("CHANGED: shape L cornice faces out", dict(BuildingShape=1, **SMALL), {}, False),
    # Arced Corner: the trim line carried the red corner colour and the mouldings kept it as a primitive Cd.
    # 3.7 removes it. Everything else (every point position, every zone count) must still equal 3.6.
    ("ONLY-CD: shape Arced Corner", dict(BuildingShape=2, **SMALL), {}, False),
    # U is the one INTENDED difference: 3.6 lists U but builds Arced Corner; 3.7 builds a U. It must differ.
    ("CHANGED: shape U is now a U", dict(BuildingShape=3, **SMALL), {}, False),
    ("CHANGED: shape Circular is now round", dict(BuildingShape=4, **SMALL), {}, False),
    ("Solid Bays", dict(SolidBaysOn=1, **SMALL), {}, False),
    ("Pack (refused without Unreal)", dict(Pack=1, **SMALL), {}, False),      # both versions refuse with the same message
    ("Pack + Unreal materials", dict(Pack=1, MaterialStyle=1, **SMALL), {}, False),
    ("Unreal materials", dict(MaterialStyle=1, **SMALL), {}, False),
    ("Tool Mode", dict(ToolModeOn=1, **SMALL), {}, False),
    ("UV layout + lightmaps", dict(UVLayoutOn=1, LightmapsOn=1, **SMALL), {}, False),
    ("odd sizes", dict(BuildingWidth=37, BuildingDepth=23, NumOfFloor=3, BaseModSize=4, BldCornerSize=2.0, MidFloorHeight=4, TopFloorHeight=6, TopHeight=3), {}, False),
    ("curve input", dict(**SMALL), {}, True),
    ("curve input, Modern", dict(BuildingStyle=1, **SMALL), {}, True),
    # tier parameters set where tiers do NOT apply: the result must still be 3.6's
    # SELF: 3.7 with the tier parameters set must equal 3.7 without them (these shapes no longer equal 3.6)
    ("SELF: tiers ignored on shape L", dict(BuildingShape=1, **SMALL), T3, False),
    ("SELF: tiers ignored on Circular", dict(BuildingShape=4, **SMALL), T3, False),
    ("SELF: tiers ignored on U", dict(BuildingShape=3, **SMALL), T3, False),
    ("tiers ignored on curve input", dict(**SMALL), T3, True),
    ("tiers ignored in Modern style", dict(BuildingStyle=1, **SMALL), T3, False),
]
curve = g.createNode("curve", "in_curve") if hou.sopNodeTypeCategory().nodeType("curve") else None
box = g.createNode("add", "in_rect")
box.parm("points").set(4); box.parm("stdswitcher1").set(1); box.parm("switcher1").set(1); box.parm("closedall").set(1)
for i, (x, z) in enumerate(((-15, -10), (-15, 10), (15, 10), (15, -10))):
    box.parm(f"usept{i}").set(1); box.parm(f"pt{i}x").set(x); box.parm(f"pt{i}z").set(z)
print("input rect points", len(box.geometry().points()), "prims", len(box.geometry().prims()))
ONLY = [a for a in sys.argv[1:] if not a.startswith("-")]
if ONLY: CASES = [c for c in CASES if c[0] in ONLY]
fails = 0
for label, both, only_new, use_curve in CASES:
    sigs, times = [], []
    # 3.7's ground floor defaults to the new layout; parity with 3.6 is claimed for GF_Layout = As 3.6
    for typ, extra in (((NEW, {"GF_Layout": 0}) if label.startswith("SELF") else (OLD, {})), (NEW, {**only_new, "GF_Layout": 0})):
        n = g.createNode(typ)
        if use_curve: n.setInput(0, box)
        for k, v in {**both, **extra}.items(): n.parm(k).set(v)
        t = time.time()
        try:
            outs = [n.geometry(0), n.geometry(1)]
            s = [signature(o) for o in outs] + [str(n.errors())[-150:]]
        except Exception as e:
            s = ["EXC " + str(e)[-200:]]
        times.append(time.time() - t); sigs.append(s); n.destroy()
    same = sigs[0] == sigs[1] and not str(sigs[0][0]).startswith("EXC")
    if same and isinstance(sigs[0][0], dict) and sigs[0][0].get("none") and "refused" not in label:
        same = False                                    # two empty results are not a parity pass
    if label.startswith("CHANGED"):
        same = (not same) and isinstance(sigs[1][0], dict) and not sigs[1][0].get("none") and sigs[1][2] == "()"
    # (ONLY-CD is re-judged below, after the difference text is built)
    fails += 0
    detail = "" if same else "  " + "; ".join(f"out{i} {k}: {a.get(k)} != {b.get(k)}" for i, (a, b) in enumerate(zip(sigs[0][:2], sigs[1][:2]))
                                               if isinstance(a, dict) and isinstance(b, dict) for k in a if a[k] != b.get(k))[:500]
    if not same and not detail.strip(): detail = f"  {str(sigs[0])[:200]} | {str(sigs[1])[:200]}"
    if label.startswith("ONLY-CD") and not same and all(isinstance(x, dict) for x in sigs[0][:2] + sigs[1][:2]):
        import copy
        o = copy.deepcopy(sigs[0]); o[0]["attrs"][1] = [x for x in o[0]["attrs"][1] if x != "Cd"]
        same = o == sigs[1] and "Cd" in sigs[0][0]["attrs"][1]
        detail = ""
    npts = sigs[0][0]["pts"] if isinstance(sigs[0][0], dict) else "?"
    fails += not same
    if same: detail = ""
    say(f"{'PASS' if same else 'FAIL'} {label:34s} {npts:>7} pts  3.6 {times[0]:5.1f}s  3.7 {times[1]:5.1f}s{detail}")
say(f"RESULT: {'PASS' if not fails else 'FAIL'} ({fails} of {len(CASES)} differ)")
open("U:/AB_Standardization/phase_b3/parity_37.log", "a" if ONLY else "w").write("\n".join(log) + "\n")
