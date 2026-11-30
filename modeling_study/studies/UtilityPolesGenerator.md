# Study: AB::UtilityPoles::2.0 (file `AB.UtilityPolesGenerator.2.0.hda`) — poles + wires along a curve

Source `Sops/WorldBuilding/AB.UtilityPolesGenerator.2.0.hda` (modified 2026-11-30 in commit `8398a82`
"legal UtilityPole names"), 260 nodes. Type `AB::UtilityPoles::2.0`, **label "Roads Simple"** — it is a cut
of RoadSimpleGenerator (same `CreateRoad/CreateMainRoad`/`CreateFreewayProfile_01` sub-networks, same parm
block). Description `networks/UtilityPolesGenerator.md`; check `networks/UtilityPolesGenerator.check.md`:
FAIL 0, REVIEW 11 (live 7), INFO 14. Pass 2, group C.

## 1. What it makes
Two rows of wooden utility poles (nested `AB::UtilityPoleGenerator::3.0`) along a curve, one row each side of
an implied road `RoadWdth` (20 m) wide, poles every `UP_length` (40 m), with sagging wires (`polywire`)
strung between the attach points of consecutive poles. The road surface itself is built but **not output**.

## 2. Interface
`MaterialStyle` (Principled / Unreal), `UE_Attributes`, `Pack`, `RoadType` (5 entries), then the full road
parm block inherited from RoadSimpleGenerator. **Live:** `MaterialStyle`, `UE_Attributes`, `Pack`,
`RoadWdth`, `UP_length`, `UP_segs2`, `radius`, `div`, the nine `Road_*` Unreal material strings.
**Dead (no reader):** `RoadType` and its five option labels, `RD_AddUtilPoles`, `freq`/`offset`/`amp`/
`rough` (normal noise), `Wood`/`Wires` ramps, `HighwayWdth`, all `FWY_*`, `MedianLeft/Right`,
`RoadSides`, I-beam parms, `ConcreteMat`/`IBeams_UEMat`/`Rails_UEMat`, stray `length` — roughly two thirds
of the interface. `Road_Concrete` default string is corrupted (two paths concatenated: `...MI_FreewayConcrete
_PropsWS02'me/Material/Masters/M_Freeway_Asphalt...`).

## 3. Order of construction
Root: `CurveIn` (input 0) → `switch4` (`npoints("../CurveIn/") == 0` → fallback `line1`, 1000 m along Z:
**default curve when the input is empty**, candidate pattern) → `resample1` (3 m, tangent → `N`) →
`attribwrangle1` (flattened N → `v@right`, `v@up`) → `MasterCurveIn` → `CreateRoad` → `RoadOut` →
`object_merge6` → `output0`.
`CreateRoad/CreateMainRoad`: `object_merge1` (`../../../MasterCurveIn`) → `resample3` → `MainCurveOut`;
`sweep1` of a `RoadWdth` line (road surface, `OUT_NURBS_ROAD`, unused downstream); `sweep2` of a
`RoadWdth + 3` line → `carve1` → `EdgeCurvesOut_01` (inference: two edge curves 1.5 m outside the road,
prim 0 and prim 1). `sweep3` (`+30`) and `CreateFreewayProfile_01` are dead.
`CreateUtilityPoles/CreateUtilityPoles`, per side (duplicated branch): `object_merge4` (EdgeCurves) →
`resample1` (`UP_length*0.5`) → `transform3` (`ty = ch("../../../CreateMainRoad/polyextrude2/translatey")`
— **dangling: no `polyextrude2` exists in this copy**, evaluates 0) → `delete1` keep prim `0` (side) →
`RangeGroup1` (every other point) → `delete3` → `polyframe1` → wrangles set `i@AddLight`,
`i@AddTransfomer` (sic), `i@MainPoleHeight` (12–14) from `rand(@ptnum + seed)` → `attribwrangle10`
(`v@up = {0,1,0}; v@orient = v@N;`) → `add1` → for-each per point: `copytopoints1` of
`UtilityPoleGenerator2` whose parms read the current loop point (`main_height =
point("../foreach_UtilityPoles", 0, "MainPoleHeight", 0)`, `AddLightScript`, `AddTransformerScript`,
`h_wood_number = rand(iteration)*5`) → `attribwrangle3` (`colorid`, `bld_id`, `i@id` = iteration) →
`attribwrangle6` (point group `Inst_<id>`) → `sort1` (by Y, reversed) → `foreach_end1`. Outputs: 0 = poles
without `curvePoint*` points (`delete8`), 1 = left `curvePoint*` points (`delete6`), 2 = right (`delete7`).
`CreateWires`: `WirePointsLeftOut` → split `A`/`B` → `conditional_wire_creation` (VEX: for each pole `i`,
connect `Inst_i` points to `Inst_{i+1}` points, swapping odd/even indices "for pt sorting correction") →
keep `Wire` → `carve1` (all breakpoints) → per wire `resample2` (2 segs) → `transform1` drops the middle
point by `prim("../foreach_begin2", 0, "WireHeight", 0)` (random 1–3) → NURBS → `resample1` (`UP_segs2`)
→ `polywire1` (`radius`, `div`) → `uvunwrap1`. Right side: same but **`transform2 ty -2` typed** instead
of `WireHeight` — copy drift. Then `Wires` name, `Cd` from `Ramp_Color`.
`AssemblePolesAndWires` merges, divides, packs by name (both `switch1/2` hard-set 1), `material1`
(8 Principled assignments). `CreateRoad`: Unreal `UE_MAT_*` attribcreates by `@name` lists → `switch3`
(`MaterialStyle`) → optional `pack1` (`Pack`).

