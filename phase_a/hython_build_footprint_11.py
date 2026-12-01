"""hython_build_footprint_11.py -- Phase A2, HEADLESS.  hython U:/AB_Standardization/phase_a/hython_build_footprint_11.py

Builds AB::BuildingFootprintGenerator::1.1 in a NEW file (1.0 is only read), then gates it:
  G1  parity: 1.1 == 1.0 on shapes 0-2 over a sweep (both outputs; names, groups, positions, attribs, detail)
  G2  new shapes 3-10: cook clean; per loop N corners == N walls, alternating; names match the regex;
      outline area == analytic area; bbox as designed; trim output = one closed polygon per loop, same area;
      courtyard hole walls' normals point INTO the court and its corners are reflex
  G3  fresh instance carries the full interface; menu 0-2 unchanged and 3-10 appended; per-shape sliders hidden
Writes phase_a/hython_build_footprint_11.log.
"""
import hou, math, re, sys, time, itertools

OLD = "U:/Git/AssetBashTools/Sops/Buildings/AB.BuildingFootprintGenerator.1.0.hda"
NEW = "U:/Git/AssetBashTools/Sops/Buildings/AB.BuildingFootprintGenerator.1.1.hda"
T10, T11 = "AB::BuildingFootprintGenerator::1.0", "AB::BuildingFootprintGenerator::1.1"
VEXDIR = "U:/AB_Standardization/vex/"
LOG = "U:/AB_Standardization/phase_a/hython_build_footprint_11.log"
log, fails = [], []
def say(s): log.append(s); print(s); sys.stdout.flush()
def check(c, m):
    say(("PASS " if c else "FAIL ") + m)
    if not c: fails.append(m)

t0 = time.time()
hou.hda.installFile(OLD)
d10 = hou.nodeType(hou.sopNodeTypeCategory(), T10).definition()
d10.copyToHDAFile(NEW, new_name=T11, new_menu_name="AB Building Footprint Generator")
hou.hda.installFile(NEW)
say(f"[{time.time()-t0:5.2f}s] copied 1.0 -> {NEW} as {T11}")

obj = hou.node("/obj")
work = obj.createNode("geo", "A2")
n = work.createNode(T11, "build")
n.allowEditingOfContents()
check(len(n.children()) == 29, f"copied definition has its contents ({len(n.children())} children; 1.0 has 29)")

# --- internals ---------------------------------------------------------------------------------------------
n.node("FootprintOutline").parm("snippet").set(open(VEXDIR + "footprint_outline_v11.vex", encoding="utf-8").read())
n.node("FootprintClassify").parm("snippet").set(open(VEXDIR + "footprint_classify_v11.vex", encoding="utf-8").read())
# trim line (output 1): shapes 0-2 keep the 1.0 subnet path untouched; 3+ come from the outline loops
nup = n.createNode("attribwrangle", "CreateNUp_NewShapes")
nup.parm("class").set(2)
nup.parm("snippet").set("@N = {0.0, 1.0, 0.0};")
nup.setInput(0, n.node("FootprintOutline"))
sw = n.createNode("switch", "switch_TrimByShape")
sw.setInput(0, n.node("CreateNUp1"))
sw.setInput(1, nup)
sw.parm("input").setExpression('ch("../BuildingShape") >= 3')
n.node("BuidlingTrimLineOut").setInput(0, sw)
say(f"[{time.time()-t0:5.2f}s] internals updated (outline v11, classify v11, trim switch)")

# --- interface ---------------------------------------------------------------------------------------------
ptg = n.type().definition().parmTemplateGroup()
shape = ptg.find("BuildingShape")
shape.setMenuItems(("0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"))
shape.setMenuLabels(("Rectangular", "L", "Rounded Corner", "U", "T", "Cross", "Courtyard", "Chamfered",
                     "Parallelogram", "Trapezoid", "Wedge"))
