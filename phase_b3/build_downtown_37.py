"""build_downtown_37.py -- Phase B3, HEADLESS. Creates AB::DowntownBuilding::3.7 from 3.6 and adds TIERS.

    hython U:/AB_Standardization/phase_b3/build_downtown_37.py

3.6 is never modified. 3.7 = a copy of 3.6's definition under a new type name in a new file, then edited:

  * a Tiers section in the interface (NumTiers 1-3; with 1 the building is 3.6, proven by parity_37.py)
  * /TIER_CTRL          every tier dimension, height and module count as readable expressions
  * /CreateBldBase      a footprint + mid-floor stack per extra tier; the top floor sits on the highest tier
  * mid-floor trim      one moulding line per storey of every tier
  * top cornice         follows the highest tier's outline
  * roof                the top roof is the existing one; setback terraces come from AB Roof Regions -> AB Roof

Tiers apply to the generated Square footprint in the Classical style (also in Tool Mode). Other shapes, curve
input and the Modern style ignore the tier parameters.
"""
import hou, sys, time, re
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *

t0 = time.time()
def say(s): print(f"[{time.time()-t0:6.1f}s] {s}"); sys.stdout.flush()

say(f"installed {install_library()} library files")
src_def = [d for d in hou.hda.definitionsInFile(OLD_FILE) if d.nodeTypeName() == OLD][0]
src_def.copyToHDAFile(NEW_FILE, NEW, "AB Downtown Buildings")
hou.hda.installFile(NEW_FILE)
work = hou.node("/obj").createNode("geo", "B3_build")
n = work.createNode(NEW, "edit")
n.allowEditingOfContents()
say(f"3.7 created from 3.6 and unlocked ({len(n.children())} root nodes)")

BLACK, GREEN = hou.Color((0, 0, 0)), hou.Color((0, 1, 0))
def null_style(x): x.setUserData("nodeshape", "circle"); x.setColor(BLACK)
def omerge_style(x): x.setUserData("nodeshape", "circle"); x.setColor(hou.Color((0, 0, 1)))
def right_of(parent, steps=0):
    """a free column to the right of everything in `parent`, on the 2 x 1 grid"""
    xs = [c.position()[0] for c in parent.children()] or [0]
    ys = [c.position()[1] for c in parent.children()] or [0]
    return hou.Vector2(round(max(xs) / 2) * 2 + 6 + steps * 2, round(max(ys)))
def mark(x): x.setComment("Tiers (3.7)"); x.setGenericFlag(hou.nodeFlag.DisplayComment, False)

# ── interface ────────────────────────────────────────────────────────────────────────────────────────
d = n.type().definition()
ptg = d.parmTemplateGroup()
NOT_SQUARE = "{ BuildingShape != 0 ToolModeOn == 0 }"       # tiers apply to the Square footprint (Tool Mode forces Square)
TIERS_OFF = "{ NumTiers < 2 } " + NOT_SQUARE
new = [hou.LabelParmTemplate("TierOptions", "Tier Options", column_labels=("Tier Options",)),
       hou.IntParmTemplate("NumTiers", "Tiers", 1, (1,), min=1, max=3, min_is_strict=True, max_is_strict=True,
                           help="1 = one block, as before. 2 or 3 = the building steps back: each tier is a smaller footprint "
                                "standing on the tier below. Square footprint, Classical style.", disable_when=NOT_SQUARE),
       hou.MenuParmTemplate("TierAlignment", "Tier Alignment", ("0", "1"), ("Centre", "Recompose Per Tier"), default_value=0,
                            help="Centre: every tier keeps the same middle (a window or a pier on the centre line), by giving "
                                 "each wall the same odd or even number of modules as the wall below. Lines up when the side "
                                 "setbacks are equal. Recompose Per Tier: each tier divides its own walls independently.",
                            disable_when=TIERS_OFF)]
for t, floors in ((2, 4), (3, 6)):
    off = "{ NumTiers < %d } " % t + NOT_SQUARE
    new += [hou.IntParmTemplate(f"Tier{t}Floors", f"Tier {t} Floors", 1, (floors,), min=1, max=40, min_is_strict=True, disable_when=off,
                                help="Mid floors in this tier. Number of Mid Floors is the count for tier 1."),
            hou.FloatParmTemplate(f"Tier{t}SetbackFront", f"Tier {t} Setback Front", 1, (5.0,), min=0.0, max=20.0, min_is_strict=True, disable_when=off,
                                  help="Metres this tier steps back from the tier below on the front (+Z). 0 = flush."),
            hou.FloatParmTemplate(f"Tier{t}SetbackBack", f"Tier {t} Setback Back", 1, (5.0,), min=0.0, max=20.0, min_is_strict=True, disable_when=off),
            hou.FloatParmTemplate(f"Tier{t}SetbackSides", f"Tier {t} Setback Sides", 1, (5.0,), min=0.0, max=20.0, min_is_strict=True, disable_when=off,
                                  help="Metres this tier steps back on the left and on the right.")]
after = "SolidBaysOn"
for p in new:
    ptg.insertAfter(after, p); after = p.name()