## 4. Technique — assembly by attributes
The interesting idea is **per-instance HDA cooking driven by point attributes**: random per-point
attributes are written first, then a for-each cooks the nested pole HDA once per point with its parms
reading `point("../foreach_begin", 0, attr, 0)` (candidate ASSEMBLY pattern "attribute-driven nested
cook"). Wires are **attach-point graph wiring**: the nested tool publishes `curvePoint*` points (B4), the
assembler groups them per instance and connects instance i to i+1 in VEX, then sags each span by dropping
its midpoint before resampling (candidate pattern "span sag by midpoint drop").

## 5. How it stays procedural / findings
No hand edits. Checker items: R7 `delete1 group 0` / `delete5 group 1` (side by prim number of a sweep
built in place — acceptable but brittle if the sweep output type changes); R7 `transform1/2 group 1`
(middle point of a 2-segment resample — fixed by construction, acceptable); R1 `transform2 ty -2` (real:
should be `WireHeight` like the left side); R3 `divide1/2 size` (false positive — `divide` brick size is
inert with `brick off`); dead R2/R7/R1 in `CreateFreewayProfile_01`; R9 `switch_MaterialStyle` (dead).
Not flagged, real: the dangling `polyextrude2/translatey` reference; **right-side `UtilityPoleGenerator1`
reads `main_height` from the left loop `../foreach_UtilityPoles`** (copy bug; inference: right poles all
get one height); all random wrangles use `seed 1` with `rand(@ptnum + seed)`, so light, transformer and
height draws are the same number per pole (correlated); `v@orient = v@N` writes a 3-float `orient`
(inference: ignored by copytopoints, orientation then comes from `N`/`up`); the odd/even swap in the wire
VEX assumes the pole publishes attach points in fixed pairs.

## 6. Output contract
Poles + wires (road not included). `s@name` from the pole tool (`UtilityPole_MainPoleWood`,
`UtilityPole_HorizPoleWood`, `UtilityPole_Bracket_00N`, `UtilityPole_StrapMetal`,
`VertConnector_001_PorclainTop/PorclainMiddle/MetalBottom`, `Transformer_001`, `StreetLightArm/Case/Emit`
...) plus **`Wires`**. Principled: `AssemblePolesAndWires/material1` — **`group4` and `group5` are both
`@name=UtilityPole_HorizPoleWood`**, so `UtilityPole_MainPoleWood` gets no Principled material (real bug;
group5 was presumably meant to be MainPoleWood). Unreal: `UE_MAT_*` assign `unreal_material` by the lists in
§9. `UE_Attributes` adds `s@unreal_instance = @name`, `s@unreal_output_name = @name`,
`i@unreal_nanite_enabled = 1`. Optional pack by name. Leftover point attribs deleted (`colorid`, `bld_id`,
`AddLight`, ...).

## 7. Idioms
**Fallback line when input is empty** · **resample at half spacing + every-other point** · **random per-point
parm attributes → nested HDA reads them in a for-each** · **`Inst_<id>` point groups as the wiring key** ·
**midpoint-drop sag** · **materials by `@name=` lists**.

## 8. Weak spots
Two thirds dead interface; duplicated left/right branches already drifting; dangling reference; per-pole HDA
cook (cost scales with pole count); road built and discarded.

## 9. Cross-tool contract
(a) Nests `AB::UtilityPoleGenerator::3.0` x2 (`UtilityPoleGenerator1/2`), driving `WorkMode 1` (Script),
`main_height`, `h_wood_number`, `AddLightScript`, `AddTransformerScript`, `rot_porclain 0`; relies on its
default `AddAttatchPoints 1`. (b) Consumes from the pole tool: point groups **`curvePoint*`**, **`A`**,
**`B`** (made by its `seperate_curvePoints_to_two_sides`), prim `s@name` values (the 2026-11-30 underscore
form, produced by the pole tool's `ZoneNamesLegal` attribstringedit `/` → `_` at its output — producer and
consumer now agree). Unreal lists: `UE_MAT_Metal_01` `@name=ReflectorBase @name=ReflectorBase1
@name=StreetLightArm @name=StreetLightCase @name=UtilityPole_Bracket_002 @name=VertConnector_001_MetalBottom`;
`UE_MAT_Porclain` `@name=VertConnector_001_PorclainTop @name=VertConnector_001_PorclainMiddle
@name=Transformer_001`; `UE_MAT_UtilityPoleWood` `@name=UtilityPole_HorizPoleWood
@name=UtilityPole_MainPoleWood`; `UE_MAT_Wires` `@name=Wires`; `UE_MAT_Emit` `@name=StreetLightEmit`;
road lists (`RoadTop`, `RoadBottom`, `RoadSides`, `RoadCenterLine`, `RoadLines`, `RoadLines1`,
`Reflector`, `Reflector1`) match nothing here (no road in the output). Pole zones **not** in any Unreal list:
`UtilityPole_Bracket_001`, `UtilityPole_HandHolds`, `UtilityPole_StrapMetal`, `UtilityPole_Porclain_001`,
`VertConnector_002_*`, `VertConnector_003_*`, `InteriorMetalSupports`, `MetalStraps` (names from
`networks/UtilityPoleGenerator.md`). (c) Emits the names above, `Wires`, optional `unreal_*` attribs, packed
prims when `Pack`.

## 10. Lessons for a new assembly tool in Jordan's style
- Write variation as point attributes first, then let the nested HDA read them — but build both sides from
  one branch (for-each over sides) so they cannot drift.
- Consume nested zone names from one shared list (the vocabulary JSON), and assert every emitted name has a
  material in each `MaterialStyle`.
- Never reference a sibling node by path in a copied sub-network without checking it exists in the copy.
- Use independent seeds per random attribute (`rand(@ptnum + seed + k)`), exposed on the HDA.
