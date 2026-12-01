"""build_gate_valve_draft.py -- HEADLESS. FIRST DRAFT of an OS&Y gate valve, for Jordan to react to. Not a library tool.

    hython U:/AB_Standardization/valve_tool/build_gate_valve_draft.py

Sizes come from valve_size_catalog.csv (flange standard + one manufacturer's sheet; see valve_size_catalog_sources.md).
Everything the catalog does not give (body bulge, chest, bonnet, yoke, stem and wheel sections) is a RATIO of a catalog
dimension, set on the CONTROL node: those are the numbers to tune together.

Writes GateValve_Draft_v001.hip and gate_valve_draft_geo.json (for draw_gate_valve_draft.py). Touches no library file.
"""
import hou, json, sys
OUT = "U:/AB_Standardization/valve_tool/"
g = hou.node("/obj").createNode("geo", "GateValve_Draft")
BLACK, BLUE = hou.Color((0, 0, 0)), hou.Color((0, 0, 1))
problems = []

def mk(kind, name, x, y, *inputs, **parms):
    n = g.createNode(kind, name)
    n.setPosition(hou.Vector2(x, y))                # 2 x 1 grid, by hand
    for i, src in enumerate(inputs):
        if src is not None: n.setInput(i, src)
    for k, v in parms.items():
        p = n.parm(k) or n.parmTuple(k)
        if p is None: problems.append(f"{name}: no parm {k}"); continue
        try:
            if isinstance(v, str) and v.startswith("="): p.setExpression(v[1:], hou.exprLanguage.Hscript)
            else: p.set(v)
        except Exception as e: problems.append(f"{name}.{k}: {str(e)[:60]}")
    if kind == "null": n.setUserData("nodeshape", "circle"); n.setColor(BLACK)
    if kind == "merge": n.setUserData("nodeshape", "circle"); n.setColor(BLUE)
    return n

# ── CONTROL: size, stem position, and the ratios the catalog does not give ──────────────────────────────
ctl = mk("null", "CONTROL", 0, 2)
ptg = ctl.parmTemplateGroup()
ptg.append(hou.MenuParmTemplate("NominalSize", "Nominal Size", ("4", "6", "8", "10", "12"), ("4 in", "6 in", "8 in", "10 in", "12 in"), default_value=1))
ptg.append(hou.FloatParmTemplate("Open", "Open", 1, (0.0,), min=0.0, max=1.0, help="0 = closed, 1 = fully open: the stem rises by the catalog travel."))
ptg.append(hou.LabelParmTemplate("ratios", "Proportions (not in the catalog)", column_labels=("ratios of a catalog dimension: tune these",)))
for nm, lab, dv, hlp in (("BodyBulge", "Body Bulge", 1.45, "Body radius at the middle, x pipe radius."),
                         ("ChestWidth", "Chest Width", 1.25, "Half width of the chest across the pipe, x pipe radius."),
                         ("ChestLength", "Chest Length", 0.24, "Half length of the chest along the pipe, x end-to-end."),
                         ("BonnetFlangeHeight", "Bonnet Flange Height", 1.10, "Height of the bonnet joint above the centre line, x flange radius."),
                         ("BonnetHeight", "Bonnet Height", 0.22, "Bonnet height, x closed height."),
                         ("YokeSpread", "Yoke Spread", 0.62, "Half distance between the yoke arms, x pipe radius."),
                         ("ArmSize", "Yoke Arm Size", 0.16, "Yoke arm section, x pipe radius."),
                         ("StemRadius", "Stem Radius", 0.20, "Stem radius, x pipe radius."),
                         ("RimSection", "Wheel Rim Section", 0.06, "Handwheel rim thickness, x handwheel radius.")):
    ptg.append(hou.FloatParmTemplate(nm, lab, 1, (dv,), min=0.0, max=3.0, help=hlp))
