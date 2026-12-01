import hou, sys, time, json
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
shp, tag = int(sys.argv[1]), sys.argv[2]
g = hou.node("/obj").createNode("geo", "q")
n = g.createNode(NEW, "b"); n.parm("BuildingShape").set(shp); n.parm("NumOfFloor").set(3)
t = time.time()
try: geo = n.geometry()
except Exception as e: geo = None; print("EXC", e)
print(f"cook {time.time()-t:.1f}s errors", str(n.errors())[-500:])
lw = n.node("Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls")
print({nm: len(lw.node(nm).geometry().prims()) for nm in ("WindowWallsOut", "DoorWallsOut", "SolidWallsOut")}, "arc bays", len(lw.node("GroupedWalls/ArcOut").geometry().prims()))
if geo:
    s = signature(geo); print(s["pts"], s["bbox"], s["zones"])
    KEEP = {"Walls", "Corners", "BuildingTrim", "TF_Cornice", "RoofPlane", "RoofParapet", "WindowGlass", "WinCasement", "DoorGlass", "GF_SolidBays", "DoorFrameMetal"}
    out = hou.node("/obj").createNode("geo", "conv"); om = out.createNode("object_merge"); om.parm("objpath1").set(n.path())
    cv = out.createNode("convert"); cv.setInput(0, om)                     # mouldings are NURBS surfaces: polygons for the drawing
    geo = cv.geometry()
    P = geo.pointFloatAttribValues("P"); polys = [[pr.attribValue("name")] + [v.point().number() for v in pr.vertices()] for pr in geo.prims() if pr.attribValue("name") in KEEP and pr.type() == hou.primType.Polygon]
    used = sorted({i for p in polys for i in p[1:]}); remap = {i: k for k, i in enumerate(used)}
    json.dump({tag: {"P": [[round(P[3*i], 3), round(P[3*i+1], 3), round(P[3*i+2], 3)] for i in used], "polys": [[p[0]] + [remap[i] for i in p[1:]] for p in polys]}},
              open(f"U:/AB_Standardization/phase_b3/preview_geo_{tag}.json", "w"))
