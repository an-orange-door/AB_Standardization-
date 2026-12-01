"""hython_build_regions.py -- Phase B2, HEADLESS. Builds AB::RoofRegions::1.0 (tier stack -> roof regions) and gates
it, alone and chained into AB::Roof::1.0.

    hython U:/AB_Standardization/phase_b/hython_build_regions.py           build + test + mutation test
    hython U:/AB_Standardization/phase_b/hython_build_regions.py --test    test the installed HDA only

Oracle for rectilinear cases: region_difference() in research/roof_reference_v001.py (a cell-grid method, unrelated
to the HDA's cut-and-side-test method). Plan numbers (roof_build_plan_v001.md 5.1 / S3) are typed below.
Log: phase_b/hython_build_regions.log
"""
import hou, sys, json, math, re, time, random, importlib.util

ROOT = "U:/AB_Standardization"
LIB = "U:/Git/AssetBashTools/Sops"
HDA = LIB + "/BuildingHelpers/AB.RoofRegions.1.0.hda"
TYPE = "AB::RoofRegions::1.0"
ROOF_HDA, ROOF = LIB + "/BuildingHelpers/AB.Roof.1.0.hda", "AB::Roof::1.0"
CLASSIFY_HDA, CLASSIFY = LIB + "/BuildingHelpers/AB.OutlineClassify.1.0.hda", "AB::OutlineClassify::1.0"
ZONEAUDIT_HDA = LIB + "/Utilities/AB.ZoneAudit.1.0.hda"
VEX = open(ROOT + "/vex/roof_regions.vex", encoding="utf-8").read()
TEST_ONLY = "--test" in sys.argv

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
oracle = load("oracle", ROOT + "/research/roof_reference_v001.py")
flat = load("flat", ROOT + "/phase_b/roof_flat_reference.py")

log = []
def say(s):
    log.append(s); print(s); sys.stdout.flush()

HELP = r'''= AB Roof Regions =

#type: node
#context: sop
#internal: AB::RoofRegions::1.0

"""Turns a stack of building tiers into the roof areas that are open to the sky: the top roof and every setback terrace."""

Input: one closed polygon per tier footprint, with two primitive attributes:

* `tier` (integer): 0 is the lowest tier.
* `tier_top` (float): the height of that tier's roof.

Several polygons can share a tier (two towers on one podium). A polygon inside another polygon of the same
tier is a courtyard. Only the plan (X and Z) of the input is read.

Each tier's region is its footprint minus every footprint above it, placed at `tier_top`.

Outputs:

# Region Edges: one line per edge, classified like AB Outline Classify, ready for AB Roof. `region_edge` is `Perimeter` (the edge of the building) or `Abutment` (against the wall of a tier above).
# Region Faces: one flat polygon per region with `region_area`. Data; it has no material zone.

Edge attributes added to the AB Outline Classify set: `region_id`, `tier`, `roof_y`, `region_edge`,
`abut_tier` (the tier whose wall it is; -1 on a perimeter edge), `tier_prim` and `tier_edge` (the input
polygon and its edge that this edge lies on).

A tier wall that is flush with the wall below leaves no terrace there. A tier that only touches the tier
below at a corner removes nothing.

WARNING:
    A tier that hangs over the tier below is reported with a warning, and the overhang is not roofed.

@parameters
Quantise Step:
    Snap the footprints to this step (metres) before working. 0 = off.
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

ATTACH = r'''// Put the region data back on each classified edge. Input 1 = this region's loops (polygons): the data rides
// on the vertex that STARTS each edge. Edges are matched by both end positions.
string need[] = {"region_edge", "abut_tier", "tier_prim", "tier_edge"};
foreach (string a; need)
    if (!hasvertexattrib(1, a)) { error("AB Roof Regions internal: vertex attribute '%s' did not reach the classifier.", a); return; }