ptg.append(hou.IntParmTemplate("Spokes", "Wheel Spokes", 1, (5,), min=3, max=8))
ctl.setParmTemplateGroup(ptg)

ROW = r'''
import hou, csv
node = hou.pwd(); geo = node.geometry(); geo.clear()
ctl = node.parent().node("CONTROL")
size = ctl.parm("NominalSize").evalAsString()
rows = {r["nps_in"]: r for r in csv.DictReader(open("U:/AB_Standardization/valve_tool/valve_size_catalog.csv"))}
if size not in rows or not rows[size]["gv_h_closed_in"]:
    raise hou.NodeError("No gate valve data for nominal size %s in valve_size_catalog.csv" % size)
r = rows[size]
IN = 0.0254
for k in ("pipe_od", "flange_od", "flange_thk", "bolt_circle", "bolt_dia", "gv_end_to_end", "gv_h_closed", "gv_h_open", "gv_handwheel"):
    geo.addAttrib(hou.attribType.Global, k, 0.0); geo.setGlobalAttribValue(k, float(r[k + "_in"]) * IN)
geo.addAttrib(hou.attribType.Global, "bolt_count", 0); geo.setGlobalAttribValue("bolt_count", int(r["bolt_count"]))
'''
row = mk("python", "catalog_row", 0, 0); row.parm("python").set(ROW)
D = lambda k: f'detail("../catalog_row", "{k}", 0)'
C = lambda k: f'ch("../CONTROL/{k}")'
R, FO = f'({D("pipe_od")} / 2)', f'({D("flange_od")} / 2)'

# ── body: a lathe profile about the pipe axis (X), flanged both ends ────────────────────────────────────
BODY = r'''// VEX picks detail()'s return type from the expression around it: `detail(1, "pipe_od") / 2` reads the float as an
// INTEGER (0). Always read through a typed function.
function float dt(string k) { float v = detail(1, k); return v; }
// (x, radius) profile of the body barrel, revolved about X. Flange faces at +-L/2.
float L = dt("gv_end_to_end"), R = dt("pipe_od") / 2, FO = dt("flange_od") / 2, FT = dt("flange_thk");
float bulge = chf("../CONTROL/BodyBulge") * R, neck = R * 1.12;
float xs[] = array(-L/2, -L/2, -L/2 + FT, -L/2 + FT, -L * 0.22, -L * 0.10, L * 0.10, L * 0.22, L/2 - FT, L/2 - FT, L/2, L/2);
float rs[] = array(R * 0.86, FO, FO, neck, neck, bulge, bulge, neck, neck, FO, FO, R * 0.86);
int pts[];
for (int i = 0; i < len(xs); i++) append(pts, addpoint(0, set(xs[i], rs[i], 0)));
addprim(0, "polyline", pts);
'''
bp = mk("attribwrangle", "body_profile", -6, -2, None, row); bp.parm("class").set(0); bp.parm("snippet").set(BODY)
body = mk("revolve", "body_lathe", -6, -3, bp, dirx=1, diry=0, dirz=0, divs=32)
# ── chest: an oval tube rising from the barrel to the bonnet joint ─────────────────────────────────────
YB = f'({C("BonnetFlangeHeight")} * {FO})'
chest = mk("tube", "chest", -2, -2, type="poly", cap=1, cols=32, rad1=1, rad2=1, height="=" + YB, ty=f'={YB} / 2')
chest_s = mk("xform", "chest_oval", -2, -3, chest, sx=f'={C("ChestLength")} * {D("gv_end_to_end")}', sz=f'={C("ChestWidth")} * {R}')
# ── bonnet joint: two oval flanges ───────────────────────────────────────────────────────────────────
bfl = mk("tube", "bonnet_flanges", 2, -2, type="poly", cap=1, cols=32, rad1=1, rad2=1, height=f'={D("flange_thk")} * 1.8', ty="=" + YB)
bfl_s = mk("xform", "bonnet_flanges_oval", 2, -3, bfl, sx=f'={C("ChestLength")} * {D("gv_end_to_end")} * 1.45', sz=f'={C("ChestWidth")} * {R} * 1.22')
# ── bonnet: a lathe profile about the stem axis (Y), up to the stuffing box ─────────────────────────────
BONNET = r'''// VEX picks detail()'s return type from the expression around it: `detail(1, "pipe_od") / 2` reads the float as an
// INTEGER (0). Always read through a typed function.
function float dt(string k) { float v = detail(1, k); return v; }
// (radius, y) profile of the bonnet, revolved about Y, then squashed to the chest's oval
float R = dt("pipe_od") / 2, FO = dt("flange_od") / 2, HC = dt("gv_h_closed");
float yb = chf("../CONTROL/BonnetFlangeHeight") * FO, h = chf("../CONTROL/BonnetHeight") * HC, sr = chf("../CONTROL/StemRadius") * R;
float rs[] = array(1.0, 1.0, 0.78, 0.45, 0.0), ys[] = array(0.0, 0.12, 0.55, 1.0, 1.0);
int pts[];
for (int i = 0; i < len(rs); i++) append(pts, addpoint(0, set(max(rs[i], 0.0), yb + ys[i] * h, 0)));
addprim(0, "polyline", pts);
setdetailattrib(0, "bonnet_top", yb + h);
'''
bnp = mk("attribwrangle", "bonnet_profile", 6, -2, None, row); bnp.parm("class").set(0); bnp.parm("snippet").set(BONNET)
bn = mk("revolve", "bonnet_lathe", 6, -3, bnp, dirx=0, diry=1, dirz=0, divs=32)
bn_s = mk("xform", "bonnet_oval", 6, -4, bn, sx=f'={C("ChestLength")} * {D("gv_end_to_end")}', sz=f'={C("ChestWidth")} * {R} * 0.9')
YBT = 'detail("../bonnet_profile", "bonnet_top", 0)'
# stuffing box and gland on top of the bonnet
gland = mk("tube", "stuffing_box", 10, -2, type="poly", cap=1, cols=20, rad1=f'={C("StemRadius")} * {R} * 2.4', rad2=f'={C("StemRadius")} * {R} * 2.4',
           height=f'={D("pipe_od")} * 0.5', ty=f'={YBT} + {D("pipe_od")} * 0.25')
