"""Read-only: what the top-level asset outputs for the Column and Molding styles, and a short
listing of CreateColumnCurve_03 (present in the network, absent from the menu). Nothing is saved."""
import json
import os
import sys

import hou

HDA = "U:/Git/AssetBashTools/Sops/Curves/AB.FancyCurves.2.0.hda"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fancycurves_top.json")


def summary(n):
    g = n.geometry()
    bb = g.boundingBox()
    return {
        "npoints": len(g.points()),
        "prims": [[pr.type().name(), pr.numVertices(), bool(pr.isClosed()) if hasattr(pr, "isClosed") else None]
                  for pr in g.prims()],
        "bbox_min": [round(c, 5) for c in bb.minvec()], "bbox_max": [round(c, 5) for c in bb.maxvec()],
        "prim_groups": [x.name() for x in g.primGroups()],
        "errors": list(n.errors()), "warnings": list(n.warnings()),
    }


hou.hda.installFile(HDA)
geo = hou.node("/obj").createNode("geo", "read")
fc = geo.createNode("AB::FancyCurves::2.0", "fc")
fc.syncDelayedDefinition()
res = {"cases": {}}
for style, sub, vals in ((1, "colStyle", (0, 1)), (0, "MoldingStyle", (0, 1))):
    fc.parm("CurveStyle").set(style)
    for v in vals:
        fc.parm(sub).set(v)
        key = "CurveStyle=%d %s=%d" % (style, sub, v)
        try:
            res["cases"][key] = summary(fc)
        except Exception as exc:  # noqa: BLE001
            res["cases"][key] = {"error": str(exc)}
for name in ("CreateColumnCurves", "CreateColumnCurves/CreateColumnCurve_01", "CreateColumnCurves/CreateColumnCurve_02",
             "CreateColumnCurves/CreateColumnCurve_03", "CreateColumnCurves/OUT", "ColumnsOut",
             "CreateDoorTrim", "DoorTrimOut"):
    n = fc.node(name)
    res["cases"]["node " + name] = summary(n) if n is not None else {"error": "missing"}
c3 = fc.node("CreateColumnCurves/CreateColumnCurve_03")
res["col03_nodes"] = [[c.name(), c.type().name(), [i.name() if i else None for i in c.inputs()],
                       {p.name(): (p.rawValue()) for p in c.parms() if not p.isAtDefault()
                        and p.parmTemplate().type() not in (hou.parmTemplateType.Folder, hou.parmTemplateType.FolderSet)}]
                      for c in c3.children()] if c3 else None
# who reads ColumnsOut / DoorTrimOut at the top level
res["consumers"] = {name: [[d.path().replace(fc.path() + "/", ""), d.type().name()] for d in fc.node(name).dependents()]
                    for name in ("ColumnsOut", "DoorTrimOut") if fc.node(name)}
json.dump(res, open(OUT, "w"), indent=1, default=str)
print(json.dumps(res, indent=1, default=str)[:9000])
sys.exit(0)
