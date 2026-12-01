import hou, sys, json
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import install_library, signature
install_library()
g = hou.node("/obj").createNode("geo", "v")
for t in ("AB::PipeCreator::2.0", "AB::ValveGenerator::2.0", "AB::HardwareMaker::2.0"):
    n = g.createNode(t)
    print("==", t, "inputs", n.type().minNumInputs(), n.type().maxNumInputs(), "outputs", n.type().maxNumOutputs())
    for p in n.parms():
        pt = p.parmTemplate()
        if pt.type() in (hou.parmTemplateType.Label, hou.parmTemplateType.Separator, hou.parmTemplateType.FolderSet): continue
        print(f"   {p.name():26s} {pt.type().name():7s} {str(p.eval())[:22]:22s} {pt.label()[:34]}" + (f"  {pt.menuLabels()}" if pt.type() == hou.parmTemplateType.Menu else ""))
# the run in the reference photo, at 6 inch nominal (pipe OD 6.625 in = 0.168 m): riser, elbow, run, tee down, stub
w = g.createNode("attribwrangle", "centre_lines"); w.parm("class").set(0)
w.parm("snippet").set('''
float h = 0.75, L = 2.6, tee = 1.9;
int a = addpoint(0, set(0, 0, 0)), b = addpoint(0, set(0, h, 0)), c = addpoint(0, set(tee, h, 0)), d = addpoint(0, set(L, h, 0));
addprim(0, "polyline", a, b, c, d);
int e = addpoint(0, set(tee, 0, 0)), f = addpoint(0, set(tee, h, 0));
addprim(0, "polyline", e, f);
''')
pc = g.createNode("AB::PipeCreator::2.0", "pipes"); pc.setInput(0, w)
for k, v in (("PipeRadius", 0.084),):
    if pc.parm(k): pc.parm(k).set(v)
try:
    geo = pc.geometry(); s = signature(geo); print("pipe run:", s["pts"], s["prims"], s["bbox"], s["zones"], "errors", pc.errors())
    cv = g.createNode("convert"); cv.setInput(0, pc); geo = cv.geometry()
    P = geo.pointFloatAttribValues("P")
    polys = [[p.attribValue("name") if geo.findPrimAttrib("name") else ""] + [v.point().number() for v in p.vertices()] for p in geo.prims() if p.type() == hou.primType.Polygon]
    json.dump({"P": [[round(P[3*i], 4), round(P[3*i+1], 4), round(P[3*i+2], 4)] for i in range(len(P)//3)], "polys": polys}, open("U:/AB_Standardization/valve_tool/probe_pipe.json", "w"))
except Exception as e: print("EXC", str(e)[-300:], pc.errors())
