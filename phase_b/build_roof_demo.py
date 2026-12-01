"""build_roof_demo.py -- HEADLESS. Builds a scene that shows how AB Roof and AB Roof Regions work, and exports the
geometry for draw_roof_demo.py.

    hython U:/AB_Standardization/phase_b/build_roof_demo.py

Writes U:/AB_Standardization/phase_b/RoofTools_Demo_v001.hip and roof_demo_geo.json. Touches no library file.
"""
import hou, json, sys
L = "U:/Git/AssetBashTools/Sops/"
for f in ("BuildingHelpers/AB.OutlineClassify.1.0.hda", "BuildingHelpers/AB.Roof.1.0.hda", "BuildingHelpers/AB.RoofRegions.1.0.hda",
          "Buildings/AB.BuildingFootprintGenerator.1.1.hda"):
    hou.hda.installFile(L + f)
OUT = "U:/AB_Standardization/phase_b/"
g = hou.node("/obj").createNode("geo", "Roof_Tools_Demo")
BLACK, BLUE = hou.Color((0, 0, 0)), hou.Color((0, 0, 1))

def mk(kind, name, x, y, *inputs):
    n = g.createNode(kind, name)
    n.setPosition(hou.Vector2(x, y))                # 2 x 1 grid, placed by hand
    for i, src in enumerate(inputs):
        if isinstance(src, tuple): n.setInput(i, src[0], src[1])
        elif src is not None: n.setInput(i, src)
    if kind == "null": n.setUserData("nodeshape", "circle"); n.setColor(BLACK)
    if kind == "merge": n.setUserData("nodeshape", "circle"); n.setColor(BLUE)
    return n

def note(text, x, y, w=7.5, h=2.6):
    s = g.createStickyNote(); s.setText(text); s.setPosition(hou.Vector2(x, y)); s.setSize(hou.Vector2(w, h)); s.setTextSize(0.32)
    return s

EDGE_COLOUR = '''// colour each line by its class so the data outputs can be read in the viewport
string c = "";
if (hasprimattrib(0, "roof_edge")) c = s@roof_edge;
if (hasprimattrib(0, "deck_edge") && s@deck_edge != "") c = s@deck_edge;
if (hasprimattrib(0, "region_edge") && c == "") c = s@region_edge;
v@Cd = {0.6, 0.6, 0.6};
if (c == "Parapet" || c == "Perimeter") v@Cd = {0.95, 0.45, 0.05};      // orange: an open edge of the building
if (c == "Abutment") v@Cd = {0.1, 0.45, 1.0};                            // blue: against a wall above
if (c == "Eave" || c == "Open") v@Cd = {0.2, 0.75, 0.3};                 // green: an edge with no parapet
if (c == "PartyWall") v@Cd = {0.6, 0.2, 0.7};
'''

# ── 1. one outline -> AB Roof ────────────────────────────────────────────────────────────────────────
x0 = 0
fpA = mk("AB::BuildingFootprintGenerator::1.1", "L_footprint", x0, 0)
for k, v in dict(BuildingShape=1, BuildingWidth=40, BuildingDepth=30).items(): fpA.parm(k).set(v)
liftA = mk("xform", "roof_height", x0, -1, (fpA, 1)); liftA.parm("ty").set(24)
roofA = mk("AB::Roof::1.0", "AB_Roof_all_parapets", x0, -3, liftA)
a0 = mk("null", "OUT_1_Roof_Surfaces", x0 - 2, -5, (roofA, 0))
a1c = mk("attribwrangle", "colour_roof_edges", x0, -5, (roofA, 1)); a1c.parm("class").set("primitive"); a1c.parm("snippet").set(EDGE_COLOUR)
a1 = mk("null", "OUT_1_Roof_Edges", x0, -6, a1c)
a2c = mk("attribwrangle", "colour_deck_edges", x0 + 2, -5, (roofA, 2)); a2c.parm("class").set("primitive"); a2c.parm("snippet").set(EDGE_COLOUR)
a2 = mk("null", "OUT_1_Roof_Decks", x0 + 2, -6, a2c)
note("1. ONE OUTLINE\nAny closed outline in, at the height of the roof. AB Roof gives three outputs:\n"
     "  output 1  Roof Surfaces: the deck (zone Roof) and the parapet (zone Parapet). This is the geometry you render.\n"
     "  output 2  Roof Edges: the outline, one line per edge, classed Parapet / Eave / Abutment. For trim tools.\n"
     "  output 3  Roof Decks: the walkable deck and its boundary. For a dressing tool.\n"
     "Try: Parapet Height, Parapet Thickness, Parapet Edges on AB_Roof_all_parapets.", x0 - 4, 1.2)

