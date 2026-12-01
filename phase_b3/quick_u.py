import hou, sys, time, json
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "q")
n = g.createNode(NEW, "b"); n.parm("BuildingShape").set(3); n.parm("NumOfFloor").set(3)
t = time.time()
try: geo = n.geometry()
except Exception as e: geo = None; print("EXC", e)
print(f"cook {time.time()-t:.1f}s errors", str(n.errors())[-500:])
if geo:
    s = signature(geo); print(s["pts"], s["bbox"], s["zones"])
    for pr in geo.prims():
        if pr.attribValue("name") == "RoofPlane": print("RoofPlane area", round(pr.intrinsicValue("measuredarea"), 2), "want 2615.8", len(pr.vertices()), "verts")
    court = [v.point().position() for pr in geo.prims() if pr.attribValue("name") == "WindowGlass" for v in pr.vertices()]
    incourt = [q for q in court if abs(q[0]) < 10.9 and q[2] > 0.5]
    print("glass points", len(court), "facing into the court", len(incourt))
    KEEP = {"Walls", "Corners", "BuildingTrim", "TF_Cornice", "RoofPlane", "RoofParapet", "WindowGlass", "WinCasement", "DoorGlass", "GF_SolidBays"}
    P = geo.pointFloatAttribValues("P"); polys = [[pr.attribValue("name")] + [v.point().number() for v in pr.vertices()] for pr in geo.prims() if pr.attribValue("name") in KEEP]
    used = sorted({i for p in polys for i in p[1:]}); remap = {i: k for k, i in enumerate(used)}
    json.dump({"U_shape": {"P": [[round(P[3*i], 3), round(P[3*i+1], 3), round(P[3*i+2], 3)] for i in used], "polys": [[p[0]] + [remap[i] for i in p[1:]] for p in polys]}},
              open("U:/AB_Standardization/phase_b3/preview_geo_u.json", "w"))