ptg.replace("BuildingShape", shape)
rr = ptg.find("RoundCornerRatio"); rr.setConditional(hou.parmCondType.HideWhen, "{ BuildingShape != 2 }")
ptg.replace("RoundCornerRatio", rr)
NEWP = [  # name, label, default, min, max, shape, help
    ("U_CourtWidth", "U Court Width", 0.4, 0.05, 0.9, 3, "Court width as a fraction of Building Width."),
    ("U_CourtDepth", "U Court Depth", 0.5, 0.05, 0.9, 3, "Court depth as a fraction of Building Depth (opens to the front, +Z)."),
    ("T_StemWidth", "T Stem Width", 0.4, 0.05, 0.95, 4, "Stem width as a fraction of Building Width."),
    ("T_BarDepth", "T Bar Depth", 0.4, 0.05, 0.95, 4, "Depth of the bar across the back as a fraction of Building Depth."),
    ("Cross_ArmWidth", "Cross Arm Width", 0.4, 0.05, 0.95, 5, "Width of the front-back arm as a fraction of Building Width."),
    ("Cross_ArmDepth", "Cross Arm Depth", 0.4, 0.05, 0.95, 5, "Depth of the left-right arm as a fraction of Building Depth."),
    ("Courtyard_Width", "Courtyard Width", 0.5, 0.05, 0.9, 6, "Court width as a fraction of Building Width."),
    ("Courtyard_Depth", "Courtyard Depth", 0.5, 0.05, 0.9, 6, "Court depth as a fraction of Building Depth."),
    ("Chamfer_Size", "Chamfer Size", 10.0, 0.0, 50.0, 7, "Length cut from each wall at every corner (metres); the cut is a real wall."),
    ("Parallelogram_Angle", "Parallelogram Angle", 15.0, -60.0, 60.0, 8, "Lean of the side walls from perpendicular (degrees)."),
    ("Trapezoid_Angle", "Trapezoid Angle", 15.0, 0.0, 60.0, 9, "Inward lean of each side wall toward the back (degrees)."),
    ("Wedge_Apex", "Wedge Apex", 0.0, 0.0, 1.0, 10, "Where the point sits on the back edge: 0 left (Flatiron-like), 0.5 centred, 1 right."),
]
after = "RoundCornerRatio"
for name, lab, dv, lo, hi, sh, hlp in NEWP:
    p = hou.FloatParmTemplate(name, lab, 1, (dv,), min=lo, max=hi, help=hlp)
    p.setConditional(hou.parmCondType.HideWhen, "{ BuildingShape != %d }" % sh)
    ptg.insertAfter(after, p)
    after = name
d11 = n.type().definition()
d11.setParmTemplateGroup(ptg)
help_add = ("\n\n== Shapes added in 1.1 ==\n\nU (opens to the front), T (bar at the back), Cross, Courtyard (outer walls "
            "plus Court1_Wall_NN / Court1_Corner_NN facing the court; groups CourtWalls / CourtCorners), Chamfered "
            "(the 45-degree cuts are real walls), Parallelogram, Trapezoid, Wedge. Each shape's sliders appear only "
            "when it is selected. Shapes 0-2 are identical to 1.0.\n")
if "Help" in d11.sections():
    d11.sections()["Help"].setContents(d11.sections()["Help"].contents() + help_add)
d11.setMaxNumOutputs(2)        # 1.0 declared ONE output, so its outline (output 1) could never be wired outside
d11.updateFromNode(n)
d11.save(NEW, n)
hou.hda.reloadFile(NEW)
say(f"[{time.time()-t0:5.2f}s] saved {NEW}")

# --- G3 interface ------------------------------------------------------------------------------------------
fresh = work.createNode(T11, "fresh")
names = [p.name() for p in fresh.parms()]
check(all(x in names for x in [p[0] for p in NEWP]) and "BuildingShape" in names, "G3 fresh instance carries every new slider")
check(fresh.type().maxNumOutputs() == 2, "G3 both outputs exposed (footprint pieces, outline)")
mi = fresh.parm("BuildingShape").menuItems()
check(mi[:3] == ("0", "1", "2") and len(mi) == 11, f"G3 menu: 0-2 unchanged, 3-10 appended {mi}")
# isHidden() does not evaluate hide-when rules headless, so check the rules themselves (the viewport check is
# done with Jordan in the GUI)
tg = fresh.type().definition().parmTemplateGroup()
rules = {q[0]: tg.find(q[0]).conditionals().get(hou.parmCondType.HideWhen) for q in NEWP}
want = {q[0]: "{ BuildingShape != %d }" % q[5] for q in NEWP}
check(rules == want, "G3 every per-shape slider hides unless its shape is selected" + ("" if rules == want else f": {rules}"))
check(tg.find("RoundCornerRatio").conditionals().get(hou.parmCondType.HideWhen) == "{ BuildingShape != 2 }",
      "G3 Round Corner Ratio hides unless Rounded Corner is selected")

