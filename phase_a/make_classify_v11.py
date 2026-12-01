"""make_classify_v11.py -- derive vex/footprint_classify_v11.vex from footprint_classify.vex (which is NOT edited:
the 1.0 HDA embeds its own copy and must not drift).

What v11 adds, mechanically:
  * ONE outer loop plus any number of HOLE loops (courtyards). Holes found by containment, as OutlineClassify.
  * Holes are wound POSITIVE, so their walls' outward normal points into the courtyard and their corners
    classify reflex (material side) -- same convention as AB::OutlineClassify.
  * Hole elements are prefixed:  Court1_Corner_01, Court1_Wall_01, ...  plus groups CourtCorners / CourtWalls,
    prim attribs loop_id / loop_is_hole. The outer loop keeps the exact 1.0 names, so single-loop output is
    unchanged (proved by the 1.0 vs 1.1 parity gate).
  * More than one OUTER loop is an error (the footprint tool makes one building).
"""
import io, sys
SRC = "U:/AB_Standardization/vex/footprint_classify.vex"
DST = "U:/AB_Standardization/vex/footprint_classify_v11.vex"
s = io.open(SRC, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    if s.count(old) < 1:
        sys.exit("anchor missing: " + old[:60])
    s = s.replace(old, new, count)

# header note
rep("// AB::BuildingFootprintGenerator — footprint classification. Detail wrangle.",
    "// AB::BuildingFootprintGenerator 1.1 — footprint classification, WITH COURTYARDS. Detail wrangle.\n"
    "// Generated from footprint_classify.vex by phase_a/make_classify_v11.py -- edit that script, not this file.\n"
    "// v11: one outer loop + any number of holes; holes wound positive (normals into the court, corners reflex),\n"
    "// prefixed Court<k>_; groups CourtCorners/CourtWalls; prim loop_id/loop_is_hole. Single-loop output unchanged.")

# A. multi-prim: containment pre-pass, then loop over prims
rep('''int nprim = nprimitives(0);
if (nprim != 1) {
    error("Footprint expects exactly ONE closed polygon; got %d primitives. A second primitive survives into the output and inverts the corner/wall ordering.", nprim);
}
int inprim = 0;
''', '''int nprim = nprimitives(0);
if (nprim < 1) error("Footprint expects at least one closed polygon.");
// v11: which loops are holes (odd containment depth), and their order -> Court1, Court2, ...
int ishole[];  int houter = 0;
for (int L = 0; L < nprim; L++) {
    int lp[] = primpoints(0, L);
    vector q = point(0, "P", lp[0]);
    int depth = 0;
    for (int K = 0; K < nprim; K++) {
        if (K == L) continue;
        int kp[] = primpoints(0, K);
        int inside = 0, m = len(kp);
        for (int i = 0; i < m; i++) {
            vector a = point(0, "P", kp[i]), b = point(0, "P", kp[(i + 1) % m]);
            if ((a.z > q.z) != (b.z > q.z)) {
                float xc = a.x + (q.z - a.z) * (b.x - a.x) / (b.z - a.z);
                if (xc > q.x) inside = !inside;
            }
        }
        depth += inside;
    }
    append(ishole, depth % 2);
    if (depth % 2 == 0) houter++;
}
if (houter != 1) {
    error("Footprint expects exactly ONE outer outline (plus any courtyard holes); got %d outer outlines. Two identical or separate outlines would invert the corner/wall ordering.", houter);
}
int tot_corners = 0, tot_walls = 0;  float tot_emitted = 0, tot_outline = 0;
int holecount = 0;
for (int inprim = 0; inprim < nprim; inprim++) {
int HOLE = ishole[inprim];
string PFX = "";
if (HOLE) { holecount++; PFX = sprintf("Court%d_", holecount); }
''')

# winding: holes positive
rep('''if (area2 > 0) {                    // clockwise from above -> reverse''',
    '''if ((!HOLE && area2 > 0) || (HOLE && area2 < 0)) {   // outer: CCW from above (negative); hole: positive''')
rep('''    area2 = -area2;
}
// area2 is now NEGATIVE, i.e. counter-clockwise seen from above.''',
    '''    area2 = -area2;
}
// area2 is now NEGATIVE (counter-clockwise seen from above) for the outer loop, POSITIVE for a hole.''')

# names + groups
rep('setprimattrib(0, "name",          cp, sprintf("Corner_%02d", i + 1));',
    'setprimattrib(0, "name",          cp, PFX + sprintf("Corner_%02d", i + 1));\n'
    '    setprimattrib(0, "loop_id",       cp, inprim);\n'
    '    setprimattrib(0, "loop_is_hole",  cp, HOLE);\n'
    '    if (HOLE) setprimgroup(0, "CourtCorners", cp, 1);')
rep('setprimgroup(0, sprintf("Corner_%02d", i + 1), cp, 1);',
    'setprimgroup(0, PFX + sprintf("Corner_%02d", i + 1), cp, 1);')
rep('setprimattrib(0, "name",        wp, sprintf("Wall_%02d", i + 1));',
    'setprimattrib(0, "name",        wp, PFX + sprintf("Wall_%02d", i + 1));\n'
    '    setprimattrib(0, "loop_id",     wp, inprim);\n'
    '    setprimattrib(0, "loop_is_hole", wp, HOLE);\n'
    '    if (HOLE) setprimgroup(0, "CourtWalls", wp, 1);')
rep('setprimgroup(0, sprintf("Wall_%02d", i + 1), wp, 1);',
    'setprimgroup(0, PFX + sprintf("Wall_%02d", i + 1), wp, 1);')
rep('if (LEGACY && n == 4) {', 'if (LEGACY && n == 4 && !HOLE) {')

# close the loop; totals
rep('''if (started) emitted2 += prevpt.x * firstpt.z - firstpt.x * prevpt.z;

setdetailattrib(0, "footprint_corners", n, "set");
setdetailattrib(0, "footprint_walls",   n, "set");
setdetailattrib(0, "footprint_area",    emitted2 * 0.5, "set");   // C: emitted
setdetailattrib(0, "outline_area",      area2 * 0.5, "set");      // the input
''', '''if (started) emitted2 += prevpt.x * firstpt.z - firstpt.x * prevpt.z;
tot_corners += n;  tot_walls += n;  tot_emitted += emitted2 * 0.5;  tot_outline += area2 * 0.5;
}   // v11: end of per-loop
setdetailattrib(0, "footprint_corners", tot_corners, "set");
setdetailattrib(0, "footprint_walls",   tot_walls, "set");
setdetailattrib(0, "footprint_area",    tot_emitted, "set");   // C: emitted (outer negative + holes positive)
setdetailattrib(0, "outline_area",      tot_outline, "set");   // the input
setdetailattrib(0, "footprint_courts",  holecount, "set");
''')
rep('removeprim(0, inprim, 1);', 'for (int k = 0; k < nprim; k++) removeprim(0, k, 1);')

io.open(DST, "w", encoding="utf-8").write(s)
print("wrote", DST, len(s.splitlines()), "lines")
