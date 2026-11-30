# Study: AB::FancyCurves::2.0 (moulding / trim profile component)

Source `Sops/Curves/AB.FancyCurves.2.0.hda` (283 nodes). Description `networks/FancyCurves.md`; check
`networks/FancyCurves.check.md` (4 FAIL, 3 live; 20 REVIEW). Pass 2, group D, 2026-11-30. Nested by
4 extracted tools, 7 instances: ArchGenerator ×1, DomeGenerator ×2, DoorGenerator ×1, DowntownBuilding ×3
(memory says "about 8 tools"; only these 4 are in the extracted set).

## 1. What it makes
A 2D moulding cross-section (curve, no surface) for consumers to sweep — the trim analogue of
MetalExtrusionMaker (A7 component). `CurveStyle` menu (ordinal): 0 Molding · 1 Column · 2 Crown ·
3 Cornice · 4 Base · 5 Mid Flr Trim, each a part subnet → `*Out` null → root `object_merge` → `switch1`
(C1 + C2). Sub-menus: `MoldingStyle` (Style 01/02), `colStyle` (Column 01/02), `baseStyle2` (Base 01/02).
Values are unit-free numbers sized for metres (cornice parms 0.2–1, mid-floor trim 0.5 × 0.2) — no
real-world standard is cited (the WM moulding chart is Jordan's stated target, memory `ab-fancycurves-moulding`).

## 2. Construction, per style
- **Cornice** `/cornice/cornice_01_create` — **A4 point chain**: `add2` (8 pts) and `add3` (5 pts) where every
  coordinate chains off the previous (`pt3 = ch("pt2x")+ch("../../../MiddleFaceDepth")`), the curved face is
  a 2-point `adad3` → `resample1` (3 segs) → two points nudged by `MainCurveAjust1/2` → NURBS order 4
  (`convert2`) → `resample2`; all merged, `join1`, `uvtexture1` (`saverage`), `fuse1`, `transform8 tx=-$XMIN`.
  Optional bevel: `BevPts1`/`BevPts2` pick corner points by literal number on the Add SOPs, then
  **the selection is carried across the join/resample by proxy geometry**: `delete1` keeps those points →
  `copytopoints1` puts a 0.01-radius `sphere1` on each → `BevelPointsFn` regroups the final curve by
  bounding object → `polybevel1` (`offset`/`filletshape`/`divisions`) → `switch_AddBevels` (C3, D2).
- **Molding Style 01** `/CreateDoorTrim/MoldingStyle_01` — circles (`circle1/2/5`, scale+divs parms) chained
  end-to-end: `copy1` repeats `CIRC1` `ncy` times offset by `-bbox(CIRC1, D_XSIZE)` (B1), first/last points
  found with `grouprange` (start/end, `invert1`, `selecttotal1 1`), segments `copytopoints` onto those ends,
  `join`, `mirror2` (A6), `ends1 closesharp`, `groupdelete *`, arclen UVs normalised `1/$SIZEX`.
- **Molding Style 02** — quarter arc (`RaduisSize`) carved at 0.5 (B3) plus an Add-SOP step profile read
  through a local `CONTROL` null (C6) that re-exports `DoorReturnSizr`/`FirstReturnSize`/`SecondReturnSize`;
  mirrored by `transform15 rx 180` + `join3`; the origin point is removed by a tiny `sphere1` (scale 0.001) used
  as a bounding object (`group4` → `delete5`) — same proxy-geometry idiom.
- **Column** `/CreateColumnCurves` — three variants (`_01` fluted rings from circles + bounding-sphere deletes
  + `piece_%d` groups by VEX, `_02` and `_03` scroll/volute curves from a half circle + Add legs, 4× `copyxform
  rz 90`). Normalised to unit size (`s = 1/$SIZEX ...`) then `scale5/scale6` (A3 normalise → fit).
- **Crown** `/crown/crown_create_01` — three hand-typed Curve SOPs + an Edit SOP. No parameters.
- **Base 01** — Add SOP profile chained off itself from literal seeds (`pt0 = 0 0 0.2`, `pt1y 0.5`,
  `+.25`, `+.05`) plus `ncy2` stacked arcs (`copy1 t = bbox(ARC_OUT1, D_YSIZE)`, B2). **Base 02** — one typed
  Curve SOP, literal point bevel `bevPt1 = "2 6"`, `polybevel1 0.05 round 6`, `scale 0.4`.
- **Mid Floor Trim** `/subnet1/add1` — a closed 8-point Add SOP fully driven by `TrimHeight/TrimDepth/TrimEdge`.
  The cleanest style in the tool.
- Root tail: `switch2` by `planeSet` (identity / `rx -90` / `ry 90`) → `switch3` by `ctrWorlTog`
  (`t = -$CEX -$CEY -$CEZ`, B6). Same orient + anchor shape as MetalExtrusion's `SwitchAxis`.

## 3. Placement, proportions, randomness
No randomness. Cornice, Molding 01 and Mid Floor Trim are fully parm-driven (point chains + bbox stepping).
Column and Base are **normalise-then-scale** — the silhouette is fixed and only the overall size moves.
Molding 02 mixes parms with literal steps (`+.02`, `*2`). Crown is fixed. Absolute and proportional
constants sit side by side (B7 inconsistency): `transform13 ry = -38.07…` (a value dragged in the viewport,
inferred from its precision), `add2 pt2x = -0.1`, `pt5z -.05`.

## 4. Procedural? (checker FAIL / REVIEW judged)
- **H1 `/crown/crown_create_01/edit1` — real, live.** Edit SOP with a 194-byte `.gdelta` moving point 3 of
  `curve2` by (-0.00136, -0.00407); with the three typed Curve SOPs (R2) the crown is a hand-drawn shape. Only
  reached when `CurveStyle = 2`; no consumer in the extracted set selects Crown.
- **H3 `/cornice/cornice_01_create/BevPts1` "2 3 4 5 6" — acceptable.** Indices into a fixed-count Add SOP;
  topology cannot change. Same for R7 `BevPts2 "1 2"`, `transform11/12 group 1/2`, `bevPt1 "2 6"`,
  `copytopoints1 targetgroup 2/5`.
- **H3 `dissolve1 "p17-18 p35-36 p53-54"` — real but dead** (see column bug below); depends on `circle2 divs 270`.
- **Live bug — `colStyle` does nothing.** `/CreateColumnCurves` has no output node; its display flag sits on
  `CreateColumnCurve_03`, so `switch3`/`OUT` are bypassed and Column always returns `_03` (which reads no
  parm: `divs 12` typed). The checker's dead-branch marking of `_01`/`_02` is what exposes it. `divs4..7`,
  `scale5/6`, `length` are therefore dead too.
- **Malformed expression** `/cornice/cornice_01_create/transform12 t[0] = ch("../../../MainCurveAjust2")0000000000000001`
  — a float literal pasted after the call (inferred: an old `0.15000000000000001` partly overwritten). Effect
  not verifiable offline.
- R2 on the Add/Curve SOPs of Base/Crown and Molding 01 `add2` — real (literal profile steps).

## 5. Interface
53 parms, flat top block then folders per style (Column, Cornice, Base, Mid Floor Trim); Molding parms are
top-level gated by `hidewhen MoldingStyle`. There is **no Crown folder** (zero controls) and folder
`Set_02` (Base 02) is empty. `arc_div` default 5 sits below its locked minimum `6!`. Names: typos `RaduisSize`,
`DoorReturnSizr`, `MainCurveAjust1/2`; ten division parms (`divs`, `divs2..8`, `divisions`, `arc_div`), six
anonymous scales; mixed casing (`planeSet`, `ctrWorlTog`, `ncy`). Dead: `colStyle`, `divs4`–`divs7`, `scale5`,
`scale6`, `length` (all inside Column).

## 6. Cross-tool contract
- **Inputs:** none read (four `Sub-Network Input` labels, nothing wired to `(0)`).
- **Output:** curve primitives in the plane chosen by `planeSet` (default 1 = XZ via `transform1 rx -90`).
  Polygons after `convert` back to poly in most styles; Crown returns **three unjoined open polylines**
  (`merge1`, no join); Molding 01 is closed (`ends1 closesharp`), Mid Floor Trim closed (`closedall on`).
- **Attributes / groups emitted:** point `uv` (Cornice `uvtexture1`, Molding 01 `uvtexture1`); Cornice keeps point
  groups `BevPts1`, `BevPts2` and (when bevelled) `BevelPointsFn`; Column `_01` would emit prim groups
  `col_curve_outside`, `col_curve_inside`; Molding 01 deletes all groups. **No `s@name`, no materials.**
- **How consumers drive it:** ArchGenerator `/FancyCurves2` (Molding 01, `planeSet 0`, `ncy/center_main_width/
  return_len` channel-linked); DomeGenerator `CurveStyle 1` (`divs5 100`, `scale6 2` — both dead parms, so
  those overrides do nothing) and `CurveStyle 3`; DoorGenerator `MoldingStyle 1`; DowntownBuilding Cornice ×2
  (`LowerFaceDepth = ch(".../BldCornerDepth")+.1`) and Mid Floor Trim. Every consumer re-orients/scales the result
  itself (Arch `transform1 ry 180, scale 0.614`).

## 7. Lessons for building a new tool in Jordan's style
1. The point-chain Add SOP (Cornice, Mid Floor Trim) is his natural profile language; make every step a parm and
   never seed it with a literal (Base 01 shows what happens).
2. To keep a point selection alive through join/resample/convert, he tags it with tiny proxy spheres and
   regroups by bounding object — robust, no indices. Candidate pattern (see summary).
3. A style subnet must end in an `output0` — a display flag is not a contract (the Column bug).
4. Expose a folder per style even when it is small; a style with no controls (Crown) is a hand model.
5. Consumers override parms that are dead (`divs5`, `scale6`): a parm interface without a reachability check
   misleads every nesting tool.