# ── yoke: two arms spread along the pipe, a bridge, and the yoke nut ──────────────────────────────────
HC = D("gv_h_closed")
YT = f'({HC} - {D("gv_handwheel")} * 0.10)'          # top of the yoke, just under the handwheel
YOKE = r'''// VEX picks detail()'s return type from the expression around it: `detail(1, "pipe_od") / 2` reads the float as an
// INTEGER (0). Always read through a typed function.
function float dt(string k) { float v = detail(1, k); return v; }
// two arm centre lines from the bonnet shoulders up to the bridge, leaning in slightly
float R = dt("pipe_od") / 2, HC = dt("gv_h_closed"), HWD = dt("gv_handwheel");
float y0 = chf("../CONTROL/BonnetFlangeHeight") * dt("flange_od") / 2 + chf("../CONTROL/BonnetHeight") * HC * 0.45;
float y1 = HC - HWD * 0.10, spread = chf("../CONTROL/YokeSpread") * R, a = chf("../CONTROL/ArmSize") * R;
for (int s = -1; s <= 1; s += 2) {
    vector p0 = set(s * spread * 1.35, y0, 0), p1 = set(s * spread, y0 + (y1 - y0) * 0.45, 0), p2 = set(s * spread, y1, 0);
    vector P[] = array(p0, p1, p2);
    for (int i = 0; i < 2; i++) {                    // each straight piece of an arm = a box
        vector c = (P[i] + P[i + 1]) / 2, d = P[i + 1] - P[i];
        int pt = addpoint(0, c);
        setpointattrib(0, "up", pt, normalize(d));
        setpointattrib(0, "len", pt, length(d) + a * 0.5);
    }
}
'''
yp = mk("attribwrangle", "yoke_arm_centres", 14, -2, None, row); yp.parm("class").set(0); yp.parm("snippet").set(YOKE)
arm = mk("box", "yoke_arm_section", 16, -2, sizex=f'={C("ArmSize")} * {R}', sizey=1, sizez=f'={C("ArmSize")} * {R} * 1.7')
ARMFIT = r'''// stretch each copied box to its piece and lean it along the piece
matrix3 m = dihedral({0, 1, 0}, v@up);
v@scale = set(1, f@len, 1);
p@orient = quaternion(m);
'''
ypo = mk("attribwrangle", "yoke_arm_orient", 14, -3, yp); ypo.parm("snippet").set(ARMFIT)
arms = mk("copytopoints::2.0", "yoke_arms", 15, -4, arm, ypo)
bridge = mk("box", "yoke_bridge", 18, -2, sizex=f'={C("YokeSpread")} * {R} * 2 + {C("ArmSize")} * {R}', sizey=f'={C("ArmSize")} * {R} * 1.4',
            sizez=f'={C("ArmSize")} * {R} * 2.4', ty="=" + YT)
