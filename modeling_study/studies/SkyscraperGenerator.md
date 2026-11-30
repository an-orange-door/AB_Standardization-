# Study: AB::SkyscraperGenerator::2.1

Source `Sops/Buildings/AB.SkyscraperGenerator.2.1.hda`, label "AB Skyscraper". 1962 nodes (the largest building
tool), 89 subnets. Nested: `AB::WindowsCreateCopies::2.0` ×3, **`AB::DoorsCreateCopies::1.1` ×2 (stale — latest
1.2)**, `AB::BuildingFootprintGenerator::1.0` ×1 (parked, see §4), `AB::GroupWalls::2.0` ×1 — all locked. Not
nested by any extracted tool. Description `networks/SkyscraperGenerator.md`; check
`networks/SkyscraperGenerator.check.md`: FAIL 6 (all dead), REVIEW 111, INFO 66. Read offline; wiring conclusions
not settled without a cook are marked *(inferred)*.

## 1. What it builds — top-level architecture
Office towers with a podium-less shaft: a ground floor band, `MainModuleHeight`-high floors, a top floor and a top
band, a flat, multi-step or barrel-vault roof with guard rail, glazing as inset panels with a lit/unlit pattern,
optional exterior side supports (diagrid-like curves), and a whole-building **twist + taper** (Bend SOP).
Defaults: 100 × 100 m footprint, 300 m tall, GF 20 m, module 10 m wide × 6 m high, TF 10 m, top band 10 m.

Root: four style subnets `Skyscraper_01..04` → `switch_BuildingStyles` by `FT_BuildingStyle` (C2; "FT_" prefix
copied from FuturisticBuildings) or `switch_BuildingStyles1` by `BuildingStyleSwitch` when `ToolModeOn` (E3/E4
tool-mode selector) → optional `uvlayout1` (`uv1`) → `output0`. One output. Root also holds two 23-node parked
subnets `RN_bld_001` / `RN_BLD_001` (unwired; §4).

Each style is a copy of one skeleton (C7 by copying, not by reference):
| stage | path (Style 01) | differs in 02 / 03 / 04 |
|---|---|---|
| footprint | `Skyscraper_01/CreateFootprint` → `FOOTPRINT_OUT` | 02: rectangle + side towers (`SideTowerRadius`); 03: Add-SOP corner Ls + NURBS walls bowed by `AdjustWidthCurves`; 04: ellipse `circle1 rad = (BuildingWidth, BuildingDepth)` |
| massing (stacked extrudes) | `ProcessBuilding/ProcessBuildingMass` | same recipe, 26–35 nodes |
| corner support curves | `ProcessBuilding/CreatCornerCurves` | same |
| floors: GF / MF / TF / TP, base, roof | `ProcessBuilding/ProcessFloors/Process_*` | 02: 71–73-node floor subnets; 03/04: 8-node floor subnets + `ProcessCorners` |
| twist + taper | `ProcessBuilding/twist1` (Bend) | 02 reads `twist2/taper2`, 03 **and 04** read `twist3/taper3` |
| side supports | `CreateBuilding_LR/CreateSideSupports` | 03/04: same subnet at style level |
| naming, Unreal materials, UV sets | `CreateBuilding_LR` | 03/04: UV switches only; 02: **none** |
| facade detail pass (doors, windows) | `CreateBuilding_MR` | **Style 01 only** |

## 2. How each stage is constructed

**Footprint.** Style 01: `CreateFootprint/curve1` is a **hand-drawn unit square** (`curve` coords `-1,…,1 -1,…,0
0,0,0 1.9e-15,…,1`, T9) scaled `s = (BuildingWidth, 1, BuildingDepth)` and centred (B6), `resample1` at
`MainModuleWidth` (module width as a maximum per edge, as in DowntownBuilding *(inferred)*), corners found by the
proxy-sphere regroup on the curve's own points (`sphere1` → `copytopoints1` → `CornerPts` bounding object, A19).
The nested `buildingfootprintgenerator` instance sits in the same subnet with the display flag but **feeds
nothing** (`output0 ← CornerPts`). Style 03: four corner L pieces of `newparameter6` ("Corner Size") rotated by
`transform1..3 ry -90/-180/-270` (typed quarter turns), wall curves rebuilt from point pairs by index
(`delete1 "2 3"`, `delete6 "5 6"`, `delete7 "8 9"`, `delete8 "11 0"`), midpoint pushed by `transform7 tx =
AdjustWidthCurves` and NURBS-converted → **bowed (convex or concave) facades**; `polyextrude1 translate y 100`
+ `polyfill2` + `delete11 group 1` recover the cap outline. Style 04 builds the same Style 03 chain but its
`transform8` takes `circle1` instead — the 40-node corner/bow chain is dead (inferred from wiring).

