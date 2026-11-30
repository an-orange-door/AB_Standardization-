# Pass 2, group B summary - Sops/CityProps + Sops/Parts (21 tools, 2026-11-30)

Inputs: `networks/<Tool>.md` + `.check.md` generated 2026-11-30 (not re-run). Studies:
`studies/<Tool>.md`. "Recent" = 2026-11-30 release-prep nodes added by an assistant (ZoneNames*,
LensZones, ZoneNamesLegal, ScaleToHeight, `bus_stop_height`, `HydrantHeight`), not Jordan's habits.
Live FAIL = checker FAIL not in a dead branch (checker reachability; see (iv) for its blind spots).

## (i) Tool table

| tool | nodes | dominant patterns | worst fragility | zones emitted (`s@name`) |
|---|---|---|---|---|
| BridgeGenerator 2.0 | 1078 | measured knife lines (B1), index-offset polylines in VEX, wireframe-then-thicken, style switch (C2) | MaterialStyle 3 entries vs 2-input switches, Principled assigns nothing; tied-arch subnet only has `outputidx 1` (verify); dead Labs node | `BR_Road`, `BR_Sidewalk`, `BR_SupportsMetal` + leftover groups (name-from-all-groups) |
| BusStopGenerator 2.0 | 162 | glass sized from measured post gaps (`BBOX_O1..3` → `bbox()`), `final_grouping` remap, template | sign branch dead (`chsop("../../objpath1")` - parm is `sign_object`); fused-literal overhang | `BusStopMetal`, `BusStopGlass`, `BenchTop`, `BenchBase` (recent) |
| ElectricBoxGenerator 2.0 | 86 | knives as edge loops, carve NURBS face by (u,v), D1 bevel | `delete7 group 17` door pick after knives | `ElectricBoxBody` (recent; 5 colour groups discarded) |
| FireHydrantGenerator 2.0 | 1187 | A2 section stacks (dragged), normalise 1 m + `HydrantHeight` (recent), named section nulls for bolts | **live Labs `measure_curvature` x2**; styles 002/003 hand-built (gdelta, polysplit); MaterialStyle inert | `FireHydrantBody` (+ `HW_*`) |
| HandrailGenerator 3.0 | 114 | A1 sweep + A2 feet from swept ends, driver-geometry nulls, MASTER + referenced clones | legacy node types; no zones; absolute collar offsets | none (groups `main_base_left/right`, `main_supports`, `interior_*`) |
| MailBoxGenerator 2.0 | 93 | knives + face groups, parm-linked twin knife, face-centre attach | malformed `ch("../grid1/sizex")0000000000000003`; prim `20` pick | `MailBoxBody` (recent) |
| PlanterGenerator 2.0 | 68 | CSG (boolean intersect of cylinders), centre → noise → `transformbyattrib` restore | no parms at all; gdelta edits + literal edge lists; no `s@name` | none (writes `s@path`; colours expect `PlanterConcrete`/`PlanterDirt`) |
| ShippingContainers 4.0 | 247 | stage sticky notes Create Pieces/Assemble/Clean-Up, measured corrugation grid, master inset | only `color` exposed; 20 ft box unreachable; height 2.62128 (mis-converted 8'6") | none (all groups deleted) |
| StreetLightGenerator 2.2 | 1243 | A2 poles, carve fraction for arm height, face-centre attach + integer face pick | lamp head copied 4x across 3 HDAs; MaterialStyle/WorkMode/sign-three dead; 3 fused literals | `MainPole`, `MainPoleCap`, `MainPoleBase`, `StreetLightArm/Case/Emit`, `AttatchEnd`, `StreetLightBody`, `TrafficLight*`, `SignOne/Two`, `WalkSignal*`, `CrossButton` |
| TowerGenerator 1.0 | 143 | guide hull → members derived, nested MetalExtrusion with ratio chain, for-each id → ramp | dead `radius`/`div`; constant-0 switches hide material and bevel | `GussetPlate` (also on braces), `MainVerticalSupports`, `UpperStructure` |
| TrashCanGenerator 2.0 | 87 | template, face groups by normal, face-centre attach (`primitive s 0`) | absolute/dragged hood extrudes; stray `elbox_main` | `TrashCanBody` (recent) |
| UtilityPoleGenerator 3.0 | 1021 | NURBS guide pole + carve attach points, Manual/Script twin parms, zones as selectors | `switch18` reads `AddLightScript` for the transformer; `parts_01_clean_up` outputs by display flag (straps/hand holds/brackets likely never reach `OUT`); light at absolute 6.99 m | `UtilityPole_*` (after recent `ZoneNamesLegal`), `VertConnector_00n_*`, `StreetLight*`, `Transformer_001`, `HW_*`; points `A`/`B`, `curvePoint*` |
| DoorHardware 2.0 | 1002 | A4 profile → revolve (knob), A1 sweep (pull bar), Parts/Assemble split | 527 dead FAIL findings parked behind `switch2 input 0`; `DorrKnob` typo; `RS_HandlePos` dead | `DoorKnob`, `Backplate`, `DoorHandle_02/03/04`, `PullBar` |
| ElectricalParts 2.0 | 571 | parts-library switch, name from groups | copy of UtilityPole parts; dead ref `../../../../strap_lngth` outside HDA | `StreetLightArm/Case/Emit`, `Transformer_001` (brackets/connectors none) |
| ElectronicComponentGenerator 1.0 | 367 | normalise-to-unit, second output = Cutter, GroupWalls face extrudes | dead `DialStyle`/`SwitchToggleChoice`; mixed size conventions | `Knob_01`, `Knob02*`, `KnobStyle_01..04`, `Dial01*`, `Toggle*`, `InputJack_01`, `PowerLight*`, `SmallMetalHandle`, `Cutter` |
| FlangeGenerator 2.0 | 20 | A4 parm-chained Add profile, dependent profile anchored on parent point | gusset x typed 0.9/0.5; promoted bevel `group` broken (R9) | none |
| HardwareMaker 2.0 | 501 | normalise-then-scale component, relative radii, name from groups, style switch | 199 FAILs in one hinge; `FinalScale` means FinalScale² for bolts, x1 rivets, x0.1 lock (inferred); washer toggle shrinks bolt | `HW_Bolt`, `HW_Nut`, `HW_Washer`, `HW_MetalPlate`, `Rivet_001`, `HingeFancy_01/02`, `HingeFancy1Rivets`, `HW_Lock` (recent) |
| PipesAndEnds 1.0 | 214 | input-or-default curve, one section null for hose + ends, referenced converter | `end_style` integer 0-10 for 3 ends; End_03 literal lists; dev ref `../../../../curve1` | none own (groups `Hose`, `HoseEnd`; passes `HW_*`) |
| SimplePipe 2.0 | 47 | A1 line + elbow sweep, chain by measured endpoint, flange from carved end section | fixed 3 segments; index picks | none |
| ValveGenerator 2.0 | 40 | variant subnet → switch; normalise to unit width | whole live branch hand-modelled (3 edits, 10 literal lists) | none |
| VentGenerator 2.0 | 157 | measured louvre grid + per-slat for-each tilt, seeded bolt rotation, C1/C2 | 5 dead bolt parms (only `FinalScale` forwarded); absolute tilt | `VentRound_001`, `VentrECTANGLE_001` |

## (ii) Proposed grammar additions / changes (evidence = tool + node path)

**New construction patterns (candidates)**
- **A8 Profile → revolve.** Parm-chained Add profile, profile-corner bevels on point picks, `revolve`.
  DoorHardware `RS_DoorHandle_001/add1 → polybevel1/2 → revolve1`. (A4 + lathe.)
- **A9 Wireframe-then-thicken / connectivity by index arithmetic.** Members as polylines created by
  `addprim(..., @ptnum, @ptnum + <count from a node parm>)`, then swept/extruded. Bridge
  `CreateArched/subnet1/attribwrangle16` (`+ chs(".../divsu")*2`), `CreateStraightTruss/attribwrangle2`;
  Tower `polywire1` on carved face diagonals. Deterministic only because the counts are parm-driven;
  backticks in VEX force recompiles (note as a trap).
- **A10 Guide hull → derived members.** Build a coarse guide surface from parms; carve its edges/faces for
  members and attach points. Tower `BaseTowerOut` → `carve1 onlybreakpoints`, `convert2 divv`;
  UtilityPole `NURBS_POLE_OUT` → `carve1/2` → `subnet3` attach points.
- **A11 Measured grid + alternate strips + scaled extrude (corrugation, louvres).** ShippingContainers
  `ConstructSideFrame/grid1` (size from `bbox("../../SIDE_BASE_OUT")`) → `side_ext_group` grouprange →
  `polyextrude3 scale 1 0.75 1`; Vent `Vent_RoundWithFans/grid1` → `grouprange1` → for-each `TopMovePts`.
- **A12 Build in NURBS, UV by row/col, convert late.** SimplePipe `sweep1 → uvtexture1 rowcol →
  convert1`; Handrail `skin1 → uvtexture1 → convert_MASTER`; UtilityPole `create_nurbs_pole/uvtexture1`;
  ElectronicComponent `CreateInputs/uvtexture1`.

**New placement patterns**
- **B8 Chain by measured endpoint.** `delete` keep `npoints()-1` → next segment at `centroid()`.
  SimplePipe `delete3` → `xform3`; Handrail `delete6/10`.
- **B9 Face-centre attach points** (refines B4): faces filtered by normal → `facet` → `normal` →
  `primitive s 0 0 0` about `$CE*` with `upvector @N` → `fuse`. TrashCan `create_graphic/primitive1`,
  MailBox `subnet2/transform4..6`, StreetLight `light_a_assembly/subnet1/primitive1` (+ integer
  `walk_sign_attatch_pt` picks one of four faces).
- **B3 refinement - carve a NURBS-converted face by (u,v)** for proportional sub-rectangles. ElectricBox
  `subnet1/carve1` (u .25-.75, v .104-.29), `carve2`.
- **B10 Normalise to unit, scale by one parm** - three variants in the library: HardwareMaker
  `transform3 s = 1/$SIZEX` + `FinalScale`; Valve/ElectronicComponent unit width, consumer scales;
  FireHydrant `transform1 1/$SIZEY` + recent `ScaleToHeight`. Must state which axis and unit.
- **B11 Publish a cutter beside the part** (second output). ElectronicComponent `CreateInputs/output1`
  (`name = "Cutter"`) → root `output1`.

**New structure / interface patterns**
- **C7 Manual/Script twin parms** chosen by `WorkMode`, so a scatter tool drives presence per instance from
  point attributes. UtilityPole `Assembley/switch13/14/11/19`; consumer UtilityPolesGenerator
  `AddLightScript = point(..., "AddLight")`. Counter: `switch18` is mis-wired.
- **C8 MASTER node + channel-referenced clones** (comment "Referenced from ..."). Handrail
  `convert_MASTER1..4`, `polybevel2`; MailBox `subnet2/knife5` → `knife3`; PipesAndEnds `convert2..6`.
- **C9 Input-or-default.** PipesAndEnds `switch4.input = npoints("../INPUT_1/") == 0` (else `line1`).
- **C10 Stage labels.** ShippingContainers sticky notes "Create Pieces" / "Assemble" / "Clean-Up";
  DoorHardware `Parts` vs `Handles` (assemble) split; UtilityPole `*_clean_up` subnets.
- **C11 Driver geometry as nulls inside a flat network.** Handrail `MAIN_LINE_OUT`, `HEIGHT_LINE_OUT`,
  `MAIN_RAD_OUT`; PipesAndEnds `CIRCLE_MAIN`.
- **C1 refinement:** the `*Out` null + relative object_merge idiom appears *without* subnets (Tower 118-node
  root, Handrail 113, ShippingContainers 95). C1 should be stated as "named null + relative merge"; the
  subnet-per-part layout is a separate, optional choice.
- **C5 counter-examples:** the hand prototype *is* the live branch in Valve (`WallValve_001/subnet1`) and
  Planter; and parked branches are often parked by **constant switches** (DoorHardware root `switch2 0`
  hides most of 527 dead FAIL findings; Tower `switch2/3`; StreetLight `Streetlight_004/switch1` material; Bridge
  `create_stayed_cable_bridge` unwired; FireHydrant `/Parts`). Proposal: release rule "no constant
  switch, no unwired subnet".
- **F refinement:** integers used as variant selectors with ranges larger than the variant count
  (PipesAndEnds `end_style 0-10` for 3; ElectricalParts `ConnectorType2 0-7` for 6; HardwareMaker
  `RivetSwitch 0-10` for 4; ElectronicComponent `KnobStyle`). Rule: variant choice = menu.

**Output contract (E) additions**
- **E1 SP_ material groups** (city-prop template): build groups → `SP_<part>` groups → `material`
  to a local `mats` matnet shader of the same name → recent `ZoneNames` maps SP group → `s@name`.
  TrashCan, ElectricBox, MailBox, BusStop (`final_grouping`). Planter is the template without zones.
- **E2 Name from groups** (`donamefromgroup "on"`, mask `*`): HardwareMaker
  `CreateNutsBoltsWashers/name1`, ElectricalParts `Lights/Streetlight_001/name1`, DoorHardware
  `RS_DoorHandle_001/name1`, Bridge root `name1`. Fragile when groups are not curated (Bridge).
- **E3 Zone named after its node** (C4 extended to `s@name`): `attribcreate string1 = opname(".")` on
  nodes called `MainPole`, `MainPoleCap` (StreetLight `Streetlight_004`), `FireHydrantBody` (FireHydrant
  `FireHydrant_001`).
- **E4 Zones drive geometry logic** (not just materials): UtilityPole `Assembley` deletes by
  `@name=UtilityPole/StrapMetal`, `@name=StreetLight*`, `@name=UtilityPole/HandHolds`; StreetLight
  `CreatePointAttrs/delete5 @name=AttatchEnd` → attach point; RooftopMechanicals and Highway split on
  `@name=HW_Bolt ...`.
- **E contradictions:** MaterialStyle is Principled/Unreal (StreetLight, switch hard-set 0), +Unity
  (Bridge, 2-input switches, Principled assigns nothing), +USD (FireHydrant, recent, unwired), absent
  (template tools, Handrail, Shipping). Size conventions: real metres (StreetLight, UtilityPole, Bridge,
  ElectricalParts) vs normalised + scale (HardwareMaker, Valve, ElectronicComponent knobs, FireHydrant).

**D refinements:** D1 angle windows differ: 88-91 (ElectricBox `edgeBev1` - lowercase, Tower, Vent,
DoorHardware `PullBar_001/EdgeBev1`), min 66 (Handrail `group1/2`), min 81 (PipesAndEnds
`CreateEnd_01/group2`), max 105 (Handrail `edge_bevel_1`).

**A7 contradiction, stronger evidence:** the cobra-head lamp `subnet1/subnet2/subnet1` (29 nodes) exists
in StreetLight `Streetlight_001` and `_004`, ElectricalParts `Lights/Streetlight_001` and UtilityPole
`CreateElectricalParts/Streetlight_001`; ElectricalParts is UtilityPole's `CreateElectricalParts` copied
out; HardwareMaker `HingeFancy_001` is copied twice into DoorHardware (`Hardware/Hinges/Hinge_010`,
`HINGE_010`, dead).

**Checker (`tools/check_procedural.py`) proposals - for the lead; no tool files touched**
1. H1: ignore 4-byte (`[` `]`) `.gdelta` on non-Edit nodes - Handrail `uvtransform2..5`, PipesAndEnds
   `Assembly/uvtransform1` are false positives. Keep flagging empty-delta Edit SOPs (their parm `t/s`
   still edits: Planter `edit1`, Valve `edit2`).
2. Reachability must follow expression references (`centroid("../X")`, `bbox("../X")`, `point("../X")`,
   `ch("../X/parm")`): SimplePipe `delete1/2/5` and Tower `polyfill1`/`TopBoundPlane` are reported dead
   but drive live nodes.
3. New FAIL/REVIEW **fused literal**: expression text `ch(...)<digits>` - 17 instances in 13 tools (group
   B: BusStop `transform3`, MailBox `create_graphics/polybevel1`, DoorHardware `.../CreateHandle/
   transform17`, StreetLight `light_b/c_assembly/circle2`, `Streetlight_004/edit1`, Bridge
   `.../xform_end_primitive`, ElectricalParts `Connector_003/transform5`, UtilityPole
   `VerticalConnector_002/transform5`; others: Billboard, Dome x2, FancyCurves, GraphicSigns x2,
   SmallBridge, Window). Raw `.chn` confirms the text (BusStop `transform3.chn`).
4. R9 should cover `chs()`/`chsop()` and HDA interface lookups: BusStop `object_merge1.objpath1 =
   chsop("../../objpath1")` (parm is `sign_object`).
5. H1/H2 should flag `curve::2.0` with `savedstashgeo` / draw mode: HardwareMaker `CreateLocks/Lock_001/
   curve1` (ElectronicComponent `CreateKnob_03/curve1` is caught only via `.data`).
6. New REVIEW: `groupcreate groupbounding on` with literal size/centre (ElectricalParts
   `Lights/Streetlight_001/extrude1`, size `0.53046488761901855 ...`) - a hand selection in disguise.
7. New REVIEW: handle-drag fingerprint (>= 10 significant digits) in xform/polyextrude/edit parms (Valve
   `polyextrude2 dist 0.08205167204141617`, FireHydrant `CreateMainStem/transform2..15`).
8. New REVIEW: interface parm never referenced (dead-parm scan, scratch script) - found in 14 of 21 tools;
   and consumer-driven parm unreferenced inside (UtilityPole `AddTransformerScript`, DoorHardware
   `RS_HandlePos`).
9. New REVIEW: ordinal/integer parm feeding a switch with fewer inputs than entries (Bridge
   `BR_MaterialStyle`, PipesAndEnds `end_style`).

## (iii) Cross-tool contract (who consumes which names from whom)

- **HardwareMaker → many.** Emits `HW_Bolt`, `HW_Nut`, `HW_Washer`, `HW_MetalPlate`, `Rivet_001`,
  `HingeFancy_01`, `HingeFancy1Rivets`, `HingeFancy_02`, `HW_Lock` (recent). Consumers by `@name=`:
  `HW_Bolt/HW_Nut/HW_Washer` - BalconyGenerator (`unreal_material` group), CommercialSignGenerator
  (material slot 2 + unreal), HighwaySignGenerator (delete/keep filters, 11-slot material, unreal),
  RoofTopSignGenerator (unreal), RooftopMechanicals (delete keep/dele), SkylightGenerator (unreal),
  StreetLightGenerator (material + unreal, both street lights), FireHydrant (help text of
  `UE_MAT_Galvanized`); `Rivet_001` - SkylightGenerator (material slot 2). Nobody consumes
  `HW_MetalPlate`, `HW_Lock`, `HingeFancy_*`. HighwaySign writes its own `s@name = "HW_Bolt"` and colours
  `@name=HW_NutBolt` (synonym matching nothing). Parm drivers: `FinalScale` (all 27 instances, typed
  0.067-0.571 or forwarded), `HardwareStyle`/`RivetSwitch`/`HingeSwitch` (Door, DoorHardware, Arch,
  ElectronicComponent), `ForwardAxis "1"` (FireHydrant), full bolt block (Highway, Balcony).
- **PipesAndEnds → RooftopMechanicals:** groups `Hose`, `HoseEnd` (delete keep); `HW_*` passed through;
  consumer drives `main_rad = point(..., "Size")`.
- **UtilityPoleGenerator → UtilityPolesGenerator (and RoadSimpleGenerator x4):** points in groups
  `curvePoint*` (renamed from `wire_pt`), side groups `A`/`B`, attribs `colorid`, `bld_id`, `N`; consumer
  deletes/keeps `curvePoint*` and deletes groups `curvePoint_*`; consumer drives `WorkMode "1"`,
  `main_height = point(..., "MainPoleHeight")`, `h_wood_number = rand(iteration)*5`, `AddLightScript =
  point(..., "AddLight")`, `AddTransformerScript = point(..., "AddTransfomer")` (typo attr; and the parm
  is dead inside), `rot_porclain 0`. Internally zones are selectors with `/` (`UtilityPole/HandHolds`),
  legalised to `_` only at `OUT` (recent `ZoneNamesLegal`).
- **DoorHardware → DoorGenerator:** `@name=DoorHandle_04` (material `Metal_GalvanizedRusty_01`); drives
  `RS_HandlePos "1"` (dead), `RS_HandleStyle`, `HW_PullBarStyle "3"`, `HW_DoorHandleStyle "1"`,
  `PB_01_PullBarLength/Depth`; consumer re-grounds with `t z = -$ZMIN`.
- **FlangeGenerator → ModulesCyberPunk** `/WallBase_011/FlangeGenerator1`: `flange_height 0.8`,
  `flange_depth 0.7`; no zones emitted.
- **GroupWalls (BuildingHelpers) → Planter, ElectronicComponent:** groups `x1 x2 y1 y2 z1 z2` (normal
  dirs); Planter consumes `y*`, ElectronicComponent `z1`, `z2`.
- **MetalExtrusionMaker → TowerGenerator:** `width/height/thick` from `polyextrude7/translatex`, second
  instance x0.6, `axis "2"`, `ext_type` default (I Beam).
- **Shared-by-copy vocabulary:** `StreetLightArm`, `StreetLightCase`, `StreetLightEmit` emitted by
  StreetLight, ElectricalParts and UtilityPole (same copied sub-network); `Transformer_001` by
  ElectricalParts and UtilityPole.
- **Internal name-driven logic:** StreetLight `@name=AttatchEnd` → attach point; ZoneNamesTraffic uses
  `^@name=TrafficLightRed ...` exclusions; Planter colours expect `@name=PlanterConcrete/PlanterDirt`
  (never written); BusStop `final_grouping` consumes `bench_seat`, `bench_top`, `bus_stop_glass`,
  `bus_stop_met1/2/3`, `bus_stop_top_det`, `postRear`; TrashCan consumes ElectricBox's `elbox_main`
  (copied node, group absent).
- **Emitted but unconsumed:** ElectronicComponent `Cutter` (output 1); Vent `VentRound_001`/
  `VentrECTANGLE_001`; Tower `GussetPlate`/`MainVerticalSupports`/`UpperStructure`; Bridge `BR_*`.

## (iv) Could not determine (offline only)

- Cook-dependent behaviour, all marked "inferred" in the studies: UtilityPole `parts_01_clean_up`
  display-flag output (straps/hand holds/brackets possibly absent); Bridge `create_tied_arch_bridge`
  output index 1; whether fused-literal expressions evaluate or error; MailBox `create_legs` knives at z
  ±0.8; TrashCan/ElectricBox/MailBox `create_light_map/attribcopy1` overwriting `uv1`; Bridge Unity
  menu index clamping; HardwareMaker `FinalScale` per-style scale and washer shrink; MaterialIDColor
  branch in UtilityPole not reaching `OUT`.
- `AB::GroupWalls::2.0` has no `networks/` description; read from `C:/abtmp/mx/GroupWalls_2.0`.
- Extractor caveats found: Name SOP `donamefromgroup "on"` is hidden by the consensus default (verified
  in raw `.parm` for HardwareMaker, ElectricalParts, DoorHardware, Bridge); StreetLight `LightStyle`
  `menu usetokenvalue` was mis-rendered as a token; sticky-note text is not extracted (read from
  `__stickynote*.postitdef` for ShippingContainers only); nodes listed as `null` with their own child
  network and a self-input (HardwareMaker root `cross_metal_001`, DoorHardware `Hardware/Hinges/
  Hinge_010`) - unclear whether that is a type change or an extractor artefact.
- Dead-parm scan counts only `../Parm` references; Python callbacks and `hidewhen` use were not counted.
- RoadSimpleGenerator's use of UtilityPole and DoorGenerator/ArchGenerator internals were not studied.
- Real-world standards: Jordan's networks cite none in group B; ISO 668 (container) and hydrant/handrail
  heights are my comparisons, labelled as observations.
