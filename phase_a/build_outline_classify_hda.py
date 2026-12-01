"""build_outline_classify_hda.py -- create AB::OutlineClassify::1.0 (Phase A1). Runs INSIDE Houdini via the MCP.

Builds a subnet with the parm interface + the detail wrangle (VEX read from vex/outline_classify.vex), turns
it into an HDA, and works around the known traps (memory: ab-utility-hdas-standardization):
  * createDigitalAsset does NOT promote the parm interface -> set it on the definition explicitly;
  * no Tools.shelf section is created -> add one (submenu 'Asset Bash/Building Helpers', with the space);
  * verify by creating a FRESH instance and listing its parms.
"""
import hou, re

ROOT = "U:/AB_Standardization"
HDA = "U:/Git/AssetBashTools/Sops/BuildingHelpers/AB.OutlineClassify.1.0.hda"
TYPE = "AB::OutlineClassify::1.0"
VEX = open(ROOT + "/vex/outline_classify.vex", encoding="utf-8").read()

HELP = r'''= AB Outline Classify =

#type: node
#context: sop
#internal: AB::OutlineClassify::1.0

"""Classifies any closed outline, with holes, into edges and corners. Shared by footprints, massing tiers and roofs."""

Input: closed planar polygons. Outer outlines and holes can be separate primitives; holes are found by
containment.

Output: one 2-point polyline per edge; points are shared between adjacent edges.

* Point: `corner_index`, `corner_angle` (interior, degrees), `corner_convex` (+1 convex, 0 straight, -1 reflex),
  `corner_turn`, `loop_id`.
* Primitive: `edge_index`, `loop_id`, `loop_is_hole`, `edge_length`, `edge_dir`, `edge_out` (outward normal),
  `edge_role`, `roof_pitch`, `roof_gable`.
* Detail: `outline_area` (negative = house winding), `edge_count`, `loop_count`.

Winding: outer outlines counter-clockwise seen from above (negative shoelace), holes the opposite. Each loop
starts at the corner nearest its bounding-box minimum. Per-edge input values (`edge_role`, `roof_pitch`,
`roof_gable` on vertices or points) stay on their physical edge when a loop is reversed.

Errors, never silent: fewer than 3 points, open polyline, non-planar outline, duplicate consecutive points,
self-intersection, loops crossing each other.

@parameters
Quantise Step:
    Snap X and Z to this step (metres) before classifying. 0 = off.
Dissolve Collinear:
    Remove straight-through corners (for module-resampled outlines). A corner is kept if its two edges carry
    different roles, pitches or gable flags.
Collinear Angle:
    Corners turning less than this (degrees) count as straight.
Front Direction:
    The direction the front faces (default +Z).
Derive Street From Front:
    Edges whose outward normal is within 45 degrees of Front Direction get the role `Street` when no role is
    supplied.
'''

def shelf_xml():
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<shelfDocument>
  <tool name="$HDA_DEFAULT_TOOL" label="$HDA_LABEL" icon="$HDA_ICON">
    <toolMenuContext name="viewer">
      <contextNetType>SOP</contextNetType>
    </toolMenuContext>
    <toolMenuContext name="network">
      <contextOpType>$HDA_TABLE_AND_NAME</contextOpType>
    </toolMenuContext>
    <toolSubmenu>Asset Bash/Building Helpers</toolSubmenu>
    <script scriptType="python"><![CDATA[import soptoolutils

soptoolutils.genericTool(kwargs, '$HDA_NAME')]]></script>
  </tool>
</shelfDocument>
"""

def build():
    obj = hou.node("/obj")
    work = obj.node("PhaseA_HDA") or obj.createNode("geo", "PhaseA_HDA")
    for c in work.children():
        c.destroy()
    sub = work.createNode("subnet", "OutlineClassify")
    ptg = hou.ParmTemplateGroup()
    ptg.append(hou.FloatParmTemplate("QuantiseStep", "Quantise Step", 1, (1e-4,), min=0.0, max=0.01))
    ptg.append(hou.ToggleParmTemplate("DissolveCollinear", "Dissolve Collinear", True))
    ptg.append(hou.FloatParmTemplate("CollinearAngle", "Collinear Angle", 1, (0.01,), min=0.0, max=5.0))
    ptg.append(hou.FloatParmTemplate("FrontDirection", "Front Direction", 3, (0.0, 0.0, 1.0),
                                     naming_scheme=hou.parmNamingScheme.XYZW))
    ptg.append(hou.ToggleParmTemplate("DeriveStreetFromFront", "Derive Street From Front", False))
    sub.setParmTemplateGroup(ptg)
    w = sub.createNode("attribwrangle", "classify")
    w.parm("class").set(0)
    w.parm("snippet").set(VEX)
    w.setInput(0, sub.indirectInputs()[0])
    o = sub.createNode("output", "output0")
    o.setInput(0, w)
    o.setDisplayFlag(True)
    sub.layoutChildren()      # inside the new asset only; never the user's networks
    hda_node = sub.createDigitalAsset(name=TYPE, hda_file_name=HDA, description="AB Outline Classify",
                                      min_num_inputs=1, max_num_inputs=1, ignore_external_references=True)
    d = hda_node.type().definition()
    d.setParmTemplateGroup(ptg)                       # trap 1: promote the interface explicitly
    d.addSection("Tools.shelf", shelf_xml())          # trap 2: no shelf section by default
    d.addSection("Help", HELP)
    d.setExtraFileOption("ParmsFromVfl", False)
    d.save(HDA, hda_node)
    hou.hda.installFile(HDA)
    # trap 3: verify on a FRESH instance
    fresh = work.createNode(TYPE, "fresh_instance")
    names = [p.name() for p in fresh.parms()]
    d2 = fresh.type().definition()
    sub_menu = re.findall(r"<toolSubmenu>(.*?)</toolSubmenu>", d2.sections()["Tools.shelf"].contents())
    fresh.destroy()
    return f"saved {HDA}\nfresh instance parms: {names}\nsubmenu: {sub_menu}\nsections: {sorted(d2.sections())}"

_result = build()
