# Pass 2 — group C summary (CityGen, WorldBuilding, CityHelpers, remaining Signs, SetDressing, PlantOns)

2026-11-30. Twenty studies in `studies/` (one per tool). Inputs: `networks/<Tool>.md` and
`networks/<Tool>.check.md` generated today. Grammar ids refer to `grammar/modeling_grammar.md` v001.
Candidate patterns proposed below are labelled **L** (layout), **AS** (assembly), **DC** (decorating),
**K** (construction) and **X** (checker/rule changes).

## (i) Tool table

| tool | nodes | dominant patterns | worst fragility | zones emitted (`s@name` unless noted) |
|---|---|---|---|---|
| BlocksRGB 1.0 | 499 | L-colour-map, AS-attribute-driven nested cook, B4 collapse-to-point | H5 `AOD::BlockSingle::1.3`; 13/26 parms dead; parks/wharf computed then dropped | `RoadAsphalt`, `RoadCrosswalks`, `RoadLines`, `ManholeSides` (+ BlockSingle's) |
| CityGenerator 2.5 | 2,143 | L-area classes, per-class min/max → attribrandomize, LOD outputs | 3 drifting LOD copies, no nesting; one seed for all size attribs; malformed `AR_GroundFloorHeight_SC` expression | `HR_*`/`MR_*`/`LR_*` facade names (e.g. `HR_GF_WindowWalls`, `HR_Roof`) |
| CityGridGenerator 1.4 | 979 | L-scatter→Voronoi, L-Manhattan, multi-output contract, nested SubdivideLots | Pattern 03 = hand-drawn street plan (316 of 319 FAILs); 4 unlocked nested HDAs; 22/40 parms dead | `BuildingLots`→`HighResLots`/`MedResLots`/`LowResLots`/`TriangleLots`, `BlockGroup_01..05`; groups `OutsideCurve`/`CenterCurve`/`InsideCurve` |
| SingleBlockGenerator 2.0 | 499 | A2 corner skin, DC per-side prop chain, AS nested StreetSign/Hydrant | 397-node flat root; 4 duplicated side chains; unseeded `rand($PT)`; nests old StreetSign 2.0 | `BuildingBlock`, `Sidewalk`, `SidewalkCorner`, `SidewalkCornerCurb`, `SidewalkCurb`, `AntiSlipBase`, `AntiSlipPads` |
| SubdivideLots 2.0 | 87 | L-recursive bisection (Labs-derived), mark-don't-delete | 3 Labs nodes (2 reached only by expression) | none (`Cd`, `area`, group `AreaGroup`) |
| GrassGenerator 1.0 | 46 | A1 blade sweep, scatter by density | H1 painted mask; empty interface; `scale 50` on output | none |
| RoadSimpleGenerator 3.4 | 2,330 | A1 section sweep, AS-profile groups → derived rails, DC along rails | five branches with drifting copies; parms hidden from the type that reads them; Highway rail kit hand-modelled | `RoadTop/Bottom/Sides`, `RoadLines`, `Reflector*`, `RoadMain`, `SupportColumn`, `Ibeams`, `LaneStripes`, `RailroadTies/Track`, `Terrain`, … + pole zones, `Wires` |
| RoadTerrainGenerator 2.9 | 589 | L-classify-then-build (road vs bridge), curve-on-heightfield | H5 ×2 AOD types; hand rail profile/post | groups only (`road_top`, `side_rail_metal`, `BR_*` …); names `RD_utilityPole_0`, `RD_utilityWire_0` |
| UtilityPolesGenerator (AB::UtilityPoles 2.0) | 260 | AS-attribute-driven nested cook, attach-point wiring, sag | 42/59 parms dead; right-side pole reads left loop; dangling `polyextrude2` ref; MainPoleWood unmaterialled (Principled) | pole zones (`UtilityPole_*`, `VertConnector_001_*`, …) + `Wires` |
| SidewalkProcessor 1.0 | 72 | DC-edge filters, DC-side-normal facing, DC-shuffle pick, DC-area minus mask | empty SOP output; scene-name object merges; `@rand` never authored; Megascans paths | none (points: `unreal_instance`, `sub_type`, `orient`, `scale`) |
| GraphicSigns 2.0 | 143 | knife-band zones, carve-margins rows, C1 stage nulls | absolute knife heights on a sized panel; half the menu inert | none (groups `sign_top_header` …) |
| RoofTopSignGenerator 4.8 | 596 | A7 nested MetalExtrusion with ratio sizes, B5 N+1 spacing, matchsize text | `PostType`/`HorizSupportsType` only work if the node is named `RoofTopSigns2`; `.gdelta` on 4 uvtransforms | `RoofSignVerticalPosts`, `RoofSignHorizonatlSupports` (sic), `RoofSignFooter`, `SignFront/Back/Frame/Neon`, `Lightbulb*`, `HW_*` |
| SignHighway (file 2.0) | 236 | reference-null spine (`SignIn`), A7, UV tile per part | three-way version identity; dangling `ModernBillboard` reference; Principled menu entry does nothing | `SignFront`, `SignMetal`, `*SupportsMetal`, `SignPlatformMetal`, `LightCasing`, `LightEmit`, `LightPipeMetal`, `WhiteReflective` |
| CeramicPotGenerator 1.0 | 71 | revolve a half-profile | hand-drawn inch-grid profile; edited variants; seams/inside by literal lists | `inside_vs_1..4`, `outside_vs_1..4` (inferred) |
| HangingClothGenerator 1.5 | 103 | K-sim-to-rest (Vellum), segment-and-shrink, stage subnets | output follows `$F`; keyframed wind; rope dropped by hard switch | `cloth<N>` (inferred), `rope` |
| HayBaleGenerator 1.0 | 57 | K-knife-pair band, edge-mask → displacement | no size parms (only tool with 0 findings) | none (groups `HayBale`, `HayBaleStrap`) |
| SmallBridgeGenerator (file 0.5) | 48 | K-segment-and-shrink planks, 3-point arch | hand-dragged bounding-box group places posts (missed by checker) | none |
| WoodenPierGenerator 1.0 | 75 | segment-and-shrink, knife-pair band | `edit1` hand-moved plank; index blast; baked scene transforms | none |
| ArchitecturalPlantOns 2.0 | 748 | hand poly modelling recorded as nodes; unit-size normalisation; HR/MR/LR | 351 live FAILs (content kept as live edits) | none |
| PlantOnsFuturistic 2.0 | 138 | library picker over stashed content; unit-height normalisation | content stored twice (locked File + Stash); two menu types unbuilt | none |

## (ii) Proposed grammar additions / changes (with evidence)

**Assembly**
- **AS1 Attribute-driven nested cook.** Write per-instance variation as point attributes, then for-each over
  points and let the nested HDA's parms read `point("../foreach_begin", 0, "<attr>", 0)`; copy the result
  to the point. UtilityPoles `CreateUtilityPoles/UtilityPoleGenerator2` (`main_height`, `AddLightScript`);
  SingleBlock `StreetSignGenerator1` (`pole_hgt = SignHeight`), `switch2` (`InputSwitch` picks hydrant vs
  sign); BlocksRGB `process_blocks/BlockSingle1` (`BlockLength = Depth`, `BlockWidth = Width`). Costs one
  HDA cook per instance; prefer packed variants + instancing when the variant set is finite.
- **AS2 Measure the slot, collapse to a point.** `bbox(D_XSIZE/D_ZSIZE)` → attribs, `xform scale 0` about
  `$CE*` + `fuse` → one point per slot (B4 generalised from attach points to slots). BlocksRGB
  `process_blocks/attribcreate1/2` + `transform1`; SignHighway `transform15/16` (supports → midpoints).
- **AS3 Reference null as assembly spine.** One null (the main panel) that every part measures with
  `bbox("../SignIn", …)`. SignHighway `SignIn`, `PlatformPlane`.
- **AS4 Parent reads child HDA parms.** `ch("../MetalExtrusionMaker1/width")`, child sizes as ratios of the
  parent member (RoofTopSign `MetalExtrusionMaker2/3` `*0.98`, `*0.5`, `*0.9`; SignHighway `copy1`).
- **AS5 Profile groups → derived rails.** Build a cross-section from named segments, sweep once, recover any
  longitudinal line by deleting the other groups + `carve`, then decorate along it. RoadSimple
  `CreateFreeway/CreateFreewayProfile_01` (`SideOutside1`, `Road`, `Underside` …) → `RoadEdgeCurvesOut`,
  `SideSupportCenterlinesOut`, `UnderSideOut`; Road `CreateMainRoad` `EdgeCurvesOut_01` (`RoadWdth + 3`).
- **AS6 Multiple outputs as products.** One output per deliverable, each a contract. CityGrid outputs 0–3
  (preview / lots / blocks / curves); RoadSimple `output1` curves; CityGenerator outputs 1/2 (MR/HR).
- **AS7 Attach-point graph wiring.** Nested part publishes attach points in groups (`curvePoint*`, `A`,
  `B`); assembler groups them per instance (`Inst_<id>`) and connects i→i+1 in VEX; spans sag by
  dropping the midpoint before resampling. UtilityPoles `CreateWires/conditional_wire_creation`,
  `transform1`; RoadTerrain `create_vert_supports/wire_droop_height`.
- Change to **A7**: record that nesting by *type version* goes stale (SingleBlock nests StreetSign 2.0;
  RoadTerrain nests the AOD pole tool) and that **unlocked** nested HDAs (CityGrid ×4, RoadSimple
  `MaterialAssignments` ×2) stop receiving fixes.

**Decorating (SidewalkProcessor generalised)**
- **DC1 Run → candidate points:** explode edges (`carve allubreakpoints`) + `f@length`, threshold groups
  (`@length < 12`, `< 200`), shrink 0.9 about centroid to clear corners, `resample` by length = spacing.
  SidewalkProcessor `primitivewrangle1`, `GroupSmallPrims`, `GroupMediumrims`, `primitive1`, `resample2`;
  SingleBlock `carve` 0.1–0.9 per side.
- **DC2 Facing from a ribbon's side normal:** extrude the run upward, take point normals, keep the ground
  row, `orient = quaternion(lookat(N, 0, up))`. SidewalkProcessor `polyextrude2` → `normal2` →
  `groupexpression1 @P.y > 3` → `attribwrangle9`.
- **DC3 Sparse random pick:** shuffle (`sort` by seed) + `grouprange` 1-of-N. SidewalkProcessor
  `sort1`/`KeepPts1`; SingleBlock `sort2..4`/`KeepPts2..4`; CityGenerator `prep_split_planes`.
- **DC4 Area decoration:** big grid minus boolean of the inputs minus a bounding object, then
  `scatteralign`. SidewalkProcessor `boolean1`, `DeleteStreets`, `scatteralign2`.
- **DC5 Asset choice as data:** string array indexed by a random attribute → `unreal_instance`
  (SidewalkProcessor `attribwrangle3/8/10`) — must author the random attribute itself.

**Layout**
- **L1 Recursive split** (feedback for-each around a per-piece for-each, seed × iteration). SubdivideLots.
- **L2 Density → scatter → Voronoi blocks**; **L3 Manhattan-metric nearest point** (grid-like blocks).
  CityGrid `CreatePattern_001`, `CreatePattern_002/ManhattenDistance3/Manhattan_Dist`.
- **L4 Colour map / colour as class id** → `partition` by `rint(Cd*255)` → connectivity → bound.
  BlocksRGB `intake/process_grps/partition2`; CityGenerator `PreProcessBlocks/partition1`.
- **L5 Area thresholds → class groups** (`@area < 1000/6000/12000`), per-class min/max ranges.
  CityGenerator `ProcessBuildingHeights`, `AR_*`.
- **L6 Classify-then-build along a curve** (terrain projection, slope/height classification, `split`).
  RoadTerrain `curveAnalysis/bridgeFinder`.
- **L7 Fallback geometry when an input is empty** (`switch` on `npoints(input) == 0`). RoadSimple/UtilityPoles
  root `switch4` → `line1` 1000 m.

**Construction**
- **K1 Segment-and-shrink boards:** resample → carve all breakpoints → `primitive` scale about centroid (ratio)
  → extrude. SmallBridge `carve1`/`primitive1` (0.57), WoodenPier (0.934), HangingCloth (0.79),
  GraphicSigns info lines (`top_line_size`). Four tools — a strong pattern.
- **K2 Knife-pair band:** two knives whose origins are linked by `ch()` cut a band that becomes a strap /
  colour zone. HayBale `knife1/4`, WoodenPier `knife1..4`, GraphicSigns `create_graphics_base`.
  Must use fractions of the measured size (GraphicSigns uses absolutes — bug).
- **K3 Sim-to-rest:** procedural rest + derived pins → Vellum → `timeshift` to a frame parm. HangingCloth.
- **K4 Normalise library pieces to unit size, back on z = 0** (`s = 1/$SIZEX` or `1/$SIZEY`).
  ArchitecturalPlantOns `ad_plant_on_001/transform1`; PlantOnsFuturistic `transform20`.
- **K5 UV tile per part** (`uvtransform t = 1..6`). SignHighway; CeramicPot.

**Checker / rule list (X)**
- **X1** Reachability must follow node references inside expressions (`detail("../X")`, `point("../X")`,
  `ch("../X/parm")`): SubdivideLots' Labs colour nodes are marked dead but are live via
  `switch1`'s `detail("../promote_cd_to_detail", …)`.
- **X2** New FAIL: `groupcreate`/`group` with `groupbounding on` and literal `size`/`t` (hand-dragged
  bounding box). SmallBridge `group1` (`size 0.5008 1.4514 5.2987`).
- **X3** New REVIEW: references that climb above the asset root or into another tool's network —
  RoofTopSign `../../../../RoofTopSigns2/HorizSupportsType`; SignHighway
  `../../../ModernBillboard/HorizSupports/...`; UtilityPoles `../../../CreateMainRoad/polyextrude2/translatey`
  (node missing); CityGrid `../../../../Road/color5`.
- **X4** New REVIEW: expressions with trailing text after a closing backtick/parenthesis (suspected
  corruption): SmallBridge `transform1` `ch("../arc_height")0000000000000002`; GraphicSigns `knife6`
  `…originy")9999999999999999`; CityGenerator `AR_GroundFloorHeight_SC` `…HRx")h("…`.
- **X5** New REVIEW: VEX reads `@rand` (or any attribute) never authored upstream in the asset
  (SidewalkProcessor); `v@orient` written as a 3-vector (UtilityPoles `attribwrangle10`, SingleBlock
  `attribwrangle1/5/9/11`).
- **X6** New REVIEW: interface parms with no reader, and menus whose Switch has fewer inputs than entries
  (GraphicSigns `sign_type`, SignHighway/RoofTopSign/BlocksRGB/SingleBlock `MaterialStyle` "Unity",
  PlantOnsFuturistic `PlantOnType`).
- **X7** Distinguish content from generators: a `stash`-only library (PlantOnsFuturistic) should report
  H2 as INFO when the stash is the only geometry source and the interface is a picker; `file` paths
  feeding only a `stash` are inert (H6 → INFO).
- **R1 false positives seen:** `scale 0` about `$CE*` (collapse idiom), pivot-only values on
  translate-only xforms (SmallBridge `transform1 pz`), `divide` brick `size` with `brick off` (R3).

## (iii) Cross-tool dependency list

Nesting (who nests whom; count; parms driven):
- RoadSimpleGenerator 3.4 → `AB::UtilityPoleGenerator::3.0` ×4 (`WorkMode 1`, `main_height`, `h_wood_number`,
  `AddLightScript`, `AddTransformerScript`, `rot_porclain`; Highway copies `AddAttatchPoints off`),
  `AB::GroupWalls::2.0` ×4, `AB::MetalExtrusionMaker::2.0` ×1 (`width/height/thick` from `Ibeams*`),
  `AB::MaterialAssignments::1.0` ×2 (unlocked).
- AB::UtilityPoles 2.0 → `AB::UtilityPoleGenerator::3.0` ×2 (same parms as Road).
- RoadTerrainGenerator 2.9 → `AOD::MOD::UtilityPoleKaker::2.5` ×1, `AOD::connect_and_partition::1.0` ×1.
- CityGridGenerator 1.4 → `AB::SubdivideLots::2.0` ×1 (unlocked; 8 parms passed through),
  `AB::ManhattenDistance::2.0` ×3 (unlocked), `AB::RadialFalloff::1.0` ×3, `AB::GroupWalls::2.0` ×3.
- SubdivideLots 2.0 → `labs::delete_small_parts`, `labs::color_gradient`, `labs::color_adjustment`.
- SingleBlockGenerator 2.0 → `AB::StreetSignGenerator::2.0` ×1 (`pole_hgt`, `PrimarySignGroup`,
  `SecondSignType2`), `AB::FireHydrantGenerator::2.0` ×1.
- BlocksRGB 1.0 → `AOD::BlockSingle::1.3` ×1 (`MaterialStyle`, `BlockLength`, `BlockWidth`, `AddStreetProps`).
- RoofTopSignGenerator 4.8 → `AB::MetalExtrusionMaker::2.0` ×4, `AB::HardwareMaker::2.0` ×1 (`FinalScale 0.5`).
- SignHighway → `AB::MetalExtrusionMaker::2.0` ×3. Nested by HighwaySignGenerator 5.0 ×3 as `AB::SignHighway::2.0`.
- PlantOnsFuturistic 2.0 → `labs::align_and_distribute` ×3 (preview).
- CityGenerator, GraphicSigns, SidewalkProcessor, and the SetDressing/Grass/PlantOns tools nest no AB types.

Name consumption (consumer ← producer: exact strings):
- UtilityPoles / RoadSimple ← UtilityPoleGenerator 3.0: groups `curvePoint*`, `A`, `B`; `s@name`
  `UtilityPole_HorizPoleWood`, `UtilityPole_MainPoleWood`, `UtilityPole_Bracket_002`,
  `VertConnector_001_MetalBottom`, `VertConnector_001_PorclainTop`, `VertConnector_001_PorclainMiddle`,
  `Transformer_001`, `StreetLightArm`, `StreetLightCase`, `StreetLightEmit` (producer converts `/`→`_` in
  `ZoneNamesLegal`; consumers updated in commit `8398a82` — consistent). Unmatched pole zones (no Unreal
  material): `UtilityPole_Bracket_001`, `UtilityPole_HandHolds`, `UtilityPole_StrapMetal`,
  `UtilityPole_Porclain_001`, `VertConnector_002_*`, `VertConnector_003_*`, `InteriorMetalSupports`, `MetalStraps`.
- RoadTerrain ← UtilityPoleKaker 2.5: `curvePoint_*`, `A`, `B`, `wire_pt`, `util_pole_wood`,
  `util_pole_horiz_wood`, `metal`, `porclain_ins`, `UT_topLine`, `h_line_top`; input 1 volume `height`.
- SidewalkProcessor ← CityGridGenerator output 3: group `OutsideCurve`; `@name=SidewalkGrids` (unwired
  consumer); deletes `SidewalkWidth`, `BlockNumber` (+ `bld_id colorid id length name Cd uv`). Also sibling
  scene nodes `SidewalksOut`, `SidewalksOut1`, `HeroAreas`; group `DeleteCurves` (no producer found).
- CityGenerator ← SubdivideLots (via CityGrid output 1): lot `Cd` ∈ {black, red, green, blue, yellow, cyan}
  as class id; `area`; filters on `BuildingLots` (bypassed), `BL_sidewalk`, `LargeRoad`.
- RoofTopSign ← HardwareMaker: `HW_Bolt`, `HW_Nut`, `HW_Washer` (Unreal list).
- SignHighway ← MetalExtrusionMaker: `profile_area`, `profile_loop` (deleted).
- HighwaySignGenerator 5.0 ← SignHighway: `SignFront` (renamed `SignFront_*`), other zones as in its study.
- BlocksRGB ← BlockSingle: output taken whole. SingleBlock ← FireHydrant: output taken whole, one
  `unreal_material` over all hydrant zones.

## (iv) Could not determine
- Whether the suspected corrupted expressions (X4) are in the assets or produced by the extractor — needs a
  live check of `SmallBridgeGenerator/transform1`, `GraphicSigns/create_graphics_base/knife6`,
  `CityGenerator/.../AR_GroundFloorHeight_SC`.
- Port meanings of some VOP outputs (Grass `attribvop2` output 4, HayBale `attribvop1` input 3) — inferred
  from wiring, not cooked.
- `sweep::2.0` default output type in UtilityPoles/RoadSimple `sweep2` (whether `EdgeCurvesOut_01` is two
  curves or a surface) — the `delete group 0/1` side picks assume curves (inference).
- Which scenes use SidewalkProcessor's `TB_*` caches, and whether the input curves carry `rand`.
- What AOD::BlockSingle 1.3 and UtilityPoleKaker 2.5 emit (their networks are not in group C).
- Who nests PlantOnsFuturistic / ArchitecturalPlantOns (no group-C tool does).
- Buildings construction inside CityGenerator was summarised only (buildings out of scope).
