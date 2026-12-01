import hou, sys, time
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "q")
n = g.createNode(NEW, "b")
for k, v in dict(BuildingWidth=40, BuildingDepth=30, NumOfFloor=2, NumTiers=3, Tier2Floors=2, Tier3Floors=2).items(): n.parm(k).set(v)
t = time.time()
try: geo = n.geometry()
except Exception as e: print("EXC", e)
print(f"cook {time.time()-t:.1f}s errors", str(n.errors())[-600:])
if not n.errors():
    s = signature(geo); print(s["pts"], s["bbox"], s["zones"])
    c = n.node("TIER_CTRL"); print({p.name(): p.eval() for p in c.parms() if p.name()[0] in "tbno" and len(p.name()) < 8})
    for pr in geo.prims():
        if pr.attribValue("name") == "RoofPlane":
            bb = pr.boundingBox(); print("RoofPlane", round(pr.intrinsicValue("measuredarea"), 3), [round(x, 2) for x in list(bb.minvec()) + list(bb.maxvec())])
    for z in ("RoofParapet", "TF_Cornice", "BuildingTrim", "Corners", "Walls"):
        ys = sorted({round(v.point().position()[1], 2) for pr in geo.prims() if pr.attribValue("name") == z for v in pr.vertices()})
        print(z, "y levels", ys[:6], "...", ys[-4:], len(ys))
