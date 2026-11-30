# Study: AB::RoadSimpleGenerator::3.4 — five road types in one HDA (slated to split)

Source `Sops/WorldBuilding/AB.RoadSimpleGenerator.3.4.hda` (modified 2026-11-30, commit `8398a82`:
material group strings follow the pole tool's new `_` zone names), 2,330 nodes in 82 subnets; versions
2.0–3.4 are all on disk. Description `networks/RoadSimpleGenerator.md`; check
`networks/RoadSimpleGenerator.check.md`: FAIL 36 (live 8), REVIEW 124, INFO 153; 111 findings in dead
branches. Pass 2, group C.

## 1. What it makes
A road/rail corridor along input curve 0: `RoadType` 0 Roadway (`CreateRoad`), 1 Highway
(`CreateHighway`), 2 Freeway (`CreateFreeway`, elevated deck on columns), 3 City Rail (`CreateCityRail`,
elevated deck + track + tunnel), 4 Train Track (`TrainTracks`, ballast terrain + ties + rails). Each branch is
a subnet ending in `RoadOut`/`HighwayOut`/`FreewayOut`/`CityRailOut`/`TrainTracksOut` (root `switch5`
by `RoadType` → `output0`) and a second output `*Curves` (root `switch6` → **`output1`**).

## 2. Interface
`MaterialStyle` (Principled/Unreal), `UE_Attributes`, `Pack`, `RoadType`, then per-type sections shown by
`hidewhen { RoadType != N }` labels (no folders), and Unreal material path strings per type
(`Road_*`, `ConcreteMat`, `IBeams_UEMat`, `Rails_UEMat`, `RoadMainMat`, `RoadSidesMat`, `UE_MAT_Lanes`,
`UE_MAT_Median`, `TrainTracks_*` — the last three defaults are the placeholder
`relative/path/to/shader/inside/Unreal/project`). Prefixes partly namespace the types (`RD_`, `UP_`,
`FWY_`) but not consistently (`RoadWdth`, `MedianLeft`, `NumberOfColums`).
**Parm-to-branch mapping (from `ch()` readers):** `RoadWdth`, `RD_AddUtilPoles`, `UP_length` → Road *and*
Highway; **`HighwayWdth` has no reader** (Highway uses `RoadWdth`, which is hidden when `RoadType == 1`);
City Rail reads `FWY_FreewayWdth`, `FWY_SideHeight`, `FWY_MainRoadArcHeight` — **all hidden unless
`RoadType == 2`**, so City Rail is driven by parms the user cannot see. Dead: `HighwayWdth`, `MedianLeft`,
`MedianRight`, `freq`/`offset`/`amp`/`rough`, the `Wood` ramp. `Road_Concrete`'s default is two paths
concatenated (corrupt string).

## 3. Shared front end and per-branch construction
Root: `CurveIn` (input 0) → `switch4` (`npoints == 0` → fallback `line1` 1000 m) → `resample1` (3 m,
tangent `N`) → `attribwrangle1` (flattened `N` → `v@right`, `v@up`) → `MasterCurveIn` null. **Every branch
object-merges `../../../MasterCurveIn`** (Freeway/CityRail/Train via an identical 5-node `InjestCurve`).
**Roadway** (`CreateRoad`, C1 throughout): `CreateMainRoad` sweeps a `RoadWdth` line along the master
curve (`OUT_NURBS_ROAD`, `polyextrude2` thickness, zones `RoadTop`/`RoadBottom`/`RoadSides`) and a
`RoadWdth + 3` line → `EdgeCurvesOut_01` (pole rows); `StreetCurves` carves centre/outer lines from
`OUT_NURBS_ROAD`; `CreateRoadDetails` (167) builds lane lines, centre line, divider and reflectors by
carve/resample/copy along those curves; `CreateUtilityPoles` = the same poles-and-wires network as
`AB::UtilityPoles::2.0` (see that study); `SideRailsCurves` → `CreateSideRails` (rail profile
`RailCurveOut` copied per curve piece) and `CreateSidePosts` (`RailSupportOut_01` copied on rail
points). Assembly: `MainRoadOut` → `switch1` (+rails, **input 0**) → `switch2` (+posts, **input 0**) →
`switch_ADD_UT_POLES` (`RD_AddUtilPoles`) → `switch_AddFreewayDetails` (input 1, + details) →
Principled `material1` (empty) / `UE_MAT_*` chain by `MaterialStyle` → optional `pack1`.
**Highway**: the same skeleton with `switch1/2 = 1` (rails and posts on), `CreateFreewayDetails` (153, a
copy of RoadDetails plus `RoadLinesYellow`), poles with `AddAttatchPoints off`, and **no `UE_MAT_*`
chain at the branch output**.
**Freeway**: `CreateFreewayProfile_01` builds the deck cross-section from Add SOP segments, each a named
group (`SideOutside1/2`, `SideTop1/2`, `SideInside1/2`, `Road`, `RoadEdge1/2`, `Underside`,
`UndersideForSupports`) → `sweep1` along the curve → `OUT_NURBS_ROAD` → **derived rails**: delete a
profile group + `carve` → `RoadEdgeCurvesOut`, `EdgeCurvesOut_02`, `RoadCenterLineOut`,
`SideSupportCenterlinesOut`, `UnderSideOut` → secondary parts placed on them: `CreateSideSupports`
(posts from `RailSupportOut_02` + swept rails), `CreateUnderSupports` (columns spaced by
`FWY_ColumnSpacing`, dropped to the ground by `ray1` onto a `RayPlane` bound; `NumberOfIbeams` I-beams
from nested `MetalExtrusionMaker1` swept along carved curves), `CreateMedian`, `CreateLanes`; `knife1`
(clip) → `null1`. `output1` = median centre line + road edges + lane lines, `ends` → `resample1`.
**City Rail**: Freeway's profile/cleanup/supports copied, plus `CreateTrack` and `CreateTunnel`; materials
via an unlocked nested `AB::MaterialAssignments::1.0`. **Train Tracks**: `CreateTrack` (ties + rails along
the curve) + `TrackTerrain` (ballast), materials `RailroadTies`/`RailroadTrack`/`Terrain`.

## 4. Hard-surface / layout technique
A1 everywhere: **a 2D cross-section swept along the master curve**, then *named profile segments become
named surfaces and extractable curves*. Candidate ASSEMBLY pattern **"profile groups → derived rails"**:
name each profile segment, sweep once, recover any longitudinal line (edge, centre, underside) by deleting
the other groups and carving, then decorate along those rails (posts, columns, lane stripes, poles). Columns
use **ray-to-ground**. Spacing is by `resample` length (`UP_length*0.5` + every-other, `FWY_ColumnSpacing`).

## 5. How it stays procedural / findings
Live FAILs (8), all in Highway's rail parts: `CreateHighway/CreateRailCurve/curve1` (hand-drawn rail
profile, saved `.data`) + `edit1` (`.gdelta`), `CreateHighway/CreateRailSupport/subnet1/edit1` and
`polybevel1` literal edge list `p5-1 p6-2 ...`, `CreateRailSupport_02/blast1 290-337`,
`TrainTracks/TrackTerrain/subnet1/uvedit1` (`.gdelta`). Judgement: the guard-rail profile and post are a
**hand-modelled kit part** used as a sweep profile/instance — the same content-vs-generator question as the
PlantOns; acceptable as content, but it should live as one nested part (or a ProfileVEX), not three copies
(root `CreateRailCurve`, `CreateRoad/CreateRailCurve`, `CreateHighway/CreateRailCurve`, all identical).
`CreateRailSupport_02/transform1` `tx 0.2286 ty 0.6096` = 9 in / 24 in (inch-grid modelling).
Dead FAILs (28): `CreateMainRoad_02` (bypassed in Road, unwired in Highway), Road's rail copies (switches
at 0), root `CreateRailSupport_01/subnet1`, `CreateCityRail/CreateTunnel`.
R9 (6 live): `CreateHighway/.../AssemblePolesAndWires/attribwrangle5` reads a `Wires` ramp on
`/CreateHighway` that does not exist — real (silent 0). R7 (65): mostly `delete group 0/1` picking a side
of a sweep made in place and `group 1` middle points — acceptable by construction; `polyextrude7/11 group
2` in details and the Freeway `delete "1 2"` picks are brittle. R1: typed offsets `ty 0.001` (z-fight
lifts), `scale 2`, `ty -10`, `ty -2` (wire sag, Highway both sides), `tx 0.35`; TrainTerrain `tz ±2`,
`ty -0.25` — absolute, not derived from gauge/width. R4 (dead): `CreateFreeway/CreateLanes/object_merge2`
= `/obj/Road/RoadSimpleGenerator7/CreateFreeway/CreateMedian/Median` (scene path baked in). R5 (dead):
two unlocked `MaterialAssignments`. Carried from the pole copy: right-side `UtilityPoleGenerator1` reads
`main_height` from the left loop; correlated `seed 1` draws; `AssemblePolesAndWires/material1` group4 =
group5 = `@name=UtilityPole_HorizPoleWood` (MainPoleWood unassigned in Principled) — in both Road and
Highway copies.