**Massing / floors (B2 by extrude).** `ProcessBuildingMass`: footprint → `polyextrude1 dist = GF_Height`
(`GF_Base`, back `BuildingBase`) → `polyextrude2 dist = BuildingHeight − (GF+TF+TP)`, **`divs = that / 
MainModuleHeight`** → `polyextrude3 TF_Height` (`TF_Base`) → `polyextrude4 TP_Height` (`TP_Base`). Floors are
**extrude divisions**, not copies (contrast DowntownBuilding `copyxform`): the shaft height is fixed by
`BuildingHeight`, so the real storey height is (shaft / integer divs) ≥ `MainModuleHeight` *(inferred)*. Corner
modules: points coloured red on `CornerPts`, promoted to prims with `method max` → `partition` by colour (G) →
`BuildingCorners`; up/down faces → `RoofPlane`, `BuildingBase` groups (C4 normal groups).

**Wall division into modules and windows (Style 01).** `Process_MF` (and GF/TF copies) re-implements GroupWalls
inline (`x1`, `x2`, `z1`, `z2` groupcreates, spread angle 0) → per side, per face: collapse to centroid, **window
size = `bbox("../XIN", D_ZSIZE)` / `D_XSIZE` and `D_YSIZE`** written as point attribs `WindowWidth`/
`WindowHeight` (axis-aligned measure, not the `magic` wrangle) → per point a `grid1` of that size → `polyextrude1
inset 0.5` (typed) → front `MF_WindowGlass`, sides `MF_WindowFrames`; `grouprange1 MF_WindowGlassLit` selects
`newparameter4` of `newparameter5` with `selectoffset1` (sorted, behind `switch_RandomWindowGroups` by
`newparameter7`); colours from the colour parms. So a module **is** a window: the whole face becomes frame +
glass; there is no wall between windows. Process_GF copies the MF subnet and keeps the group name
`MF_WindowGlassLit`.

**Facade detail pass (Style 01 `CreateBuilding_MR`, live: `switch1 input = 1` constant).** Takes the LR building,
keeps `@name=BuildingRoof|BuildingWalls|GuardRail` as is and re-processes the rest: `Process_GF` → front wall
(`FrontWall` normal `0 0 1`, angle 0) → `FrontDoorPlanes` bounding box `MainModuleWidth*1.75` wide at the front
wall's `centroid()` (B1 — measured, unlike DowntownBuilding's world-origin box) → `DoorsCreateCopies3`
(`WinWallSides 2`, `DoorHeight 6`); other GF modules sorted and `RandomDoors` grouprange 1-of-10 →
`DoorsCreateCopies1` (same typed parms); the rest → `WindowsCreateCopies1` (defaults). `Process_MF`/`Process_TF`:
`@name=MF_Planes` / `TF_Planes` → `WindowsCreateCopies1` (defaults, **no parms driven**) → `@name=WindowPlanes`
sorted → `WindowsLitBase` 1-of-6 → renamed **`WindowsLit`** / **`WindowsUnlit`** by `` `opname(".")` `` (C4);
walls `@name=WindowWalls` kept. No WindowGenerator anywhere: skyscraper windows are flat planes.

**Roof.** `Process_Roof`: `switch_RoofStyle` by `RoofStyle` → `CreateFlatRoof`, `CreateRoofExtrudes` (two
inset/extrude steps `inset`, `dist2`, `inset2`, `dist3`), `CreateBarrelVault` (60 nodes: `transform2 sx 2.9`
typed, point groups `"1 2"` by index, `polyfill groups 0`); `CreateGuardRail` (posts by `SupportSeperation`, rail
`RailRadius`, `div2`/`div3`, Name SOP `name1`) behind `switch_AddGuardRail` (by `AddGuardRail` in Style 01; **constant
1 in Styles 02–04**).

