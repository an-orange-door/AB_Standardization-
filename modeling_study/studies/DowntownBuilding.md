# Study: AB::DowntownBuilding::3.6

Source `Sops/Buildings/AB.DowntownBuilding.3.6.hda`, label "AB Downtown Buildings". 1425 nodes (excl. locked nested
contents), 65 subnets. Nested: `AB::WindowsCreateCopies::2.0` ×8 (one **unlocked**), `AB::GroupWalls::2.0` ×4,
`AB::WindowGenerator::3.1` ×4, `AB::FancyCurves::2.0` ×3, `AB::DoorsCreateCopies::1.2` ×1,
`AB::BuildingLightGenerator::2.1` ×1 — all at the library's latest version. No extracted network nests
DowntownBuilding. Description `networks/DowntownBuilding.md`; check `networks/DowntownBuilding.check.md`: FAIL 0,
REVIEW 32 (live 30), INFO 96. Read offline; nothing cooked — wiring conclusions are marked *(inferred)* where a cook
would settle them.

**Authorship note.** The root window-instancing chain (`WindowPaneProto`, `CreateWindowPoints`,
`PromoteInstanceAttribs`, `pack1`) and `Classical/attribwrangle6`, `PackWindowData`, `PackAbandonedWindow`,
`CreateWallUV2` carry dated, explanatory comments ("Removed 2026-08-13", HoudiniEngine source line numbers): they
are 2026-08 campaign work built with an assistant *(inferred from comment style and dates)* and are excluded from
the grammar per its authorship rule. Everything else reads as Jordan's.

## 1. What it builds — top-level architecture
A downtown commercial block: a storefront ground floor (doors, shop windows, wall lights, cornice), `NumOfFloor`
identical mid floors (windows, a moulded trim line per floor), a top floor and a parapet band with cornice,
projecting corner piers with quoins, and a flat roof with parapet. Defaults: 54 × 64 m footprint, 5 m module,
GF 20 m, 6 mid floors × 5 m, top 8 m, parapet band 5 m.

Root (C2 + C8 + C11):
- **Footprint:** `CreateBldBase` (generated, by `BuildingShape`) or `BaseFromCurve` (input 0 curve); root
  `switch4 input = npoints("../INPUT_1") == 0` picks (C8) → `BuildingBaseOut`. Both subnets build the same
  **massing** (stage 2) and publish `BLD_FOOTPRINT_IN` and `BuildingTrimLineOut`.
- **Style:** `switch3` by `BuildingStyle` (Classical / "Modernsit" [sic]) over subnets `/Classical` and
  `/SimpleModern`; `switch_TOOL_MODE` (by `ToolModeOn`) swaps in constant switch `uwitch1 = 0` = Classical.
- **Output 0:** `switch_Pack` (`Pack`): off = the building; on = `BlastRemoveWindows @name=WindowGlass` → `pack1`
  (pack by name) merged with **window instances** (`CreateWindowPoints` turns every WindowGlass quad into a point
  with `orient`, `scale = (win_width, win_height, 1)` and the per-window payload; `CopyWindowInstances` copies one
  unit pane `WindowPaneProto` packed; `PromoteInstanceAttribs` mirrors to prims).
- **Output 1:** `switch_TOOL_MODE1` → Classical out 1 = **roof placement points** (`RoofPtsOut`); for SimpleModern it
  is the whole building (`switch5` input 1 ← `SimpleModern` out 0) — two different contracts on one output.

Classical stages (subnet paths under `/Classical`):

| stage | path |
|---|---|
| footprint → module segments | `/CreateBldBase/Footprint*` or `/BaseFromCurve` |
| massing: GF / MF stack / TF + parapet band | `/CreateBldBase/{GF,MF,TF}_ModBase`, `CreateModGroupings` |
| corners (piers + quoins) | `ProcessWalls/ProcessCorners` |
| GF storefront: lower walls (doors / windows / solid), upper band, cornice | `ProcessWalls/ProcessWalls/GF_walls/{LowerWalls,UpperWalls,CreateCornice}` |
| mid floors: openings, windows, floor trim | `ProcessWalls/ProcessWalls/MF_walls` |
| top floor + parapet band + cornice | `ProcessWalls/ProcessWalls/TF_top` |
| zone renaming, UVs | `ProcessWalls/ProcessWalls` root, `ProcessWalls` (`uvlayout1`, lightmap `uv1`) |
| roof + parapet + roof-prop points | `ProcessRoofs` (out 0 roof, out 1 points) |
| materials / Unreal attributes | `/Classical` root (`UE_MAT_*`, `switch_UE_AttributesMaster`) |

## 2. How each stage is constructed