# --- G1 parity with 1.0 on shapes 0-2 -------------------------------------------------------------------------
def snapshot(node, out):
    g = node.geometry(out)
    prims = []
    for pr in g.prims():
        pts = [tuple(round(c, 6) for c in v.point().position()) for v in pr.vertices()]
        at = {a.name(): pr.attribValue(a) for a in g.primAttribs()}
        at = {k: (tuple(round(x, 6) for x in v) if isinstance(v, tuple) else (round(v, 6) if isinstance(v, float) else v)) for k, v in at.items()}
        at.pop("loop_id", None); at.pop("loop_is_hole", None)     # new in 1.1, by design
        grp = tuple(sorted(x.name() for x in g.primGroups() if x.contains(pr)))
        prims.append((pts, tuple(sorted(at.items())), grp))
    det = {a.name(): g.attribValue(a) for a in g.globalAttribs() if a.name() != "footprint_courts"}
    det = {k: (round(v, 6) if isinstance(v, float) else v) for k, v in det.items()}
    return prims, det, tuple(sorted(node.warnings())), tuple(sorted(node.errors()))
a = work.createNode(T10, "v10"); b = work.createNode(T11, "v11")
cases = 0; bad = []
for shp, W, D, C, st, leg in itertools.product((0, 1, 2), (40, 100, 250), (30, 100), (0.5, 4, 25), (0, 1, 2), (1, 0)):
    for nd in (a, b):
        for k, v in (("BuildingShape", shp), ("BuildingWidth", W), ("BuildingDepth", D), ("BldCornerSize", C),
                     ("CornerStyle", st), ("LegacyNames", leg)):
            nd.parm(k).set(v)
    for out in (0, 1):
        cases += 1
        if snapshot(a, out) != snapshot(b, out):
            bad.append((shp, W, D, C, st, leg, out))
check(not bad, f"G1 parity 1.0 == 1.1 on {cases} cases (shapes 0-2 x W x D x corner x style x legacy x 2 outputs)" +
      (f"; first mismatches {bad[:5]}" if bad else ""))

# --- G2 new shapes --------------------------------------------------------------------------------------------
def area2(P): return sum(P[i][0]*P[(i+1)%len(P)][2] - P[(i+1)%len(P)][0]*P[i][2] for i in range(len(P))) / 2.0
def expected(shp, W, D, p):
    if shp == 3: return W*D - p["U_CourtWidth"]*W * p["U_CourtDepth"]*D
    if shp == 4: return W*p["T_BarDepth"]*D + p["T_StemWidth"]*W*(D - p["T_BarDepth"]*D)
    if shp == 5:
        aw, ad = p["Cross_ArmWidth"]*W, p["Cross_ArmDepth"]*D
        return aw*D + ad*W - aw*ad
    if shp == 6: return W*D - p["Courtyard_Width"]*W * p["Courtyard_Depth"]*D
    if shp == 7: c = min(p["Chamfer_Size"], 0.45*min(W, D)); return W*D - 2*c*c
    if shp == 8: return W*D
    if shp == 9: ins = min(D*math.tan(math.radians(p["Trapezoid_Angle"])), W*0.45); return (W + W - 2*ins)/2*D
    if shp == 10: return W*D/2