**Side supports.** `CreateSideSupports` (57 nodes + an attribVOP): curves from the corner support lines, swept
(`scale`, `divs`, `dist`, `segs`, `radius1`, `div`, three curve scalars `newparameter`, `newparameter2`,
`newparameter3`). Style 01: by `AddSideSupports`; Styles 03/04: `switch1 = 0` / `switch2 = 1` constants, chosen by
`ToolModeOn` — **supports appear only in tool mode and `AddSideSupports` is ignored**.

**Base.** `ProcessBuildingBase` (plinth: `polyextrude2 inset -40`, `polyextrude1 dist 3`, typed → `BD_ConcreteBase`)
exists in every style; in Style 01 it is **not merged** into `ProcessFloors/merge2` (dead), and `AddBuildingBase`
has no reader. Styles 03/04 merge it unconditionally (`merge2` input 0).

**Naming / engine (Style 01 `CreateBuilding_LR`).** `delete11` keeps `BD_GuardRail BuildingCorners
RF_GuardRailSupports RoofPlane TP_Base` → walls renamed `BuildingWalls`, `RoofPlane` → `BuildingRoof`, rails →
`GuardRail`; everything else per piece `uvunwrap` then **Name SOP `name1` "name from groups" (`namefromgroupmask
*`)** — the `GF_Planes`/`MF_Planes`/`TF_Planes` names the MR pass selects come from group names *(inferred; the
extractor hides the Name SOP mode)*. Unreal (`switch4` by `MaterialStyle`): `unreal_material` literal paths on
`@name=BuildingRoof`, `BuildingWalls`, `GuardRail`, **`@name=WindowWall` (singular — matches nothing)**. UV sets:
`UE_UVS` (`uv1` unwrap+layout, `uv2` texture) vs `UN_UVS` (swapped) by `UVStyleMenu`, behind `LightmapsOn`.

## 3. Placement and proportions
Measured: window sizes (bbox per face), front door bay (front wall centroid), corner curves (`bbox PRE_TWIST
D_YSIZE`), roof steps (inset). Typed in parms: all heights (integers: `BuildingHeight`, `GF_Height`, `TF_Height`,
`TP_Height`, `MainModuleHeight`), module width, rail sizes. Typed in the network: window frame inset 0.5, door
`WinWallSides 2` / `DoorHeight 6`, plinth inset −40 / height 3, barrel `sx 2.9`, corner support lines at
`±BuildingWidth*0.5, ±BuildingDepth*0.5` (assumes a centred rectangle even for the ellipse and bowed styles),
lit ratios 1-of-6 (MR), 1-of-5 (Style 03 `grouprange1`), doors 1-of-10. Randomness: `sort` by seed 0 everywhere
(no promoted seed). Real-world dimensions: none asserted; 6 m module height and 6 m door height are not office
standards (≈ 3.6–4.2 m floor-to-floor) *(observation)*.

## 4. Hand-edit / fragility findings
Checker FAIL 6 — **all in the dead `RN_bld_001` / `RN_BLD_001` subnets**: `edit1` (Edit SOP with `.gdelta`, H1)
and `group "2-4"` (H3). Those subnets also hold a hand-drawn profile `curve1` (`85,0,0 85,15,0 95,15,0 …`, R2) and
`copy1 ncy = ../../../../num_mid_floors` — **a reference that climbs above the asset root (T4)**: a building
prototype pasted in from another scene (C5/C7). Their extract shows two nulls wired to themselves — the
case-insensitive `hotl -X` filename collision (two node names differing only in case), so their real types are
unknown *(inferred)*.
REVIEW by class:
- R7 ×56 — mostly **acceptable**: index groups on Add-SOP/Line topology that is fixed by construction (Style 03/04
  `CreateFootprint/delete1,6,7,8` and `transform4..7 group 1`, `CreatCornerCurves/delete5 "0"`, Style 02
  `delete3..12`, `EndPtsLine basegroup 1`, `polyfill groups 0`). Real where the topology depends on parms:
  `CreateBarrelVault/transform2,3 group "1 2"` and `CreateGuardRail/delete6 "5"` *(inferred)*.
- R1 `scale 0` / `sy 0` — false positives; `ry ±90/180/270` quarter turns — acceptable; `CreateBarrelVault/
  transform2 sx 2.9` — **real** (typed vault proportion).
