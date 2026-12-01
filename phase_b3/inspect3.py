import hou, sys, re
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "insp")
n = g.createNode(OLD, "b"); n.syncDelayedDefinition()
pat = re.compile(sys.argv[1])
def walk(node):
    for c in node.children():
        yield c
        if not c.isLockedHDA(): yield from walk(c)
for c in walk(n):
    for p in c.parms():
        try: raw = p.rawValue() if not p.keyframes() else p.expression()
        except Exception: continue
        if isinstance(raw, str) and pat.search(raw):
            print(f"{c.path().replace(n.path(), '')}  {p.name()} = {raw[:150]}")
