# Study: AB::IndustrialBuildings::2.1

Source `Sops/Buildings/AB.IndustrialBuildings.2.1.hda`, label "AB Industrial Buildings " (trailing space). 449
nodes. Nested: `AB::WindowGenerator::3.1` x3 only. Description `networks/IndustrialBuildings.md`; check
`networks/IndustrialBuildings.check.md`: FAIL 0, REVIEW 21, INFO 10. Pass 3, 2026-11-30; offline read, not cooked.

## 1. What it builds; architecture
Industrial sheds from a section profile, four styles by `BuildingStyle` → root `switch3` (C2): **Clearstory** (stepped
monitor-roof shed), **Peaked** (gable shed), **Loft** (stacked box floors), **Warehouse** (a plain box). Defaults:
width 20, depth 40, `wall_height` 4, peak 12 m, 10 depth divisions. Each style has resolution tiers by `MainRes`
(Low/Med/High) — the tier, not a style option, decides whether windows and roof detail exist.
Root: `CreateClearStory` → `ClearStory_OUT`, `CreatePeaked` → `PEAK_OUT`, `CreateLoft` → `LOFT_OUT`, `CreateWarehouse`
→ `WAREHOUSE_OUT` → `switch3` → `transform1` (centre X/Z, B6) → `normal1` → `OUT` → `output0`. Also at root, unwired:
four **hand-typed Curve SOP profiles** (`i_beam_curve`, `curve1` c-channel, `curve2` square, `curve3` chamfered square)
→ `switch1` (constant 0) → `xform4` — a parked steel-section library (C5), not used.
| stage | Clearstory | Peaked | Loft | Warehouse |
|---|---|---|---|---|
| footprint | none — section profile `ClearStoryBase/add1` (half profile, A4) → `mirror4` → `join` → `ends` | `create_peaked_base/subnet1/add_create_front_elevation_shape` (6 pts) | `box1` (W x `wall_height` x D) | `box1` |
| massing | profile `skin`ned to a copy at `building_depth` (`transform2`), `convert5 divv = build_depth_modules − 1` | same | `copy1 ncy = loft_floor_num`, `t = bbox(WALLS_OUT).ysize` | box only |
| zones | `partition` by `color_r_g_b` (G) → `front_back_walls_cu`, `lower_walls_cu`, `upper_walls_cu1`, `roof_cu` | same idea | `roof_plane`, `floor_plane`, `LF_roof`, `LF_ground` | none |
| openings | `ClearStory_MR/lower_window_wall`, `upper_window_wall` | **none** | `CreateLoft/MR` | none |
| windows | `ClearStory_HR/CreateLowerWindows|CreateUpperWindows` (WindowGenerator) | none | `MR/WindowGenerator1` | none |
| roof | `RoofMain` (thickness + overhang), `RoofLower`, `HR/UpperRoofDetails` (vents) | profile roof only | parapet inset/extrude | none |
| doors | **none in any style** | | | |

