"""Headless: list the inside of AB::BuildingFootprintGenerator::1.0 and its output groups/attributes."""
import hou
F = "U:/Git/AssetBashTools/Sops/Buildings/AB.BuildingFootprintGenerator.1.0.hda"
hou.hda.installFile(F)
g = hou.node("/obj").createNode("geo", "g")
n = g.createNode("AB::BuildingFootprintGenerator::1.0", "fp")
out = []
def walk(node, depth=0):
    for c in node.children():
        extra = ""
        if c.type().name() in ("attribwrangle",):
            extra = f"  class={c.parm('class').eval()}  snippet_len={len(c.parm('snippet').eval())}  first='{c.parm('snippet').eval().splitlines()[0][:70]}'"
        out.append("  " * depth + f"{c.name()}  [{c.type().name()}]  in={[i.name() if i else None for i in c.inputs()]}{extra}")
        if c.children() and depth < 2 and not c.type().definition():
            walk(c, depth + 1)
walk(n)
out.append("display/output: " + str([c.name() for c in n.children() if c.type().name() == 'output']))
for shape in range(3):
    n.parm("BuildingShape").set(shape)
    geo = n.geometry()
    out.append(f"shape {shape}: prims={len(geo.prims())} pts={len(geo.points())} "
               f"primgroups={[x.name() for x in geo.primGroups()]} ptgroups={[x.name() for x in geo.pointGroups()]} "
               f"prim attrs={[a.name() for a in geo.primAttribs()]} pt attrs={[a.name() for a in geo.pointAttribs()]} "
               f"detail={[a.name() for a in geo.globalAttribs()]}")
# who consumes the footprint HDA in the library? (scan HDA files' sections text for the type name; files only)
import glob, os
users = []
for f in glob.glob("U:/Git/AssetBashTools/Sops/**/*.hda", recursive=True):
    try:
        for d in hou.hda.definitionsInFile(f):
            if "BuildingFootprintGenerator" in d.sections()["Contents.gz"].contents() if "Contents.gz" in d.sections() else False:
                users.append(f"{os.path.basename(f)} :: {d.nodeTypeName()}")
    except Exception as e:
        pass
out.append("library users of BuildingFootprintGenerator: " + str(users))
print("\n".join(out))