- R2 `Skyscraper_01/CreateFootprint/curve1` — **real, live**: the Style 01 footprint is a hand-drawn curve (works
  only because it is a unit square later scaled).
- R9 ×2 — the T4 climbers above (dead).
Traps found by reading:
- **T2 subnet with no Output**: `/Skyscraper_02` (4 nodes) has no Output SOP — it returns its display node
  `ProcessBuilding`, so Style 02 skips naming, Unreal materials, UV sets, lightmaps and VisUV entirely.
- **Constant switches hiding toggles (C3)**: Style 01 `switch1 = 1` (LR/MR choice), `Process_MF/switch1 = 0`;
  Styles 02–04 `switch_AddGuardRail* = 1`; Styles 03/04 side-support `switch1 = 0`, `switch2 = 1`.
- **Parked nested tool**: `Skyscraper_01/CreateFootprint/buildingfootprintgenerator` (`BuildingDepth 91.7`,
  `BldCornerSize 10` typed) — unwired, display flag only.
- **Dead parms**: `AddBuildingBase`, `BldCornerSize` (no reader); `AddSideSupports` effective in Style 01 only;
  `MaterialStyle` 3 entries (Principled/Unreal/**Unity**) over `switch4` with 2 inputs (T5) and Style 01 only;
  `UVStyleMenu` token `" 0"` (leading space).
- **Name that matches nothing**: `unreal_material6 group @name=WindowWall` (singular; the producer
  WindowsCreateCopies emits `WindowWalls`, and only in the MR pass that runs after).
- **Style 04 has no option group** and reads Style 03's `twist3/taper3`; the "Style Two/Three Options" folders
  have internal names `BuildingStyleOneOptions_1`, `_1_1` (copied folder ids).
- Ranges contradict defaults: `MainModuleWidth` default 10, range 0–5; `BldCornerSize` default 100 = full width.
- No T1 fused literals; no absolute paths.

## 5. Interface
63 parms: building style, Material/UV/tool toggles, sizes, roof (3 styles + guard rail + barrel), window lit pattern
("Random Values", "Select N of M", "Offset" — promoted Group Range parms keeping their default names
`newparameter4/5/7`, `selectoffset1`), twist/taper, side supports (with `newparameter`, `newparameter2/3`
"Curve Scalar" names), seven colours, Style Two/Three groups, Tool Options. Leftover default names (`newparameter*`,
`dist2`, `div2`, `scale`, `divs`, `segs`) are the "promoted defaults" pattern (I counter); renaming any is a breaking
change for saved scenes. Parms that only work in some styles: `MaterialStyle`, `AddSideSupports`, `AddGuardRail`
(Style 01), `UVStyleMenu`/`LightmapsOn`/`VisUV` (not Style 02), `SideTowerRadius`, `twist2..3`. A user cannot control:
door count/position/size, window type, mullions, spandrels, wall between windows, setbacks, podium, crown/spire,
mechanical floors, per-side facades, seeds.

## 6. Limits of the design as built
1. **Four fixed plan shapes** (rectangle, rectangle + side towers, bowed-corner, ellipse); no input footprint, and the
   nested BuildingFootprintGenerator is not connected.
2. **Prismatic shaft**: one outline extruded to full height; variation only by a global Bend twist/taper — no
   setbacks, podium/tower split, tiers, crowns, or tapering by floor groups.
3. **A module is a window panel**: glazing is an inset grid on every module face (inset 0.5); no spandrel/column
   expression, no curtain-wall mullion grid, no window types.
4. **Facade detail only in Style 01** (doors, WindowsCreateCopies); Styles 02–04 are LR-level massing with panels.
5. Window lighting baked into names (`WindowsLit`/`WindowsUnlit`) and colours, not data.
6. One roof per building from three types; guard rail always on in Styles 02–04; no rooftop equipment.
7. Corner support curves assume a centred rectangle; GroupWalls-style axis tests (spread 0) misclassify the bowed
   and elliptical styles' faces *(inferred)*.

## 7. Cross-tool contract
**(a) Nested HDAs.**
| type | n | where | driven |
|---|---|---|---|
| `AB::DoorsCreateCopies::1.1` (**stale**; 1.2 exists) | 2 | `Skyscraper_01/CreateBuilding_MR/Process_GF/DoorsCreateCopies1`, `DoorsCreateCopies3` | `WinWallSides 2`, `DoorHeight 6` (typed) |
| `AB::WindowsCreateCopies::2.0` | 3 | MR `Process_GF`, `Process_MF`, `Process_TF` | none |
| `AB::BuildingFootprintGenerator::1.0` | 1 | `Skyscraper_01/CreateFootprint/buildingfootprintgenerator` (unwired) | `BuildingDepth 91.7`, `BldCornerSize 10` |
| `AB::GroupWalls::2.0` | 1 | Style 02 floors | none |
**(b) Consumed by name.** `@name=BuildingRoof @name=BuildingWalls @name=GuardRail` (MR `delete1/2`, own);
`@name=GF_Planes`, `MF_Planes`, `TF_Planes` (MR, produced by LR's name-from-groups Name SOP); `@name=WindowPlanes`,
`@name=WindowWalls` (from WindowsCreateCopies); `@name=BD_GuardRail @name=RF_GuardRailSupports` (LR `delete7/10`) —
note `delete11` uses the same strings as **groups**; UE groups `@name=BuildingRoof|BuildingWalls|GuardRail|WindowWall`.
Groups: `GF_Base MF_Base TF_Base TP_Base BuildingBase RoofPlane BuildingCorners CornerPts CornerSupportCurves
SupportCurves x1 x2 z1 z2 FrontWall FrontDoorPlanes RandomDoors WindowsLitBase MF_WindowGlass MF_WindowFrames
MF_WindowGlassLit *WindowGlass *WindowFrame color_255_0_0`. Point attribs `WindowWidth`, `WindowHeight`; parms of
siblings read by `ch("../switch1/input")`, `ch("../switch11/input")`, `ch("../transform7/tx")`.
**(c) Emitted** `s@name` (Style 01, live MR path): `BuildingWalls`, `BuildingRoof`, `GuardRail`, `WindowWalls`,
`WindowsLit`, `WindowsUnlit`, DoorsCreateCopies 1.1 door zones (inferred `DoorGlass`, `DoorFrame*`, `Backplate`,
`PullBar` — 1.1 not studied), plus any group-derived names from `name1`. Style 02: `GF_/MF_/TF_WindowsLit`,
`*_WindowsUnlit`, `GF_/MF_/TF_WinodwFrame` [sic], `GF_/TF_BuildingCorners`, `TP_Walls`, `BuildingBase`, `RoofPlane`,
`GuardRail` (opname attribcreates). Styles 03/04: groups and `Cd` only, plus the guard-rail Name SOP. Against the
standard: `BuildingWalls` → `Walls`, `BuildingRoof` / `RoofPlane` → `Roof`, `WindowsLit`/`WindowsUnlit` (state in
name), `WinodwFrame` misspelt, level-prefixed names. Unreal: `unreal_material` (Style 01, literal `/Game/...`
paths, not parms), `uv1`/`uv2`. No packing, no instancing attributes.
**(d) If a nested tool renames.** WindowsCreateCopies renaming `WindowPlanes` → no lit/unlit windows;
`WindowWalls` → MR walls vanish from `ProcessWalls/delete5`. A DoorsCreateCopies 1.1 → 1.2 bump changes which door
zones survive (1.2 added `DoorFrameMetal`). Renaming `RoofPlane` breaks the LR roof rename and RooftopProcessor.

## 8. Lessons
- Keep: extrude-with-divisions for storeys (fast, one node) and the measured front-door box.
- Collapse the four copied styles into **one pipeline with a plan-shape input** (BuildingFootprintGenerator output 0
  or a curve) and per-style parameter presets; today every fix must be made four times and has not been (Style 02
  has no Output; guard rail/supports constants differ per style).
- Replace "module = window panel" with the WindowsCreateCopies + WindowGenerator chain DowntownBuilding uses, or a
  curtain-wall operator (mullion grid, spandrel band, column cover) — the single biggest gain in realism.
- Add massing operators: podium + tower, setbacks every N floors, crown; drive them from the same footprint.
- Fix the dead and inconsistent controls (`AddBuildingBase`, `AddSideSupports` in 03/04, `MaterialStyle` Unity,
  `@name=WindowWall`) and promote a seed for every `sort`.
- Delete `RN_bld_001`/`RN_BLD_001` (hand-edited prototype with an above-root reference) and bump DoorsCreateCopies
  to 1.2.