# U shape: 3.6 lists U in the menu but never built it (it fell through to Arced Corner). 3.7 builds it.
after = "BuildingDiameter"
for nm, lab, dv, hlp in (("U_CourtWidth", "U Court Width", 0.4, "Court width as a fraction of Building Width."),
                         ("U_CourtDepth", "U Court Depth", 0.5, "Court depth as a fraction of Building Depth. The court opens to the front (+Z).")):
    pt = hou.FloatParmTemplate(nm, lab, 1, (dv,), min=0.05, max=0.9, help=hlp)
    pt.setConditional(hou.parmCondType.HideWhen, "{ BuildingShape != 3 }")
    ptg.insertAfter(after, pt); after = nm
# Ground floor by side of the building. In 3.6 every side and back bay became a door (the nodes meant to share the
# bays out between doors, solid walls and windows are empty placeholders).
OLD_GF = "{ GF_Layout == 0 }"
gf = [hou.MenuParmTemplate("GF_Layout", "Ground Floor Layout", ("0", "1"),
                           ("As 3.6: A Door In Every Side And Back Bay", "Street Front, Service Sides And Back"), default_value=1,
                           help="Street Front, Service Sides And Back: the front (+Z) has the entrance and shop windows; the sides and "
                                "the back are solid bays with a few doors. As 3.6 keeps the old result for scenes that depend on it."),
      hou.IntParmTemplate("GF_FrontDoors", "Front Doors", 1, (2,), min=0, max=6, min_is_strict=True, disable_when=OLD_GF,
                          help="Door bays side by side in the middle of the front wall. Every other front bay is a shop window."),
      hou.IntParmTemplate("GF_SideDoors", "Side Doors", 1, (1,), min=0, max=4, min_is_strict=True, disable_when=OLD_GF,
                          help="Doors on each side wall, spread evenly (1 = the middle bay)."),
      hou.FloatParmTemplate("GF_SideWindows", "Side Windows", 1, (0.0,), min=0.0, max=1.0, min_is_strict=True, max_is_strict=True, disable_when=OLD_GF,
                            help="Share of the remaining side bays that get a window, spread evenly. 0 = all solid, 1 = all windows."),
      hou.IntParmTemplate("GF_BackDoors", "Back Doors", 1, (1,), min=0, max=4, min_is_strict=True, disable_when=OLD_GF,
                          help="Doors on the back wall, spread evenly (1 = the middle bay)."),
      hou.FloatParmTemplate("GF_BackWindows", "Back Windows", 1, (0.0,), min=0.0, max=1.0, min_is_strict=True, max_is_strict=True, disable_when=OLD_GF,
                            help="Share of the remaining back bays that get a window. 0 = all solid, 1 = all windows.")]
after = "GroundFloorOptions2"
for p in gf:
    ptg.insertAfter(after, p); after = p.name()
d.setParmTemplateGroup(ptg)
say("interface: Tiers section added after Solid Bays On")

# ── /TIER_CTRL: every tier number in one readable place ──────────────────────────────────────────────
ctrl = n.createNode("null", "TIER_CTRL"); null_style(ctrl); mark(ctrl)
ctrl.setPosition(right_of(n))
cp = ctrl.parmTemplateGroup()
E = {}                                              # name -> hscript expression (paths relative to /TIER_CTRL)
E["on"] = 'ch("../NumTiers") > 1 && ch("../switch4/input") == 1 && (ch("../BuildingShape") == 0 || ch("../ToolModeOn") == 1)'
E["n"] = 'if(ch("on"), ch("../NumTiers"), 1)'
E["t1_w"], E["t1_d"], E["t1_oz"] = 'ch("../BuildingWidth")', 'ch("../BuildingDepth")', '0'
E["base1"] = 'ch("../GF_FloorHeight")'
E["base2"] = 'ch("base1") + ch("../NumOfFloor") * ch("../MidFloorHeight")'
E["base3"] = 'ch("base2") + ch("../Tier2Floors") * ch("../MidFloorHeight")'
for t in (2, 3):
    E[f"t{t}_w"] = f'ch("t{t-1}_w") - 2 * ch("../Tier{t}SetbackSides")'
    E[f"t{t}_d"] = f'ch("t{t-1}_d") - ch("../Tier{t}SetbackFront") - ch("../Tier{t}SetbackBack")'
    E[f"t{t}_oz"] = f'ch("t{t-1}_oz") + (ch("../Tier{t}SetbackBack") - ch("../Tier{t}SetbackFront")) / 2'
for t in (1, 2, 3):
    for ax, dim in (("x", "w"), ("z", "d")):
        # modules on a wall run: the run is the wall minus two corner pieces; module width is a MAXIMUM
        natural = f'ceil((ch("t{t}_{dim}") - 2 * ch("../BldCornerSize")) / ch("../BaseModSize") - 0.000001)'
        if t == 1:
            E[f"t1_n{ax}"] = natural
        else:   # Centre: same odd / even count as the wall below, never wider than the module size
            E[f"t{t}_n{ax}"] = f'{natural} + (ch("../TierAlignment") == 0 && ({natural} % 2) != (ch("t{t-1}_n{ax}") % 2))'
