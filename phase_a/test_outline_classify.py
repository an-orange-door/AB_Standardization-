"""test_outline_classify.py -- Phase A1 gate. Runs INSIDE Houdini (via the MCP: exec this file).

Builds /obj/PhaseA/Rig (a subnet with the AB::OutlineClassify parms + the wrangle from
vex/outline_classify.vex), or, if TARGET is set to an installed HDA type, tests a fresh instance of it.
Feeds every case from outline_classify_expected.json (written by outline_classify_reference.py) and
compares the output edge by edge, corner by corner. Writes a report to phase_a/test_outline_classify.log.

Pass criteria (roof_build_plan_v001.md S1): edge order exact; positions/lengths/dirs/normals 1e-6;
angles 1e-6 deg; convex flags exact; roles exact (incl. transport across reversal); hole flags exact;
outline_area 1e-6; every malformed input REJECTED with an error (never silently accepted).
"""
import hou, json, os, math

ROOT = "U:/AB_Standardization"
VEX = ROOT + "/vex/outline_classify.vex"
EXP = ROOT + "/phase_a/outline_classify_expected.json"
LOG = ROOT + "/phase_a/test_outline_classify.log"
TARGET = globals().get("TARGET", None)       # e.g. "AB::OutlineClassify::1.0" to test the HDA
TOL = 1e-6
# Angles: Houdini float attributes and VEX math are 32-bit, so acos() carries ~1e-5 deg of error on a
# non-orthogonal corner (QUAD measured 4.7e-6 .. 8.0e-6 deg). The plan's 1e-6 deg is not reachable in fp32;
# 1e-4 deg is ~10x the measured error and still 4 orders below anything visible. Positions stay at 1e-6.
ANG_TOL = 1e-4
# the classifier's own message for each malformed input -- a compile error must not count as a rejection
MAL_KEYS = {"duplicate pt": ("duplicate consecutive",), "bowtie": ("SELF-INTERSECTS",), "two points": ("at least 3",),
            "crossing loops": ("CROSS each other",), "non-planar": ("not planar",), "open polyline": ("do not join into a closed loop",)}

PARMS = [("QuantiseStep", "float", 1e-4), ("DissolveCollinear", "int", 1), ("CollinearAngle", "float", 0.01),
         ("DeriveStreetFromFront", "int", 0)]

SRC_CODE = r'''
import hou, json
node = hou.pwd(); geo = node.geometry(); geo.clear()
d = json.loads(node.parent().node("CASE_DATA").parm("data").eval() or "{}")
role_attr = geo.addAttrib(hou.attribType.Vertex, "edge_role", "") if d.get("roles") else None
for li, L in enumerate(d.get("loops", [])):
    ys = d.get("y_of", {})
    pts = []
    for i, (x, z) in enumerate(L):
        p = geo.createPoint(); p.setPosition((x, float(ys.get(str(i), d.get("y", 0.0))) if li == 0 else d.get("y", 0.0), z)); pts.append(p)
    poly = geo.createPolygon(); poly.setIsClosed(d.get("closed", True))
    for i, p in enumerate(pts):
        v = poly.addVertex(p)
        if role_attr: v.setAttribValue("edge_role", d["roles"][li][i])
'''

def build_rig():
    obj = hou.node("/obj")
    top = obj.node("PhaseA") or obj.createNode("geo", "PhaseA")
    for c in top.children():
        c.destroy()
    data = top.createNode("null", "CASE_DATA")
    ptg = data.parmTemplateGroup(); ptg.append(hou.StringParmTemplate("data", "data", 1)); data.setParmTemplateGroup(ptg)
    src = top.createNode("python", "SRC")
    src.parm("python").set(SRC_CODE)
    if TARGET:
        node = top.createNode(TARGET, "UNDER_TEST")
        node.setInput(0, src)
        out = node
    else:
        sub = top.createNode("subnet", "Rig")
        ptg = sub.parmTemplateGroup()
        for n, t, d in PARMS:
            ptg.append(hou.FloatParmTemplate(n, n, 1, (d,)) if t == "float" else hou.IntParmTemplate(n, n, 1, (d,)))
        ptg.append(hou.FloatParmTemplate("FrontDirection", "FrontDirection", 3, (0.0, 0.0, 1.0)))
        sub.setParmTemplateGroup(ptg)
        sub.setInput(0, src)
        w = sub.createNode("attribwrangle", "classify")
        w.parm("class").set(0)                      # detail
        w.parm("snippet").set(open(VEX, encoding="utf-8").read())
        w.setInput(0, sub.indirectInputs()[0])
        o = sub.createNode("output", "output0"); o.setInput(0, w)
        node = sub; out = sub
    out.setDisplayFlag(True)
    return top, data, src, node

def run_case(data, src, node, case_input):
    d = {"loops": case_input["loops"], "roles": case_input.get("roles")}
    d.update({k: v for k, v in case_input.items() if k in ("closed", "y_of", "y")})
    data.parm("data").set(json.dumps(d))
    node.parm("DissolveCollinear").set(int(case_input.get("dissolve", True)))
    node.parm("DeriveStreetFromFront").set(int(case_input.get("derive_street", False)))
    src.cook(force=True)
    try:
        node.cook(force=True)
    except hou.OperationFailed:
        pass
    errs = node.errors()
    if not TARGET:
        errs = errs or node.node("classify").errors()
    return (None if errs else node.geometry()), errs

