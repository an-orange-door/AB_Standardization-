import hou, sys
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "insp")
n = g.createNode(OLD, "b"); n.syncDelayedDefinition()
def dump(path, depth=0, maxdepth=0):
    node = n.node(path) if path else n
    for c in sorted(node.children(), key=lambda c: -c.position()[1]):
        ins = [(i.name() if i else "-") for i in c.inputs()]
        vals = []
        for p in c.parms():
            try:
                if p.isAtDefault(): continue
                try: e = p.expression(); vals.append(f"{p.name()}={{{e}}}")
                except hou.OperationFailed: vals.append(f"{p.name()}={str(p.unexpandedString() if p.parmTemplate().type()==hou.parmTemplateType.String else p.eval())[:60]}")
            except Exception: pass
        kids = len(c.children())
        print("  " * depth + f"{c.name()} [{c.type().name()}]{' (%d kids)' % kids if kids else ''} <- {ins}  " + "; ".join(vals)[:260])
        if kids and depth < maxdepth and not c.isLockedHDA(): dump(path + "/" + c.name() if path else c.name(), depth + 1, maxdepth)
for sec in sys.argv[1:]:
    path, md = sec.split(":")
    print("=====", path or "<root>"); dump(path, 0, int(md))