for name in E:
    cp.append(hou.FloatParmTemplate(name, name, 1, (0.0,)))
ctrl.setParmTemplateGroup(cp)
for name, ex in E.items():
    ctrl.parm(name).setExpression(ex, hou.exprLanguage.Hscript)
say(f"/TIER_CTRL: {len(E)} expressions")

# ── /CreateBldBase: tier footprints, tier floor stacks, top-tier selection ───────────────────────────
cb = n.node("CreateBldBase")
base = right_of(cb)
empty = cb.createNode("add", "NO_TIER"); empty.setPosition(base + hou.Vector2(0, 2)); mark(empty)
fsq, mfb = cb.node("FootprintSquare"), cb.node("MF_ModBase")
RUN_AXIS = {"resample1": "z", "resample2": "x", "resample3": "z", "resample4": "x"}     # WallLeft, WallFront, WallRight, WallBack
tier_fp, tier_trim, tier_stack = {}, {}, {}
for t in (2, 3):
    col = base + hou.Vector2((t - 2) * 6, 0)
    fp = hou.copyNodesTo([fsq], cb)[0]; fp.setName(f"FootprintTier{t}"); fp.setPosition(col); mark(fp)
    nrep = 0
    for c in fp.children():
        for p in c.parms():
            try: ex = p.expression()
            except hou.OperationFailed: continue
            new_ex = (ex.replace('ch("../../../BuildingWidth")', f'ch("../../../TIER_CTRL/t{t}_w")')
                        .replace('ch("../../../BuildingDepth")', f'ch("../../../TIER_CTRL/t{t}_d")'))
            if new_ex != ex: p.setExpression(new_ex, hou.exprLanguage.Hscript); nrep += 1
    for rname, ax in RUN_AXIS.items():              # module COUNT from TIER_CTRL instead of a maximum length
        r = fp.node(rname)
        assert r.parm("length").expression() == 'ch("../../../BaseModSize")', rname
        r.parm("dolength").set(0); r.parm("dosegs").set(1)
        r.parm("segs").setExpression(f'ch("../../../TIER_CTRL/t{t}_n{ax}")', hou.exprLanguage.Hscript)
    assert nrep >= 7, nrep
    outs = []
    for i, label in enumerate(("FOOTPRINT", "TRIMLINE")):
        x = cb.createNode("xform", f"Tier{t}_place_{label.lower()}"); x.setInput(0, fp, i)
        x.parm("tz").setExpression(f'ch("../../TIER_CTRL/t{t}_oz")', hou.exprLanguage.Hscript)
        x.setPosition(col + hou.Vector2(i * 2, -2)); mark(x)
        w = hou.copyNodesTo([cb.node("CreateNUp")], cb)[0]; w.setName(f"Tier{t}_CreateNUp_{label.lower()}"); w.setInput(0, x)
        w.setPosition(col + hou.Vector2(i * 2, -3)); mark(w)
        o = cb.createNode("null", f"T{t}_{label}"); o.setInput(0, w); o.setPosition(col + hou.Vector2(i * 2, -4)); null_style(o); mark(o)
        outs.append(o)
    tier_fp[t], tier_trim[t] = outs
    st = hou.copyNodesTo([mfb], cb)[0]; st.setName(f"MF_ModBase_T{t}"); st.setPosition(col + hou.Vector2(0, -6)); mark(st)
    st.node("object_merge4").parm("objpath1").set(f"../../T{t}_FOOTPRINT")
    st.node("copy1").parm("ncy").setExpression(f'ch("../../../Tier{t}Floors")', hou.exprLanguage.Hscript)
    st.node("transform1").parm("ty").setExpression(f'ch("../../../TIER_CTRL/base{t}")', hou.exprLanguage.Hscript)
    sw = cb.createNode("switch", f"switch_Tier{t}"); sw.setInput(0, empty); sw.setInput(1, st)
    sw.parm("input").setExpression(f'ch("../../TIER_CTRL/n") >= {t}', hou.exprLanguage.Hscript)
    sw.setPosition(col + hou.Vector2(0, -7)); mark(sw)
    tier_stack[t] = sw
mf_out = cb.node("MF_MAIN_OUT")
assert mf_out.inputs()[0].name() == "MF_ModBase"
mg = cb.createNode("merge", "merge_tier_stacks"); mg.setPosition(mf_out.position() + hou.Vector2(0, 1)); mark(mg)
mg.setInput(0, cb.node("MF_ModBase")); mg.setInput(1, tier_stack[2]); mg.setInput(2, tier_stack[3])
mf_out.setInput(0, mg)
for label, first, tiers in (("TOP_FOOTPRINT", cb.node("BLD_FOOTPRINT_IN"), tier_fp), ("TOP_TRIMLINE", cb.node("BuildingTrimLineOut"), tier_trim)):
    sw = cb.createNode("switch", f"switch_{label}"); sw.setInput(0, first); sw.setInput(1, tiers[2]); sw.setInput(2, tiers[3])
    sw.parm("input").setExpression('ch("../../TIER_CTRL/n") - 1', hou.exprLanguage.Hscript)
    k = 0 if label == "TOP_FOOTPRINT" else 2
    sw.setPosition(base + hou.Vector2(12 + k, -3)); mark(sw)
    o = cb.createNode("null", label); o.setInput(0, sw); o.setPosition(base + hou.Vector2(12 + k, -4)); null_style(o); mark(o)
