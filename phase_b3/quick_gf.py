import hou, sys, time, json
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "q")
n = g.createNode(NEW, "b"); n.parm("NumOfFloor").set(2)
lw = n.node("Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls")
for lay in (1, 0):
    n.parm("GF_Layout").set(lay)
    print("layout", lay, {nm: len(lw.node(nm).geometry().prims()) for nm in ("WindowWallsOut", "DoorWallsOut", "SolidWallsOut")}, "solid built:", len(lw.node("CreateSolidWall").geometry().prims()))
n.parm("GF_Layout").set(1)
t = time.time()
try: geo = n.geometry()
except Exception as e: geo = None; print("EXC", e)
print(f"cook {time.time()-t:.1f}s errors", str(n.errors())[-500:])
if geo:
    s = signature(geo); print(s["pts"], s["zones"])
    KEEP = {"Walls", "Corners", "BuildingTrim", "TF_Cornice", "RoofPlane", "RoofParapet", "WindowGlass", "WinCasement", "DoorGlass", "GF_SolidBays", "DoorFrameMetal"}
    P = geo.pointFloatAttribValues("P"); polys = [[pr.attribValue("name")] + [v.point().number() for v in pr.vertices()] for pr in geo.prims() if pr.attribValue("name") in KEEP]
    used = sorted({i for p in polys for i in p[1:]}); remap = {i: k for k, i in enumerate(used)}
    json.dump({"GF": {"P": [[round(P[3*i], 3), round(P[3*i+1], 3), round(P[3*i+2], 3)] for i in used], "polys": [[p[0]] + [remap[i] for i in p[1:]] for p in polys]}},
              open("U:/AB_Standardization/phase_b3/preview_geo_gf.json", "w"))
