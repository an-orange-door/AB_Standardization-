# Study: AB::PipesAndEnds::1.0

Source `Sops/Parts/AB.PipesAndEnds.1.0.hda`, 214 nodes, nests `AB::HardwareMaker::2.0` x1. Nested by
`RooftopMechanicals /CreatePipes/PipesAndEnds1` (`main_rad = point("../foreach_begin2", 0, "Size", 0)`).
Description `networks/PipesAndEnds.md`; check `networks/PipesAndEnds.check.md`: FAIL 5 (all live),
REVIEW 27 (live 20), INFO 14.

## 1. What it makes
A hose/pipe swept along **an input curve** (or a 10 m default line), radius `main_rad` 0.3, with a
connector copied onto both ends; three connector styles (`end_style`: `CreateEnd_01` flared collar,
`CreateEnd_02` collar with ribbed band, `CreateEnd_03` flanged end with bolts from HardwareMaker).
Structure: root `INPUT_1` → `switch4` → `CURVE_IN`; `CreateEndGeo` (end variants → `END_01..03` →
switch → `END_OUT_MAIN`, plus the shared section `CIRCLE_MAIN`); `Assembly` (sweep + ends) → `output0`.

## 2. Interface
Four parms: `UVLayoutOn`, `main_rad`, `end_style` (an **integer 0-10, not a menu**; only 0-2 exist),
`base_add` (pushes end geometry along Z, `CreateEnd_03 ... t z = -$CEZ+ch("../../../base_add")`). No
material/colour/name toggles. snake_case beside one Pascal toggle.

## 3. Order of construction
Input: `switch4.input = npoints("../INPUT_1/") == 0` - **use the input curve if one is wired, else a
default `line1` (10 m along X)** → NURBS → `CURVE_IN`. Assembly: `object_merge3` (`../../CURVE_IN`) →
`uvtexture1` (arc-length) → `uvtransform1` (normalise) → `resample1` (bypassed) → `CURVE_OUT` →
`end_pt`/`end_pts` (`grouprange` - first/last points) → `polyframe1` → `@N = @N*-1` on `end_pt` (flip
the last end) → `copytopoints1` of `END_OUT_MAIN` onto the ends. Hose: `refine1` → `sweep2` (`sweep::2.0`,
`surfaceshape input`) with `CIRCLE_MAIN` (`circle2`, `scale = main_rad`, NURBS) unrolled by `ends1` →
`reverse` → `convert1` → `normal1` → `Hose` group → merge with ends → `normal2` → optional `uvlayout1`
→ `attribdelete3 dtldel *` → `material1` (empty path).
Ends (all read `../../CIRCLE_MAIN`, so they follow `main_rad`): `CreateEnd_01` = A2 stack (scale 1.32,
push 0.1, scale 1.19, push 1) skinned → `convert2` (channel-references `../../../Assembly/convert1`) →
bevel on angle group (`group2`, min 81°) → `HoseEnd`. `CreateEnd_02` adds a band of copies along a
centroid line (`add1` from `centroid("../st_01")` to `centroid("../st_02")`) and booleans. `CreateEnd_03`
carves a bolt circle (`BOLT_CURVE_OUT`) and copies `HardwareMaker2` (`FinalScale 0.24`) onto it, with
dissolves/bevels on literal edge lists.

## 4. Hard-surface technique
A1 (curve + swept section, `sweep::2.0`) and A2 section stacks for the ends, with every end section
derived from the one `CIRCLE_MAIN` null - **one section drives hose and connectors** (B1-style coupling
by geometry, not by parm). NURBS-then-convert with `convert_MASTER`-style referencing to the Assembly's
converter (Handrail idiom). Bevels on angle groups (End_01/02) vs literal lists (End_03).

## 5. How it stays procedural
Hose and ends 01/02 are procedural; End_03 is partly hand-picked.
- **H3 `CreateEnd_03/dissolve1`, `polybevel1`, `polybevel2`, `group1` (literal edge lists) - real**;
  they bind to the boolean/skin output of a fixed-resolution circle (12 div).
- **H1 `Assembly/uvtransform1` .gdelta** - checker false positive (1 empty delta file, expression parms;
  see Handrail).
- **R1** End_01/02 scale ratios (1.32, 1.19, 1.21, 1.3, 0.56) - acceptable B7 ratios of `main_rad`;
  absolute pushes (`tz 0.1`, `tz 1`, `tz 2`) and End_03 dragged pushes (`-0.12468705512583256`,
  `0.0077411483973264666`) - real: collar length does not follow `main_rad`.
- **R7 `CreateEnd_03/delete1` `1`** - acceptable (carve output).
- Dead: `Assembly/object_merge_curve_in` → `../../../../curve1` reaches **outside the HDA** (a dev-scene
  curve) behind `switch1 input 0` - harmless but should be removed; `switch2`/`switch3` constant 0 hide a
  `pscale`/`creaseweight` attribute branch and a Cd-by-UV VOP; root `CreateEndGeo/transform1..6` stack and
  `tube1`, `circle4` unwired (dead scratch).

## 6. Output contract
No `s@name` of its own. Groups **`Hose`** (sweep) and **`HoseEnd`** (each end variant) survive to output;
End_03's bolts carry HardwareMaker's `s@name` `HW_Bolt`/`HW_Nut`/`HW_Washer` through (nothing overwrites
`name`). `uv` (arc-length on the hose, unwrap on ends), vertex N, all detail attribs deleted, empty
`shop_materialpath` (`material1` with no path).

## 7. Idioms
**Input-or-default curve** (`switch input = npoints(input)==0`) - candidate new C-pattern for curve-driven
tools · **one section null (`CIRCLE_MAIN`) feeds sweep and all end variants** · **end attach =
`grouprange` first/last + `polyframe` + flip N on the last** (B4 for curve ends) · **referenced
converter** (`convert2..6` channel-reference `Assembly/convert1`) · style subnets → `END_0n` → switch (C2).

## 8. Weak spots
- `end_style` integer instead of a menu (values 3-10 select nothing).
- End_03 literal edge lists; absolute collar lengths; dead dev reference to `curve1`.
- No zones for hose vs connector (groups only).

## 9. Cross-tool contract
(a) Nested `AB::HardwareMaker::2.0` (`CreateEndGeo/CreateEnd_03/HardwareMaker2`): `FinalScale = 0.24`.
(b) Consumes: input 0 curve (any); node paths `../../CURVE_IN`, `../../CreateEndGeo/END_OUT_MAIN`,
`../../CreateEndGeo/CIRCLE_MAIN`, `../BOLT_CURVE_OUT`, `../../../Assembly/convert1/*`; groups `end_pt`,
`end_pts`, `extrudeFront*`, `extrudeSide*`, `group2`. (c) Emits groups `Hose`, `HoseEnd` - **consumed by
RooftopMechanicals** (`delete` keep `Hose` / keep `HoseEnd`); passes `HW_Bolt`, `HW_Nut`, `HW_Washer`
(RooftopMechanicals also splits on `@name=HW_Bolt @name=HW_Nut @name=HW_Washer`); `uv`, `N`.

## 10. Lessons for a new tool in Jordan's style
- Curve-driven parts should take an input curve with a sensible default when unwired.
- Publish the cross-section once as a null and derive every end fitting from it.
- Expose variant choice as a menu, not an open integer.
- Treat output group names (`Hose`, `HoseEnd`) as API - a consumer already depends on them.
