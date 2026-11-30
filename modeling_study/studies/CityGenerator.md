# Study: AB::CityGenerator::2.5 — buildings on lots, by size class and LOD

Source `Sops/CityGen/AB.CityGenerator.2.5.hda`, 2,143 nodes in 71 networks, **no nested HDAs** (every
part is inlined). Description `networks/CityGenerator.md`; check `networks/CityGenerator.check.md`:
**FAIL 0**, REVIEW 14, INFO 55; 7 findings dead. Pass 2, group C.
Scope note: building tools are out of scope until Jordan writes up their problems; this study covers the
tool as a **layout/assembly** system (how lots are classified, sized and turned into building instances,
what goes in and out) and only summarises the facade construction.

## 1. What it makes
Procedural buildings, one per lot polygon of the input: five size classes (Skyscraper `SC`, Extra Large
`XL`, Large `LG`, Medium `MD`, Small `SM`), each built from ground floor, mid floors, top floor, top and
roof modules, at three resolutions (`CreateBuilding_HR`, `_MR`, `_LR`). Outputs: `output0` = the
`ViewMode` view (Proxies / Color Coded / Color By Building / Final), **`output1` = MR buildings packed**
(`delete3` keep `MR_*` → `divide2` → `pack2`), **`output2` = HR buildings packed** (`delete4` keep
`HR_*` → `pack3`). An LR branch (`delete2` keep `LR_*`) and a roofs-only branch (`delete1` keep
`@name=*_Roof`) are built but feed no output.

## 2. Interface
`ViewMode`, `vis_uv`, `turn_off_color` (both `hidewhen { work_mode == 1 }` — **`work_mode` is not a parm of
this asset**, copied from BlocksRGB), then per class ten **min/max `vector2` ranges** (`SC_MainModSize_HR`
6–16, `SC_GroundFloorHeight_HR` 6–20, …, `SM_DoorHeight_HR` 3–4), a "General Building Option" block
(`Gen_*`), and `HeightStyle` (Ramp / Radial / Point) with `MainHeightRamp`, `HeightRampMult`. Class
prefixes namespace the parms (F-section convention). **No reader:** `vis_uv`, `turn_off_color`,
`LG_CornerSize_HR`, and six `Gen_*` ranges (`Gen_CornerSize`, `Gen_GroundFloorBelowWindows`,
`Gen_RoofDepth`, `Gen_GroundFloorWindowHeight`, `Gen_WindowInset`, `Gen_DoorHeight`). No seed parm.

