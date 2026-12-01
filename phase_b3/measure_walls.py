import hou, sys
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "m")
for shp in [int(a) for a in sys.argv[1:]]:
    n = g.createNode(NEW); n.parm("BuildingShape").set(shp); n.parm("NumOfFloor").set(2)
    geo = n.geometry()
    bands = {"GF 0-20": (0, 20), "MF 20-30": (20, 30), "TF 30-43": (30, 43)}
    res = {}
    for zone in ("Walls", "WindowGlass", "RoofParapet"):
        for b, (lo, hi) in bands.items():
            tot = out = 0.0
            for p in geo.prims():
                if p.attribValue("name") != zone or p.type() != hou.primType.Polygon: continue
                nn = p.normal()
                if abs(nn[1]) > 0.5: continue
                c = p.boundingBox().center()
                if not (lo <= c[1] < hi): continue
                a = p.intrinsicValue("measuredarea")
                # radial direction is "outward" for both the square and the circle when measured per face from the centre... use face centre for square walls too
                tot += a; out += a * (1 if nn.dot(hou.Vector3(c[0], 0, c[2])) > 0 else 0)
            res[f"{zone} {b}"] = round(out / tot, 2) if tot else None
    fp = n.node("CreateBldBase/BLD_FOOTPRINT_IN").geometry()
    pts = [v.point().position() for p in fp.prims() for v in p.vertices()]
    a2 = sum(pts[i][0] * pts[(i + 1) % len(pts)][2] - pts[(i + 1) % len(pts)][0] * pts[i][2] for i in range(len(pts)))
    print(n.parm("BuildingShape").menuLabels()[shp], "footprint area2", round(a2), "prims", len(fp.prims()), res)
    n.destroy()