**Footprint (generated).** `FootprintSquare` is not a box: it is eight Add-SOP polylines chained by expression
(A4) — four corner L-pieces of `BldCornerSize` (3 m) and four wall runs (`add4 pt1x = pt0x + BuildingWidth −
2·BldCornerSize`), each wall run **resampled at `BaseModSize`** with `edge on` (`resample1..4`), corners coloured
red, walls yellow (`color2`, `color8` …) and grouped by node name (`Corner_01..04`, `WallLeft/Front/Right/Back`,
C4); centred `-$CE*` (B6); output 1 is a closed outline (`add9` → NURBS) = the **trim line** for cornices.
`FootprinL` is the same chain with 12 pieces; **wing proportions are fixed at 50 %** (`add2 pt1z = BuildingDepth*0.5
− BldCornerSize`, `add4 … BuildingWidth*0.5`). `FootprintRoundCorner` replaces one corner by a 90° arc
(`circle1 rad = bbox("../IN", D_XSIZE)*0.4`, `resample8 segs 44`), then `mirror1` (constant `switch1 = 0`) mirrors
it. **Module width is a maximum**: `resample` by length with `edge on` divides each run evenly into segments no
longer than `BaseModSize` *(inferred from Resample semantics; consistent with the verified "ModuleWidth is a
MAXIMUM")*, so there is no remainder module — every module on a run is the same width, but widths differ between
runs of different length. Corners are a separate fixed-width class.

**Footprint (input curve).** `/BaseFromCurve`: `resample1` at `BaseModSize`; the input's own vertices become
corners by **proxy-geometry regroup (A19)** — spheres copied onto `IN` points (`copytopoints1`), `CornerPts`
bounding-object group, `color2` red. Wall faces are classed by `attribpromote Cd method "min"` (`*_ModBase`), so a
face touching a corner point is a corner module *(inferred)* — corners on curve input are the two modules either
side of each input vertex, not a `BldCornerSize` piece.

**Massing.** `GF_ModBase/polyextrude2` extrudes the outline by `translate y = GF_FloorHeight` (side group
`GF_walls`); `MF_ModBase` extrudes one `MidFloorHeight` storey, deletes caps (`extrudePlane` normal group),
`copy1 (copyxform) ncy = NumOfFloor, ty = MidFloorHeight`, then lifts by `GF_FloorHeight` — **stacking by copy, one
storey height for every mid floor**; `TF_ModBase` lifts to `bbox("../../MF_MAIN_OUT", D_YMAX)` (B2), extrudes
`TopFloorHeight` (`TF_walls`) then the front again by `TopHeight` (`TF_top` sides, `RF_roof` cap).
`CreateModGroupings` partitions by colour (`partition1 rule color_rint(@Cd.r*255)…`, G "colour as class id"),
renames corner pieces `GF_Corner/MF_Corner/MF_Top/TF_Corner`, groups `BldCorners` and `BldBase`. Every floor uses
the **same** `BLD_FOOTPRINT_IN` outline — no setback is possible.

**Wall division into modules.** Already done by the footprint resample: each module is one quad face. Downstream
`ProcessWalls/ProcessWalls/facet2` (unique points) makes every module independent; `grouprange1` (start 0, end 0,
of 2) marks every other module, used only when `SolidBaysOn` ("windows on every other module") through
`switch_SolidBays*` in GF, MF and TF.

**Openings — the module → opening → instance chain (E1 + E2).** Each floor band passes its module faces to a
nested `WindowsCreateCopies` (study `WindowsCreateCopies.md`), which rebuilds every module as a wall with a knifed
opening (`WinWallSides` jambs, `WinWallBaseHeight` sill wall, `AboveWindowHeight` head) and returns
`WindowWalls` + `WindowPlanes` named prims. The parent then: `delete @name=WindowPlanes` keep → collapse each to its
centroid (`transform1 scale 0` about `$CE*` + `fuse`, B4) carrying `width`/`height` (from the `magic` wrangle) and
`N` → for-each point → `WindowGenerator1 WindowWidth = point("../foreach_begin2", 0, "width", 0)`,
`WindowHeight = …"height"…` → `copytopoints1` (orient from `N`). Same in GF (`LowerWalls/CreateWindowWalls`,
`PrepWindowPoints` primitive SOP `s 0`), mezzanine (`UpperWalls`), MF, TF. **One WindowGenerator cook per window**
(E1) — the main cost of the tool *(inferred)*. Windows are pushed out `tz 0.1` (`transform2`, typed) in GF/mezz and
by `ch("../WindowsCreateCopies1/win_wall_open_z")` in MF (E5).

**GF storefront.** `LowerWalls/SeparateWalls` knife at `GF_LowerWallHeight`; `GroupedWalls/GroupWalls1` →
`x1 x2 y1 y2 z1 z2` (normal groups) — anything in none of them (curved arc faces) goes to `ArcOut` → windows.
`ProcessFrontWallPlanes`: on the `z1` (+Z) wall, a **bounding box at the world origin** `DoorWallsFront size =
BaseModSize*2 × 100 × 10000` picks the centre modules → **doors**; the rest of the front → windows.
`GroupRanges` sorts the other walls (`sort1 primsort seed`) and splits them into doors / solid walls / windows
(`group1`) — **the 1-of-N selection nodes are unreadable** (see §4). Doors: `CreateDoorWalls/DoorsCreateCopies1`
(`InsetDoorDepth ← InsetDoorDepth2`, `WinWallSides ← DoorWallSide_GF`, `DoorHeight ← DoorHeight_GF`,
`handle_side "1"`, `CM_doorStileWidth 0.25`, `CM_DoorBottomRail 0.5`, `CM_DoorTopRail 0.25`); its second output
(attach points) feeds `ProcessDoorWallAttachPts` → `BuildingLightGenerator1` copied beside each door
(`AttachPointsSwitches/switch_AttatchPointOptions input = 3` constant = left + right). Solid walls:
`CreateSolidWall` clips at `WinWallBaseHeight` / `DoorHeight_GF` / head and names the bands `GF_SolidWallBase`,
`GF_SolidWallMid`, `GF_SolidWallTop` (C4, `` `opname(".")` ``). Upper band: `UpperWalls/AboveWallsDetails` cuts a
mezzanine band at a **typed y = 5.3089994659423825** (`knife1`/`knife2`) → `MZ_Walls` below, mezzanine windows above.
GF cornice: `CreateCornice` sweeps `FancyCurves2` (`CurveStyle "3"` Cornice, `LowerFaceDepth = BldCornerDepth+.1`,
nine typed profile sizes) along the trim line at `bbox("../../UpperWallsOut", D_YMIN)`, profile scaled 0.4.

**Mid floors.** `MF_walls`: `WindowsCreateCopies1` (unlocked) on all `MF_walls` modules; floor trim = `FancyCurves2`
`CurveStyle "5"` (Mid Flr Trim) swept along the trim line at `GF_FloorHeight`, `copy1 ncy = NumOfFloor+1, ty =
MidFloorHeight`, centred by `-(ch("../FancyCurves2/TrimHeight")*0.5)` (E5), named `MF_Trim`.

**Top floor + parapet band.** `TF_top`: `TF_walls` → `WindowsCreateCopies1` (`WinWallBaseHeight4`,
`AboveWindowHeight3`, `win_wall_open_z2`); the `TF_top` band → `WindowsCreateCopies2` with `AddInsetWindows off`,
all heights 0 → panels named `BuildingTop`; cornice `FancyCurves3` (`CurveStyle "3"`, `LowerFaceDepth =
BldCornerDepth+ 1`) at `bbox("../../OUT", D_YMAX)`, profile scale 0.5 → `TF_Cornice`.

**Corners.** `ProcessCorners`: `BldCorners` faces extruded `BldCornerDepth` (`polyextrude2`) → side faces and front
faces split; quoins = a grid per corner face sized by `bbox("../IN1", D_ZSIZE)`/`D_XSIZE` with `rows` (horizontal,
default 50) or `cols` (vertical) by `CornerDivStyle`, `grouprange` every other, copied onto the face centroid and
extruded **typed 0.06 + 0.14 inset 0.14**; corner base band typed **0.64 m** (`knife6/7`). Corner faces are split by
`GroupWalls1` `x1 x2` / `z1 z2` — **axis-aligned faces only** (GroupWalls spread angle 0). Quoins are built only for
generated footprints (`switch_MASTER_INPUT input = ch("../../../../switch4/input")`; curve input → plain piers).

**Roof.** `ProcessRoofs`: generated footprint → `polyfill1` of the base outline; curve input → `RF_roof` cap
(`switch_MASTER_INPUT`). `polyextrude1 inset 0.5` (typed) → `polyextrude2 dist -1` (typed) gives a **0.5 m thick,
1 m parapet** (`RF_PararpetTop` [sic], `RF_ParapetSide`), named `RoofParapet`; the field `RoofPlane`. Roof-prop
points: roof inset 3 → `divide brick 3 × 5` → border strip / ngons / bricks → per-piece `magic` (w/h, groups
`square/horizontal/vertical`) → random `SubDiv = int(rand($PT)*3)` subdivide → `measure area` → `attribwrangle2`
classes `small` (1–9 m²) / `medium` (9–39) / `large` (≥40) written into **`s@name`** → collapse to centroids with
`Width`/`Depth` (`attribcreate2/3 bbox`) → `output1`. This is the same chain as RooftopProcessor (§7).

**Materials / engine attributes.** `switch_UE_AttributesMaster` by `MaterialStyle`: Principled = `material1` with
an **empty path** (no material at all); Unreal = `UE_MAT_*` attribcreates of `unreal_material` by `@name` lists,
`attribwrangle6` (`unreal_output_name = @name`, `unreal_nanite_enabled = 1`), window custom data
(`switch_UE_MaterialTarget input = 1` constant → `PackAbandonedWindow`), `CreateWallUV2` (`uv2` block grid).

**SimpleModern.** A separate, much smaller branch: its own `CreateBldBase` reads the **generated**
`../../../../CreateBldBase/BLD_FOOTPRINT_IN` (not `BuildingBaseOut`, so it **ignores the input curve**), knifes a
mezzanine at `GF_LowerWallHeight`, adds floor slabs (trim line `polyextrude1 dist 1`, `polyextrude2 dist 3`,
typed), and runs three `WindowsCreateCopies` with **no parms driven**. It emits groups only (`GF_Walls`, `MZ_Walls`,
`MF_Walls`, `TF_walls`, `*Corners`, `MF_FloorSlabs`, `BuildingBase`) — **no `s@name`, no WindowGenerator, no roof**:
`TF_ModBase/polyextrude8 outputfront off` and its `RF_roof` branch (`delete1 → groupdelete1 → attribdelete1`) is
unwired, so `ProcessRoof` keeps nothing *(inferred)*; `TP_walls` keeps `TF_top`, which this branch never creates.

## 3. Placement and proportions
Measured: module widths (resample), opening sizes (`magic` w/h), window/door size (point attribs), cornice heights
(`bbox`), TF lift (`bbox MF_MAIN_OUT`), quoin grid size (`bbox`). Typed in parms: every storey height, module size,
jamb/sill/head sizes per floor band — in metres, absolute, not ratios (B7 counter). Typed in the network: parapet
0.5/1 m, roof inset 3 m, roof divide 3×5/1/10 m, quoins 0.06/0.14 m, corner base 0.64 m, mezzanine cut 5.309 m,
window push 0.1 m, cornice profile 0.1–0.6 m and scales 0.4/0.5, door rails 0.25/0.5/0.25, slab 1/3 m (Modern).
Randomness: `CreateRandomID` (`seed` spare, `@P*1000` hash), `rand(@id*Seed_RampColor)` colour per window (B14,
spare never promoted), roof `rand($PT)` (no seed), PackWindowData centroid hash (assistant). Heights are
**integer parms** (`GF_FloorHeight`, `MidFloorHeight`, `TopFloorHeight`, `TopHeight`, `BuildingWidth/Depth`,
`BaseModSize`): whole metres only, and `GF_FloorHeight` default 20 lies outside its range 1–10 (also
`DoorHeight_GF` 3 vs range 0.0001–2).

## 4. Hand-edit / fragility findings
Checker FAIL 0. REVIEW judged by class:
- R1 `scale 0` ×9 (`ProcessRoofs/transform9-11`, `ProcessCorners/transform1-2`, `UpperWalls/transform1`,
  `CreateSolidWall/transform1`, `MF_walls/transform1`, `TF_top/PrepPts/transform1`) and `sy 0` flatten ×4
  (`CreateCornice/transform1,4`, `MF_walls/transform3,6`) — **false positives** (B4 collapse, flatten trim line).
- R1 orientation `ry -90`, `sy -1` mirrors (cornice/trim profile orientation, ×8) — acceptable (profile → sweep
  frame); `transform6 scale 0.4`, `transform3 scale 0.5` — **real, minor**: cornice size typed, not tied to storey.
- R1 `tz 0.1` ×2 (`UpperWalls/transform2`, `CreateWindowWalls/transform2`) — real, minor (window push typed).
- R3 `divide1/2/_DefineLargeSize` — real: roof-zone sizes typed (3, 5, 1, 10 m).
- R7 `polyfill1 groups 0` ×2, `FootprintRoundCorner/delete1 "1"`, `delete3 "0"` — acceptable: Add-SOP topology is
  fixed by construction.
- R5 `MF_walls/WindowsCreateCopies1` **unlocked** — real but benign today: diffing its 87 nodes against the 2.0
  definition shows one extra dangling `uvunwrap1` (display flag, no effect behind the Output node) and
  `vex_strictvariables on` on `magic`/`magic1`; it will not receive future fixes (A7 counter).
Traps found by reading (not caught by the checker):
- **T8 hand-dragged literal**: `AboveWallsDetails/knife1/knife2 origin y = 5.3089994659423825`, re-read by
  `ProcessCorners/knife4` — the mezzanine cut is typed. With defaults (`GF_LowerWallHeight 6`) it lies below the band
  and does nothing *(inferred)*; it only acts when `GF_LowerWallHeight < 5.31`.
- **T5 menu longer than switch**: `BuildingShape` has 5 entries (Square, L, Arced Corner, U, Circular), the
  footprint switches `CreateBldBase/switch1`, `switch4` have 3 inputs. `FootprintU` (24 nodes) and `FootprintRound`
  (8 nodes) exist but are **unwired**; U and Circular select nothing of their own (clamp to Rounded, inferred). Their
  hidewhen (`BuildingDiameter` shown only for Circular) advertises a shape that is not built.
- **Constant switches hiding choices (C3 counter)**: `switch_AddCornice = 1`, `switch_AddCorniceU = 1`,
  `switch_AddTrim = 1`, `ProcessCorners/switch1 = 1`, `switch3 = 1`, `FootprintRoundCorner/switch1 = 0`,
  `switch_AttatchPointOptions = 3`, `switch_HeightBasedUVs = 0`, `switch_UE_MaterialTarget = 1`,
  `SimpleModern/ProcessFloorSlabs/switch_AddBevels = 1`, `LowerWalls/switch1 = 1`.
- **Unwired / dead nodes**: `ProcessWalls/ProcessWalls/WindowTrim` (attribcreate with no input — its rename of the
  window trim pieces to `WindowTrim` never happens; in the older DestructionBuilding the same node is wired
  `delete7 → WindowTrim → merge2`, so this is a disconnection made during the 3.x work, inferred), `switch_UV_Style` and `CreateBuildingWideUVs` (no inputs),
  `FootprintSquare1` (41 nodes), `FootprintRoundCorner/attribwrangle1`, `object_merge2` (empty path), `fuse1`,
  `CreateWindowWalls/attribwrangle3`, `FootprinL/transform1`, the `AboveWallsDetails` awning chain
  (`bound1 → transform1 s 0.95 0.1 10 → AwningPlane → polyextrude2 -3 → merge1`, not wired to `output0`), the MF glass
  stream `color7 → attribcreate2 WindowsMiddleFloors` (dropped by `delete7` keep `@name=WindowWalls`), `GroupRanges/sort1`.
- **Unreadable**: `GF_walls/LowerWalls/GroupRanges/grouprange1` and `grouprange2` appear in the extract as `null`
  nodes whose input is themselves. Each has a sibling differing only in case (`GroupRange1`, `GroupRange2`), so this
  is almost certainly a **case-insensitive filename collision in `hotl -X` on Windows** (the same signature appears in
  SkyscraperGenerator `RN_bld_001`/`RN_BLD_001`) — the real nodes are presumably Group Range SOPs whose parms were
  overwritten *(inferred)*. The 1-of-N rule that splits side walls into doors / solid / windows cannot be read
  offline; needs a live look or a case-sensitive extraction.
- **Name used where a group exists**: `MF_walls/delete4 group "@name=WinPlaneGeo"` — `WinPlaneGeo` is a *group*
  inside WindowsCreateCopies, never a name → no-op.
- **Malformed hidewhen**: `UnrealMaterialPaths`, `UE_MAT_*` use `{ MaterialStyle!= == 1 }` (not a valid condition).
- **Cross-branch parm reads** (work, but fragile to renames): `ch("../../CreateDoorWalls/DoorsCreateCopies1/
  DoorHeight")`, `ch("../../CreateWindowWalls/WindowsCreateCopies1/WinWallBaseHeight")`, `ch("../../ProcessWalls/
  GF_walls/UpperWalls/AboveWallsDetails/knife1/originy")`, `ch("../../../switch4/input")` ×6 (the input-or-default
  decision re-read deep inside subnets). No reference climbs above the asset root (all `../` chains checked by depth);
  no T1 fused literals; no absolute paths.

## 5. Interface
53 parms: General (MaterialStyle 2 entries, ToolModeOn, UV/lightmap/UDIM/VisUV/UseColor/Pack), building
(style, shape, sizes, storeys, `SolidBaysOn`), four window bands (GF, Mezz, Mid, Top) each with its own copy of
`RectangularWindowType*`, `WinWallBaseHeight*`, `AboveWindowHeight*`, `CasingDepth*`, `CasingWidth*`,
`WinFrameWidthRect*`, `SK_WinFrameDepthRect*` (numbered suffixes, not prefixes — I counter), GF doors, corner detail,
colours, eight `UE_MAT_*` strings. Findings:
- **Dead (no reader)**: `WinWallBaseHeight2` (door section "Below Win Height"), `handle_side`, `RS_HandleStyle`,
  `RS_DoorStyle`, `InsetDoorDepth` (0.1 — the door uses `InsetDoorDepth2`), `bld_mod_size` (invisible).
- **Mis-wired**: GF "Add Exterior Trim" `AddExtWindowTrim2` drives the **mezzanine** WindowGenerator
  (`UpperWalls/WindowGenerator1`), while the GF WindowGenerator has `AddExtWindowTrim "off"` typed; the Mezz section
  has only a window type. Mezz `CasingDepth` is typed **1** (GF/MF/TF use the 0.3 parms).
- **Inert in effect**: every "Add Exterior Trim" toggle — the window streams keep only `WindowGlass`, `WinCasement`,
  `WindowFrame` (`delete2`/`delete3` → `switch1 = 1` in GF, mezz, MF `switch6`, TF `switch3`), so WindowGenerator's
  `WindowSill`, `WindowTrimLower`, `WindowTrimSides`, `WindowTrimTop_01`, `Mullions` are discarded *(inferred)*.
  The older DestructionBuilding has no such keep-list (its window streams are unfiltered), so the filter came in
  with the per-window random-colour step (`attribwrangle2/4`, `rand(@id*Seed_RampColor)`) and the constant
  `switch1 = 1` that selects the filtered branch.
- **Classical only**: all window, door, corner, colour and UE parms. SimpleModern reads only the storey/size parms,
  `GF_LowerWallHeight` and `UseColor`. `ToolModeOn` forces Square + Classical.
- **Cannot control (feeds "increase in complexity")**: number/position of entrances (one centre bay on +Z), per-side
  facades, floor-specific heights, bay rhythm (only every-other), window type per bay, cornice/trim profile and
  size (all typed in the FancyCurves instances), parapet height, roof form, corner style, setbacks, seed for any
  random choice, door style (Commercial default, not exposed), light style.

## 6. Limits of the design as built (structural, traceable)
1. **Footprints are axis-aligned rectangles and three fixed derivatives** (Square, 50 % L, one arced corner);
   U/Circular are menu entries only. Curve input works for massing and windows but loses quoins, the centre door
   (box at world origin, assumes a centred footprint), and the SimpleModern branch ignores it.
2. **Extrusion of one outline**: every storey is the same plan (`BLD_FOOTPRINT_IN` ×3) — no setbacks, tiers,
   tapering, courtyards, or towers on a podium.
3. **One module width per building** (`BaseModSize`), resampled per run; modules align vertically on every floor;
   only rhythm = all bays or every-other (`grouprange1`). No pilasters, no wide/narrow bay patterns, no shopfront
   grid different from upper floors.
4. **Identical facades on all four sides** except the single GF door zone on the `z1` wall; no front/back/side
   hierarchy, no party walls (a block in a row still gets windows on all sides).
5. **One window design per band**, and trims/sills/mullions are discarded — the "Add Exterior Trim" look the
   interface offers cannot appear *(inferred)*.
6. **One storey height for all mid floors** (`copyxform`), integer metres.
7. **Flat roof with a fixed 0.5 × 1 m parapet**; no pitched, mansard, stepped or setback roofs; roof furniture is
   not built — only points are published (output 1).
8. **Corner treatment = projecting pier + quoins**, axis-aligned only (GroupWalls), absent on curve input.
9. Not present at all: balconies, fire escapes, awnings (prototype dead), signage, storefront canopies, alleys,
   rear service walls, interior floors.

## 7. Cross-tool contract
**(a) Nested HDAs** (all locked except one; none stale):
| type | n | where | driven parms |
|---|---|---|---|
| `AB::WindowsCreateCopies::2.0` | 8 | GF `CreateWindowWalls`, `AboveWallsDetails`; MF (**unlocked**); TF ×2; SimpleModern MZ/MF/TF | GF: `WinWallSides`, `WinWallBaseHeight`, `AboveWindowHeight` ← same-name root parms; Mezz: `WinWallSides` only; MF: `win_wall_open_z`, `WinWallSides`, `WinWallBaseHeight3`, `AboveWindowHeight2`; TF1: `win_wall_open_z2`, `WinWallSides`, `WinWallBaseHeight4`, `AboveWindowHeight3`; TF2: `AddInsetWindows off`, all heights 0; Modern ×3: none |
| `AB::WindowGenerator::3.1` | 4 | GF, Mezz, MF, TF | `WindowWidth/Height ← point(foreach, "width"/"height")`; GF: `CasingDepth/Width`, `WinFrameWidthRect`, `SK_WinFrameDepthRect`, `RectangularWindowType`, colours, `AddExtWindowTrim "off"`; Mezz: `CasingDepth 1`, `AddExtWindowTrim ← AddExtWindowTrim2`, `RectangularWindowType4`; MF/TF: the `*2`/`*3` parm sets + `WindowTrimColor` |
| `AB::GroupWalls::2.0` | 4 | `ProcessCorners` ×2, `CreateSolidWall`, `GroupedWalls` | none |
| `AB::FancyCurves::2.0` | 3 | GF cornice, MF trim, TF cornice | `CurveStyle "3"/"5"/"3"`, `planeSet "2"`, `LowerFaceDepth = BldCornerDepth+.1` / `+ 1`, GF: 10 typed profile sizes; MF reads back `TrimHeight` |
| `AB::DoorsCreateCopies::1.2` | 1 | `CreateDoorWalls` | `InsetDoorDepth ← InsetDoorDepth2`, `WinWallSides ← DoorWallSide_GF`, `DoorHeight ← DoorHeight_GF`, `handle_side "1"`, `CM_doorStileWidth 0.25`, `CM_DoorBottomRail 0.5`, `CM_DoorTopRail 0.25` |
| `AB::BuildingLightGenerator::2.1` | 1 | `ProcessDoorWallAttachPts` | `MaterialStyle ← MaterialStyle` |

**(b) Consumed by name.** `@name=` selectors:
- `ProcessWalls/ProcessWalls/delete1`/`delete3` — **wall list** `WindowWalls GF_SolidWallTop GF_SolidWallMid
  GF_SolidWallBase BuildingTop MZ_Walls` → renamed `Walls`. Producers: WindowsCreateCopies (`WindowWalls`),
  DoorsCreateCopies (`WindowWalls`), own nodes. **A wall zone missing from this list escapes the rename and the
  wall UV/material** (e.g. `GF_SolidBays`, below).
- `delete5`/`delete4` `GF_Cornice MF_Trim` → `BuildingTrim`.
- `delete9`/`delete7` — **trim list** `WinCasement WindowFrame WindowSill WindowTrimLower WindowTrimSides
  WindowTrimTop_01 DoorFrame DoorFrameMetal Backplate DoorGlass LightBase LightEmit LightMetal PullBar TF_Cornice`
  (producers WindowGenerator, DoorGenerator/DoorHardware via DoorsCreateCopies, BuildingLightGenerator, own). By
  wiring both halves re-merge in `merge2`, so membership only decides which half runs the `@name=WindowGlass` UV
  normalise (`attribwrangle1/2`) — **the list does not delete anything here** *(inferred; the selective list that does
  is DoorsCreateCopies `delete5`)*.
- Window streams: `@name=WindowGlass`, `@name=WinCasement @name=WindowFrame` (GF/Mezz/MF/TF `delete2/3/8`) — the
  **keep-list that drops every other WindowGenerator zone**; `@name=WindowPlanes`, `@name=WindowWalls` (from
  WindowsCreateCopies), `@name=DoorGlass`.
- UE groups: `UE_MAT_Metal "@name=Backplate @name=LightBase @name=LightMetal @name=PullBar"`, `UE_MAT_Walls
  @name=Walls`, `UE_MAT_Trim "@name=BuildingTrim @name=TF_Cornice @name=WindowTrim @name=WindowFrame
  @name=WinCasement"` (`WindowTrim` is never emitted — see `WindowTrim` unwired), `UE_MAT_WindowGlass`, `UE_MAT_DoorGlass`,
  `UE_MAT_Emits @name=LightEmit`, `UE_MAT_Roof "@name=RoofParapet @name=RoofPlane"`, `UE_MAT_Corners @name=Corners`;
  root `BlastRemoveWindows/BlastKeepWindows @name=WindowGlass`.
- Roof: `@name=small|medium|large` (own classes). Groups: `GF_walls MF_walls TF_walls TF_top RF_roof BldBase BldCorners
  extrudePlane color_255_0_0`, GroupWalls `x1 x2 y1 y2 z1 z2 y*`, `grouprange1`, `group1`, `DoorWallsFront`,
  `DoorAboveAtatchPt1 DoorLeftAtatchPt1 DoorRightAtatchPt1` (DoorsCreateCopies out 1), `square horizontal vertical
  Ngons border patch`. Point attribs: `width`, `height` (from the shared `magic` wrangle inside WindowsCreateCopies /
  own), `N`, `id`, `SeqID`, `SubDiv`, `area`, `Width`, `Depth`. Nested parms read back: `DoorsCreateCopies1/DoorHeight`,
  `WindowsCreateCopies1/WinWallBaseHeight`, `/AboveWindowHeight`, `/win_wall_open_z`, `FancyCurves2/TrimHeight`.

**(c) Emitted.** Output 0 (Classical) `s@name`: `Walls`, `BuildingTrim`, `TF_Cornice`, `Corners`, `RoofPlane`,
`RoofParapet`, `GF_SolidBays` (SolidBaysOn; stamped by `GF_walls/SolidBays/attribcreate1`, `MF_walls/SolidBays/
attribcreate1`, `TF_top/SolidBays3/attribcreate1` — the GF_ prefix is copied onto mid and top floors),
`WindowGlass`, `WinCasement`, `WindowFrame` (WindowGenerator), `DoorGlass`, `DoorFrameMetal` (Commercial default) /
`DoorFrame`, `Backplate`, `PullBar` (DoorsCreateCopies), `LightBase`, `LightEmit`, `LightMetal`
(BuildingLightGenerator, inferred for its default variant). Against the zone standard: `WinCasement` →
`WindowCasement`; `RoofPlane` → `Roof`; `RoofParapet` → `Parapet`; `GF_SolidBays`, `BuildingTrim`, `TF_Cornice`,
`Corners` are not in the vocabulary as written *(check against `ab-zone-name-standard`)*. Unnamed prims: none found
on the live path *(inferred)*. Unreal (MaterialStyle = Unreal): `unreal_material`, `unreal_output_name`,
`unreal_nanite_enabled`, `unreal_per_instance_custom_data0..5` + `unreal_num_custom_floats` on WindowGlass, `uv2`,
`win_*`; **no `unreal_material` for `GF_SolidBays`, `DoorFrame`, `DoorFrameMetal`**. Lightmap `uv1` when `LightmapsOn`.
Pack mode: packed prims by name + packed window instances (`scale`, `orient`). Output 1: points with `s@name =
small|medium|large|unassigned`, `Cd`, `Width`, `Depth`, `width`, `height`, `area` — **`name` used as a size class**.
SimpleModern output 0: groups only, no `s@name`.

**(d) What breaks if a nested tool renames a zone.** WindowGenerator renaming `WindowGlass`, `WinCasement` or
`WindowFrame` → that part vanishes from every window (keep-lists) and from UE material groups; renaming
`WinCasement` → `WindowCasement` (the standard) needs the four keep-lists, `delete7/9`, `UE_MAT_Trim` and
`CreateBuildingWideUVs` edited together. WindowsCreateCopies renaming `WindowWalls`/`WindowPlanes` → walls lose the
`Walls` rename/UVs/material and every window disappears (`PrepWindowPoints/delete4`, `PrepPts/delete4`).
DoorGenerator renaming `DoorFrameMetal`/`DoorGlass`/`PullBar`/`Backplate` → dropped by DoorsCreateCopies `delete5`
before Downtown ever sees it. BuildingLightGenerator renaming `LightEmit` → no emissive material. Renaming
`RoofPlane` here breaks RooftopProcessor (`delete1 @name=RoofPlane`).

## 8. Lessons
- Keep: the **module-face pipeline** — footprint runs resampled at a maximum module width, extrude, every module a
  quad, openings knifed per module, opening collapsed to a point with measured `width/height`, nested generator per
  point. It is fully procedural and is the right skeleton for "more complex" facades.
- Keep: colour-as-class (`partition` by `Cd`) for corner vs wall, and C8 input-or-default for footprints.
- Fix first: the keep-lists that silently drop window trims; make `@name` routing **pass-through by default** (delete
  only what is named for deletion), and publish the list once (a detail string or one control null) instead of
  copying it into 10 delete nodes.
- Replace typed geometry with parms or ratios: mezzanine cut 5.309, parapet 0.5/1, quoins, cornice scales, door rails.
- Wire or remove: `FootprintU`, `FootprintRound`, `WindowTrim`, awning, `CreateBuildingWideUVs`; make `BuildingShape`
  match its switch; promote the dead door parms (`handle_side`, styles) to DoorsCreateCopies.
- For range: per-side facade selection (GroupWalls `z1` front already exists), a bay-rhythm pattern string instead of
  `grouprange` every-other, per-floor storey heights from a ramp or list, setbacks by re-insetting the outline per
  tier, and roof forms as an operator on `RF_roof` — these all fit the existing data flow.
- Read input-curve support end to end: SimpleModern, quoins and the door box all assume the generated, centred,
  axis-aligned footprint.
