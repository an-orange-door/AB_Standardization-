# Pass 2 — group A (Sops/BuildingProps) summary — 2026-11-30

22 studies in `studies/<Tool>.md`, written from `networks/<Tool>.md` + `networks/<Tool>.check.md` (generated
2026-11-30; no Houdini, no re-extraction). Everything below is offline reading; behaviour that would need a cook
is marked *inferred* in the studies.

## (i) Overview

| tool | nodes | dominant patterns | worst fragility | zones emitted (`s@name`) |
|---|---|---|---|---|
| AirConCondeserGenerator (op 3.0) | 90 | box + tube cutters, boolean subtract+intersect, for-each inset rings | fixed size, 5/7 parms dead, no zones | none |
| AntennaGenerator (op 3.0) | 24 | edge-ring extrude chain | **6 live H3 viewport edge rings** | none (groups `RoofAntennaMetal/Glow`) |
| AwningGenerator 2.0 | 127 | Add-SOP profile extrude, measured scallop spacing, skin, Cd-carried selection | dead "Entry Way" menu entry, typed −2.3 overshoot | `AngleSupports`, `AwningCloth`, `AwningUpperMetal` |
| BalconyGenerator 2.0 | 187 | nested MetalExtrusion beam, bbox footprint, framed-points skin rail | dangling `MD_metal_extrusion_maker1` ref (silent 0) | `Ibeam`, `MetalBackPlate`, `FloorPlate`, `Bannisters`, `BannisterMountPlate` (+`HW_*`) |
| BuildingLightGenerator 2.1 | 285 | sweep + carve-grow, section stacks, sphere-matched circles | 6 live H3 seams/bevel edges + drawn `curve::2.0` (checker miss) | `LightMetal`, `LightEmit`, `LightBase`, `LightMount`, `LightCover`, `LightMainPipe`, `LightBody`, `LightBodySupport`, `LightMainSupport`, `LightRotatorsX` |
| DomeGenerator 1.0 | 543 | section stack + skin, isoparm ribs + FancyCurves sweep, normalise-then-scale | unlocked FancyCurves with Edit SOP; Renaissance proportions drift | `DomeWallLower/Upper`, `DomeWallLowerTrim`, `VerticalTrimLower/Upper`, `DomeTopTrim`, `DomeCapDetail`, `Dome`, `DomeTopDetail` (Onion: none) |
| DoorGenerator 4.0 | 1071 | knife frame-and-panel, attach point on stile, mirror banks, prefix-namespaced parms | Speciality_02 hand model (186 FAILs); RollUp Edit SOP; menus selecting stubs | `DoorFrame`, `DoorGlass`, `Glass`, `Mullions`, `DoorPanel`, `DoorFrameMetal`, `RollUpDoor`, `DoorWood`, `DoorTrim`, `DoorFancyRivets` (+hardware) |
| ElectricalPropGenerator 2.0 | 513 | attach-point bus, copy-to-points, resample N+1 | constant switches hide options; pack never on | `PipeConnectorMetal`, `MeterGlass`, `MeterMetal`, `MetalRing`, `Pipes` |
| FireEscapeGenerator 2.0 | 296 | storey height measured from stair bound, footprint corner polylines | typed stair rise/run and ladder x (+"adjust" parms) | none (groups `FE_*`, `stairs`, `ladder`…) |
| LadderGenerator 2.0 | 93 | expression profile + polywire + boolean, collision proxies | metal variant unnamed | `LadderRung`, `LadderSupports` (metal: group `ladder`) |
| LargeWalls 1.0 | 217 | hand poly-modelling as node history; UDIM-by-group | **70 live FAILs, zero parms, 78 R9 refs above root** | none (UDIM groups `rampart_01_100n`, `tower_detail_10nn`) |
| LowWalls 1.1 | 282 | mirrored typed profile swept on raised path, box copies | live Edit SOP; `attribdelete primdel "* copynum"` wipes `name` | intended `PostBase`, `PostTop`, `WallUpperDetail`, `WallLower`, `WallTop` — wiped (inferred) |
| ModernLightGenerator 1.0 | 112 | profile revolve, carve-fraction zones | three drawn `curve::2.0` profiles (checker miss) | `LightSmall_001_Body`, `LightSmall_001_Emit` |
| RoofVentGenerator 3.0 | 90 | inset/extrude, re-divide face into slats, bbox point stretch | `chamferEdge "p2-3 p11-10"`; half-wired colours; case-mismatched groups | `VentBody` + group-derived (`VentGrill`, `top`, `stripe`… inferred) |
| RooftopMechanicals 3.0 | 231 | knife + bounding groups, attach point carrying size attrs, seeded scatter → nested pipes | **Labs node on output**; typed knife origins | `MainBody`, `FanBezel`, `FanGrate`, `Pipes`, `PipeEnds` (+`HW_*`) |
| SateliteDishGenerator (op 3.0) | 65 | 3-CV parabola, revolve, offset shell | no parms; typed f/D, neck | none |
| SkylightGenerator 2.0 | 78 | expression gable profile, extrude divs = bays, inset chain, mid-isoparm rivets | material bindings to names that don't exist | `SkylightGlass`, `SkylightMetal` (+`HW_*`) |
| SolarPanelGenerator 3.0 | 96 | sample-and-measure subdivision, padded-bound boolean trim | no zones | none |
| StairGenerator 1.0 | 320 | master step box drives all flights, attach point on last tread | **3 live AOD nodes**, Edit SOP, `$JOB` File cache — all hidden as "dead" by the checker | none (groups `stairTreads`, `collision_geo_ucx_box*`…) |
| StairwayTops 3.0 | 378 | role-named faces, knife openings, placeholder → nested Door/ElectricalProp | partial material binding; dead UE string parms | `RoofTop`, `RoofSides`, `RoofInside`, `WindowSlats`, `WindowGlowPlane`, `ConcreteStep`, `DoorPlane`, `InsideWalls` (+nested) |
| WaterTankGenerator 2.0 | 379 | section stacks, nested TowerGenerator, ray-seat, overshoot-knife legs | Labs node; MaterialStyle token order differs | `WatertankRoof`, `WatertankBody`, `WatertankBodySeams`, `Ladder`, `MainWaterPipe`; `MainTank`, `MainTankBand`, `MainTankTop`, `MainReducer`, `MidStrap`, `TopStrap`, `LowerStrap`, `LowerPipe`, `Hinge`, `Pin`, `Leg` |
| WindowGenerator 3.1 | 1025 | opening master → plane → casing; knife frame-and-sash; tool-mode API | dead scene-coordinate prototype; dead style menu on default layout | `WinCasement`, `WindowFrame`, `WindowGlass`, `Mullions`, `WindowTrim`, `WindowSill`, `WindowTrimLower`, `WindowTrimTop_01`, `WindowTrimSides`, `WindowTrimTopBase`, `WindowWall`, `WindowPlane`, `LowerDetail`, `LowerTrim`, `UpperTrim`, `UpperRoof`, `UpperRoofDetail` |