nut = mk("tube", "yoke_nut", 20, -2, type="poly", cap=1, cols=6, rad1=f'={C("StemRadius")} * {R} * 2.0', rad2=f'={C("StemRadius")} * {R} * 2.0',
         height=f'={C("ArmSize")} * {R} * 2.6', ty="=" + YT)
# ── stem: rises with Open by the catalog travel ───────────────────────────────────────────────────────
TOP = f'({HC} + {C("Open")} * ({D("gv_h_open")} - {HC}))'
stem = mk("tube", "stem", 24, -2, type="poly", cap=1, cols=16, rad1=f'={C("StemRadius")} * {R}', rad2=f'={C("StemRadius")} * {R}',
          height=f'={TOP} - {YBT}', ty=f'=({TOP} + {YBT}) / 2')
# ── handwheel: rim, hub and spokes, on top of the yoke ────────────────────────────────────────────────
HWR = f'({D("gv_handwheel")} / 2)'
YW = f'({HC} - {D("gv_handwheel")} * 0.04)'
rim = mk("torus", "wheel_rim", 28, -2, type="poly", rows=40, cols=10, radx="=" + HWR, rady=f'={C("RimSection")} * {HWR}', ty="=" + YW)
hub = mk("tube", "wheel_hub", 30, -2, type="poly", cap=1, cols=16, rad1=f'={C("StemRadius")} * {R} * 2.2', rad2=f'={C("StemRadius")} * {R} * 2.2',
         height=f'={D("gv_handwheel")} * 0.07', ty="=" + YW)
spoke = mk("box", "wheel_spoke", 32, -2, sizex="=" + HWR, sizey=f'={C("RimSection")} * {HWR} * 1.2', sizez=f'={C("RimSection")} * {HWR} * 1.8',
           tx=f'={HWR} / 2', ty="=" + YW)
spokes = mk("copyxform", "wheel_spokes", 32, -3, spoke, ncy="=" + C("Spokes"), ry=f'=360 / {C("Spokes")}')
# ── flange bolts on the two pipe flanges ──────────────────────────────────────────────────────────────
BOLTS = r'''// VEX picks detail()'s return type from the expression around it: `detail(1, "pipe_od") / 2` reads the float as an
// INTEGER (0). Always read through a typed function.
function float dt(string k) { float v = detail(1, k); return v; }
// bolt positions on both end flanges, straddling the centre lines as flange bolts do
float L = dt("gv_end_to_end"), bc = dt("bolt_circle") / 2, FT = dt("flange_thk");
int n = detail(1, "bolt_count");
for (int s = -1; s <= 1; s += 2)
    for (int i = 0; i < n; i++) {
        float a = (i + 0.5) * 2 * PI / n;
        addpoint(0, set(s * (L / 2 - FT / 2), bc * cos(a), bc * sin(a)));
    }
'''
bpts = mk("attribwrangle", "flange_bolt_points", 36, -2, None, row); bpts.parm("class").set(0); bpts.parm("snippet").set(BOLTS)
bolt = mk("tube", "flange_bolt", 38, -2, type="poly", cap=1, cols=6, orient="x", rad1=f'={D("bolt_dia")} * 0.8', rad2=f'={D("bolt_dia")} * 0.8',
          height=f'={D("flange_thk")} * 2.4')