tf_om = cb.node("TF_ModBase/object_merge3")
assert tf_om.parm("objpath1").eval() == "../../BLD_FOOTPRINT_IN"
tf_om.parm("objpath1").set("../../TOP_FOOTPRINT")
say("/CreateBldBase: FootprintTier2/3, MF_ModBase_T2/T3, TOP_FOOTPRINT, TOP_TRIMLINE")

# ── U shape from the shared footprint tool ───────────────────────────────────────────────────────────
# AB Building Footprint Generator 1.1 emits the same pieces this building's own footprints do (corner pieces and
# wall runs, in order, centred). What it does not do is cut the walls into modules or colour corners red.
ub = base + hou.Vector2(18, 0)
fu = cb.createNode("AB::BuildingFootprintGenerator::1.1", "FootprintU_Shared"); fu.setPosition(ub); mark(fu)
fu.parm("BuildingShape").set(3)
for k in ("BuildingWidth", "BuildingDepth", "BldCornerSize", "U_CourtWidth", "U_CourtDepth"):
    fu.parm(k).setExpression(f'ch("../../{k}")', hou.exprLanguage.Hscript)
rs = cb.createNode("resample", "U_wall_modules"); rs.setInput(0, fu, 0); rs.setPosition(ub + hou.Vector2(0, -1)); mark(rs)
rs.parm("group").set("@element=wall"); rs.parm("maintainprimorder").set(1); rs.parm("edge").set(1)
rs.parm("length").setExpression('ch("../../BaseModSize")', hou.exprLanguage.Hscript)
cw = cb.createNode("attribwrangle", "U_corner_colour"); cw.setInput(0, rs); cw.setPosition(ub + hou.Vector2(0, -2)); mark(cw)
cw.parm("class").set("primitive")
cw.parm("snippet").set('// this building tells corner pieces from walls by colour: corners red, walls yellow\n'
                       'if (!hasprimattrib(0, "element")) { error("The footprint tool did not mark its pieces (prim attribute element)."); return; }\n'
                       'v@Cd = s@element == "corner" ? {1, 0, 0} : {1, 1, 0};')
cu = cb.createNode("attribdelete", "U_clean"); cu.setInput(0, cw); cu.setPosition(ub + hou.Vector2(0, -3)); mark(cu)
cu.parm("ptdel").set("* ^P"); cu.parm("primdel").set("* ^Cd")
cu.parm("dtldel").set("*")                  # the footprint tool's own bookkeeping (footprint_area, footprint_walls ...) must not ride out on the building
uo = cb.createNode("null", "UFootprintOut"); uo.setInput(0, cu); uo.setPosition(ub + hou.Vector2(0, -4)); null_style(uo); mark(uo)
ct = cb.createNode("attribdelete", "U_trim_clean"); ct.setInput(0, fu, 1); ct.setPosition(ub + hou.Vector2(2, -3)); mark(ct)
ct.parm("ptdel").set("* ^P"); ct.parm("dtldel").set("*")
ut = cb.createNode("null", "UTrimOut"); ut.setInput(0, ct); ut.setPosition(ub + hou.Vector2(2, -4)); null_style(ut); mark(ut)
for swn, usrc in (("switch1", uo), ("switch4", ut)):
    sw = cb.node(swn)
    assert len(sw.inputs()) == 3, swn
    third = sw.inputs()[2]
    sw.setInput(3, usrc)                    # menu entry 3 = U
    sw.setInput(4, third)                   # menu entry 4 = Circular: placeholder, rewired to the circle just below
say("/CreateBldBase: U footprint wired from AB Building Footprint Generator 1.1")