## 6. Output contract
`output0` = the corridor. Zones (`s@name`): Road — `RoadTop`, `RoadBottom`, `RoadSides`, `RoadDivider`,
`RoadLines`, `RoadCenterLine`, `ReflectorBase`, `Reflector` (`CleanUpNames` folds the `*1` copies),
`SideRailMetal`, `SideSupportPost`, `Wires` + all pole zones; Highway adds `RoadLinesYellow`; Freeway —
`RoadMain`, `RoadMainEnds`, `RoadConcrete`, `RoadSides`, `FreewaySupportRail`, `SideSupportPost`,
`SupportBeam`, `SupportColumn`, `Ibeams`, `Median`, `MedianCtrLine`, `LaneStripes`, `LaneStripesEdges`;
City Rail adds `TummnelMain`, `TummnelGlowTubes` (sic); Train — `RailroadTies`, `RailroadTrack`, `Terrain`.
`UE_Attributes` adds `unreal_instance`/`unreal_output_name = @name`, `unreal_nanite_enabled 1`.
`output1` carries curves **only for Freeway** (Road/Highway/CityRail/Train `null1` have no input → empty).

## 7. Shared vs duplicated (input to the split)
Measured by identical (path, type, parms, inputs) nodes between same-named subnets:
- Identical copies: `StreetCurves` 15/15, `SideRailsCurves` 22/22, `CreateRailSupport` 12/12,
  `CreateRailCurve` 5/5 (x3), `CreateMainRoad_02` 24/24 (Road↔Highway); `InjestCurve` 5/5 (Freeway,
  CityRail, Train); `CleanUp_01` 32/32 and `CreateFreewayProfile_01` 54/55 (Freeway↔CityRail).