Group-A model tools for Jordan's rule: **SkylightGenerator** (0 FAIL, 0 REVIEW), **StairwayTops**, **ElectricalPropGenerator**,
DoorGenerator's Residential/Commercial families. Counter-models: **LargeWalls**, **DoorGenerator/Speciality_02**,
**AntennaGenerator**.

## (ii) Proposed grammar additions and changes (evidence = tool + node path)

**New construction / placement patterns (candidates):**
1. **A-knife: frame-and-panel by knife lines.** Cut one sheet with knives at parm/bbox offsets, extrude each region,
   name regions by role. Door `Residential/CreateDoorParts/knife1..9` (stiles `±(sizex*.5−RS_doorStileWidth)`);
   Window `SpliHorizWindow/knife3..8` (offsets from `bbox("../IN")`); StairwayTops `knife1..3` (door opening),
   `CreateWindowWall` knives; RooftopMechanicals `CreateMainBody/CreateMainBody/knife1..8` (typed — the bad variant).
2. **A-lathe: profile → revolve → carve v-bands into zones.** ModernLight `CreateTableLight_00n/revolve3` + `carve2/3`
   (0–0.9 body, 0.9–1 emit); SateliteDish `revolve1` + `carve4..7`. Sub-idiom: **3-CV order-3 NURBS = exact parabola**
   (SateliteDish `line1` points 3 → `convert1 orderu 3`).
