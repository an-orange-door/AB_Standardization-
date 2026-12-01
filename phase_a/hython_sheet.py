"""hython_sheet.py -- headless: cook AB::OutlineClassify::1.0 on a few cases, export edges/corners to JSON."""
import hou, json
EXP = json.load(open("U:/AB_Standardization/phase_a/outline_classify_expected.json"))
OUT = "U:/AB_Standardization/phase_a/outline_classify_sheet.json"
hou.hda.installFile("U:/Git/AssetBashTools/Sops/BuildingHelpers/AB.OutlineClassify.1.0.hda")
geo = hou.node("/obj").createNode("geo", "sheet")
res = {}
for name in ("L", "U", "T", "QUAD", "COURTYARD", "TWO_TOWERS", "COLLINEAR", "ROLE_REVERSAL"):
    c = EXP["cases"][name]["input"]
    src = geo.createNode("python", "src_" + name)
    src.parm("python").set(
        "import hou\nnode=hou.pwd();g=node.geometry();g.clear()\n"
        f"loops={c['loops']!r}\nroles={c.get('roles')!r}\n"
        "ra=g.addAttrib(hou.attribType.Vertex,'edge_role','') if roles else None\n"
        "for li,L in enumerate(loops):\n"
        "    pts=[g.createPoint() for _ in L]\n"
        "    [p.setPosition((x,0,z)) for p,(x,z) in zip(pts,L)]\n"
        "    poly=g.createPolygon()\n"
        "    for i,p in enumerate(pts):\n"
        "        v=poly.addVertex(p)\n"
        "        if ra: v.setAttribValue('edge_role',roles[li][i])\n")
    n = geo.createNode("AB::OutlineClassify::1.0", "oc_" + name)
    n.setInput(0, src)
    n.parm("DissolveCollinear").set(1)
    g = n.geometry()
    edges = []
    for pr in g.prims():
        a, b = (v.point() for v in pr.vertices())
        edges.append({"a": [a.position()[0], a.position()[2]], "b": [b.position()[0], b.position()[2]],
                      "i": pr.attribValue("edge_index"), "loop": pr.attribValue("loop_id"),
                      "hole": pr.attribValue("loop_is_hole"), "out": [pr.attribValue("edge_out")[0], pr.attribValue("edge_out")[2]],
                      "role": pr.attribValue("edge_role")})
    corners = [{"p": [pt.position()[0], pt.position()[2]], "i": pt.attribValue("corner_index"),
                "cvx": pt.attribValue("corner_convex"), "ang": pt.attribValue("corner_angle")} for pt in g.points()]
    res[name] = {"edges": edges, "corners": corners, "area": g.attribValue("outline_area")}
json.dump(res, open(OUT, "w"))
print("ok", list(res))
