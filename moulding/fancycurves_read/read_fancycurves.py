"""Read-only dump of three networks inside AB::FancyCurves::2.0 (headless, hython).

Nothing is saved: the asset is instanced in an empty session, read, and the session is discarded.
Output: fancycurves_read.json next to this script.
"""
import json
import os
import sys

import hou

HDA = "U:/Git/AssetBashTools/Sops/Curves/AB.FancyCurves.2.0.hda"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fancycurves_read.json")
TARGETS = [
    "CreateColumnCurves/CreateColumnCurve_01",
    "CreateColumnCurves/CreateColumnCurve_02",
    "CreateDoorTrim/MoldingStyle_01",
]


def parm_record(p):
    rec = {}
    try:
        rec["eval"] = p.eval()
    except Exception as exc:  # noqa: BLE001
        rec["eval"] = "ERR %s" % exc
    try:
        rec["expr"] = p.expression()
    except hou.OperationFailed:
        try:
            raw = p.rawValue()
            if str(raw) != str(rec["eval"]):
                rec["raw"] = raw
        except Exception:  # noqa: BLE001
            pass
    return rec


def node_record(n, root):
    rec = {
        "path": root.relativePathTo(n),
        "type": n.type().name(),
        "inputs": [root.relativePathTo(i) if i is not None else None for i in n.inputs()],
        "parms": {},
    }
    for flag in ("isDisplayFlagSet", "isRenderFlagSet", "isBypassed"):
        try:
            rec[flag] = getattr(n, flag)()
        except Exception:  # noqa: BLE001
            pass
    for p in n.parms():
        try:
            if p.isAtDefault() and not p.keyframes():
                continue
        except Exception:  # noqa: BLE001
            pass
        if p.parmTemplate().type() in (hou.parmTemplateType.Folder, hou.parmTemplateType.FolderSet,
                                       hou.parmTemplateType.Separator, hou.parmTemplateType.Label):
            continue
        rec["parms"][p.name()] = parm_record(p)
    return rec


def geo_record(n):
    try:
        g = n.geometry()
    except Exception as exc:  # noqa: BLE001
        return {"error": str(exc)}
    if g is None:
        return {"error": "no geometry"}
    pts = [[round(c, 6) for c in pt.position()] for pt in g.points()]
    prims = []
    for pr in g.prims():
        d = {"type": pr.type().name(), "verts": [v.point().number() for v in pr.vertices()]}
        try:
            d["closed"] = pr.isClosed()
        except Exception:  # noqa: BLE001
            pass
        prims.append(d)
    bb = g.boundingBox()
    return {
        "npoints": len(pts), "nprims": len(prims),
        "bbox_min": [round(c, 6) for c in bb.minvec()], "bbox_max": [round(c, 6) for c in bb.maxvec()],
        "point_attribs": [a.name() for a in g.pointAttribs()],
        "prim_attribs": [a.name() for a in g.primAttribs()],
        "points": pts, "prims": prims,
    }


def walk(n, root, out, depth=0):
    for c in n.children():
        out.append(node_record(c, root))
        if c.isSubNetwork() and depth < 4:
            try:
                c.syncDelayedDefinition()
            except Exception:  # noqa: BLE001
                pass
            walk(c, root, out, depth + 1)


def output_node(n):
    for c in n.children():
        if c.type().name() == "output":
            return c
    for c in n.children():
        try:
            if c.isDisplayFlagSet():
                return c
        except Exception:  # noqa: BLE001
            pass
    return None


def main():
    hou.hda.installFile(HDA)
    geo = hou.node("/obj").createNode("geo", "read")
    fc = geo.createNode("AB::FancyCurves::2.0", "fc")
    fc.syncDelayedDefinition()

    result = {"hda": HDA, "houdini": hou.applicationVersionString(), "top_parms": {}, "top_children": [], "targets": {}}
    for p in fc.parms():
        if p.parmTemplate().type() in (hou.parmTemplateType.Folder, hou.parmTemplateType.FolderSet,
                                       hou.parmTemplateType.Separator, hou.parmTemplateType.Label):
            continue
        d = {"label": p.parmTemplate().label(), "eval": p.eval()}
        if p.parmTemplate().type() == hou.parmTemplateType.Menu:
            d["menu"] = list(zip(p.parmTemplate().menuItems(), p.parmTemplate().menuLabels()))
        result["top_parms"][p.name()] = d
    for c in fc.children():
        result["top_children"].append(node_record(c, fc))
    for sub in ("CreateColumnCurves", "CreateDoorTrim"):
        s = fc.node(sub)
        if s is not None:
            result["targets"][sub + " (children only)"] = {"nodes": [node_record(c, fc) for c in s.children()]}

    for t in TARGETS:
        n = fc.node(t)
        if n is None:
            result["targets"][t] = {"error": "not found"}
            continue
        try:
            n.syncDelayedDefinition()
        except Exception:  # noqa: BLE001
            pass
        nodes = []
        walk(n, fc, nodes)
        rec = {"type": n.type().name(), "nodes": nodes, "subnet_output": geo_record(n)}
        on = output_node(n)
        if on is not None:
            rec["output_node"] = fc.relativePathTo(on)
        # geometry at every direct child, so each construction step can be followed
        rec["step_geo"] = {}
        for c in n.children():
            g = geo_record(c)
            rec["step_geo"][c.name()] = g
        result["targets"][t] = rec

    with open(OUT, "w") as f:
        json.dump(result, f, indent=1, default=str)
    print("wrote", OUT)


main()
sys.exit(0)
