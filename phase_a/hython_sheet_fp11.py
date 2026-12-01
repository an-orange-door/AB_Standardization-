"""Headless: cook AB::BuildingFootprintGenerator::1.1 for every shape at defaults; export corners/walls to JSON."""
import hou, json
hou.hda.installFile("U:/Git/AssetBashTools/Sops/Buildings/AB.BuildingFootprintGenerator.1.1.hda")
g0 = hou.node("/obj").createNode("geo", "s")
n = g0.createNode("AB::BuildingFootprintGenerator::1.1", "fp")
labels = n.parm("BuildingShape").menuLabels()
res = {}
for shp in range(len(labels)):
    n.parm("BuildingShape").set(shp)
    g = n.geometry(0)
    res[f"{shp} {labels[shp]}"] = [{"name": p.attribValue("name"), "el": p.attribValue("element"),
                                    "hole": p.attribValue("loop_is_hole") if g.findPrimAttrib("loop_is_hole") else 0,
                                    "pts": [[v.point().position()[0], v.point().position()[2]] for v in p.vertices()]}
                                   for p in g.prims()]
json.dump(res, open("U:/AB_Standardization/phase_a/fp11_sheet.json", "w"))
print("ok", len(res))