bolts = mk("copytopoints::2.0", "flange_bolts", 37, -4, bolt, bpts)

# ── zones and output ─────────────────────────────────────────────────────────────────────────────────
def zone(name, x, *srcs):
    m = mk("merge", "merge_" + name, x, -6, *srcs)
    nm = mk("name", name, x, -7, m); nm.parm("class").set("primitive"); nm.parm("name1").set("$OS")
    return nm
z_body = zone("ValveBody", 4, body, chest_s, bfl_s, bn_s, gland, arms, bridge, nut)
z_stem = zone("ValveStem", 24, stem)
z_wheel = zone("ValveHandwheel", 30, rim, hub, spokes)
z_bolt = zone("ValveBolts", 37, bolts)
allm = mk("merge", "merge_all", 18, -9, z_body, z_stem, z_wheel, z_bolt)
out = mk("null", "OUT_GateValve", 18, -10, allm)
out.setDisplayFlag(True); out.setRenderFlag(True)
s = g.createStickyNote(); s.setPosition(hou.Vector2(-8, 3)); s.setSize(hou.Vector2(7, 2.4)); s.setTextSize(0.3)
s.setText("GATE VALVE, FIRST DRAFT (OS&Y, flanged)\nSizes from valve_size_catalog.csv: pipe, flanges, bolt circle, end-to-end, closed and open height, handwheel.\n"
          "Everything else is a ratio on CONTROL. Parts overlap rather than join (no booleans yet). Thread, packing gland bolts,\n"
          "bonnet bolts and cast lettering are not modelled.")
print("parm problems:", problems)

def dump():
    geo = out.geometry()
    P = [[round(c, 4) for c in p.position()] for p in geo.points()]
    return {"P": P, "polys": [[p.attribValue("name")] + [v.point().number() for v in p.vertices()] for p in geo.prims() if p.type() == hou.primType.Polygon]}
data, info = {}, {}
for size_i, lab in ((0, "4 in"), (1, "6 in"), (3, "10 in")):
    ctl.parm("NominalSize").set(size_i)
    for op in (0.0, 1.0):
        ctl.parm("Open").set(op)
        try:
            geo = out.geometry(); bb = geo.boundingBox()
            data[f"{lab} {'open' if op else 'closed'}"] = dump()
            info[f"{lab} {'open' if op else 'closed'}"] = (len(geo.prims()), round(bb.sizevec()[0], 4), round(bb.maxvec()[1], 4), round(bb.sizevec()[2], 4))
        except Exception as e:
            print("COOK FAIL", lab, op, str(e)[-300:], [(c.name(), c.errors()) for c in g.children() if c.errors()][:3])
row_geo = row.geometry()
print("catalog 10 in (m):", {a.name(): round(row_geo.attribValue(a), 4) for a in row_geo.globalAttribs()})
for k, v in info.items(): print(f"{k:14s} prims {v[0]:5d}  length {v[1]:.4f}  top {v[2]:.4f}  width {v[3]:.4f}")
ctl.parm("NominalSize").set(1); ctl.parm("Open").set(0)
json.dump(data, open(OUT + "gate_valve_draft_geo.json", "w"))
hou.hipFile.save(OUT + "GateValve_Draft_v001.hip")
print("saved")