- Drifted copies: `CreateMainRoad` 83 of 91/99, `CreateSideRails` 62 of 74/83, `CreateSidePosts` 56 of
  66/68, `CreateUtilityPoles` 88 of 132/157 (Highway's is the older one: no attach points, ramp refs),
  `CreateWires` 35 of 49/59, `CreateSideSupports` 29 of 37/38, `CreateUnderSupports` 32 of 51/75,
  `CreateTrack` 11 of 43/60 (CityRail↔Train), `CreateFreewayProfile_01` 30 of 39/55 (Road/Highway's
  dead inner copy vs Freeway's).
- Truly shared (one instance, read by all): only the root master-curve front end and `RailSupportOut_01/02`.
Recommendation (inference): the split should first extract **one** nested curve front end, one
cross-section-sweep + derived-rails core, one poles-and-wires (already `AB::UtilityPoles`), one rail kit
(profile + post), and one details/markings HDA; Road and Highway are one tool with a preset.

## 8. Weak spots
Duplication with drift (above); parms hidden from the type that reads them; empty second output for four
types; Highway with no Unreal material pass; 2,330 nodes cooked under one switch.

## 9. Cross-tool contract
(a) Nested: `AB::UtilityPoleGenerator::3.0` x4 (Road 2 with `WorkMode 1`, `main_height`,
`h_wood_number`, `AddLightScript`, `AddTransformerScript`, `rot_porclain 0`; Highway 2 with
`AddAttatchPoints off`, no height); `AB::GroupWalls::2.0` x4 (`CreateRailSupport_02` x3,
`TrainTracks/CreateTrack` x1 — a building helper used for face grouping); `AB::MetalExtrusionMaker::2.0` x1
(`CreateFreeway/CreateUnderSupports/MetalExtrusionMaker1`: `width/height/thick =
ch("../../../Ibeams*")`); `AB::MaterialAssignments::1.0` x2 **unlocked** (CityRail, Train).
(b) Consumes from the pole tool: groups `curvePoint*`, `A`, `B`; names in `UE_MAT_*` lists (exact strings as
in the UtilityPoles study: `UtilityPole_HorizPoleWood`, `UtilityPole_MainPoleWood`,
`UtilityPole_Bracket_002`, `VertConnector_001_MetalBottom`, `VertConnector_001_PorclainTop`,
`VertConnector_001_PorclainMiddle`, `Transformer_001`, `StreetLightArm`, `StreetLightCase`,
`StreetLightEmit`); from MetalExtrusion: `profile_*` attribs (not deleted here). From the input curve:
nothing named (only `P`).
(c) Emits the zone lists in §6, `unreal_material` strings from parms, optional `unreal_*` instancing attribs,
packed prims by name when `Pack`; `output1` curves (Freeway). No street signs or GraphicSigns are nested —
signs are not part of this tool (the T-Bone road signs came from elsewhere; inference).

## 10. Lessons for building in Jordan's style
- One master-curve front end (fallback curve, `right`/`up` frame) read by every type is right — make it the
  only copy and nest it.
- Build cross-sections as named segments; sweep once; derive every rail by group + carve; decorate on rails.
- A type switch must not hide the parms that type reads; give each type its own folder or tool.
- Never copy a sub-network between branches — nest it, or the copies drift (measured above).