# ── Circular: the circle footprint exists in 3.6 (FootprintRound) but was never wired ────────────────
kb = base + hou.Vector2(24, 0)
fr = cb.node("FootprintRound")
rsr = fr.node("resample1")                          # modules: cut the circle at the module size, as every other wall is
rsr.parm("dolength").set(1); rsr.parm("dosegs").set(0); rsr.parm("edge").set(0)
rsr.parm("length").setExpression('ch("../../../BaseModSize")', hou.exprLanguage.Hscript)
# The wall pieces must run the same way round as Square's (negative XZ shoelace) or every wall is extruded inside out;
# the trim line runs the other way, also as Square's. Measured: Square footprint -6912 / trim +, circle +5628 before this.
kdir = cb.createNode("reverse", "Circular_same_direction_as_square"); kdir.setInput(0, fr, 0); kdir.setPosition(kb); mark(kdir)
unroll = cb.createNode("ends", "Circular_open_loop"); unroll.setInput(0, kdir); unroll.setPosition(kb + hou.Vector2(0, -1)); mark(unroll)
unroll.parm("closeu").set(4)                        # unroll with a new point: the massing extrudes CURVES; a closed polygon would extrude as a disc
ycol = cb.createNode("attribwrangle", "Circular_wall_colour"); ycol.setInput(0, unroll); ycol.setPosition(kb + hou.Vector2(0, -2)); mark(ycol)
ycol.parm("class").set("primitive"); ycol.parm("snippet").set("// a circle has no corner pieces: every bay is a wall (yellow)\nv@Cd = {1, 1, 0};")
ycl = cb.createNode("attribdelete", "Circular_clean"); ycl.setInput(0, ycol); ycl.setPosition(kb + hou.Vector2(0, -3)); mark(ycl)
ycl.parm("ptdel").set("* ^P"); ycl.parm("vtxdel").set("*"); ycl.parm("primdel").set("* ^Cd"); ycl.parm("dtldel").set("*")
ko = cb.createNode("null", "CircularFootprintOut"); ko.setInput(0, ycl); ko.setPosition(kb + hou.Vector2(0, -4)); null_style(ko); mark(ko)
ktc = cb.createNode("attribdelete", "Circular_trim_clean"); ktc.setInput(0, fr, 0); ktc.setPosition(kb + hou.Vector2(2, -2)); mark(ktc)
ktc.parm("ptdel").set("* ^P"); ktc.parm("vtxdel").set("*"); ktc.parm("primdel").set("*"); ktc.parm("dtldel").set("*")
kt = cb.createNode("null", "CircularTrimOut"); kt.setInput(0, ktc); kt.setPosition(kb + hou.Vector2(2, -4)); null_style(kt); mark(kt)
cb.node("switch1").setInput(4, ko); cb.node("switch4").setInput(4, kt)
say("/CreateBldBase: Circular footprint wired from FootprintRound")

# ── mouldings: every trim line reaches the sweeps as the same kind of curve, with no colour on it ────
# Square and Arced Corner publish a NURBS trim line; L and U published a polygon, and the sweeps that build the
# cornice and trims orient a polygon the other way round (the top cornice rendered inside out). Arced Corner's
# line also carried the red corner colour, which the mouldings kept when Use Color is off.
nup = cb.node("CreateNUp1")
src_trim = nup.inputs()[0]
tclean = cb.createNode("attribdelete", "trimline_no_colour"); tclean.setInput(0, src_trim); tclean.setPosition(nup.position() + hou.Vector2(2, 1)); mark(tclean)
tclean.parm("ptdel").set("Cd"); tclean.parm("vtxdel").set("Cd"); tclean.parm("primdel").set("Cd")
tconv = hou.copyNodesTo([cb.node("FootprintSquare/convert1")], cb)[0]; tconv.setName("trimline_as_curve"); tconv.setInput(0, tclean)
tconv.setPosition(nup.position() + hou.Vector2(2, 0)); mark(tconv)
nup.setInput(0, tconv)
say("/CreateBldBase: trim lines cleaned and converted to one curve type")

# ── top cornice follows the highest tier ─────────────────────────────────────────────────────────────
om = n.node("Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/object_merge4")
assert om.parm("objpath1").eval().endswith("CreateBldBase/BuildingTrimLineOut")
om.parm("objpath1").set("../../../../../../CreateBldBase/TOP_TRIMLINE")

# ── mid-floor trim: one line per storey of each extra tier ───────────────────────────────────────────
mfw = n.node("Classical/ProcessWalls/ProcessWalls/MF_walls")
copy1, name_trim = mfw.node("copy1"), mfw.node("attribcreate1")
assert name_trim.inputs()[0] == copy1
tb = right_of(mfw)
empty2 = mfw.createNode("add", "NO_TIER"); empty2.setPosition(tb + hou.Vector2(0, 2)); mark(empty2)
mtrim = mfw.createNode("merge", "merge_tier_trims"); mtrim.setPosition(name_trim.position() + hou.Vector2(0, 1)); mark(mtrim)
mtrim.setInput(0, copy1)
for t in (2, 3):
    col = tb + hou.Vector2((t - 2) * 4, 0)
    om = mfw.createNode("object_merge", f"Tier{t}TrimLineIn"); om.parm("objpath1").set(f"../../../../../CreateBldBase/T{t}_TRIMLINE")
    om.setPosition(col); omerge_style(om); mark(om)
    ad = hou.copyNodesTo([mfw.node("attribdelete2")], mfw)[0]; ad.setName(f"Tier{t}_trim_clean"); ad.setInput(0, om); ad.setPosition(col + hou.Vector2(0, -1)); mark(ad)
    xf = hou.copyNodesTo([mfw.node("transform3")], mfw)[0]; xf.setName(f"Tier{t}_trim_height"); xf.setInput(0, ad); xf.setPosition(col + hou.Vector2(0, -2)); mark(xf)
    # the first line of a tier sits at the top of its first storey (tier 1's extra line at the ground-floor top stays as it is)
    xf.parm("ty").setExpression(f'ch("../../../../../TIER_CTRL/base{t}") + ch("../../../../../MidFloorHeight")', hou.exprLanguage.Hscript)
    swp = hou.copyNodesTo([mfw.node("sweep1")], mfw)[0]; swp.setName(f"Tier{t}_trim_sweep"); swp.setInput(0, xf); swp.setInput(1, mfw.node("switch2"))
    swp.setPosition(col + hou.Vector2(0, -3)); mark(swp)
    ce = hou.copyNodesTo([mfw.node("transform2")], mfw)[0]; ce.setName(f"Tier{t}_trim_centre"); ce.setInput(0, swp); ce.setPosition(col + hou.Vector2(0, -4)); mark(ce)
    cp_ = hou.copyNodesTo([copy1], mfw)[0]; cp_.setName(f"Tier{t}_trim_storeys"); cp_.setInput(0, ce); cp_.setPosition(col + hou.Vector2(0, -5)); mark(cp_)
    cp_.parm("ncy").setExpression(f'ch("../../../../../Tier{t}Floors")', hou.exprLanguage.Hscript)
    sw = mfw.createNode("switch", f"switch_Tier{t}Trim"); sw.setInput(0, empty2); sw.setInput(1, cp_)
    sw.parm("input").setExpression(f'ch("../../../../../TIER_CTRL/n") >= {t}', hou.exprLanguage.Hscript)
    sw.setPosition(col + hou.Vector2(0, -6)); mark(sw)
    mtrim.setInput(t - 1, sw)
