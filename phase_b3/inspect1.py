import hou, time, sys
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
t = time.time(); print("installed", install_library(), f"{time.time()-t:.1f}s")
g = hou.node("/obj").createNode("geo", "insp")
n = g.createNode(OLD, "b")
for p in n.parms():
    pt = p.parmTemplate()
    print(f"{p.name():28s} {pt.type().name():8s} {str(p.eval())[:30]:30s} {pt.label()}" + (f"  menu={pt.menuLabels()}" if pt.type() == hou.parmTemplateType.Menu else ""))
t = time.time(); geo = n.geometry(); print("default cook", f"{time.time()-t:.1f}s", signature(geo)["pts"], signature(geo)["zones"], signature(geo)["bbox"])
print("errors", n.errors(), "warnings", n.warnings()[:2] if n.warnings() else None)
print("inputs", n.type().minNumInputs(), n.type().maxNumInputs(), "outputs", n.type().maxNumOutputs())
