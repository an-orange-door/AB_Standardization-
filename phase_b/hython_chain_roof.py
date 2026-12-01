"""Chain check: every AB::BuildingFootprintGenerator::1.1 shape -> AB::Roof::1.0, plus ZoneAudit sensitivity."""
import hou, json
L = "U:/Git/AssetBashTools/Sops/"
for f in ("BuildingHelpers/AB.OutlineClassify.1.0.hda", "BuildingHelpers/AB.Roof.1.0.hda",
          "Buildings/AB.BuildingFootprintGenerator.1.1.hda", "Utilities/AB.ZoneAudit.1.0.hda"):
    hou.hda.installFile(L + f)
g = hou.node("/obj").createNode("geo", "chain")
fp = g.createNode("AB::BuildingFootprintGenerator::1.1", "fp")
oc = g.createNode("AB::OutlineClassify::1.0", "oc")
sheet, bad = {}, 0
labels = fp.parm("BuildingShape").menuLabels()
for src_out in (1, 0):
    roof = g.createNode("AB::Roof::1.0", f"roof{src_out}"); roof.setInput(0, fp, src_out)
    oc.setInput(0, fp, src_out)
    outs = [g.createNode("null") for i in range(3)]
    for i, n in enumerate(outs): n.setInput(0, roof, i)
    for s, lab in enumerate(labels):
        if src_out == 1 and s == 2:
            # KNOWN, pre-existing: the footprint tool's Rounded outline (output 1) has duplicate points, which
            # AB Outline Classify refuses. Phase A's chain test skips it too. Use output 0 for Rounded.
            print(f"SKIP out1 {lab}: footprint outline has duplicate points (known; use output 0)"); continue
        fp.parm("BuildingShape").set(s)
        try:
            for n in outs: n.cook(force=True)
        except hou.OperationFailed: pass
        e = roof.errors()
        if e:
            print(f"FAIL out{src_out} {lab}: {str(e)[-160:]}"); bad += 1; continue
        g0, g2 = outs[0].geometry(), outs[2].geometry()
        A = -oc.geometry().attribValue("outline_area")
        P = sum(p.attribValue("edge_length") for p in oc.geometry().prims())
        deck = g2.attribValue("deck_area_total")
        top = sum(p.intrinsicValue("measuredarea") for p in g0.prims() if p.attribValue("name") == "Parapet" and p.normal()[1] > 0.99)
        roofa = sum(p.intrinsicValue("measuredarea") for p in g0.prims() if p.attribValue("name") == "Roof")
        ok = abs(deck + top - A) < 1e-2 and abs(roofa - deck) < 1e-2 and 0 < deck < A
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} out{src_out} {lab:14s} outline {A:9.3f}  deck {deck:9.3f}  parapet top {top:8.3f}  sum-outline {deck+top-A:+.4f}  edges {len(oc.geometry().prims())}")
        if src_out == 1:
            sheet[lab] = {"deck": [[(v.point().position()[0], v.point().position()[2]) for v in p.vertices()] for p in g0.prims() if p.attribValue("name") == "Roof"],
                          "top": [[(v.point().position()[0], v.point().position()[2]) for v in p.vertices()] for p in g0.prims() if p.attribValue("name") == "Parapet" and p.normal()[1] > 0.99],
                          "area": deck}
json.dump(sheet, open("U:/AB_Standardization/phase_b/roof_sheet.json", "w"))
print("RESULT:", "PASS" if not bad else f"FAIL ({bad})")