name_trim.setInput(0, mtrim)
say("mid-floor trim: tier lines added")

# ── roof: the top roof stays; terraces from AB Roof Regions -> AB Roof ───────────────────────────────
pr = n.node("Classical/ProcessRoofs")
swm = pr.node("switch_MASTER_INPUT")
assert swm.parm("input").expression() == 'ch("../../../switch4/input")'
# Generated footprints roof the building by filling the open top of the massing (polyfill -> upward patches).
# With tiers the massing has an open top on EVERY tier; only the highest is the top roof (terraces come below).
d1 = pr.node("delete1")
assert swm.inputs()[1] == d1
tpo = pr.createNode("attribwrangle", "top_patch_only"); tpo.setInput(0, d1); tpo.setPosition(d1.position() + hou.Vector2(2, 0)); mark(tpo)
tpo.parm("class").set("primitive")
tpo.parm("snippet").set('// tiers only: keep the highest filled patch. One block: nothing is removed.\n'
                        'if (ch("../../../TIER_CTRL/on") && v@P.y < getbbox_max(0).y - 0.01) removeprim(0, @primnum, 1);')
swm.setInput(1, tpo)
rb = right_of(pr)
TIER_POLYS = r'''// One rectangle per tier for AB Roof Regions. Numbers come from /TIER_CTRL (the single source for tier sizes).
string C = "../../../TIER_CTRL/";
int n = chi(C + "n");
float corner = chf("../../../BldCornerSize");
for (int t = 1; t <= n; t++) {
    float w = chf(C + sprintf("t%d_w", t)), d = chf(C + sprintf("t%d_d", t)), oz = chf(C + sprintf("t%d_oz", t));
    if (w < 2 * corner + 1 || d < 2 * corner + 1) {
        error("Tier %d is %g x %g m after its setbacks: too small for two corner pieces and a wall. Reduce the setbacks.", t, w, d);
        return;
    }
    float top = t < n ? chf(C + sprintf("base%d", t + 1)) : 1e6;      // the highest tier keeps its existing roof
    int p0 = addpoint(0, set(-w / 2, 0, oz - d / 2)), p1 = addpoint(0, set(-w / 2, 0, oz + d / 2));
    int p2 = addpoint(0, set( w / 2, 0, oz + d / 2)), p3 = addpoint(0, set( w / 2, 0, oz - d / 2));
    int pr = addprim(0, "poly", p0, p1, p2, p3);
    setprimattrib(0, "tier", pr, t - 1);
    setprimattrib(0, "tier_top", pr, top);
}
'''
tp = pr.createNode("attribwrangle", "tier_polys"); tp.parm("class").set(0); tp.parm("snippet").set(TIER_POLYS); tp.setPosition(rb); mark(tp)
rr = pr.createNode("AB::RoofRegions::1.0", "RoofRegions1"); rr.setInput(0, tp); rr.setPosition(rb + hou.Vector2(0, -1)); mark(rr)
bl = pr.createNode("blast", "terraces_only"); bl.setInput(0, rr, 0); bl.setPosition(rb + hou.Vector2(0, -2)); mark(bl)
bl.parm("group").set('@tier=`ch("../../../TIER_CTRL/n") - 1`'); bl.parm("grouptype").set("prims")
rf = pr.createNode("AB::Roof::1.0", "Roof1"); rf.setInput(0, bl); rf.setPosition(rb + hou.Vector2(0, -3)); mark(rf)
rf.parm("ParapetHeight").setExpression('abs(ch("../polyextrude2/dist"))', hou.exprLanguage.Hscript)     # same parapet as the top roof
rf.parm("ParapetThickness").setExpression('ch("../polyextrude1/inset")', hou.exprLanguage.Hscript)
zn = pr.createNode("attribwrangle", "terrace_zone_names"); zn.setInput(0, rf, 0); zn.setPosition(rb + hou.Vector2(0, -4)); mark(zn)
zn.parm("class").set("primitive")
zn.parm("snippet").set('// this building still uses its own roof zone names (RoofPlane / RoofParapet): materials, UE groups and\n'
                       '// AB Rooftop Processor read them. Renaming them library-wide is a separate step.\n'
                       'if (s@name == "Roof") s@name = "RoofPlane";\nelse if (s@name == "Parapet") s@name = "RoofParapet";\n'
                       'else error("Unexpected roof zone \'%s\' from AB Roof.", s@name);')