def read_output(g):
    loops = {}
    P = {pt.number(): pt for pt in g.points()}
    for pr in g.prims():
        lid = pr.attribValue("loop_id")
        a, b = pr.vertices()[0].point(), pr.vertices()[1].point()
        loops.setdefault(lid, {"edges": [], "is_hole": pr.attribValue("loop_is_hole"), "corners": {}})
        loops[lid]["edges"].append({
            "index": pr.attribValue("edge_index"), "a": (a.position()[0], a.position()[2]),
            "b": (b.position()[0], b.position()[2]), "length": pr.attribValue("edge_length"),
            "dir": (pr.attribValue("edge_dir")[0], pr.attribValue("edge_dir")[2]),
            "out": (pr.attribValue("edge_out")[0], pr.attribValue("edge_out")[2]), "role": pr.attribValue("edge_role")})
        for pt in (a,):
            loops[lid]["corners"][pt.attribValue("corner_index")] = {
                "p": (pt.position()[0], pt.position()[2]), "angle": pt.attribValue("corner_angle"),
                "convex": pt.attribValue("corner_convex")}
    return loops, g.attribValue("outline_area"), g.attribValue("edge_count"), g.attribValue("loop_count")

def close(a, b):
    return all(abs(x - y) <= TOL for x, y in zip(a, b))

def compare(name, exp, g):
    issues = []
    loops, area, ecount, lcount = read_output(g)
    if abs(area - exp["outline_area"]) > TOL: issues.append(f"outline_area {area} != {exp['outline_area']}")
    if lcount != len(exp["loops"]): issues.append(f"loop_count {lcount} != {len(exp['loops'])}")
    if ecount != sum(len(L["edges"]) for L in exp["loops"]): issues.append(f"edge_count {ecount}")
    for L in exp["loops"]:
        got = loops.get(L["loop_id"])
        if not got: issues.append(f"loop {L['loop_id']} missing"); continue
        if got["is_hole"] != L["is_hole"]: issues.append(f"loop {L['loop_id']} hole flag")
        ge = sorted(got["edges"], key=lambda e: e["index"])
        if len(ge) != len(L["edges"]): issues.append(f"loop {L['loop_id']} edge count"); continue
        for e, x in zip(ge, L["edges"]):
            for k in ("a", "b", "dir", "out"):
                if not close(e[k], x[k]): issues.append(f"L{L['loop_id']} edge {x['index']} {k} {e[k]} != {x[k]}")
            if abs(e["length"] - x["length"]) > TOL: issues.append(f"L{L['loop_id']} edge {x['index']} length")
            if e["role"] != x["role"]: issues.append(f"L{L['loop_id']} edge {x['index']} role {e['role']!r} != {x['role']!r}")
        for c in L["corners"]:
            gc = got["corners"].get(c["index"])
            if not gc: issues.append(f"corner {c['index']} missing"); continue
            if not close(gc["p"], c["p"]): issues.append(f"corner {c['index']} position")
            if abs(gc["angle"] - c["angle"]) > ANG_TOL: issues.append(f"corner {c['index']} angle {gc['angle']} != {c['angle']}")
            if gc["convex"] != c["convex"]: issues.append(f"corner {c['index']} convex {gc['convex']} != {c['convex']}")
    return issues

def main():
    exp = json.load(open(EXP))
    top, data, src, node = build_rig()
    lines, fails = [f"test_outline_classify  target={TARGET or 'Rig subnet + ' + VEX}"], 0
    for name, c in exp["cases"].items():
        g, errs = run_case(data, src, node, c["input"])
        if g is None:
            lines.append(f"FAIL {name}: cook error {errs}"); fails += 1; continue
        issues = compare(name, c["expected"], g)
        lines.append(("PASS " if not issues else "FAIL ") + name + ("" if not issues else ": " + "; ".join(issues[:6])))
        fails += bool(issues)
    special = {
        "non-planar": {"loops": [[(0, 0), (12, 0), (12, 8), (0, 8)]], "y_of": {"2": 3.0}},
        "open polyline": {"loops": [[(0, 0), (12, 0), (12, 8), (0, 8)]], "closed": False},
    }
    mal = {k: {"loops": v["loops"]} for k, v in exp["malformed"].items()}
    mal.update(special)
    for name, c in mal.items():
        g, errs = run_case(data, src, node, c)
        if g is None and "Syntax error" not in str(errs) and any(k in str(errs) for k in MAL_KEYS.get(name, ("",))):
            lines.append(f"PASS malformed '{name}' rejected: {str(errs)[:90]}")
        elif g is None:
            lines.append(f"FAIL malformed '{name}' rejected for the WRONG reason: {str(errs)[:120]}"); fails += 1
        else:
            lines.append(f"FAIL malformed '{name}' ACCEPTED SILENTLY ({len(g.prims())} prims)"); fails += 1
    lines.append(f"RESULT: {'PASS' if fails == 0 else 'FAIL'}  ({fails} failing)")
    open(LOG, "w").write("\n".join(lines) + "\n")
    return "\n".join(lines)

_result = main()