## 2. How each stage is constructed
**Section-profile massing (candidate J pattern "section skinned along depth").** `ClearStoryBase/add1` gives the half
section in XY: `pt1 (0, wall_height)`, `pt2 (W*.15, wall_height+1)`, `pt3 (W*.15, pt2y+4)`, `pt4 (W*.5,
center_peak_height2)`; `color2/3/4` paint points `0`, `2`, `4` red/green/blue (literal indices — R7) so the colours
mark wall/lower-roof/clerestory spans; `mirror` + `join` + `ends closesharp` → full section; `skin` with its copy at
`building_depth`; `convert5` divides the depth into `build_depth_modules` bays; `attribpromote Cd min` → `partition rule
color_`rint(@Cd.r*255)`_…`` → per-class subnets that name groups by role (`back_wall`, `front_wall` from `polyfill`
caps, `left_wall/right_wall` by normal, `lower_roof`, `left_wall_upper`, `right_wall_upper`, `roof`). UVs: walls
`uvunwrap strip` + `uvtransform s = (sy, 1/$SIZEY)`, roof tile 1, rest tile 2 (D4), optional `uvlayout`, lightmap UV
`uv1`, `uvquickshade`; colours by group; `material1 group1 "back_wall front_wall left_wall"` with **empty path**.
**Module division.** Module = one skin span: depth / `build_depth_modules` (a count, not a width; all equal; no
remainder). Width is never subdivided in Clearstory/Peaked; Loft front uses `box divrate 4`.
**Openings ("measure the first module, stamp it everywhere" — candidate J).** `lower_window_wall`: `delete3 group 0`
keeps the first side-wall span, `transform1` centres it and turns it `ry 90`, knives at `win_base_height`,
`win_base_height + win_height`, `±win_width*0.5` cut the window, `winWall1` → inset `−0.241` (typed) behind
`switch1 = add_inset_win` → `window_plane`/`wall` groups; then **all** side spans are `facet`ed, collapsed to centre
points (`primitive s 0`, B4) and this one template is copied onto them (`copytopoints1`). `upper_window_wall` is the
same with the same parms (its `switch1` is **typed 1**, ignoring `add_inset_win`). HR: `CreateLowerWindows`/
`CreateUpperWindows` take `window_plane`/`window_plane_upper`, measure the **first** plane (`delete2 group 0` →
`transform1 ry 90` → `WIN_BBOX`), and size one `WindowGenerator1` by `bbox("../WIN_BBOX", D_XSIZE|D_YSIZE)` (B11),
copied to every plane centre (for-each per point, but all windows share the first plane's size).
**Roof.** `RoofMain`: `roof` extruded `roof_thick`, then x1/x2 faces (normal ±X, spread 33°) and z1/z2 extruded
`roof_overhang`. `RoofLower`: `lower_roof` halves (knife at x 0) lifted `ty 0.1`, edges extruded by `RoofMain`
thickness (one with the fused literal, see 4). HR `UpperRoofDetails`: face `5` of the roof bound (`delete1 group 5`,
literal), scaled 0.8, `scatter npts 10 seed 0`, `attribrandomize pscale 1–4 seed 4082`, tubes copied and
`boolean subtract` from a 20 m-tall extrusion → `vents` (A20 counter: boolean as roof decoration).
HR `walls/knife1` cuts the front wall at **typed y 3**.
**Loft.** `box1` (W x `wall_height` x D, divrate 4 2 depth+1) → walls copied `loft_floor_num` times (B2) → roof plane
moved to the top (`bbox(WALLS_ALL_OUT)`) → `MR`: side faces scaled 0.6 (`primitive3`, the window = 60 % of the
module) → extruded `−0.475` → window planes; first one (`delete7 group 0`) sizes `WindowGenerator1`
(`RectangularWindowType "3"`, `WindowStyleSplitH "1"`, `WinFrameWidthRect 0.1228`); `hole1`; roof `polyextrude4 1` →
`polyextrude2 inset 0.444` → `polyextrude3 −0.5` (parapet, typed). `LR` = object merge of the base (no windows).
**Peaked.** 6-point gable section (`wall_height`, `center_peak_height`, `±W/2`) skinned along depth; partitioned to
`lower_walls_cu`, `roof_cu` (no Output node — returns its display `roof`, T2), `front_back_walls_cu`. `PEAK_OUT_MR`
and `PEAK_OUT_HR` both come from `subnet1` = object merge of `PEAK_OUT_LR`; `CreatePeaked/switch1` is **typed 0**.
**Warehouse.** `box1` + `transform3`; subnet has **no Output node** (T2, returns `transform3`).

## 3. Placement and proportions
Ratios of width: `.15` clerestory step, `.5` ridge, window 0.6 (Loft). Typed absolutes: clerestory rise `+1` and `+4`,
inset depths −0.241 / −0.475, parapet 0.444 / −0.5, lower-roof lift 0.1 / −0.155, vent extrusion 20, HR front-wall
knife 3, vent scale 0.8. Windows sized from the first module (measured, B11). Random only in HR roof vents (seeds 0 and
4082, typed). `MainRes` default `3` with a 3-entry menu (0–2) and 3-input switches (T5: out-of-range default).

## 4. Hand-edit / fragility findings
Checker REVIEW 21 judged:
- R7 literal indices: `ClearStoryBase/color2/3/4 group 0|2|4`, `polyfill1 0`, `subnet1/color1-3`, `polyfill1` —
  **acceptable while the Add-SOP profile is fixed** (point order is the design), but they lock the section to 9/6
  points; `lower|upper_window_wall/delete3 0`, `HR/Create*Windows/delete2 0`, `Loft/MR/delete7 0` — **real design
  limit** (one template module for all); `UpperRoofDetails/delete1 5` (bound face) — acceptable (Bound topology).
- R1 `UpperRoofDetails/transform1 scale 0.8` — minor typed. R2 four Curve SOP profiles — real hand-drawn data but
  **dead** (unwired). R9 ×2 `Loft/MR/WindowGenerator1 CasingDepth|CasingWidth = ch("../../../../../win_wall_open_z
  |win_casing_thick")` — **real (T4)**: five `../` from `/CreateLoft/MR/WindowGenerator1` climb two levels above the
  root (three reach it), so the Loft window depth/casing do not follow the parms (inferred: evaluate to 0).
- Checker "dead" on `HR/Create*Windows/delete2` — **false** (read by `bbox("../WIN_BBOX")`, known checker gap).
Traps by reading: **T1** `ClearStory_MR/RoofLower/polyextrude5 dist = ch("../../RoofMain/polyextrude3/dist")
0000000000000001`; **T2** `CreateWarehouse`, `CreatePeaked/subnet1`, `create_peaked_base/roof_cu` have no Output
node; **T5** `MainRes` default 3 vs 0–2; constant switches `CreatePeaked/switch1 0`, `upper_window_wall/switch1 1`,
root `switch1 0`.

## 5. Interface
Boilerplate (`MainRes`, `uv_layout`, `lightmaps_on`, `vis_uv`, `use_color` — all wired in Clearstory/Peaked bases),
building block, then per-style blocks gated by `hidewhen BuildingStyle`. snake_case naming (older).
- **Dead (0 readers):** `add_winsill`, `window_type`, `win_div_y`, `win_div_x`, `window_main_thick` and all eight
  "Upper Window Options" parms (`*2`), plus invisible `irregularity`, `cluster_lots`, `number_of_clusters`,
  `vertical_bias` (lot-subdivision parms copied from a layout tool). The upper row reuses the lower row's parms.
- Clearstory-only parms are hidden for other styles, but `win_*` sizes also drive Loft (shared names).
- Not controllable: doors (none exist), loading docks, roll-up doors, number of window rows, side vs end openings,
  roof material zones, Warehouse anything.

## 6. Limits of the design as built
- No footprint: buildings are a section extruded in Z; plan is always a rectangle, no L/T plans, no annexes.
- Openings only on the long sides; end walls blank except an HR knife; **no doors at all**, although
  DoorGenerator 4.0 has Industrial and RollUp families and the library's StairwayTops shows the door-in-opening pattern.
- One window size per row (first module), equal bays; no pilasters/columns expressed, no gutters/downpipes.
- Peaked and Warehouse are shells (no openings, no detail tiers); Loft LR is a bare box.
- **No `s@name` at all**: zones are groups (`back_wall`, `front_wall`, `left_wall`, `right_wall`, `lower_roof`,
  `roof`, `roof_upper`, `window_plane`, `wall`, `vents`, `IN_walls`, `IN_roof`, `LF_roof`, `LF_ground`). Only the
  WindowGenerator output carries names, so the shell is the measured **904 unnamed prims** (9 %) — inferred: every
  non-window prim.

## 7. Cross-tool contract
**(a) Nested:** `AB::WindowGenerator::3.1` x3, all locked: `CreateLoft/MR/WindowGenerator1` (`WindowWidth/Height =
bbox("../WIN_BBOX")`, `CasingDepth/Width` T4, `WinFrameWidthRect 0.1228`, `AddExtWindowTrim off`,
`RectangularWindowType "3"`, `WindowStyleSplitH "1"`); `ClearStory_HR/CreateLowerWindows/WindowGenerator1` (`CasingDepth
= win_wall_open_z`, `CasingWidth = win_casing_thick`, `RectangularWindowType "1"`, `WindowStyleSplitH "2"`, trim off);
`CreateUpperWindows/WindowGenerator1` (same, defaults otherwise). Current with the library (3.1).
**(b) Consumed by name:** no `@name=` anywhere. Groups: own (`color_0_255_0` etc. from partition, `window_plane`,
`window_plane_upper`, `windowPlane`, `winWall1`, `roof_plane`, `floor_plane`, `wallsSide`, `extrudeFront*`, `x1 x2 z1
z2` made locally — **not** GroupWalls). Nothing consumed from another tool.
**(c) Emitted:** groups listed in 6; WindowGenerator `s@name` zones (`WindowGlass`, `WindowFrame`, `WinCasement`,
`WindowPlane`, `WindowWall`, `Mullions`, trims…); `Cd`; `uv`, `uv1`. No `unreal_*`, no packing, one output.
**(d) Rename impact:** none inbound by name; WindowGenerator renames pass straight through to the output.

## 8. Lessons
1. Keep the section-profile + skin + colour-partition approach; it is the cleanest way to get monitor and gable sheds.
   Promote the profile to a parm-driven (or input) curve and drop the literal point indices.
2. Name zones (`Walls`, `Roof`, `Parapet`, `WindowGlass`…) at the partition step — this tool alone is the largest
   unnamed-prim source measured.
3. Add doors: industrial personnel doors and roll-up doors on end walls via DoorGenerator in an opening placeholder
   (StairwayTops pattern), plus loading docks.
4. Finish or remove Peaked MR/HR and Warehouse (currently shells), fix `MainRes` default, add Output nodes.
5. Fix the Loft T4 references; delete or wire the 16 dead window/lot parms.