uvw = hou.copyNodesTo([pr.node("uvunwrap1")], pr)[0]; uvw.setName("terrace_uvunwrap"); uvw.setInput(0, zn); uvw.setPosition(rb + hou.Vector2(0, -5)); mark(uvw)
colr = hou.copyNodesTo([pr.node("color2")], pr)[0]; colr.setName("terrace_color"); colr.setInput(0, uvw); colr.setPosition(rb + hou.Vector2(0, -6)); mark(colr)
cln = pr.createNode("attribdelete", "terrace_clean"); cln.setInput(0, colr); cln.setPosition(rb + hou.Vector2(0, -7)); mark(cln)
cln.parm("primdel").set("region_id src_edge band pitch_deg roof_form"); cln.parm("ptdel").set("* ^P")
empty3 = pr.createNode("add", "NO_TIER"); empty3.setPosition(rb + hou.Vector2(2, -7)); mark(empty3)
swt = pr.createNode("switch", "switch_Terraces"); swt.setInput(0, empty3); swt.setInput(1, cln); swt.setPosition(rb + hou.Vector2(0, -8)); mark(swt)
# no terrace at all when every tier is flush with the one below (AB Roof would refuse an empty input)
swt.parm("input").setExpression('ch("../../../TIER_CTRL/on") && npoints("../terraces_only") > 0', hou.exprLanguage.Hscript)
m2 = pr.node("merge2")
assert [i.name() for i in m2.inputs()] == ["color2", "color3"]
m2.setInput(2, swt)
say("roof: terraces branch added")

# ── ground floor: bays by side of the building ──────────────────────────────────────────────────────
lw = n.node("Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls")
gb = right_of(lw)
roles = lw.createNode("attribwrangle", "ground_bay_roles"); roles.setInput(0, lw.node("GroupedWallsOut")); roles.setPosition(gb); mark(roles)
roles.parm("class").set(0); roles.parm("snippet").set(open("U:/AB_Standardization/phase_b3/gf_bay_roles.vex", encoding="utf-8").read())
arc = lw.createNode("object_merge", "ArcWallsIn"); arc.parm("objpath1").set("../GroupedWalls/ArcOut"); arc.setPosition(gb + hou.Vector2(-2, -1)); omerge_style(arc); mark(arc)
# a round building has no front wall: its own rule, on every bay (square-on and curved together)
ROUND = 'ch("../../../../../../BuildingShape") == 4 && ch("../../../../../../switch4/input") == 1 && ch("../../../../../../ToolModeOn") == 0'
allb = lw.createNode("merge", "all_ground_bays"); allb.setInput(0, lw.node("GroupedWallsOut")); allb.setInput(1, arc); allb.setPosition(gb + hou.Vector2(-2, 2)); mark(allb)
rroles = lw.createNode("attribwrangle", "ground_bay_roles_round"); rroles.setInput(0, allb); rroles.setPosition(gb + hou.Vector2(-2, 1)); mark(rroles)
rroles.parm("class").set(0); rroles.parm("snippet").set(open("U:/AB_Standardization/phase_b3/gf_bay_roles_round.vex", encoding="utf-8").read())
roles.setPosition(gb + hou.Vector2(0, 1))
sw_round = lw.createNode("switch", "switch_round_building"); sw_round.setInput(0, roles); sw_round.setInput(1, rroles); sw_round.setPosition(gb); mark(sw_round)
sw_round.parm("input").setExpression(ROUND, hou.exprLanguage.Hscript)
no_arc = lw.createNode("add", "NO_ARCS"); no_arc.setPosition(gb + hou.Vector2(-4, -1)); mark(no_arc)
sw_arc = lw.createNode("switch", "switch_arcs_already_shared"); sw_arc.setInput(0, arc); sw_arc.setInput(1, no_arc); sw_arc.setPosition(gb + hou.Vector2(-2, -2)); mark(sw_arc)
sw_arc.parm("input").setExpression(ROUND, hou.exprLanguage.Hscript)
streams = {}
for i, (kind, target, legacy) in enumerate((("window", "WindowWallsOut", "ProcessWindowWalls"), ("door", "DoorWallsOut", "ProcessDoorWalls"),
                                            ("solid", "SolidWallsOut", "ProcessSolidWalls"))):
    col = gb + hou.Vector2(i * 2, -1)
    b = lw.createNode("blast", f"bays_{kind}"); b.setInput(0, sw_round); b.setPosition(col); mark(b)
    b.parm("group").set(f"gf_{kind}"); b.parm("grouptype").set("prims"); b.parm("negate").set(1)
    gd = lw.createNode("groupdelete", f"bays_{kind}_ungroup"); gd.setInput(0, b); gd.parm("group1").set("*"); gd.setPosition(col + hou.Vector2(0, -1)); mark(gd)
    last = gd
    if kind == "window":                    # arcs and slanted walls stay windows, as before
        mw = lw.createNode("merge", "bays_window_and_arcs"); mw.setInput(0, gd); mw.setInput(1, sw_arc); mw.setPosition(col + hou.Vector2(0, -2)); mark(mw); last = mw
    if kind == "solid":                     # Create Solid Wall keeps only the bays in a group called group1
        g1 = lw.createNode("groupcreate", "group1"); g1.setInput(0, gd); g1.parm("groupname").set("$OS"); g1.setPosition(col + hou.Vector2(0, -2)); mark(g1); last = g1
    out = lw.node(target)
    assert out.inputs()[0].name() == legacy, (target, out.inputs()[0].name())
    sw = lw.createNode("switch", f"switch_GF_Layout_{kind}"); sw.setInput(0, lw.node(legacy)); sw.setInput(1, last)
    sw.parm("input").setExpression('ch("../../../../../../GF_Layout")', hou.exprLanguage.Hscript)
    sw.setPosition(col + hou.Vector2(0, -3)); mark(sw)
    out.setInput(0, sw)
