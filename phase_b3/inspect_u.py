import hou, sys
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "u")
n = g.createNode(NEW); n.parm("BuildingShape").set(0)
fp = g.createNode("AB::BuildingFootprintGenerator::1.1")
print("fp parms:", [(p.name(), p.eval()) for p in fp.parms()][:30])
def desc(geo, tag):
    print(tag, "pts", len(geo.points()), "prims", len(geo.prims()), "closed", [p.intrinsicValue("closed") for p in geo.prims()][:14],
          "ptattr", [a.name() for a in geo.pointAttribs()], "primattr", [a.name() for a in geo.primAttribs()], "vtxattr", [a.name() for a in geo.vertexAttribs()],
          "pgroups", [x.name() for x in geo.primGroups()], "ptgroups", [x.name() for x in geo.pointGroups()], "types", {p.type().name() for p in geo.prims()})
    bb = geo.boundingBox(); print("   bbox", [round(x, 3) for x in list(bb.minvec()) + list(bb.maxvec())])
    for p in geo.prims()[:14]:
        v = p.vertices(); a, b = v[0].point().position(), v[-1].point().position()
        cd = p.attribValue("Cd") if geo.findPrimAttrib("Cd") else (v[0].point().attribValue("Cd") if geo.findPointAttrib("Cd") else None)
        print("   prim", p.number(), len(v), "pts", [round(x, 2) for x in a], "->", [round(x, 2) for x in b], "Cd", cd, [x.name() for x in geo.primGroups() if x.contains(p)])
for nm in ("FootprintSquare", "FootprinL"):
    desc(n.node("CreateBldBase/" + nm).geometry(0), "DT " + nm + " out0"); desc(n.node("CreateBldBase/" + nm).geometry(1), "DT " + nm + " out1")
for k in ("BuildingWidth", "BuildingDepth", "BldCornerSize", "BaseModSize"):
    if fp.parm(k): fp.parm(k).set(n.parm(k).eval())
for shp in (0, 1, 3):
    fp.parm("BuildingShape").set(shp)
    desc(fp.geometry(0), f"FP1.1 shape {shp} out0"); desc(fp.geometry(1), f"FP1.1 shape {shp} out1")