# ── 2. street parapet only ───────────────────────────────────────────────────────────────────────────
x1 = 12
fpB = mk("AB::BuildingFootprintGenerator::1.1", "square_footprint", x1, 0)
for k, v in dict(BuildingShape=0, BuildingWidth=30, BuildingDepth=20).items(): fpB.parm(k).set(v)
liftB = mk("xform", "roof_height1", x1, -1, (fpB, 1)); liftB.parm("ty").set(15)
ocB = mk("AB::OutlineClassify::1.0", "mark_the_street_side", x1, -2, liftB); ocB.parm("DeriveStreetFromFront").set(1)
roofB = mk("AB::Roof::1.0", "AB_Roof_street_parapet_only", x1, -3, ocB); roofB.parm("ParapetEdges").set(1)
b0 = mk("null", "OUT_2_Roof_Surfaces", x1 - 2, -5, (roofB, 0))
b2c = mk("attribwrangle", "colour_deck_edges1", x1 + 2, -5, (roofB, 2)); b2c.parm("class").set("primitive"); b2c.parm("snippet").set(EDGE_COLOUR)
b2 = mk("null", "OUT_2_Roof_Decks", x1 + 2, -6, b2c)
note("2. A PARAPET ON THE STREET SIDE ONLY\nAB Outline Classify marks the edge facing the front (+Z) as Street. AB Roof with\n"
     "Parapet Edges = Street Edges Only builds the parapet there and leaves the other edges open.\n"
     "The parapet gets a square end where it stops. The deck only shrinks along the parapet.", x1 - 4, 1.2)

# ── 3. a tier stack -> AB Roof Regions -> AB Roof ────────────────────────────────────────────────────
x2 = 24
TIERS = r'''// A hand-made tier stack: one rectangle per tier with i@tier and f@tier_top. This is all AB Roof Regions needs.
// Tier 1 is flush with the BACK of the podium; tier 2 sits inside tier 1.
float w = chf("width"), d = chf("depth");
float sides = chf("setback_sides"), front = chf("setback_front");
float tops[] = array(chf("top_1"), chf("top_2"), chf("top_3"));
float x0 = -w / 2, x1 = w / 2, z0 = -d / 2, z1 = d / 2;
for (int t = 0; t < 3; t++) {
    int a = addpoint(0, set(x0, 0, z0)), b = addpoint(0, set(x0, 0, z1)), c = addpoint(0, set(x1, 0, z1)), e = addpoint(0, set(x1, 0, z0));
    int pr = addprim(0, "poly", a, b, c, e);
    setprimattrib(0, "tier", pr, t);
    setprimattrib(0, "tier_top", pr, tops[t]);
    x0 += sides;  x1 -= sides;  z1 -= front;            // the next tier steps back at the sides and the front
    if (t == 1) z0 += front;                            // the top tier also steps in from the back
}
'''
ts = mk("attribwrangle", "tier_stack", x2, 0)
ts.parm("class").set(0); ts.parm("snippet").set(TIERS)
ptg = ts.parmTemplateGroup()
for nm, lab, dv in (("width", "Width", 30.0), ("depth", "Depth", 20.0), ("setback_sides", "Setback Sides", 4.0), ("setback_front", "Setback Front", 4.0),
                    ("top_1", "Top Of Tier 1", 10.0), ("top_2", "Top Of Tier 2", 26.0), ("top_3", "Top Of Tier 3", 46.0)):
    ptg.append(hou.FloatParmTemplate(nm, lab, 1, (dv,), min=0.0, max=60.0))