say("ground floor: bays shared out by side of the building (GF_Layout)")

# ── help, save ───────────────────────────────────────────────────────────────────────────────────────
help_add = ("\n\n== Tiers (added in 3.7) ==\n\nTiers 2 or 3 makes the building step back. Each tier is a smaller rectangle standing on the "
            "tier below, set by its front, back and side setbacks (0 = flush with the wall below) and its own number of mid floors. "
            "The ground floor and Number of Mid Floors belong to tier 1; the top floor and cornice sit on the highest tier. Every "
            "setback gets a terrace with a parapet on its open edges and none against the wall above.\n\n"
            "Tier Alignment: Centre gives each wall the same odd or even number of modules as the wall below, so the middle of the "
            "facade stays a window or stays a pier all the way up. Recompose Per Tier divides each tier's walls independently.\n\n"
            "Tiers apply to the Square footprint in the Classical style. With Tiers = 1 the tool is identical to 3.6.\n\n"
            "== U shape (built in 3.7) ==\n\nBuilding Shape U now makes a U-shaped block whose court opens to the front; U Court Width and "
            "U Court Depth set the court as fractions of the building. In 3.6 the U entry made the Arced Corner shape.\n\n"
            "== Circular (built in 3.7) ==\n\nBuilding Shape Circular makes a round building of Building Diameter. In 3.6 it made the "
            "Arced Corner shape. A round building has no front wall: its doors go on the bays that face most nearly front, back and "
            "to each side, and every other ground-floor bay is a shop window.\n\n"
            "== Mouldings ==\n\nThe top cornice on the L shape faced inwards in 3.6 (it rendered black); it now faces out on every "
            "shape. Mouldings on the Arced Corner shape no longer keep a red colour when Use Color is off.\n\n"
            "== Ground floor by side (new in 3.7) ==\n\nThe front of the building faces +Z. Ground Floor Layout = Street Front, Service "
            "Sides And Back puts the entrance (Front Doors) and shop windows on the front, and makes the sides and the back solid "
            "bays with Side Doors / Back Doors spread along the longest wall; Side Windows and Back Windows turn a share of the "
            "solid bays into windows. On a U the entrance is at the back of the court. As 3.6 puts a door in every side and back "
            "bay, which is what 3.6 did.\n")
if "Help" in d.sections():
    d.sections()["Help"].setContents(d.sections()["Help"].contents().replace("DowntownBuilding::3.6", "DowntownBuilding::3.7") + help_add)
else:
    d.addSection("Help", "= AB Downtown Buildings =\n\n#type: node\n#context: sop\n#internal: AB::DowntownBuilding::3.7\n" + help_add)
d.updateFromNode(n)
d.save(NEW_FILE, n)
hou.hda.reloadFile(NEW_FILE)
fresh = work.createNode(NEW, "fresh")
ok = fresh.isLockedHDA() and all(fresh.parm(p.name()) for p in new if not isinstance(p, hou.LabelParmTemplate)) and fresh.parm("NumTiers").eval() == 1
ok = ok and "Tools.shelf" in fresh.type().definition().sections() and fresh.type().definition().icon() != ""
say(("PASS" if ok else "FAIL") + f" saved {NEW_FILE}; fresh instance locked {fresh.isLockedHDA()}, NumTiers {fresh.parm('NumTiers').eval()}, "
    f"sections {sorted(fresh.type().definition().sections())[:12]}, icon {fresh.type().definition().icon()}")