## 3. Layout and assembly (what drives what)
Intake: `process_intake/IN` (the asset input) → `BUILDING_PLANE_IN` (`switch1 input 1` = **all input
polygons**; the `@name=BuildingLots` filter `delete2` is bypassed), `SIDEWALKS_IN` (drops `BL_sidewalk`,
`@name=LargeRoad`), `BLOCKS_IN`. `PreProcessBlocks`: `partition1` rule
`color_`rint(@Cd.r*255)`_...`` → keep six exact colours → groups **`black`, `blue`, `green`, `cyan`,
`red`, `yellow`** (the lot colour is the class id).
`ProcessBuildingPlanes`: `prep_split_planes` takes `black` and `green` lots, shuffles prims
(`sort` `primsort seed`, seed 0) and drops ranges (`grouprange` 1-of-4 → `blackDeleteRange`,
`GreenDeleteRange`) = open space; `createVaryingSpace` insets each lot by a point attribute `bldAdjust`
(setbacks); `bound` per lot → `BLD_PLANES_OUT`.
`ProcessBuildingHeights`: `attribrandomize1` prim **`NumberOfFloors` 5–100 (seed 8253)** shaped by
`HeightStyle`: `RampBasedHeight` (ramp VOP), `RadialBasedHeight`, `PointBasedHeight` (scatter height
centres, `get_max_distance_per_pt`, `get_radiant` falloff) → class by area: `LotsSmall` `@area < 1000`,
`LotsMedium` `< 6000`, `LotsLarge` `< 12000`, else `LotsXtraLarge`; `PlanesToSkyscrapers`
`@NumberOfFloors > 10`.
`CreateBuildings`: per class, `attribrandomize` nodes (`AR_MainModSize_SC`, `AR_GroundFloorHeight_SC`,
… 45 in HR) draw each building's module sizes **from the class's min/max parm pair** (`min =
ch("../../../../SC_MainModSize_HRx")`, `max = ...HRy`) — **every AR node uses `seed 2430`**, so all size
attributes of one building come from the same random stream (correlated; inference). Each class subnet
(`OutToSkyscrapers`, `OutToXtraLarge`, `OutToLarge`, `OutToMedium`, `OutToSmall`) builds floors by the
module sizes (`CreateGroundFloor`, `CreateMidFloors`, `CreateTopFloor`, `CreateTop`, `CreateRoof`,
each copied five times in HR as `…1..4`) → `*Out` nulls → merge → `Process_HR/MR/LR` → `ApplyFinalColors`
(colour by `@name=*Windows*`, `*WindowsLit*`, `*Roof`) → `switch4` (`ViewMode`).

## 4. Technique (summary)
Facades are module grids: floor bands resampled into window/corner/door modules sized by the per-building
attributes, window planes inset, parapets/guard rails on roofs (`HR_Parapet`, `HR_GuardRail`). Lot
handling is the reusable part: **colour-as-class-id input**, **area thresholds → size classes**,
**attribute ranges per class → per-building attributes → geometry**.

## 5. How it stays procedural / findings
No hand edits, no frozen geometry. REVIEW: R7 x8 `polyfill groups 0` on roof caps (the polyfill's single
patch — acceptable); R7 `PointBasedHeight/delete1/2/5 group 0/1/2` (scatter points by index, partly dead);
R7 dead `process_building_planes/delete1 group 5` (bound face — acceptable); R3 `divide2/3` sizes (false
positive). Not flagged, real:
- `AR_GroundFloorHeight_SC min` reads `ch("../../../../SC_GroundFloorHeight_HRx")h("../../../../SC_MidFloorHeight_HRx")`
  — an expression with trailing text that cannot parse as extracted (corrupted expression or extractor
  artefact — same signature as SmallBridge `transform1` and GraphicSigns `knife6`; verify in Houdini).
- Same seed (2430) on all size randomizers; no exposed seed.
- HR repeats the five floor sub-networks per class (`CreateGroundFloor` … `CreateGroundFloor4`, 55 nodes
  each); HR vs MR/LR copies share only 28 of 54–55 nodes (`CreateGroundFloor`), 12 of 25–27
  (`CreateMidFloors`), 5–6 of 8–42 (`CreateRoof`) — three drifting LOD implementations.
- Three unused outputs' worth of work (LR, roofs) cooked every time.

## 6. Output contract
`s@name` = **node name of the stamping `attribcreate`** (141 `opname(".")` stamps): HR — `HR_GF_Corners`,
`HR_GF_SolidWalls`, `HR_GF_DoorWalls`, `HR_GF_WindowWalls`, `HR_GF_WindowPlanes`, `HR_GF_WindowBase`,
`HR_GF_AboveDoors_*`, `HR_MF_Corners`, `HR_MF_WindowWalls`, `HR_MF_WindowPlanes`, `HR_TF_WindowWalls`,
`HR_TF_WindowPlanes`, `HR_CornersTop`, `HR_WallsTop`, `HR_Parapet`, `HR_GuardRail`, `HR_Roof`; the same
families with `MR_`/`LR_` prefixes, plus `LR_WindowsLit`, `LR_WindowsUnLit`. These are **LOD-prefixed
names, not the zone vocabulary**. `UE_Attributes` switches are hard-set on (`input 1`):
`s@unreal_instance = @name`, `s@unreal_output_name = @name`, `i@unreal_nanite_enabled = 1` (seven
wrangles). Outputs 1 and 2 are packed (one packed prim per piece after `divide`); groups `HR_*`/`MR_*` are
what the output splits key on.

## 7. Idioms
**Colour-coded lots → partition by exact colour** · **area thresholds → class groups** · **min/max vector2
parm pairs feeding `attribrandomize` per class** · **LOD prefix in zone names, split to separate outputs** ·
**view-mode switch output 0 + product outputs 1..N**.

## 8. Weak spots
No nesting (2,143 inlined nodes, LOD copies drifting); class × LOD duplication; zone names not standard;
correlated seeds; dead parms and a `hidewhen` on a missing parm; outputs exist for MR and HR only.

## 9. Cross-tool contract
(a) Nests nothing. (b) **Consumes lot polygons whose `Cd` is one of six pure colours** (`0 0 0`, `0 0 1`,
`0 1 0`, `0 1 1`, `1 0 0`, `1 1 0`) — exactly what `AB::SubdivideLots` produces (`color2` constant ramp;
CityGridGenerator also sets SubdivideLots' `Ramp_Color` keys to red/green/blue/yellow/cyan) and black for
small lots (`AreaGroup`) — so CityGridGenerator output 1 → CityGenerator input is the intended chain
(inference from matching colours; no network wires them). Also reads names `BuildingLots`,
`BL_sidewalk`, `LargeRoad` (filters, one bypassed) and prim `area` (from SubdivideLots/measure).
(c) Emits the LOD zone names above, `unreal_*` attributes, packed MR/HR outputs. Downstream, SidewalkProcessor
deletes point attribs `BlockNumber bld_id colorid id` — `bld_id`/`colorid` are written by the
utility-pole/road wrangles, not by this tool (inference: SidewalkProcessor's delete lists are generic).

## 10. Lessons for an assembly tool in Jordan's style
- "Colour = class id" works as a contract only if it is written down; replace it with an int/string class
  attribute that both producer and consumer name.
- Per-class min/max ranges driving per-instance attributes is a clean pattern — give each attribute its own
  seed offset and expose a master seed.
- Build one floor/module network and nest it per class and LOD; never copy it five times.
- Emit standard zones (`Wall`, `Window`, `Roof` …) plus an LOD attribute, not LOD-prefixed names.
