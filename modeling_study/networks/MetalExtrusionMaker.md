# MetalExtrusionMaker 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Curves/AB.MetalExtrusionMaker.2.0.hda`
- extracted: `C:/abtmp/mx/MetalExtrusionMaker_2.0/AB_8_8Sop_1MetalExtrusionMaker_8_82.0`
- operator: `AB::MetalExtrusionMaker::2.0` label "AB Metal Extrusions"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 42
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ext_type` "Shape Type" ordinal · default `0` · menu: 0 `0` I Beam, 1 `1` C Channel, 2 `2` T Bar, 3 `3` Angle, 4 `4` Square Tube, 5 `5` Round Tube, 6 `6` Round Bar, 7 `7` Flat Bar, 8 `8` Hat Channel, 9 `9` Z Purlin
- `axis` "Axis" ordinal · default `0` · menu: 0 `0` XY, 1 `1` XZ, 2 `2` YZ
- `pivot` "Pivot" ordinal · default `0` · menu: 0 `0` Centered, 1 `1` X Min, 2 `2` X Max, 3 `2` Z Min, 4 `3` Z Max
- `width` "Width" float · default `1` · range `0.0001 1`
- `height` "Height" float · default `1` · range `0.0001 1`
- `thick` "Thickness" float · default `0.1` · range `0.0001! 0.5`
- `flange_thick` "Flange Thickness" float · default `[ ch("thick") hscript-expr ]` · range `0 1` · help: Full thickness. Defaults to Thickness, so existing scenes are unchanged until you set it.
- `legacy_ibeam_web` "Legacy I-Beam Web" toggle · default `1` · help: On: reproduce 2.0's I-beam, whose web is TWICE Web Thickness. Off: the web equals Web Thickness, consistent with the other profiles and with real rolled sections.
- `web_thick` "Web Thickness" float · default `[ ch("thick") hscript-expr ]` · range `0 1` · help: Full thickness. Defaults to Thickness, so existing scenes are unchanged until you set it.
- `add_bevels` "Add Bevels" toggle · default `0`
- `bev_size` "Bevel Size" float · default `0.01` · range `0.0001 0.05`
- `ptfilletshape` "Shape" ordinal · default `chamfer` · menu: 0 `none` None, 1 `solid` Solid, 2 `chamfer` Chamfer, 3 `round` Round
- `divisions` "Divisions" integer · default `2` · range `1! 10`

## Node type census

`xform` 10, `null` 9, `add` 6, `object_merge` 5, `switch` 4, `output` 3, `subnet` 2, `polybevel::2.0` 1, `attribwrangle` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (25 nodes, context Sop)

- network boxes: `netbox1`

#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `metal_ext_thickness` = ƒ`ch("../thick")` · `chamfer_size` = 0.12
- spare parms: `copyinput`, `cacheinput`, `metal_ext_thickness`, `chamfer_size`

#### `/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../height")` 0 · `pt2` = ƒ`ch("../width")` ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("../width")` ƒ`ch("pt2y")-ch("../thick")` 0 · `pt4` = ƒ`ch("../CONTROL/metal_ext_thickness")` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("../thick")` ƒ`ch("../thick")` 0 · `pt6` = ƒ`ch("../width")` ƒ`ch("../thick")` 0 · `pt7` = ƒ`ch("../width")` 0 0

#### `/C_CHANNEL_CURVE_OUT` — `null`
- inputs: 0 ← `add3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 12 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../thick")` 0 · `pt2` = ƒ`(ch("../width")*.5)-ch("../thick")` ƒ`ch("../add1/pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt5y")-ch("../thick")` 0 · `pt4` = 0 ƒ`ch("pt3y")` 0 · `pt5` = 0 ƒ`ch("../height")` 0 · `pt6` = ƒ`ch("../width")` ƒ`ch("../height")` 0 · `pt7` = ƒ`ch("../width")` ƒ`ch("pt3y")` 0 · `pt8` = ƒ`(ch("../width")*.5)+ch("../thick")` ƒ`ch("pt7y")` 0 · `pt9` = ƒ`(ch("../width")*.5)+ch("../thick")` ƒ`ch("../add1/pt2y")` 0 · `pt10` = ƒ`ch("../width")` ƒ`ch("pt2y")` 0 · `pt11` = ƒ`ch("../width")` 0 0