3. **A-iso: features from isoparms.** Ribs, hoops, mullions, rings and fastener rows are carved isoparms of a
   surface, so counts follow divisions. Dome `CreateVerticalDomeTrim/carve1/2 onlybreakpoints`; WaterTank
   `WaterTank_01/carve10 divsv 6`; Door `CreateMultiLight/carve1 divsu = RS_MultiLiteVertDivs+2`; Rooftop
   `CreateFanGrate/carve1 divsv 8`; Skylight `carve1 u 0.5` (rivet rows).
4. **B-norm: normalise the finished asset, then scale by one parm.** Dome `NormalizeTransform` (`s = 1/$SIZEX` →
   `scale = DomeBaseSize`); BuildingLight `LightIndustrialMounted_001/transform1` (`1/$SIZEY` × `IND_MountedMasterScale`);
   Door `Speciality_02/transform3/4`. Makes typed sketch values proportional — **refines B7/R1**, with the caveat
   that every dimension must be inside the normalised space (Dome Renaissance mixes `DomeBaseSize*0.5` radius with
   typed heights → proportions drift, inferred).
5. **B-place: placeholder → measured attributes → nested generator.** StairwayTops `CreateDoor`: `door_plane` →
   point attribs `Width/Height = bbox(DoorPlaneOut)` → `DoorGenerator1 CM_DoorWidth = point(..,"Width")` inside a
   for-each, `DoorPlaneOn` chooses plane or door. RooftopMechanicals `ProcessTop` (`TopWidth`/`TopDepth` on the attach
   point → fan radius). WindowGenerator's `WindowPlane` master is the same contract seen from inside.
6. **B-stretch: move a bounding-box point group** to taper/raise a built part. Balcony `BottomPts`+`transform1`;
   RoofVent `bound1`+`xform_pts`+`transform2 ty = height_adj`; StairwayTops `MoveRoofPts` (`RoofSlopeAmount`);
   SolarPanel `scalePts`.
7. **B-sample: measure one sample piece to size the next level.** SolarPanel `PAN_SIZE`/`PAN_SIZE1` (face 0 →
   `grid2/3 size = bbox(...)`); Awning `SizeOut` (2-point line → `copy1 t`, circle scale).
8. **B-bus: attach-point bus subnet** (refines B4): Electrical `main_elbow_attach_pts` publishes 5 named point
   nulls; every part copies onto them. Same collapse recipe as B4 in Pole/Highway.
9. **B-overshoot: oversize then knife/boolean.** Awning `Style_01/polyextrude2 −2.3` + `knife1`; WaterTank
   `polyextrude10 dist 100` + `knife1`; SolarPanel `bound1 maxpad 10` rotated as a boolean cutter for legs.
10. **B-ray: seat a part on a curved surface with Ray SOP.** WaterTank `WaterTank_01/ray1` (hatch onto the cone roof).
11. **B-scatter: area-filter faces → seeded sort → every-Nth → `attribrandomize` ranges → nested generator.**
    RooftopMechanicals `CreatePipePoints` (`measure` → `@area < .2` → `sort primseed PipePlacementSeed` →
    `grouprange` → `attribrandomize Length/Size`).