int pts[] = primpoints(0, @primnum);
vector a = point(0, "P", pts[0]), b = point(0, "P", pts[1]);
int found = 0;
foreach (int np; nearpoints(1, a, 1e-3)) {
    foreach (int v; pointvertices(1, np)) {
        int pr = vertexprim(1, v);
        int n = len(primvertices(1, pr));
        int vn = primvertex(1, pr, (vertexprimindex(1, v) + 1) % n);
        vector q = point(1, "P", vertexpoint(1, vn));
        if (distance(q, b) > 1e-3) continue;
        string re = vertex(1, "region_edge", v);
        s@region_edge = re;
        i@abut_tier = vertex(1, "abut_tier", v);
        i@tier_prim = vertex(1, "tier_prim", v);
        i@tier_edge = vertex(1, "tier_edge", v);
        i@region_id = prim(1, "region_id", pr);
        i@tier = prim(1, "tier", pr);
        f@roof_y = prim(1, "roof_y", pr);
        found = 1;
    }
}
if (!found) error("AB Roof Regions internal: a classified edge near (%g, %g) matches no region edge.", a.x, a.z);
'''

def style_null(n):
    n.setUserData("nodeshape", "circle"); n.setColor(hou.Color((0, 0, 0)))

def build():
    t0 = time.time()
    hou.hda.installFile(CLASSIFY_HDA)
    work = hou.node("/obj").createNode("geo", "PhaseB2_HDA")
    sub = work.createNode("subnet", "RoofRegions")
    ptg = hou.ParmTemplateGroup()
    ptg.append(hou.FloatParmTemplate("QuantiseStep", "Quantise Step", 1, (1e-4,), min=0.0, max=0.01))
    sub.setParmTemplateGroup(ptg)

    def mk(kind, name, x, y, *inputs):
        n = sub.createNode(kind, name)
        n.setPosition(hou.Vector2(x, y))            # 2 x 1 grid, placed by hand: never auto-layout
        for i, src in enumerate(inputs):
            n.setInput(i, src)
        return n

    IN = sub.indirectInputs()[0]
    IN.setPosition(hou.Vector2(0, 2)); IN.setColor(hou.Color((0, 1, 0)))
    rg = mk("attribwrangle", "regions", 0, 0, IN)
    rg.parm("class").set(0); rg.parm("snippet").set(VEX)

    # warnings raised inside a wrangle do not reach the asset node; an Error SOP does
    ew = mk("error", "report_overhang", 0, -1, rg)
    ew.parm("numerror").set(1); ew.parm("severity1").set("warn")
    ew.parm("errormsg1").set('`details("../regions", "overhang_warning")`')
    ew.parm("enable1").setExpression('strlen(details("../regions", "overhang_warning")) > 0')
    rg = ew
    # out 0: classify each region with the shared classifier, then put the region data back
    fb = mk("block_begin", "foreach_region_begin", -4, -2, rg)
    fb.parm("method").set("piece"); fb.parm("blockpath").set("../foreach_region_end")
    cl = mk(CLASSIFY, "classify", -4, -3, fb)
    cl.parm("DissolveCollinear").set(0)             # a straight wall can change from Perimeter to Abutment part-way
    cl.parm("QuantiseStep").setExpression('ch("../QuantiseStep")')
    at = mk("attribwrangle", "attach_region_data", -4, -4, cl, fb)
    at.parm("class").set("primitive"); at.parm("snippet").set(ATTACH)
    fe = mk("block_end", "foreach_region_end", -4, -5, at)
    fe.parm("itermethod").set("pieces"); fe.parm("method").set("merge"); fe.parm("class").set("primitive")
    fe.parm("useattrib").set(1); fe.parm("attrib").set("region_id")
    fe.parm("blockpath").set("../foreach_region_begin"); fe.parm("templatepath").set("../foreach_region_begin")
    c0 = mk("attribdelete", "clean_edges", -4, -6, fe)
    c0.parm("negate").set(1)
    c0.parm("ptdel").set("corner_index corner_angle corner_convex corner_turn loop_id")
    c0.parm("primdel").set("edge_index loop_id loop_is_hole edge_length edge_dir edge_out edge_role roof_pitch roof_gable "
                           "region_id tier roof_y region_edge abut_tier tier_prim tier_edge")
    o0n = mk("null", "OUT_RegionEdges", -4, -7, c0); style_null(o0n)
    o0 = mk("output", "output0", -4, -8, o0n); o0.parm("outputidx").set(0)

    # out 1: flat faces, courtyards and towers bridged out
    rv = mk("reverse", "face_up", 4, -2, rg)
    ho = mk("hole", "bridge_holes", 4, -3, rv)
    c1 = mk("attribdelete", "clean_faces", 4, -6, ho)
    c1.parm("negate").set(1); c1.parm("primdel").set("region_id tier roof_y region_area hole_count")
    c1.parm("dtldel").set("region_count")
    o1n = mk("null", "OUT_RegionFaces", 4, -7, c1); style_null(o1n)
    o1 = mk("output", "output1", 4, -8, o1n); o1.parm("outputidx").set(1)
    o0.setDisplayFlag(True); o0.setRenderFlag(True)
    say(f"[{time.time()-t0:6.2f}s] subnet built ({len(sub.children())} nodes)")

    node = sub.createDigitalAsset(name=TYPE, hda_file_name=HDA, description="AB Roof Regions",
                                  min_num_inputs=1, max_num_inputs=1, ignore_external_references=True)
    d = node.type().definition()
    d.setParmTemplateGroup(ptg)
    d.setMaxNumOutputs(2)
    d.addSection("Tools.shelf", SHELF)
    d.addSection("Help", HELP)
    d.addSection("IconSVG", open("U:/Git/AssetBashTools/IconDev/Icons/SOP_AB__RoofRegions.svg", encoding="utf-8").read())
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
    ok = (parms == ["QuantiseStep"] and fresh.type().maxNumOutputs() == 2 and menu == ["Asset Bash/Building Helpers"]
          and fresh.isLockedHDA() and d2.description() == "AB Roof Regions" and d2.icon().endswith("RoofRegions::1.0?IconSVG"))
    say(("PASS" if ok else "FAIL") + f" fresh instance: parms {parms}, outputs {fresh.type().maxNumOutputs()}, "
        f"submenu {menu}, locked {fresh.isLockedHDA()}, label '{d2.description()}', icon {d2.icon()}")
    work.destroy()
    return ok

# ── test rig ────────────────────────────────────────────────────────────────────────────────────────────
SRC_CODE = r'''
import hou, json
node = hou.pwd(); geo = node.geometry(); geo.clear()
d = json.loads(node.parent().node("CASE_DATA").parm("data").eval() or "{}")
if not d.get("no_tier"): ta = geo.addAttrib(hou.attribType.Prim, "tier", 0)
tt = geo.addAttrib(hou.attribType.Prim, "tier_top", 0.0)
for t in d.get("tiers", []):
    poly = geo.createPolygon(); poly.setIsClosed(t.get("closed", True))
    for x, z in t["loop"]:
        p = geo.createPoint(); p.setPosition((x, t.get("y", 0.0), z)); poly.addVertex(p)
    if not d.get("no_tier"): poly.setAttribValue("tier", t["tier"])
    poly.setAttribValue("tier_top", float(t["top"]))