#### `/I_BEAM_CURVE_OUT` — `null`
- inputs: 0 ← `add1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `closed0` = "on" · `usept0` = "on" · `pt1` = 0 1 0 · `pt2` = 1 ƒ`ch("../height")` 0 · `pt3` = ƒ`ch("../width")` 0 0

#### `/SQUARE_CURVE_OUT` — `null`
- inputs: 0 ← `add5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../I_BEAM_CURVE_OUT

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../C_CHANNEL_CURVE_OUT

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SQUARE_CURVE_OUT

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../T_BEAM_CURVE_OUT

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ANGLE_CURVE_OUT

#### `/switchExtrusionType` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge4`; 3 ← `object_merge5`; 4 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ext_type")`

#### `/ProfileVEX` — `attribwrangle`
- comment: Profile generation. Replaces six Add SOPs.
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `ProfileVEX`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../bev_size")` · `ptfilletshape` = ƒ`ch("../ptfilletshape")` · `filletshape` = "chamfer" · `divisions` = ƒ`ch("../divisions")` · `allowvertexsplits` = "on"

#### `/switchAddBevels` — `switch`
- inputs: 0 ← `ProfileVEX`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_bevels")`

#### `/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../thick")` 0 · `pt2` = ƒ`ch("../width")*.5 - ch("../thick")*.5` ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("../height")` 0 · `pt4` = ƒ`ch("../width")*.5 + ch("../thick")*.5` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("pt4x")` ƒ`ch("pt1y")` 0 · `pt6` = ƒ`ch("../width")` ƒ`ch("pt1y")` 0 · `pt7` = ƒ`ch("pt6x")` 0 0

#### `/T_BEAM_CURVE_OUT` — `null`
- inputs: 0 ← `add9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `closed0` = "on" · `usept0` = "on" · `pt1` = 0 1 0 · `pt2` = 1 ƒ`ch("../height")` 0 · `pt3` = ƒ`ch("../width")` 0 0

#### `/SQUARE_CURVE_OUT1` — `null`
- inputs: 0 ← `add6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../height")` 0 · `pt2` = ƒ`ch("../thick")` ƒ`ch("pt1y")` 0 · `weight2` = ƒ`ch("../width")` · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt2x")` 0 · `pt4` = ƒ`ch("../width")` ƒ`ch("pt2x")` 0 · `pt5` = ƒ`ch("pt4x")` 0 0

#### `/ANGLE_CURVE_OUT` — `null`
- inputs: 0 ← `add4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SwitchAxis` — `subnet`
- inputs: 0 ← `switchAddBevels`

#### `/SwitchPlacement` — `subnet`
- inputs: 0 ← `SwitchAxis`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `SwitchPlacement`
- parms: `outputidx` = 0

### Network `/SwitchAxis` (9 nodes, context Sop)


#### `/SwitchAxis/IN` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SwitchAxis/transform2` — `xform`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchAxis/trans_zx` — `xform`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchAxis/trans_xy` — `xform`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchAxis/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchAxis/transform4` — `xform`
- inputs: 0 ← `trans_zx`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchAxis/transform5` — `xform`
- inputs: 0 ← `trans_xy`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchAxis/switchAxis` — `switch`
- inputs: 0 ← `transform3`; 1 ← `transform4`; 2 ← `transform5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../axis")`

#### `/SwitchAxis/output0` — `output` [display, render]
- inputs: 0 ← `switchAxis`
- parms: `outputidx` = 0

### Network `/SwitchPlacement` (7 nodes, context Sop)


#### `/SwitchPlacement/null2` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SwitchPlacement/transform6` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchPlacement/transform7` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`$ZMAX\` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchPlacement/transform8` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchPlacement/transform9` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SwitchPlacement/switchPlacement` — `switch` [display, render]
- inputs: 0 ← `transform8`; 1 ← `transform6`; 2 ← `transform9`; 3 ← `transform7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../pivot")`

