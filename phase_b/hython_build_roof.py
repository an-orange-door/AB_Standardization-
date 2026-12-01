"""hython_build_roof.py -- Phase B1, HEADLESS. Builds AB::Roof::1.0 (flat roof + parapet + deck) and gates it.

    hython U:/AB_Standardization/phase_b/hython_build_roof.py            build + test + mutation test
    hython U:/AB_Standardization/phase_b/hython_build_roof.py --test     test the installed HDA only

Never touches the GUI session. Log: phase_b/hython_build_roof.log
"""
import hou, sys, json, math, re, time, importlib.util

ROOT = "U:/AB_Standardization"
LIB = "U:/Git/AssetBashTools/Sops"
HDA = LIB + "/BuildingHelpers/AB.Roof.1.0.hda"
TYPE = "AB::Roof::1.0"
CLASSIFY_HDA = LIB + "/BuildingHelpers/AB.OutlineClassify.1.0.hda"
CLASSIFY = "AB::OutlineClassify::1.0"
ZONEAUDIT_HDA = LIB + "/Utilities/AB.ZoneAudit.1.0.hda"
VEX = open(ROOT + "/vex/roof_flat_build.vex", encoding="utf-8").read()
TEST_ONLY = "--test" in sys.argv

spec = importlib.util.spec_from_file_location("ref", ROOT + "/phase_b/roof_flat_reference.py")
ref = importlib.util.module_from_spec(spec); spec.loader.exec_module(ref)

log = []
def say(s):
    log.append(s); print(s); sys.stdout.flush()

HELP = r'''= AB Roof =

#type: node
#context: sop
#internal: AB::Roof::1.0

"""Builds a flat roof with a parapet from any building outline, and publishes the walkable deck for dressing tools."""

Input: a closed outline (courtyards and several outlines are fine), or the output of AB Outline Classify.

Outputs:

# Roof Surfaces: the deck (zone `Roof`) and the parapet (zone `Parapet`), welded.
# Roof Edges: the outline, one line per edge, `roof_edge` = `Parapet`, `Eave` or `Abutment`. Data for trim tools; not for rendering.
# Roof Decks: the walkable deck (group `Deck`) and its boundary (group `DeckEdge`). Data for dressing tools; not for rendering.

The deck is the outline moved inward by the parapet thickness on every edge that carries a parapet, and not
at all on edges that do not. A parapet that stops part-way along a straight wall gets a square end.

Deck attributes: `usable_area` (inside the parapets), `deck_y`, `deck_axis` (direction of the longest
edge), `max_clearance`, `is_terrace`, `is_ledge`, `tier`, `tier_above`, `region_id`, `roof_form`.
Deck boundary attributes: `deck_edge` (`Parapet`, `PartyWall`, `Open`, `Abutment`), `edge_role`, `edge_out`
(pointing away from the deck), `edge_height`, `edge_length`, `src_edge`.

`max_clearance` is the radius of the largest circle that touches three deck edges. It is exact for
rectangles, strips, rings and every convex deck. Where the widest spot is the elbow of an L it is a safe
underestimate. It is -1 (not computed) on outlines with more than 160 edges.

NOTE:
    This version treats everything on its input as one roof at one height. Stacked tiers arrive with AB
    Roof Regions.

@parameters
Parapet Edges:
    Which edges get a parapet. `Street Edges Only` uses edges whose `edge_role` is `Street`.
Parapet Height:
    Metres above the deck.
Parapet Thickness:
    Metres. The deck shrinks by this much along every parapet.
Quantise Step:
    Snap the outline to this step (metres) before building. 0 = off.
'''