ts.setParmTemplateGroup(ptg)
rr = mk("AB::RoofRegions::1.0", "AB_Roof_Regions", x2, -2, ts)
r0c = mk("attribwrangle", "colour_region_edges", x2 + 4, -3, (rr, 0)); r0c.parm("class").set("primitive"); r0c.parm("snippet").set(EDGE_COLOUR)
r0 = mk("null", "OUT_3_Region_Edges", x2 + 4, -4, r0c)
roofC = mk("AB::Roof::1.0", "AB_Roof_all_tiers", x2, -3, (rr, 0))
c0 = mk("null", "OUT_3_Roof_Surfaces", x2 - 2, -5, (roofC, 0))
MASS = r'''// the walls of each tier, only so the picture reads as a building (the roof tools do not make walls)
int n = nprimitives(0);
float base = 0;
for (int pr = 0; pr < n; pr++) {
    int pts[] = primpoints(0, pr);
    float top = prim(0, "tier_top", pr);
    int m = len(pts);
    for (int i = 0; i < m; i++) {
        vector a = point(0, "P", pts[i]), b = point(0, "P", pts[(i + 1) % m]);
        int q0 = addpoint(0, set(a.x, base, a.z)), q1 = addpoint(0, set(b.x, base, b.z)), q2 = addpoint(0, set(b.x, top, b.z)), q3 = addpoint(0, set(a.x, top, a.z));
        int w = addprim(0, "poly", q0, q1, q2, q3);
        setprimattrib(0, "name", w, "Walls");
    }
    base = top;
}
for (int pr = 0; pr < n; pr++) removeprim(0, pr, 1);
'''
ms = mk("attribwrangle", "tier_walls_for_display", x2 - 4, -3, ts); ms.parm("class").set(0); ms.parm("snippet").set(MASS)
c1 = mk("null", "OUT_3_Walls_For_Display", x2 - 4, -5, ms)
note("3. A STACK OF TIERS\ntier_stack makes one rectangle per tier with a tier number and the height of its roof.\n"
     "AB Roof Regions works out what is open to the sky on each tier: the top roof and every setback terrace.\n"
     "Each edge is Perimeter (orange, edge of the building) or Abutment (blue, against the wall above).\n"
     "AB Roof then builds all of them at once: parapets on the open edges, none against a wall above.\n"
     "Try: the setbacks and tops on tier_stack. Set Setback Sides to 0: the side terraces disappear.", x2 - 6, 1.6, w=9.5, h=3.0)

# ── show everything side by side ─────────────────────────────────────────────────────────────────────
sx = 12
mA = mk("merge", "show_example_1", sx - 6, -9, a0, a1, a2)
tB = mk("merge", "show_example_2", sx, -9, b0, b2)
xB = mk("xform", "place_example_2", sx, -10, tB); xB.parm("tx").set(50)
tC = mk("merge", "show_example_3", sx + 6, -9, c0, c1, r0)
xC = mk("xform", "place_example_3", sx + 6, -10, tC); xC.parm("tx").set(100)
show = mk("merge", "SHOW_ALL", sx, -12, mA, xB, xC)
out = mk("null", "OUT_Demo", sx, -13, show)
out.setDisplayFlag(True); out.setRenderFlag(True)
errs = [(n.name(), n.errors()) for n in (roofA, roofB, rr, roofC, out) if (n.cook(force=True) or True) and n.errors()]
print("errors:", errs)

def dump(node, zones=True):
    geo = node.geometry()
    P = [[round(c, 3) for c in p.position()] for p in geo.points()]
    prims = []
    for p in geo.prims():
        d = {"v": [v.point().number() for v in p.vertices()], "closed": bool(p.intrinsicValue("closed")) if p.type() == hou.primType.Polygon else True}
        for a in ("name", "roof_edge", "deck_edge", "region_edge"):
            if geo.findPrimAttrib(a): d[a] = p.attribValue(a)
        for a in ("tier", "usable_area", "is_terrace"):
            if geo.findPrimAttrib(a): d[a] = p.attribValue(a)
        prims.append(d)
    return {"P": P, "prims": prims}
data = {"1_outline": dump(liftA), "1_surfaces": dump(a0), "1_edges": dump(a1), "1_decks": dump(a2),
        "2_surfaces": dump(b0), "2_decks": dump(b2),
        "3_tiers": dump(ts), "3_regions": dump(r0), "3_surfaces": dump(c0), "3_walls": dump(c1)}
json.dump(data, open(OUT + "roof_demo_geo.json", "w"))
hou.hipFile.save(OUT + "RoofTools_Demo_v001.hip")
print("saved", OUT + "RoofTools_Demo_v001.hip", {k: len(v["prims"]) for k, v in data.items()})