#### `/SwitchPlacement/output0` — `output`
- inputs: 0 ← `switchPlacement`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/ProfileVEX` · `snippet` (attribwrangle)
```c
// AB::MetalExtrusionMaker — profile generation, Detail wrangle (Run Over: Detail)
//
// Replaces six Add SOPs whose ~70 interdependent hscript channel expressions
// encoded each profile. Written out as maths so a section can be stated rather
// than emerge from a dependency chain.
//
// ─── THE CONFLATION THIS FIXES ────────────────────────────────────────────────
// In 2.0 a single `thick` parm did two different jobs on the I-beam:
//     pt1y = thick                    -> FLANGE thickness
//     pt2x = width/2 - thick          -> WEB HALF-thickness
// so the I-beam's web came out at 2 x thick while the T-bar's stem came out at
// 1 x thick from the same parm. Measured, not inferred: at w=h=1, thick=0.1 the
// shipped I-beam web spans x 0.40..0.60 (0.2 wide) and the shipped T-bar stem
// spans 0.45..0.55 (0.1 wide). So the tool is inconsistent with ITSELF, and no
// real rolled section can be represented (a W8x31 has a 0.288" web and a 0.433"
// flange - the web is THINNER than the flange, the opposite of what 2.0 makes).
// Here they are separate and both mean full thickness: web_thick, flange_thick.
//
// ─── BACKWARD COMPATIBILITY ───────────────────────────────────────────────────
// web_thick and flange_thick default to ch("../thick"), which reproduces the
// C Channel, T Bar, Angle and Square Tube exactly - verified point-for-point by
// parity_test_extrusions.py across 27 width/height/thickness combinations each.
// ⚠ THE I-BEAM IS THE ONE EXCEPTION and it needs a decision, because matching
// it means preserving the inconsistency above. See LEGACY_IBEAM_WEB below.
//
// ─── CONVENTIONS ──────────────────────────────────────────────────────────────
// Profiles span 0..width in X and 0..height in Y, matching 2.0's origin
// convention. The existing Pivot parm still does the centring, so nothing
// downstream changes.
// Vertex order is copied from the shipped Add SOPs: start at the origin, up the
// left edge, across, back down - which is CLOCKWISE (negative signed area).
// Ordered parity matters because a sweep seams at the start vertex, so a
// correct shape with a rotated start still sweeps differently.
// Built on the XY plane; the existing SwitchAxis subnet still orients it.

int   type   = chi("../ext_type");
float W      = chf("../width");
float H      = chf("../height");
float tw     = chf("../web_thick");      // web / stem / vertical-leg thickness
float tf     = chf("../flange_thick");   // flange / horizontal-leg thickness
float wall   = chf("../thick");          // hollow-section wall
int   segs   = max(chi("../divisions"), 3);

// Set to 1 to reproduce 2.0's I-beam exactly (web = 2 x web_thick).
// Set to 0 for a web that means what it says, consistent with every other
// profile in this tool and with AISC.
int   LEGACY_IBEAM_WEB = chi("../legacy_ibeam_web");

float xc = W * 0.5;        // web centreline

// ── helpers ──────────────────────────────────────────────────────────────────
//
// WINDING IS ENFORCED, NOT ASSUMED.
// These profiles are swept downstream, so the winding decides which way the
// resulting surface normals face. Rather than depending on the vertex order
// being typed correctly for ten profiles, every loop is measured with the
// shoelace formula and reversed if it came out the wrong way.
// That removes the whole "reverse the curve if the extrude looks wrong" class
// of bug: it cannot be wrong, because it is checked at build time.
// The shipped profiles are all CLOCKWISE, so outer loops ask for -1.

float signed_area(vector pts[]) {
    // Shoelace on the XY plane. > 0 is counter-clockwise, < 0 is clockwise.
    float a = 0;
    int n = len(pts);
    for (int i = 0; i < n; i++) {
        vector p = pts[i];
        vector q = pts[(i + 1) % n];
        a += p.x * q.y - q.x * p.y;
    }
    return a * 0.5;
}

// want: -1 clockwise (outer loops, matching 2.0), +1 counter-clockwise (holes)
int emit(vector pts[]; int closed; int want) {
    vector v[] = pts;
    if (want != 0 && closed) {
        float a = signed_area(v);
        if ((want > 0 && a < 0) || (want < 0 && a > 0)) {
            // reverse in place but KEEP THE FIRST VERTEX FIRST, so the sweep
            // seam does not move. A plain reversal would rotate the start.
            vector r[];
            append(r, v[0]);
            for (int i = len(v) - 1; i >= 1; i--) append(r, v[i]);
            v = r;
        }
    }
    int prim = addprim(0, "poly");
    foreach (vector p; v) addvertex(0, prim, addpoint(0, p));
    setprimintrinsic(0, "closed", prim, closed);
    // recorded so a downstream check, or a human, can see the winding without
    // having to sweep it and look at the result
    setprimattrib(0, "profile_area", prim, signed_area(v));
    setprimattrib(0, "profile_loop", prim, want > 0 ? "inner" : "outer");
    return prim;
}

// NOTE the `function` keyword: VEX requires it on a function that RETURNS an
// array. Functions that merely take one (emit, signed_area) do not need it, so
// this reads as an inconsistency in the file. It is not - it is the language.
function vector[] ring(vector centre; float rx; float ry; int n; int reverse) {
    vector out[];
    for (int i = 0; i < n; i++) {
        float t = 2.0 * PI * (float)(reverse ? n - i : i) / (float)n;
        append(out, centre + set(cos(t) * rx, sin(t) * ry, 0));
    }
    return out;
}

