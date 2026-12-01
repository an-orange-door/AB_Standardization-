"""export_preview.py -- cook a few tiered buildings headless and dump their polygons for draw_preview.py"""
import hou, sys, json, time
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "preview")
KEEP = {"Walls", "Corners", "BuildingTrim", "TF_Cornice", "RoofPlane", "RoofParapet", "WindowGlass", "WinCasement", "DoorGlass", "GF_SolidBays"}
CASES = {
    "A_three_tiers_centre": dict(NumTiers=3, Tier2Floors=4, Tier3Floors=6, NumOfFloor=4),
    "B_front_setback_only": dict(NumTiers=3, Tier2Floors=4, Tier3Floors=6, NumOfFloor=4, Tier2SetbackBack=0, Tier2SetbackSides=0, Tier2SetbackFront=8,
                                 Tier3SetbackBack=0, Tier3SetbackSides=0, Tier3SetbackFront=8),
    "C_one_block_as_3_6": dict(NumOfFloor=14),
}
out = {}
for name, parms in CASES.items():
    n = g.createNode(NEW)
    for k, v in parms.items(): n.parm(k).set(v)
    t = time.time(); geo = n.geometry()
    P = geo.pointFloatAttribValues("P")
    polys = []
    for pr in geo.prims():
        z = pr.attribValue("name")
        if z not in KEEP: continue
        polys.append([z] + [v.point().number() for v in pr.vertices()])
    used = sorted({i for p in polys for i in p[1:]}); remap = {i: k for k, i in enumerate(used)}
    out[name] = {"P": [[round(P[3*i], 3), round(P[3*i+1], 3), round(P[3*i+2], 3)] for i in used], "polys": [[p[0]] + [remap[i] for i in p[1:]] for p in polys]}
    print(name, f"{time.time()-t:.1f}s", len(polys), "polys", n.errors()); sys.stdout.flush()
    n.destroy()
json.dump(out, open("U:/AB_Standardization/phase_b3/preview_geo.json", "w"))
# a scene Jordan can open: the three-tier building, display flag on
n = g.createNode(NEW, "DowntownTiers")
for k, v in CASES["A_three_tiers_centre"].items(): n.parm(k).set(v)
n.setDisplayFlag(True); n.setRenderFlag(True)
hou.hipFile.save("U:/AB_Standardization/phase_b3/DowntownTiers_v001.hip")
print("saved hip")