12. **C-name: zone name = node name.** `attribcreate string1 = $OS` or `` `opname(".") `` with the node named after
    the zone: Window (`CreateCasement/WinCasement`, `…/FinalCleanUp/WindowFrame`), LowWalls (`PostBase`, `WallTop`),
    WaterTank (`WatertankRoof`, `Ladder`). Extends C4 from groups to `s@name`.
13. **C-groups→names: one Name SOP converts surviving groups to zones** (`namefromgroupmask *`): RoofVent
    `CreateVents/name1`, StairwayTops `WallFinalCleanUp/name1`, Door `ZoneNames_*` incl. the **safety net
    `group1 @name="" → DoorPanel`** (`ZoneNames_Residential`, 2026-08 style); Electrical root does it with
    delete/attribcreate pairs.
14. **C-ref: paste-relative reference copies keep parallel nodes identical.** Door (27 nodes "Referenced from …",
    e.g. `CreateDoorParts/polyextrude3..5`), Ladder `polywire3`, Balcony `convert3`, Rooftop `ProcessTop/knife9/10`.
    Trap: copied from outside the asset they climb above the root (LargeWalls R9 ×78).
15. **C-api: parms as API for a parent HDA.** Prefix namespaces (`CM_*` in DoorGenerator driven 1:1 by StairwayTops),
    `ToolModeOn` + integer selectors (`WindowSkyStyleSwitch`, `WindowCommercialCasementOn`), inherited `SK_` parms
    (Window). Renaming is a breaking change.
16. **D-collide: engine collision proxies per piece, named for Unreal.** Ladder `Ladder_02/group1`
    (`collision_geo_simple_box_<iteration>`, `CollisionOn`); Stair `create_colliders/copy1 newgroupprefix
    collision_geo_ucx_box`.
17. **D-tint / D-wear: per-piece variation.** `i@id` from for-each metadata → `Cd = chramp(rand(@id*seed))` (Ladder
    `attribwrangle3`, Skylight `attribwrangle2`, Rooftop pipe wrangles); `aanoise` point jitter (Ladder `attribvop2/3`).
18. **Utility: carry a selection in an attribute across a topology change** (Awning `Cd` → `attribpromote` →
    `groupexpression "@Cd.r > .9"`); **merge path from own number** (Stair `` ../ASSEMBLE_OUT`opdigits(".")` ``);
    **close a cone/dome with a scale-0 section** (WaterTank `transform36`, refines A2).

**Refinements of v001:**
- **A6** also appears as Mirror SOP (Balcony `mirror1`), four-fold mirror+copy (BuildingLight ArtDeco `mirror1` +
  `copy1 rz 90`) and as a counting device (Door `createDoorBanks` single→quad).
- **C6** Control nulls are live, not "mostly unread", in group A: BuildingLight `WallHanging_01/Control`,
  Electrical `CTRL`, Ladder `Ladder_02/Control`, LowWalls `CreateWall_002` spare parms.
- **E** MaterialStyle now has ≥5 variants: P/U (ModernLight, BuildingLight), P/U/Unity (most props),
  P/U/Unity/MaterialX (Awning, Balcony, Electrical), **None/P/U** (WaterTank — token 0 means *None*, not
  Principled), `WIN_MaterialStyle` "Pricipled/U/Unity" (Window, dead). UV toggle spellings: `uv_layout_on`,
  `UVLayoutOn`, `UV_LayoutOn`, `UV_layout`, `add_uv_layout`, `uv_layout_on2`. The 7-parm boilerplate
  (`MaterialStyle`, `PropTypeToolMode`, `ToolModeOn`, `uv_layout_on`, `light_map_uvs`, `vis_uvs`, `use_color`) is
  mostly **dead** in AirCon, Antenna, SateliteDish, RoofVent, RooftopMechanicals, SolarPanel, StairwayTops.
- **F** adds camelCase (Stair) and promoted default names (`dist`, `dist2`, `cuspangle3`, `newparameter` in
  RoofVent/Awning).

**Counter-examples to v001 / the core rule:**
- Hand models kept as node history: LargeWalls (all), DoorGenerator `Speciality_02`, StairGenerator tread `edit9`,
  LowWalls `CreateWall_001/edit1`, DoorGenerator `RollUp/edit1`, BuildingLight/ModernLight drawn curves.
- 9 of 22 tools emit **no `s@name`** (AirCon, Antenna, Dish, SolarPanel, FireEscape, Stair, LargeWalls, Dome/Onion,
  LowWalls after the wipe) — E is aspirational for BuildingProps.
- Imperial modelling units survive as literals: BuildingLight Mounted (3.048/2.4384/1.2192), LowWalls `curve1`
  (1.09728 = 3.6 ft), ModernLight curves on a 0.1016 m grid, Door sizes (0.914 × 2.032/2.134 = US door standards —
  deliberate, and correct).

**Checker (`tools/check_procedural.py`) issues found while judging:**
1. Reachability ignores expression references (`bbox()`, `centroid()`, `ch()` to a node) → false "dead" (Awning
   `Style_01/delete1`, SolarPanel `delete2/3`).
2. Backtick object-merge paths are not evaluated → **all of StairGenerator reported dead** (13 FAIL incl. 3 H5, 1 H1,
   1 H2 are live).
3. A Switch whose `input` is `ch("../switch2/input")` of a constant switch is not treated as constant (Door
   `Speciality_02/switch1` — LR branch counted live).
4. `curve::2.0` with non-empty `savedstashgeo`/`parmpoints` is not H1/H2 (BuildingLight `curve1`, ModernLight ×3).
5. R1 should skip `scale 0` / single-axis `s 0` with a `$CE*`/`$YMIN`/`$YMAX` pivot (collapse/flatten idioms) — the
   largest false-positive class in group A (Electrical ×11, WaterTank, Stair, Awning, StairwayTops).
6. R9 should cover **missing nodes**, not only missing parms (Balcony `prep_sweep_curve/transform4`
   `ch("../../../MD_metal_extrusion_maker1/height")`).
7. Suggested new rules: menu entries > switch inputs / tokens that select stubs (Awning, Dome, BuildingLight ×2,
   Door ×2, Window); `$JOB` paths in File/ROP nodes (Stair `file2`, ModernLight `rop_fbx`); group/name references
   that no upstream node creates or that differ only by case (RoofVent `ventBody`, Skylight `metal_frame`);
   malformed expressions (Dome `ch("sx")0000000000000002`); default outside hard range (FireEscape `stair_num`,
   Window `NumberOfWindowSides`, Ladder `div`).

## (iii) Cross-tool contract (who consumes which names from whom)

- **HardwareMaker** emits `HW_Bolt`, `HW_Nut`, `HW_Washer` (Name SOP from `HW_*` groups), `HW_Lock`, `Rivet_001`,
  `HingeFancy_*` (`networks/HardwareMaker.md`). Consumed: Balcony `/unreal_material` group
  `"@name=HW_Bolt @name=HW_Nut @name=HW_Washer …"`; RooftopMechanicals `CreatePipes/delete3/4` (same three, via
  PipesAndEnds — inferred nesting); Skylight `/unreal_material "metal_frame @name=HW_Bolt @name=HW_Nut @name=HW_Washer"`
  and `material1 "@name=Rivet_001 …"` (rivet style not selected — mismatch). Driven parms: Balcony (HardwareStyle,
  BoltHeight, BoltResolution, AddWasher, Washer*, colours; FinalScale typed 0.3), Skylight (FinalScale 0.2), Door
  (`HardwareStyle 1|3`, `RivetSwitch 2`, `HingeSwitch 1`), WaterTank (defaults).
- **PipesAndEnds** emits groups `Hose`, `HoseEnd` → RooftopMechanicals `CreatePipes/delete1/2`; driven `main_rad`
  from per-point `Size`.
- **GroupWalls** emits side groups `x1 x2 z1 z2` → RooftopMechanicals `CreatePipePoints/delete8 "x1 x2 z1 z2"`;
  also nested in WindowGenerator ×9 and StairwayTops (`WindowsAndDoorCleanUp/GroupWalls1`).
- **AOD::connect_and_partition** emits groups `mainPost0`, `mainPost1` → StairGenerator
  `create_landing_base/transform1 group "mainPost0 mainPost1"`.
- **LadderGenerator** emits group `ladder` (metal) → FireEscape root `color7 group ladder`; FireEscape drives
  `ladder_height, parapet_height, ladder_width, ladder_depth, radius, div, segs`.
- **ElectricalPropGenerator** emits `MeterMetal`, `PipeConnectorMetal`, `Pipes`, `MeterGlass`, `MetalRing` →
  StairwayTops `material1 group1 "@name=MeterMetal @name=PipeConnectorMetal @name=Pipes @name=WindowSlats"`
  (`MeterGlass`, `MetalRing` left unbound); StairwayTops drives `pipe_lngth_1 = stairweel_top_depth*.6`.
- **DoorGenerator** is driven by StairwayTops `CreateDoor/DoorGenerator1` via `MasterDoorStyle "1"`, `handle_side`,
  `CM_DoorWidth/CM_DoorHeight` (from point attribs `Width`/`Height`), `CM_DoorDepth`, `CM_doorStileWidth`,
  `CM_DoorBottomRail`, `CM_DoorTopRail`; emits `DoorFrameMetal`, `DoorGlass` for that family. Door itself consumes
  DoorHardware `DoorHandle_04` (`Speciality_01/material1`).
- **WindowGenerator** emits `WindowWall` (singular), `WinCasement`, `WindowPlane`, `WindowTrim*` … → building tools
  (zone standard: `WindowWall` singular in ApartmentRow traced to `WindowGenerator*/CreateRoundTopWindows` +
  `CreateBayWindows`; `WinCasement` in DowntownBuilding's non-canonical list). Parent tools drive it through
  `ToolModeOn`, `WindowSkyStyleSwitch`, `WindowCommercialCasementOn` (inferred).
- **TowerGenerator** driven by WaterTank (`TowerBaseSize = circle4/scale*1.5`, 13 relayed parms); names not studied.
- **MetalExtrusionMaker** driven by Balcony (`bev_size ← BanisterCornerBevel`, `divisions ← CornerDivisions`) and
  WaterTank (`axis 2`, typed width/height/thick); no names consumed.
- **FancyCurves** nested in Dome (one **unlocked**, `CurveStyle "1"`; one locked `"3"`) and Door `Speciality_01`
  (`MoldingStyle "1"`, `SecondReturnSize 0.04`).
- **labs::measure_curvature** emits point attribs `concavity`/`convexity` → RooftopMechanicals (leak; deletion behind
  constant switch 0) and WaterTank Style Two (deleted after material).
- Internal API worth noting: StairwayTops point attribs `Width`/`Height`; RooftopMechanicals `TopWidth`/`TopDepth`,
  `Length`/`Size`; Stair groups `attatchPtStairLast`, `landing_attach`; Door group `AttatchPt`; Ladder/Skylight
  `i@id` from loop metadata.

## (iv) Could not determine (offline limits)
- Any cooked result: actual dimensions, whether `` `opname(".") `` without a closing backtick evaluates (C4
  assumption), whether `ch("sx")0000000000000002` errors, whether a Switch clamps or errors on out-of-range menu
  tokens (assumed clamp), the bay window with `NumberOfWindowSides = 0`, whether `attribdelete primdel "* copynum"`
  removes `name` (inferred yes, LowWalls).
- Names emitted by nested tools outside group A: TowerGenerator, DoorHardware (beyond `DoorHandle_04`),
  PipesAndEnds' `s@name` values, GroupWalls internals (`networks/GroupWalls.md` does not exist — only the check file).
- Which building tools nest which props (needs the building-tool networks; out of scope until Jordan's write-up).
- Intent of parked prototypes (C5) and of imperial literals — questions for Jordan.