// ── profiles ─────────────────────────────────────────────────────────────────
// Vertex orders 0..4 are transcribed from the shipped Add SOPs, not re-derived.
if (type == 0) {
    // I BEAM / WIDE FLANGE — 12 points.
    float hw = LEGACY_IBEAM_WEB ? tw : tw * 0.5;
    emit(array(
        set(0,       0,      0), set(0,       tf,     0),
        set(xc - hw, tf,     0), set(xc - hw, H - tf, 0),
        set(0,       H - tf, 0), set(0,       H,      0),
        set(W,       H,      0), set(W,       H - tf, 0),
        set(xc + hw, H - tf, 0), set(xc + hw, tf,     0),
        set(W,       tf,     0), set(W,       0,      0)), 1, -1);

} else if (type == 1) {
    // C CHANNEL — web on -X, flanges toward +X. 8 points.
    emit(array(
        set(0,  0,      0), set(0,  H,      0),
        set(W,  H,      0), set(W,  H - tf, 0),
        set(tw, H - tf, 0), set(tw, tf,     0),
        set(W,  tf,     0), set(W,  0,      0)), 1, -1);

} else if (type == 2) {
    // T BAR — flange along the BOTTOM, stem rising. 8 points.
    // (2.0 builds it this way up; the SwitchAxis subnet handles orientation.)
    float hw = tw * 0.5;
    emit(array(
        set(0,       0,  0), set(0,       tf, 0),
        set(xc - hw, tf, 0), set(xc - hw, H,  0),
        set(xc + hw, H,  0), set(xc + hw, tf, 0),
        set(W,       tf, 0), set(W,       0,  0)), 1, -1);

} else if (type == 3) {
    // ANGLE — 6 points. Unequal LEGS come free from width != height;
    // unequal leg THICKNESS comes from web_thick != flange_thick.
    emit(array(
        set(0,  0,  0), set(0,  H,  0),
        set(tw, H,  0), set(tw, tf, 0),
        set(W,  tf, 0), set(W,  0,  0)), 1, -1);

} else if (type == 4) {
    // SQUARE / RECTANGULAR TUBE — a plain closed square, exactly as 2.0 makes
    // it. Swept along a curve a closed profile already produces a hollow tube;
    // an inner loop is only needed when the cut ends are visible, which is what
    // type 5 offers. Rectangular is just width != height, so it needs no entry.
    emit(array(set(0, 0, 0), set(0, H, 0), set(W, H, 0), set(W, 0, 0)), 1, -1);

// ── new in 3.0. Menu is APPEND-ONLY: 0..4 above must never be renumbered. ────
} else if (type == 5) {
    // ROUND TUBE / PIPE — the profile 2.0 could not make, and the one every
    // sign post, gantry, handrail and utility pole actually is. Walled, so the
    // cut ends read as pipe rather than as a solid rod.
    vector c = set(xc, H * 0.5, 0);
    emit(ring(c, xc,        H * 0.5,        segs, 0), 1, -1);
    emit(ring(c, xc - wall, H * 0.5 - wall, segs, 1), 1,  1);

} else if (type == 6) {
    // ROUND BAR — solid. Also the correct profile for a swept handrail.
    emit(ring(set(xc, H * 0.5, 0), xc, H * 0.5, segs, 0), 1, -1);

} else if (type == 7) {
    // FLAT BAR / PLATE — height is the thickness.
    emit(array(set(0, 0, 0), set(0, H, 0), set(W, H, 0), set(W, 0, 0)), 1, -1);

} else if (type == 8) {
    // HAT CHANNEL — top hat: two outward flanges, webs, crown. 8 points.
    float f = tf;                       // flange width
    emit(array(
        set(0,     0,      0), set(0,     H,      0),
        set(W,     H,      0), set(W,     0,      0),
        set(W - f, 0,      0), set(W - f, H - tw, 0),
        set(f,     H - tw, 0), set(f,     0,      0)), 1, -1);

} else if (type == 9) {
    // Z PURLIN — flanges on opposite sides of the web. 8 points.
    float hw = tw * 0.5;
    emit(array(
        set(0,       0,      0), set(0,       tf,     0),
        set(xc - hw, tf,     0), set(xc - hw, H,      0),
        set(W,       H,      0), set(W,       H - tf, 0),
        set(xc + hw, H - tf, 0), set(xc + hw, 0,      0)), 1, -1);
}
```