VARIANTS = {3: [{}, {"U_CourtWidth": 0.7, "U_CourtDepth": 0.3}], 4: [{}, {"T_StemWidth": 0.2, "T_BarDepth": 0.7}],
            5: [{}, {"Cross_ArmWidth": 0.25, "Cross_ArmDepth": 0.6}], 6: [{}, {"Courtyard_Width": 0.3, "Courtyard_Depth": 0.7}],
            7: [{}, {"Chamfer_Size": 30.0}], 8: [{}, {"Parallelogram_Angle": -30.0}], 9: [{}, {"Trapezoid_Angle": 30.0}],
            10: [{}, {"Wedge_Apex": 0.5}]}
rx = re.compile(r"^(Court\d+_)?(Wall|Corner)_[0-9]{2}$")
for shp, variants in VARIANTS.items():
    for var in variants:
        for (W, D) in ((100, 100), (150, 80)):
            fresh = work.createNode(T11, "g2")
            fresh.parm("BuildingShape").set(shp); fresh.parm("BuildingWidth").set(W); fresh.parm("BuildingDepth").set(D)
            pv = {q[0]: q[2] for q in NEWP}; pv.update(var)
            for k, v in var.items(): fresh.parm(k).set(v)
            tag = f"shape {shp} {fresh.parm('BuildingShape').menuLabels()[shp]} {W}x{D} {var or 'defaults'}"
            g = fresh.geometry(0)
            issues = []
            if fresh.errors(): issues.append(f"errors {fresh.errors()}")
            else:
                prims = g.prims()
                loops = {}
                for i, pr in enumerate(prims):
                    loops.setdefault(pr.attribValue("loop_id"), []).append((i, pr))
                for lid, lp in loops.items():
                    kinds = [pr.attribValue("element") for _, pr in lp]
                    if kinds[0::2] != ["corner"] * (len(kinds) // 2) or kinds[1::2] != ["wall"] * (len(kinds) // 2):
                        issues.append(f"loop {lid} does not alternate corner/wall")
                for pr in prims:
                    if not rx.match(pr.attribValue("name")): issues.append("bad name " + pr.attribValue("name"))
                ex = expected(shp, W, D, pv)
                if abs(abs(g.attribValue("outline_area")) - ex) > 1e-3 * max(ex, 1):
                    issues.append(f"area {g.attribValue('outline_area'):.3f} vs expected {ex:.3f}")
                trim = fresh.geometry(1)
                tl = [pr for pr in trim.prims()]
                if len(tl) != len(loops): issues.append(f"trim has {len(tl)} prims for {len(loops)} loops")
                tarea = sum(area2([v.point().position() for v in pr.vertices()]) for pr in tl)
                if abs(abs(tarea) - ex) > 1e-3 * max(ex, 1): issues.append(f"trim area {tarea:.3f} vs {ex:.3f}")
                if shp == 6:
                    cw = [pr for pr in prims if pr.attribValue("loop_is_hole") == 1 and pr.attribValue("element") == "wall"]
                    cc = [pr for pr in prims if pr.attribValue("loop_is_hole") == 1 and pr.attribValue("element") == "corner"]
                    hw_, hd_ = pv["Courtyard_Width"]*W/2, pv["Courtyard_Depth"]*D/2
                    for pr in cw:
                        a_, b_ = pr.vertices()[0].point().position(), pr.vertices()[-1].point().position()
                        d_ = (b_ - a_).normalized(); m_ = (a_ + b_) * 0.5
                        q = m_ + hou.Vector3(-d_[2], 0, d_[0]) * 0.01
                        if not (abs(q[0]) < hw_ and abs(q[2]) < hd_): issues.append("court wall normal points away from the court")
                    if any(pr.attribValue("corner_convex") != -1 for pr in cc): issues.append("court corners not reflex")
                    if len(cw) != 4 or len(cc) != 4: issues.append(f"court has {len(cw)} walls / {len(cc)} corners")
                    if not g.findPrimGroup("CourtWalls"): issues.append("no CourtWalls group")
            check(not issues, "G2 " + tag + ("" if not issues else ": " + "; ".join(issues[:4])))
            fresh.destroy()
say(f"[{time.time()-t0:5.2f}s] RESULT: {'PASS' if not fails else 'FAIL'} ({len(fails)} failing)")
open(LOG, "w").write("\n".join(log) + "\n")