'''

class Rig:
    def __init__(self, name="PhaseB2_Test"):
        for f in (CLASSIFY_HDA, ROOF_HDA, HDA, ZONEAUDIT_HDA): hou.hda.installFile(f)
        self.top = hou.node("/obj").createNode("geo", name)
        self.data = self.top.createNode("null", "CASE_DATA")
        ptg = self.data.parmTemplateGroup(); ptg.append(hou.StringParmTemplate("data", "data", 1)); self.data.setParmTemplateGroup(ptg)
        self.src = self.top.createNode("python", "SRC"); self.src.parm("python").set(SRC_CODE)
        self.reg = self.top.createNode(TYPE, "UNDER_TEST"); self.reg.setInput(0, self.src)
        self.o0 = self.top.createNode("null", "EDGES"); self.o0.setInput(0, self.reg, 0)
        self.o1 = self.top.createNode("null", "FACES"); self.o1.setInput(0, self.reg, 1)
        self.roof = self.top.createNode(ROOF, "roof"); self.roof.setInput(0, self.reg, 0)
        self.r = []
        for i in range(3):
            n = self.top.createNode("null", f"ROOF{i}"); n.setInput(0, self.roof, i); self.r.append(n)
        self.audit = self.top.createNode("AB::ZoneAudit::1.0", "audit"); self.audit.setInput(0, self.roof, 0)

    def run(self, tiers, roof=False, **extra):
        d = {"tiers": tiers}; d.update(extra)
        self.data.parm("data").set(json.dumps(d))
        self.src.cook(force=True)
        try:
            self.o0.cook(force=True); self.o1.cook(force=True)
            if roof:
                for n in self.r: n.cook(force=True)
        except hou.OperationFailed:
            pass
        return self.reg.errors() or (self.roof.errors() if roof else ())

def T(tier, top, loop, **kw):
    d = {"tier": tier, "top": top, "loop": [list(p) for p in loop]}; d.update(kw); return d

P = oracle.PODIUM
L_POD = [(0, 0), (32, 0), (32, 20), (16, 20), (16, 44), (0, 44)]
CASES = {
    # name: (podium, [towers], plan numbers {areas (sorted), abutment length}) -- two tiers, rectilinear
    "RING":    (P, [oracle.TOWER_CENTRED], {"areas": [540.0], "abut": 32.0}),
    "STRIP10": (P, [oracle.TOWER_STREET10], {"areas": [91.44], "abut": 30.0}),
    "STRIP15": (P, [oracle.TOWER_STREET15], {"areas": [137.16], "abut": 30.0}),
    "PINCH":   (P, [oracle.TOWER_PINCH], {"areas": [600.0], "abut": 0.0}),
    "CHECKER": ([(0, 0), (20, 0), (20, 20), (0, 20)], [[(10, 0), (20, 0), (20, 10), (10, 10)], [(0, 10), (10, 10), (10, 20), (0, 20)]],
                {"areas": [100.0, 100.0], "abut": 40.0}),
    # review finding 4: the L podium's wing rises as the tower -> Abutment and Perimeter collinear at (16, 20)
    "LPOD":    (L_POD, [[(0, 20), (16, 20), (16, 44), (0, 44)]], {"areas": [640.0], "abut": 16.0}),
    "TWO":     (P, [[(2, 2), (10, 2), (10, 18), (2, 18)], [(20, 5), (28, 5), (28, 15), (20, 15)]], {"areas": [600.0 - 128 - 80], "abut": 48.0 + 36.0}),
    "CORNER":  (P, [[(20, 12), (30, 12), (30, 20), (20, 20)]], {"areas": [520.0], "abut": 18.0}),
}

def edges_of(g, tier=None):
    out = []
    for p in g.prims():
        if tier is not None and p.attribValue("tier") != tier: continue
        a, b = [v.point().position() for v in p.vertices()]
        out.append({"a": (a[0], a[2]), "b": (b[0], b[2]), "y": a[1], "cls": p.attribValue("region_edge"),
                    "rid": p.attribValue("region_id"), "loop": p.attribValue("loop_id"), "idx": p.attribValue("edge_index"),
                    "hole": p.attribValue("loop_is_hole"), "len": p.attribValue("edge_length"), "out": p.attribValue("edge_out"),
                    "abut": p.attribValue("abut_tier"), "tier": p.attribValue("tier"), "roof_y": p.attribValue("roof_y")})
    return out

def region_areas(edges):
    """signed shoelace per region from the directed edges (outers negative, holes positive)"""
    a2 = {}
    for e in edges: a2[e["rid"]] = a2.get(e["rid"], 0.0) + e["a"][0] * e["b"][1] - e["b"][0] * e["a"][1]
    return sorted(-v / 2 for v in a2.values())

def signature(g):
    return sorted((e["rid"], e["loop"], e["idx"], e["cls"], e["abut"], round(e["a"][0], 4), round(e["a"][1], 4),
                   round(e["b"][0], 4), round(e["b"][1], 4), round(e["y"], 4)) for e in edges_of(g))

def check_case(rig, name, quiet=False):
    A, Bs, plan = CASES[name]
    issues = []
    errs = rig.run([T(0, 10, A)] + [T(1, 40, B) for B in Bs])
    if errs:
        issues.append(f"cook error {str(errs)[-200:]}")
    else:
        g0, g1 = rig.o0.geometry(), rig.o1.geometry()
        e0 = edges_of(g0, 0)
        regs = oracle.region_difference(A, list(Bs))
        o_areas = sorted(oracle.region_area(R) for R in regs)
        o_edges = [e for R in regs for Lp in [R["outer"]] + R["holes"] for e in Lp]
        def cls_stats(items, get):
            s = {}
            for it in items:
                c, ln = get(it); n, t = s.get(c, (0, 0.0)); s[c] = (n + 1, t + ln)
            return {c: (n, round(t, 4)) for c, (n, t) in s.items()}
        got = cls_stats(e0, lambda e: (e["cls"], e["len"]))
        want = cls_stats(o_edges, lambda e: (e[2], math.hypot(e[1][0] - e[0][0], e[1][1] - e[0][1])))
        areas = region_areas(e0)
        if len(areas) != len(plan["areas"]) or any(abs(a - b) > 1e-3 for a, b in zip(areas, sorted(plan["areas"]))):
            issues.append(f"region areas {[round(a, 4) for a in areas]} != plan {plan['areas']}")
        if len(areas) != len(o_areas) or any(abs(a - b) > 1e-3 for a, b in zip(areas, o_areas)):
            issues.append(f"region areas {areas} != oracle {o_areas}")
        if got != want: issues.append(f"edge classes (count, length) {got} != oracle {want}")
        if abs(got.get("Abutment", (0, 0))[1] - plan["abut"]) > 1e-3: issues.append(f"abutment length {got.get('Abutment')} != plan {plan['abut']}")
        if any(abs(e["y"] - 10) > 1e-5 or abs(e["roof_y"] - 10) > 1e-5 for e in e0): issues.append("tier 0 region (position or roof_y) not at tier_top 10")
        if any((e["cls"] == "Abutment") != (e["abut"] == 1) for e in e0): issues.append("abut_tier does not match region_edge")
        # outward normals: 1 mm outside every edge must NOT be in the region (inside tier 0, outside the towers)
        for e in e0:
            q = ((e["a"][0] + e["b"][0]) / 2 + e["out"][0] * 1e-3, (e["a"][1] + e["b"][1]) / 2 + e["out"][2] * 1e-3)
            if flat.inside(q, [A]) and not any(flat.inside(q, [B]) for B in Bs):
                issues.append("an edge_out points INTO the region (loop wound the wrong way)"); break
        # the towers' own roofs: tier 1 = its footprint, all Perimeter (PINCH's tower stands off the podium, still roofed)
        e1 = edges_of(g0, 1)
        t_area = sum(-oracle.area2(oracle.canon(B)) / 2 for B in Bs)
        if abs(sum(region_areas(e1)) - t_area) > 1e-3 or any(e["cls"] != "Perimeter" for e in e1) or any(abs(e["y"] - 40) > 1e-5 for e in e1):
            issues.append("top tier's roof is not its own footprint, all Perimeter, at tier_top")
        # faces
        fa = {}
        for p in g1.prims():
            fa[p.attribValue("region_id")] = fa.get(p.attribValue("region_id"), 0.0) + p.intrinsicValue("measuredarea")
            if abs(p.attribValue("region_area") - 0) < 1e-9: issues.append("region_area missing on a face")
            if p.normal()[1] < 0.99: issues.append("a Region Face does not face up")
        ea = {}
        for e in e0 + e1: ea[e["rid"]] = ea.get(e["rid"], 0.0) - (e["a"][0] * e["b"][1] - e["b"][0] * e["a"][1]) / 2
        if set(fa) != set(ea) or any(abs(fa[k] - ea[k]) > 2e-3 for k in ea): issues.append(f"Region Faces areas {fa} != edge areas {ea}")
        if g1.findPrimAttrib("name") or g0.findPrimAttrib("name"): issues.append("a data output carries s@name")
    if not quiet:
        say(("PASS " if not issues else "FAIL ") + f"{name:8s}" + ("" if not issues else ": " + "; ".join(issues[:4])))
    return issues

def variants_agree(rig, name):
    """the same stack with towers listed first / windings reversed / start vertices rotated: same Region Edges"""
    A, Bs, plan = CASES[name]
    sigs = []
    for v in range(4):
        tiers = [T(0, 10, A)] + [T(1, 40, B) for B in Bs]
        if v & 1: tiers = tiers[::-1]
        if v & 2: tiers = [dict(t, loop=(t["loop"][2:] + t["loop"][:2])[::-1]) for t in tiers]
        e = rig.run(tiers)
        sigs.append(None if e else signature(rig.o0.geometry()))
    return all(s is not None and s == sigs[0] for s in sigs)

def run_gate(rig, quiet=False):
    fails = []
    for n in CASES:
        issues = check_case(rig, n, quiet)
        if not variants_agree(rig, n):
            issues = issues + ["input arrangement changes the result"]
            if not quiet: say(f"FAIL {n:8s}: the result depends on the order / winding / start vertex of the input")
        if issues: fails.append(n)
    return fails

def overhang_warning(rig):
    """hou.Node.warnings() on a locked asset does not list its children's warnings in hython, so read the Error SOP
    that raises it. Whether the badge shows on the asset node itself must be looked at in the GUI."""
    rig.reg.syncDelayedDefinition()
    return str(rig.reg.node("report_overhang").warnings())

def extra_checks(rig):
    fails = 0
    def chk(ok, msg):
        nonlocal fails
        say(("PASS " if ok else "FAIL ") + msg); fails += not ok
    # order, winding and start vertex of the input must not matter
    base = [T(0, 10, P), T(1, 40, [(4, 0), (26, 0), (26, 16), (4, 16)]), T(2, 80, [(10, 4), (20, 4), (20, 12), (10, 12)])]
    rig.run(base); s0 = signature(rig.o0.geometry())
    rnd = random.Random(7); same = len(s0) > 0
    for _ in range(6):
        t2 = [dict(t) for t in base]; rnd.shuffle(t2)
        for t in t2:
            Lp = t["loop"]; k = rnd.randrange(len(Lp)); Lp = Lp[k:] + Lp[:k]
            t["loop"] = Lp[::-1] if rnd.random() < 0.5 else Lp
            t["y"] = rnd.uniform(-5, 5)                     # the input's Y is ignored
        e = rig.run(t2); same = same and not e and signature(rig.o0.geometry()) == s0
    chk(same, f"shuffled order / reversed winding / rotated start / any input Y give identical Region Edges ({len(s0)} edges)")

    # three tiers end to end through AB Roof: podium -> setback (flush at the rear) -> tower
    e = rig.run(base, roof=True)
    exp = [flat.roof_flat(loops=[[(0, 0), (4, 0), (4, 16), (26, 16), (26, 0), (30, 0), (30, 20), (0, 20)]], abut=[(4, 8), (15, 16), (26, 8)]),
           flat.roof_flat(loops=[[(4, 0), (26, 0), (26, 16), (4, 16)], [(10, 4), (20, 4), (20, 12), (10, 12)]], holes=(1,),
                          abut=[(15, 4), (15, 12), (10, 8), (20, 8)]),
           flat.roof_flat(loops=[[(10, 4), (20, 4), (20, 12), (10, 12)]])]
    ok, why = not e, str(e)[-200:]
    if ok:
        g0, g2 = rig.r[0].geometry(), rig.r[2].geometry()
        decks = sorted((p for p in g2.prims() if g2.findPrimGroup("Deck").contains(p)), key=lambda p: p.attribValue("tier"))
        want = [(0, 1, 10.0, 1), (1, 2, 40.0, 1), (2, -1, 80.0, 0)]
        ok = len(decks) == 3
        for p, x, (tier, above, y, terr) in zip(decks, exp, want):
            got = (p.attribValue("tier"), p.attribValue("tier_above"), round(p.attribValue("deck_y"), 4), p.attribValue("is_terrace"))
            if got != (tier, above, y, terr) or abs(p.attribValue("usable_area") - x["deck_area"]) > 2e-3 or abs(p.intrinsicValue("measuredarea") - x["deck_area"]) > 2e-3:
                ok = False; why = f"tier {tier}: got {got} area {p.attribValue('usable_area'):.4f}/{p.intrinsicValue('measuredarea'):.4f}, want {(tier, above, y, terr)} area {x['deck_area']:.4f}"
        total = sum(x["deck_area"] for x in exp)
        if ok and abs(g2.attribValue("deck_area_total") - total) > 5e-3: ok, why = False, f"deck_area_total {g2.attribValue('deck_area_total')} != {total}"
        npar = sum(1 for p in g0.prims() if p.attribValue("name") == "Parapet")
        if ok and npar != sum(x["faces"] for x in exp): ok, why = False, f"parapet faces {npar} != {sum(x['faces'] for x in exp)}"
        rep = rig.audit.geometry().attribValue("zone_report")
        if ok and any(tag in rep for tag in ("UNNAMED", "->", "state-in-name", "not-PascalCase")): ok, why = False, rep
        cls = {}
        for p in rig.r[1].geometry().prims(): cls[p.attribValue("roof_edge")] = cls.get(p.attribValue("roof_edge"), 0) + 1
        wantc = {}
        for x in exp:
            for c, n in x["roof_edge"].items(): wantc[c] = wantc.get(c, 0) + n
        if ok and cls != wantc: ok, why = False, f"roof_edge {cls} != {wantc}"
    chk(ok, "three tiers -> AB Roof: three decks (tier, tier_above, height, terrace flag, area), parapets return at the strip ends, "
            f"none against the tower{'' if ok else '  -- ' + why}")
    if ok:
        g0, g2 = rig.r[0].geometry(), rig.r[2].geometry()
        sheet = {"deck": [[(v.point().position()[0], v.point().position()[2]) for v in p.vertices()] + [p.attribValue("tier")] for p in g2.prims() if g2.findPrimGroup("Deck").contains(p)],
                 "top": [[(v.point().position()[0], v.point().position()[2]) for v in p.vertices()] for p in g0.prims() if p.attribValue("name") == "Parapet" and p.normal()[1] > 0.99]}
        json.dump(sheet, open(ROOT + "/phase_b/regions_sheet.json", "w"))

    # LPOD through AB Roof = the jog case: 613.87
    A, Bs, _ = CASES["LPOD"]
    e = rig.run([T(0, 10, A)] + [T(1, 40, B) for B in Bs], roof=True)
    g2 = rig.r[2].geometry()
    d = [p for p in g2.prims() if g2.findPrimGroup("Deck").contains(p) and p.attribValue("tier") == 0] if not e else []
    chk(len(d) == 1 and abs(d[0].attribValue("usable_area") - (31.4 * 19.4 + 15.7 * 0.3)) < 2e-3,
        f"L podium with its wing rising -> AB Roof: the parapet stops where the tower wall starts (deck {d[0].attribValue('usable_area') if d else e})")

    # a courtyard tier (a polygon inside another of the same tier) and a slanted tower on a slanted podium
    e = rig.run([T(0, 10, P), T(0, 10, oracle.TOWER_CENTRED)], roof=True)
    ed = edges_of(rig.o0.geometry()); g2 = rig.r[2].geometry()
    chk(not e and abs(sum(region_areas(ed)) - 540) < 1e-3 and all(x["cls"] == "Perimeter" for x in ed) and sum(x["hole"] for x in ed) == 4
        and abs(g2.attribValue("deck_area_total") - (29.4 * 19.4 - 10.6 * 6.6)) < 2e-3, "courtyard in one tier: 540 m2, all Perimeter, deck 500.40 through AB Roof")
    quad, tw = [(0, 0), (14, 0), (12, 9), (1, 7)], [(5, 2), (9, 3), (8, 6), (4, 5)]
    e = rig.run([T(0, 10, quad), T(1, 40, tw)])
    ed = edges_of(rig.o0.geometry(), 0)
    want = (abs(flat.area2(quad)) - abs(flat.area2(tw))) / 2
    chk(not e and abs(sum(region_areas(ed)) - want) < 1e-3 and sum(x["cls"] == "Abutment" for x in ed) == 4, f"slanted tower on a slanted podium: {want:.4f} m2, 4 abutments")
    # a tower crossing the podium edge: only the part of its wall over the podium is an abutment; warns about the overhang
    e = rig.run([T(0, 10, P), T(1, 40, [(25, 5), (35, 5), (35, 15), (25, 15)])])
    ed = edges_of(rig.o0.geometry(), 0)
    ab = sum(x["len"] for x in ed if x["cls"] == "Abutment")
    chk(not e and abs(sum(region_areas(ed)) - 550) < 1e-3 and abs(ab - 20) < 1e-3 and "overhangs" in overhang_warning(rig),
        f"tower crossing the podium edge: 550 m2, 20 m of abutment, overhang warning (got {sum(region_areas(ed)):.3f}, {ab:.3f}, {overhang_warning(rig)[-70:]!r})")
    # a tier that covers the whole tier below leaves no region for it
    e = rig.run([T(0, 10, P), T(1, 40, P)])
    ed = edges_of(rig.o0.geometry())
    chk(not e and {x["tier"] for x in ed} == {1}, "a tier covering the whole tier below: only the top roof remains")
    # refusals
    e = rig.run([T(0, 10, P), T(1, 10, oracle.TOWER_CENTRED)])
    chk("must be higher" in str(e), "a tier no higher than the one below is refused")
    e = rig.run([T(0, 10, P)], no_tier=True)
    chk("attribute 'tier'" in str(e), "a missing 'tier' attribute is refused with the fix in the message")
    e = rig.run([T(0, 10, P, closed=False)])
    chk("open curve" in str(e), "an open curve is refused")
    # no warnings or dangling references on a clean input
    e = rig.run([T(0, 10, P), T(1, 40, oracle.TOWER_PINCH)])
    chk(not e and "overhangs" in overhang_warning(rig), "a tower standing off the podium (PINCH) also raises the overhang warning")
    rig.run(base)
    rig.reg.syncDelayedDefinition()
    warn = [(c.name(), c.warnings()) for c in rig.reg.allSubChildren() if c.warnings()] + ([("HDA", rig.reg.warnings())] if rig.reg.warnings() else [])
    chk(not warn, f"no warnings inside the asset on a clean stack {warn or ''}")
    # cost: 40 lots x 3 tiers through both tools
    lots = []
    for i in range(40):
        ox, oz = (i % 8) * 40.0, (i // 8) * 30.0
        lots += [T(0, 10, [(ox + x, oz + z) for x, z in P]), T(1, 40, [(ox + x, oz + z) for x, z in [(4, 0), (26, 0), (26, 16), (4, 16)]]),
                 T(2, 80, [(ox + x, oz + z) for x, z in [(10, 4), (20, 4), (20, 12), (10, 12)]])]
    t = time.time(); e = rig.run(lots, roof=True); dt = time.time() - t
    n = rig.r[2].geometry().attribValue("deck_area_total") if not e else -1
    chk(not e and abs(n - 40 * sum(x["deck_area"] for x in exp)) < 0.5, f"40 buildings x 3 tiers in one input: {dt:.2f} s for both tools (measured, not a limit)")
    return fails

MUTATIONS = [
    ("flush walls kept",          'if (in_mat == in_out) continue;', 'if (!in_mat && !in_out) { in_mat = 1; }'),
    ("first turn, not rightmost", 'if (c < bestc) { bestc = c; nxt = m; }', 'if (nxt < 0) { bestc = c; nxt = m; }'),
    ("everything is Perimeter",   'int cls = ST[i] != k;', 'int cls = 0;'),
    ("runs merged across kinds",  'int same = KCLS[e0] == KCLS[e1] && KABUT[e0] == KABUT[e1] && KROLE', 'int same = KROLE'),
    ("towers not subtracted",     'if (j > k && in_tier(p, j, SA, SB, ST)) return 0;', ''),
    ("region at the wrong height", 'setprimattrib(0, "roof_y", pr, stops[tk]);', 'setprimattrib(0, "roof_y", pr, 0.0);'),
]

def mutation_test():
    bad = 0
    for label, old, new in MUTATIONS:
        rig = Rig("Mut")
        rig.reg.allowEditingOfContents()
        w = rig.reg.node("regions")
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
say(f"gate: {len(CASES) - len(gate)}/{len(CASES)}")
total += len(gate)
total += extra_checks(rig)
total += mutation_test()
say(f"RESULT: {'PASS' if total == 0 else 'FAIL'} ({total} failing)")
open(ROOT + "/phase_b/hython_build_regions.log", "w").write("\n".join(log) + "\n")
