import hou, sys
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "q"); n = g.createNode(NEW, "b")
lw = n.node("Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls")
for nm in ("GroupedWallsOut", "WindowWallsOut", "DoorWallsOut", "SolidWallsOut"):
    geo = lw.node(nm).geometry()
    print(nm, len(geo.prims()), "prims; groups", {x.name(): len(x.prims()) for x in geo.primGroups() if len(x.prims())})
geo = lw.node("GroupedWallsOut").geometry()
p = geo.prims()[0]; print("module prim verts", len(p.vertices()), [tuple(round(c, 2) for c in v.point().position()) for v in p.vertices()], "attrs", [a.name() for a in geo.primAttribs()], [a.name() for a in geo.pointAttribs()])
for nm in ("grouprange1", "GroupRange1", "grouprange2", "GroupRange2"):
    c = lw.node("GroupRanges/" + nm); print(nm, c.type().name(), [i.name() for i in c.inputs()])