SHELF = """<?xml version="1.0" encoding="UTF-8"?>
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

DECK_TOTALS = r'''// the contract's detail attributes, after every region has been built
float total = 0;
foreach (int pr; expandprimgroup(0, "Deck")) { float a = prim(0, "usable_area", pr); total += a; }
setdetailattrib(0, "roof_contract_version", 1);
setdetailattrib(0, "deck_area_total", total);
'''

SURFACE_ATTRS = r'''i@band = 0;
f@pitch_deg = 0;
s@roof_form = "Flat";
'''

def style_null(n):
    n.setUserData("nodeshape", "circle"); n.setColor(hou.Color((0, 0, 0)))

def build():
    t0 = time.time()
    hou.hda.installFile(CLASSIFY_HDA)
    work = hou.node("/obj").createNode("geo", "PhaseB_HDA")
    sub = work.createNode("subnet", "Roof")
    ptg = hou.ParmTemplateGroup()
    ptg.append(hou.MenuParmTemplate("ParapetEdges", "Parapet Edges", ("0", "1", "2"),
                                    ("All Perimeter Edges", "Street Edges Only", "None"), default_value=0))
    ptg.append(hou.FloatParmTemplate("ParapetHeight", "Parapet Height", 1, (1.1,), min=0.0, max=3.0,
                                     disable_when="{ ParapetEdges == 2 }"))
    ptg.append(hou.FloatParmTemplate("ParapetThickness", "Parapet Thickness", 1, (0.3,), min=0.0, max=1.0,
                                     disable_when="{ ParapetEdges == 2 }"))
    ptg.append(hou.FloatParmTemplate("QuantiseStep", "Quantise Step", 1, (1e-4,), min=0.0, max=0.01))
    sub.setParmTemplateGroup(ptg)

    def mk(kind, name, x, y, *inputs):
        n = sub.createNode(kind, name)
        n.setPosition(hou.Vector2(x, y if (y > -5 or kind in ("block_begin", "block_end") or name == "build") else y - 3))   # 2 x 1 grid, by hand: never auto-layout
        for i, src in enumerate(inputs):
            n.setInput(i, src)
        return n

    IN = sub.indirectInputs()[0]
    IN.setPosition(hou.Vector2(0, 2)); IN.setColor(hou.Color((0, 1, 0)))
    classify = mk(CLASSIFY, "classify", -2, 0, IN)
    classify.parm("QuantiseStep").setExpression('ch("../QuantiseStep")')
    sw = mk("switch", "already_classified", 0, -2, classify, IN)
    sw.parm("input").setExpression('hasprimattrib(opinputpath("..", 0), "edge_out") && hasprimattrib(opinputpath("..", 0), "edge_index")')
    # one roof per region: RoofRegions sends several (region_id); a bare outline is region 0
    ens = mk("attribwrangle", "ensure_region", 0, -3, sw)
    ens.parm("class").set("primitive"); ens.parm("snippet").set("i@region_id = i@region_id;   // creates it (0) when absent")
    fb = mk("block_begin", "foreach_region_begin", 0, -4, ens)
    fb.parm("method").set("piece"); fb.parm("blockpath").set("../foreach_region_end")
    bw = mk("attribwrangle", "build", 0, -5, fb)
    bw.parm("class").set(0); bw.parm("snippet").set(VEX)
    fe = mk("block_end", "foreach_region_end", 0, -6, bw)
    fe.parm("itermethod").set("pieces"); fe.parm("method").set("merge"); fe.parm("class").set("primitive")
    fe.parm("useattrib").set(1); fe.parm("attrib").set("region_id")
    fe.parm("blockpath").set("../foreach_region_begin"); fe.parm("templatepath").set("../foreach_region_begin")
    bw = fe                                             # the streams read the merged result

    def stream(name, x):
        b = mk("blast", "stream_" + name, x, -5, bw)
        b.parm("group").set("@ab_stream=" + name); b.parm("grouptype").set("prims"); b.parm("negate").set(1)
        return b
    s_deck, s_par, s_redge, s_dedge = stream("deck", -6), stream("parapet", -2), stream("roofedge", 2), stream("deckedge", 8)

    hole = mk("hole", "bridge_courtyards", -6, -6, s_deck)

    # out 0: Roof + Parapet
    n_roof = mk("name", "Roof", -6, -9, hole);  n_roof.parm("class").set("primitive"); n_roof.parm("name1").set("$OS")
    n_par = mk("name", "Parapet", -2, -9, s_par); n_par.parm("class").set("primitive"); n_par.parm("name1").set("$OS")
    m0 = mk("merge", "merge_surfaces", -4, -10, n_roof, n_par)
    fz = mk("fuse", "weld", -4, -11, m0); fz.parm("usetol3d").set(1); fz.parm("tol3d").set(1e-4)
    sattr = mk("attribwrangle", "surface_attributes", -4, -12, fz)
    sattr.parm("class").set("primitive"); sattr.parm("snippet").set(SURFACE_ATTRS)
    c0 = mk("attribdelete", "clean_surfaces", -4, -13, sattr)
    c0.parm("negate").set(1); c0.parm("primdel").set("name region_id src_edge band pitch_deg roof_form")
    o0n = mk("null", "OUT_RoofSurfaces", -4, -14, c0); style_null(o0n)
    o0 = mk("output", "output0", -4, -15, o0n); o0.parm("outputidx").set(0)

    # out 1: classified outline edges
    c1 = mk("attribdelete", "clean_edges", 2, -13, s_redge)
    c1.parm("negate").set(1)
    c1.parm("primdel").set("region_id roof_edge edge_role edge_out edge_length parapet_height parapet_thickness src_edge loop_id")
    o1n = mk("null", "OUT_RoofEdges", 2, -14, c1); style_null(o1n)
    o1 = mk("output", "output1", 2, -15, o1n); o1.parm("outputidx").set(1)

    # out 2: the dressing contract
    g_deck = mk("groupcreate", "Deck", 6, -9, hole); g_deck.parm("groupname").set("$OS")
    g_edge = mk("groupcreate", "DeckEdge", 8, -9, s_dedge); g_edge.parm("groupname").set("$OS")
    m2 = mk("merge", "merge_decks", 8, -10, g_deck, g_edge)
    tot = mk("attribwrangle", "deck_totals", 8, -11, m2)
    tot.parm("class").set(0); tot.parm("snippet").set(DECK_TOTALS)
    c2 = mk("attribdelete", "clean_decks", 8, -13, tot)
    c2.parm("negate").set(1)
    c2.parm("primdel").set("region_id tier tier_above is_terrace is_ledge deck_y usable_area deck_axis max_clearance "
                           "roof_form deck_edge edge_role edge_out edge_height edge_length src_edge loop_id")
    c2.parm("dtldel").set("roof_contract_version deck_area_total")
    o2n = mk("null", "OUT_RoofDecks", 8, -14, c2); style_null(o2n)
    o2 = mk("output", "output2", 8, -15, o2n); o2.parm("outputidx").set(2)
    o0.setDisplayFlag(True); o0.setRenderFlag(True)
    say(f"[{time.time()-t0:6.2f}s] subnet built ({len(sub.children())} nodes)")

    node = sub.createDigitalAsset(name=TYPE, hda_file_name=HDA, description="AB Roof",
                                  min_num_inputs=1, max_num_inputs=1, ignore_external_references=True)
    d = node.type().definition()
    d.setParmTemplateGroup(ptg)
    d.setMaxNumOutputs(3)
    d.addSection("Tools.shelf", SHELF)
    d.addSection("Help", HELP)
    d.addSection("IconSVG", open("U:/Git/AssetBashTools/IconDev/Icons/SOP_AB__Roof.svg", encoding="utf-8").read())
    d.setIcon("opdef:.?IconSVG")
    d.setExtraFileOption("ParmsFromVfl", False)
    d.updateFromNode(node)
    d.save(HDA, node)
    say(f"[{time.time()-t0:6.2f}s] saved {HDA}")
    hou.hda.reloadFile(HDA)
    fresh = work.createNode(TYPE, "fresh_instance")
    d2 = fresh.type().definition()
    parms = [p.name() for p in fresh.parms()]
    menu = re.findall(r"<toolSubmenu>(.*?)</toolSubmenu>", d2.sections()["Tools.shelf"].contents())
    ok = ({"ParapetEdges", "ParapetHeight", "ParapetThickness", "QuantiseStep"} <= set(parms)
          and fresh.type().maxNumOutputs() == 3 and menu == ["Asset Bash/Building Helpers"]
          and fresh.isLockedHDA() and d2.description() == "AB Roof"
          and d2.icon().endswith("Roof::1.0?IconSVG") and "<svg" in d2.sections()["IconSVG"].contents())
    say(("PASS" if ok else "FAIL") + f" fresh instance: parms {parms}, outputs {fresh.type().maxNumOutputs()}, "
        f"submenu {menu}, locked {fresh.isLockedHDA()}, label '{d2.description()}'")
    work.destroy()
    return ok

# ── test rig ────────────────────────────────────────────────────────────────────────────────────────────
SRC_CODE = r'''
import hou, json
node = hou.pwd(); geo = node.geometry(); geo.clear()
d = json.loads(node.parent().node("CASE_DATA").parm("data").eval() or "{}")
role = geo.addAttrib(hou.attribType.Vertex, "edge_role", "") if d.get("street") else None
def on_seg(p, a, b):
    ab = (b[0]-a[0], b[1]-a[1]); l2 = ab[0]**2 + ab[1]**2
    u = max(0.0, min(1.0, ((p[0]-a[0])*ab[0] + (p[1]-a[1])*ab[1]) / l2))
    return ((p[0]-a[0]-u*ab[0])**2 + (p[1]-a[1]-u*ab[1])**2) ** 0.5 < 1e-6
for L in d.get("loops", []):
    pts = []
    for x, z in L:
        p = geo.createPoint(); p.setPosition((x, d.get("y", 0.0), z)); pts.append(p)
    poly = geo.createPolygon()
    for i, p in enumerate(pts):
        v = poly.addVertex(p)
        if role and any(on_seg(q, L[i], L[(i + 1) % len(L)]) for q in d["street"]):
            v.setAttribValue("edge_role", "Street")
'''
MARK_CODE = r'''
import hou, json
node = hou.pwd(); geo = node.geometry()
d = json.loads(node.parent().node("CASE_DATA").parm("data").eval() or "{}")
at = geo.addAttrib(hou.attribType.Prim, "region_edge", "")
for pr in geo.prims():
    a, b = [v.point().position() for v in pr.vertices()]
    a, b = (a[0], a[2]), (b[0], b[2])
    ab = (b[0]-a[0], b[1]-a[1]); l2 = ab[0]**2 + ab[1]**2
    hit = False
    for p in d.get("abut", []):
        u = max(0.0, min(1.0, ((p[0]-a[0])*ab[0] + (p[1]-a[1])*ab[1]) / l2))
        hit = hit or ((p[0]-a[0]-u*ab[0])**2 + (p[1]-a[1]-u*ab[1])**2) ** 0.5 < 1e-4
    pr.setAttribValue(at, "Abutment" if hit else "Perimeter")
'''

class Rig:
    def __init__(self, name="PhaseB_Test"):
        hou.hda.installFile(CLASSIFY_HDA); hou.hda.installFile(HDA); hou.hda.installFile(ZONEAUDIT_HDA)
        self.top = hou.node("/obj").createNode("geo", name)
        self.data = self.top.createNode("null", "CASE_DATA")
        ptg = self.data.parmTemplateGroup(); ptg.append(hou.StringParmTemplate("data", "data", 1)); self.data.setParmTemplateGroup(ptg)
        self.src = self.top.createNode("python", "SRC"); self.src.parm("python").set(SRC_CODE)
        self.pre = self.top.createNode(CLASSIFY, "pre_classify"); self.pre.setInput(0, self.src)
        self.pre.parm("DissolveCollinear").set(0)
        self.mark = self.top.createNode("python", "MARK"); self.mark.parm("python").set(MARK_CODE); self.mark.setInput(0, self.pre)
        self.roof = self.top.createNode(TYPE, "UNDER_TEST")
        self.outs = []
        for i in range(3):
            n = self.top.createNode("null", f"OUT{i}"); n.setInput(0, self.roof, i); self.outs.append(n)
        self.audit = self.top.createNode("AB::ZoneAudit::1.0", "audit"); self.audit.setInput(0, self.roof, 0)

    def run(self, kw, y=0.0, T=0.3, H=1.1, classified=None):
        d = {"loops": kw["loops"], "street": kw.get("street"), "abut": kw.get("abut", []), "y": y}
        self.data.parm("data").set(json.dumps(d))
        use_mark = bool(kw.get("abut")) if classified is None else classified
        self.roof.setInput(0, self.mark if use_mark else self.src)
        self.roof.parm("ParapetEdges").set(kw.get("mode", 0))
        self.roof.parm("ParapetThickness").set(T); self.roof.parm("ParapetHeight").set(H)
        self.src.cook(force=True)
        try:
            for n in self.outs: n.cook(force=True)
        except hou.OperationFailed:
            pass
        errs = self.roof.errors()
        return errs

def tri_area(g, prims):
    return sum(p.intrinsicValue("measuredarea") for p in prims)

def check_case(rig, name, kw, plan, fails, quiet=False):
    """every assertion names the defect that trips it"""
    issues = []
    T, H, Y = 0.3, 1.1, 37.5
    r = ref.roof_flat(T=T, H=H, **kw)
    errs = rig.run(kw, y=Y, T=T, H=H)
    if errs:
        issues.append(f"cook error {errs}")
    else:
        g0, g1, g2 = (n.geometry() for n in rig.outs)
        roofp = [p for p in g0.prims() if p.attribValue("name") == "Roof"]
        parp = [p for p in g0.prims() if p.attribValue("name") == "Parapet"]
        # deck area: attribute, measured polygon, reference, plan
        deck_attr = g2.attribValue("deck_area_total")
        deck_meas = tri_area(g0, roofp)
        for label, v in (("deck_area_total", deck_attr), ("measured Roof area", deck_meas)):
            if abs(v - plan) > 2e-3: issues.append(f"{label} {v:.5f} != plan {plan:.5f} (inset wrong)")
            if abs(v - r["deck_area"]) > 2e-3: issues.append(f"{label} {v:.5f} != reference {r['deck_area']:.5f}")
        # zones
        names = sorted(set(p.attribValue("name") for p in g0.prims()))
        want = ["Parapet", "Roof"] if r["faces"] else ["Roof"]
        if names != want: issues.append(f"zones {names} != {want}")
        rep = rig.audit.geometry().attribValue("zone_report")       # ZoneAudit reports in a detail string, not warnings
        if any(tag in rep for tag in ("UNNAMED", "->", "state-in-name", "not-PascalCase")) or "zones" not in rep:
            issues.append(f"ZoneAudit: {rep!r}")
        # parapet: face count, top area (= volume / H), every face at the right height
        if len(parp) != r["faces"]: issues.append(f"parapet faces {len(parp)} != {r['faces']} (missing/extra cap or face)")
        tops = [p for p in parp if p.normal()[1] > 0.99]
        if abs(tri_area(g0, tops) - r["top_area"]) > 2e-3:
            issues.append(f"parapet top area {tri_area(g0, tops):.5f} != {r['top_area']:.5f} (volume = top x height)")
        ys = [v.point().position()[1] for p in g0.prims() for v in p.vertices()]
        if ys and (abs(min(ys) - Y) > 1e-4 or abs(max(ys) - (Y + H if r["faces"] else Y)) > 1e-4):
            issues.append(f"Y range {min(ys)}..{max(ys)}: roof not at the outline's height or parapet height wrong")
        # normals: deck up; no parapet face looks INTO the parapet body
        if any(p.normal()[1] < 0.99 for p in roofp): issues.append("a Roof face does not face up (winding)")
        if any(p.normal()[1] < -0.5 for p in parp): issues.append("a Parapet face faces down")
        for p in parp:
            n = p.normal()
            if abs(n[1]) > 0.5: continue
            c = hou.Vector3(0, 0, 0)
            for v in p.vertices(): c += v.point().position()
            c /= len(p.vertices())
            q = (c[0] + n[0] * 1e-3, c[2] + n[2] * 1e-3)
            if ref.inside(q, r["outline"]) and not ref.inside(q, r["deck"]):
                issues.append("a Parapet wall face points into the parapet body (winding)"); break
        # watertight above the roof plane: every edge used once must lie ON the roof plane
        use = {}
        for p in g0.prims():
            pts = [v.point().number() for v in p.vertices()]
            for i in range(len(pts)):
                k = tuple(sorted((pts[i], pts[(i + 1) % len(pts)]))); use[k] = use.get(k, 0) + 1
        open_len = 0.0
        for (a, b), c in use.items():
            if c != 1: continue
            pa, pb = g0.point(a).position(), g0.point(b).position()
            if abs(pa[1] - Y) > 1e-4 or abs(pb[1] - Y) > 1e-4:
                issues.append("an open edge above the roof plane (parapet not closed, or not welded to the deck)"); break
            open_len += (pa - pb).length()
        if r["parapet_edges"] == r["edges"] and abs(open_len - r["perimeter"]) > 1e-2:
            issues.append(f"open boundary {open_len:.4f} != outline perimeter {r['perimeter']:.4f} (crack between deck and parapet)")
        # out 1
        cls = {}
        for p in g1.prims(): cls[p.attribValue("roof_edge")] = cls.get(p.attribValue("roof_edge"), 0) + 1
        if cls != r["roof_edge"]: issues.append(f"roof_edge classes {cls} != {r['roof_edge']}")
        if abs(sum(p.attribValue("edge_length") for p in g1.prims()) - r["perimeter"]) > 1e-3: issues.append("RoofEdges length != perimeter")
        if g1.findPrimAttrib("name") or g2.findPrimAttrib("name"): issues.append("a data output carries s@name")
        # out 2
        deck = [p for p in g2.prims() if g2.findPrimGroup("Deck") and g2.findPrimGroup("Deck").contains(p)]
        dedge = [p for p in g2.prims() if g2.findPrimGroup("DeckEdge") and g2.findPrimGroup("DeckEdge").contains(p)]
        if len(deck) + len(dedge) != len(g2.prims()) or not deck: issues.append("RoofDecks: prims outside Deck / DeckEdge, or no Deck")
        for a in ("region_id", "tier", "tier_above", "is_terrace", "is_ledge", "deck_y", "usable_area", "deck_axis",
                  "max_clearance", "roof_form", "deck_edge", "edge_role", "edge_out", "edge_height", "edge_length"):
            if not g2.findPrimAttrib(a): issues.append(f"RoofDecks lacks '{a}'")
        if g2.attribValue("roof_contract_version") != 1: issues.append("roof_contract_version != 1")
        if not issues:
            dcls = {}
            for p in dedge: dcls[p.attribValue("deck_edge")] = dcls.get(p.attribValue("deck_edge"), 0) + 1
            if dcls != r["deck_edge"]: issues.append(f"deck_edge classes {dcls} != {r['deck_edge']}")
            if abs(tri_area(g2, deck) - r["deck_area"]) > 2e-3: issues.append("Deck group area != reference")
            d0 = deck[0]
            if abs(d0.attribValue("usable_area") - r["deck_area"]) > 2e-3: issues.append("usable_area wrong")
            if abs(d0.attribValue("deck_y") - Y) > 1e-4: issues.append("deck_y wrong")
            if d0.attribValue("is_terrace") != int(bool(kw.get("abut"))): issues.append("is_terrace wrong")
            if d0.attribValue("tier_above") != -1: issues.append("tier_above wrong")
            if name in ref.CLEARANCE and abs(d0.attribValue("max_clearance") - ref.CLEARANCE[name]) > 1e-3:
                issues.append(f"max_clearance {d0.attribValue('max_clearance'):.4f} != {ref.CLEARANCE[name]:.4f}")
            if name in ("RECT", "STRIP10", "LJOG") and abs(abs(d0.attribValue("deck_axis")[0]) - 1) > 1e-5: issues.append("deck_axis not along the long side")
            # every deck edge's edge_out must point AWAY from the deck
            for p in dedge:
                a, b = [v.point().position() for v in p.vertices()]
                o = p.attribValue("edge_out")
                q = ((a[0] + b[0]) / 2 + o[0] * 1e-3, (a[2] + b[2]) / 2 + o[2] * 1e-3)
                if ref.inside(q, r["deck"]): issues.append("a deck edge's edge_out points into the deck"); break
    if not quiet:
        say(("PASS " if not issues else "FAIL ") + f"{name:8s}" + ("" if not issues else ": " + "; ".join(issues[:5])))
    fails.append(name) if issues else None
    return issues

def run_gate(rig, quiet=False):
    fails = []
    for name, (kw, plan, src) in ref.CASES.items():
        check_case(rig, name, kw, plan, fails, quiet)
    return fails

def extra_checks(rig):
    fails = 0
    def chk(ok, msg):
        nonlocal fails
        say(("PASS " if ok else "FAIL ") + msg); fails += not ok
    # a bare outline and the same outline pre-classified must give the same roof
    kw = ref.CASES["U"][0]
    def sig():
        return [sorted((round(v.point().position()[0], 4), round(v.point().position()[1], 4), round(v.point().position()[2], 4))
                       for p in n.geometry().prims() for v in p.vertices()) for n in rig.outs]
    rig.run(kw, classified=False); a = sig()
    e = rig.run(kw, classified=True); b = sig()
    chk(not e and a == b and len(a[0]) > 0, "bare outline == pre-classified outline (U, all three outputs)")
    # input winding and start vertex must not matter
    rig.run({"loops": [kw["loops"][0][::-1]]}); c = sig()
    L = kw["loops"][0]
    rig.run({"loops": [L[3:] + L[:3]]}); d = sig()
    chk(a == c == d, "reversed winding and rotated start vertex give the same roof (U)")
    # refusals carry the tool's own message
    e = rig.run(ref.CASES["RECT"][0], T=5.0)
    chk(bool(e) and "leaves no deck" in str(e), f"parapet thicker than the roof is refused: {str(e)[:80]}")
    e = rig.run({"loops": [[(0, 0), (12, 0), (12, 8), (0, 8)], [(4, 3), (8, 3), (8, 5), (4, 5)]]}, T=1.6)
    chk(bool(e) and "the parapets meet" in str(e), f"parapets that would overlap round a courtyard are refused: {str(e)[-90:]}")
    # zero height or thickness = no parapet, full deck, no error
    e = rig.run(ref.CASES["RECT"][0], H=0.0)
    g0 = rig.outs[0].geometry()
    chk(not e and abs(tri_area(g0, g0.prims()) - 96) < 1e-3 and {p.attribValue("name") for p in g0.prims()} == {"Roof"},
        "Parapet Height 0 gives the full 96 m2 deck and no Parapet zone")
    # Quantise Step must reach the nested classifier: a 0.4 m-off outline snapped to 1 m is the 12 x 8 RECT
    rig.roof.parm("QuantiseStep").set(1.0)
    e = rig.run({"loops": [[(0.4, -0.3), (11.6, 0.2), (12.3, 8.4), (-0.4, 7.7)]]})
    v = rig.outs[2].geometry().attribValue("deck_area_total") if not e else -1
    rig.roof.parm("QuantiseStep").set(1e-4)
    chk(abs(v - 84.36) < 2e-3, f"Quantise Step 1 m snaps a ragged outline to the 12 x 8 rectangle (deck {v:.4f})")
    # no dangling references anywhere inside the asset (they evaluate to 0 silently)
    rig.run(ref.CASES["RECT"][0])
    rig.roof.syncDelayedDefinition()
    warn = [(c.name(), c.warnings()) for c in rig.roof.allSubChildren() if c.warnings()]
    warn += [("HDA node", rig.roof.warnings())] if rig.roof.warnings() else []
    refs = [p.path() for c in rig.roof.children() for p in c.parms()
            if p.keyframes() and "ch(" in p.expression() and p.getReferencedParm() == p]
    chk(not warn and not refs, f"no warnings or dangling channel references inside the asset {warn or refs or ''}")
    # ZoneAudit must be able to fail: a wrong name is reported
    bad = rig.top.createNode("attribwrangle", "bad_name"); bad.parm("class").set("primitive")
    bad.parm("snippet").set('s@name = "RoofPlane";'); bad.setInput(0, rig.roof, 0)
    rig.audit.setInput(0, bad); rig.audit.cook(force=True)
    rep = rig.audit.geometry().attribValue("zone_report")
    rig.audit.setInput(0, rig.roof, 0)
    chk("->" in rep, "ZoneAudit flags a non-canonical name (the audit check can fail)")
    # timing: a 64-edge outline (the clearance search is cubic)
    n = 64
    circ = [(20 * math.cos(2 * math.pi * i / n), 20 * math.sin(2 * math.pi * i / n)) for i in range(n)]
    t = time.time(); e = rig.run({"loops": [circ]}); dt = time.time() - t
    g2 = rig.outs[2].geometry()
    deck = [p for p in g2.prims() if g2.findPrimGroup("Deck").contains(p)]
    mc = deck[0].attribValue("max_clearance") if deck else -9
    want = 20 * math.cos(math.pi / n) - 0.3
    chk(not e and abs(mc - want) < 1e-2 and dt < 5.0, f"64-gon: max_clearance {mc:.4f} (inradius - t = {want:.4f}), cook {dt:.2f}s")
    return fails

MUTATIONS = [
    ("abutments ignored",       'abut = (re == "Abutment");', 'abut = 0;'),
    ("deck not reversed",       'for (int i = rn - 1; i >= 0; i--) append(rp', 'for (int i = 0; i < rn; i++) append(rp'),
    ("jog dropped",             'if (distance(EB[k], SA[kn]) > TOL) {', 'if (0) {'),
    ("mitre ignores neighbour", 'a1 = A[e1] - OUT[e1] * TT[e1];', 'a1 = A[e1];'),
    ("zone renamed",            None, None),
    ("end caps dropped",        'if (!PAR[kn]) addquad', 'if (0) addquad'),
    ("parapet height doubled",  'vector up = set(0, H, 0);', 'vector up = set(0, 2 * H, 0);'),
]

def mutation_test():
    """the gate must FAIL on each deliberately broken copy (edits an unlocked instance; nothing is saved)"""
    bad = 0
    for label, old, new in MUTATIONS:
        rig = Rig("Mut")
        rig.roof.allowEditingOfContents()
        if old is None:                                  # rename the Roof zone: ZoneAudit / the zone check must object
            rig.roof.node("Roof").parm("name1").set("RoofPlane")
            fails = run_gate(rig, quiet=True)
            say(("PASS " if fails else "FAIL ") + f"mutation '{label}' is caught by: {fails if fails else 'NOTHING'}")
            bad += not fails; rig.top.destroy(); continue
        w = rig.roof.node("build")
        src = w.parm("snippet").eval()
        if old not in src:
            say(f"FAIL mutation '{label}': pattern not found in the VEX"); bad += 1; rig.top.destroy(); continue
        w.parm("snippet").set(src.replace(old, new))
        fails = run_gate(rig, quiet=True)
        say(("PASS " if fails else "FAIL ") + f"mutation '{label}' is caught by: {fails if fails else 'NOTHING'}")
        bad += not fails
        rig.top.destroy()
    return bad

total = 0
if not TEST_ONLY:
    total += not build()
rig = Rig()
gate = run_gate(rig)
say(f"gate: {len(ref.CASES) - len(gate)}/{len(ref.CASES)}")
total += len(gate)
total += extra_checks(rig)
total += mutation_test()
say(f"RESULT: {'PASS' if total == 0 else 'FAIL'} ({total} failing)")
open(ROOT + "/phase_b/hython_build_roof.log", "w").write("\n".join(log) + "\n")
