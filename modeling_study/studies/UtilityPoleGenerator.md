# Study: AB::UtilityPoleGenerator::3.0

Source `Sops/CityProps/AB.UtilityPoleGenerator.3.0.hda`, 1021 nodes, nests `AB::HardwareMaker::2.0` x1
(`/CreateDetails/HardwareMaker2`, `FinalScale 0.2`). Nested by `UtilityPolesGenerator 2.0`
(`Sops/WorldBuilding`, `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UtilityPoleGenerator1/2`) and
`RoadSimpleGenerator` (x4). Description `networks/UtilityPoleGenerator.md`; check `.check.md`: FAIL 93
(live 75), REVIEW 114, INFO 52. **Release-prep additions 2026-11-30 (assistant):** root `ZoneNamesLegal`
(`attribstringedit`, `/` → `_` on prim `name`, comment "\"/\" is illegal in USD prim and Unreal component
names") and `ProcessConnectors/ZoneNames_Connector002`, `ZoneNames_Connector003`.

## 1. What it makes
A wooden distribution pole: tapered NURBS shaft (`create_nurbs_pole/tube1`, rad 0.15 top / 0.25 base,
`main_height` 12 m, round or 4-sided by `main_shape`), `h_wood_number` (3) cross-arms
(`h_wood_length` 3 x 0.1 x 0.065 m), insulators/connectors (`HorizConnectorType` 0-2), cross bolts,
straps, hand holds (step bolts), a street light and a can transformer, plus **wire attach points**. Part
subnets each end in a root `*_OUT` null: `NURBS_POLE_OUT`, `MAIN_POLE_OUT`, `H_BARS_OUT`, `DETAILS_OUT`,
`HAND_HOLDS_OUT`, `TOP_BAR_CONNECTIONS_OUT`, `PARTS_OUT`, `TRANSFORMER_OUT`, clean-up nulls `WOOD_OUT`,
`PARTS_01_OUT`, `PARTS_02_OUT`, `TRANSFORMER_cu_OUT`; `Assembley` combines them; root `OUT` → `output0`.
The parts library `CreateElectricalParts` (Bracket_001/002, Streetlight_001, Transformer_001,
Vertical/HorizontalConnector_*, porclain_ins_001, ut_pole_strap_001, ut_pole_connect_001) is the source
that `AB::ElectricalParts` was copied from.

## 2. Interface
Header: `WorkMode` (Manual/Script), `main_shape`, `uv_layout_on`, `lightmaps_on`, `vis_uv_`,
`MaterialIDColor`, `AddAttatchPoints`; Main and Detail sections; colours. **Manual/Script twin parms**:
each optional part has a toggle for Manual (`AddLightToggle`, `add_transformer1`, `AddHandHoldsToggle`,
`AddCrossPorclianToggle`) and an integer for Script (`AddLightScript`, `AddTransformerScript`,
`AddHandHoldsScript`, `AddCrossPorclianScript`), and `Assembley` picks with `switch(..., WorkMode)` -
so a scattering tool can drive presence per instance from point attributes (UtilityPolesGenerator sets
`AddLightScript = point(..., "AddLight")`, `AddTransformerScript = point(..., "AddTransfomer")`).
- **Bug (real):** `Assembley/switch18` (transformer, Script branch) reads `ch("../../AddLightScript")`;
  `AddTransformerScript` is referenced nowhere, so in Script mode the transformer follows the light flag.
- **Dead:** `lightmaps_on`, `vis_uv_`, `ColorBolt`, `ColorNut`, `ColorWasher` (HardwareMaker colours not
  forwarded), `AddTransformerScript`. `AddHandHoldsToggle` has a stray range `-0.5 0.5`.
- `h_wood_number` range 2-4 but the consumer sets `rand(iteration)*5` (0-5, float).

## 3. Order of construction
Pole: `tube1`/`tube2` (NURBS, 12 cols or 4 cols rotated 45°) → ground → rowcol UV → `NURBS_POLE_OUT`.
The **pole surface is the placement guide**: root `carve1`/`carve2` (u 0-0.5 or 0.375-0.875 by shape)
take a vertical iso-line; `subnet3` carves its top span (u 0.065-0.144), `resample` to `h_wood_number-1`
segments, splits first/last point with `@N = {0,0,-1}` / `{0,0,1}` → `ATTATCH_BAR_PTS`; `subnet2` does
the same for the vertical attach points → `ATTATCH_VERT_PTS` (B3 carve fractions + B4 attach points).
`MainPole`: convert → UV normalise → top cap by `polyfill` + `polybevel` (`top_bevel_amount`) → brick
divide. Cross-arms: `HorizWood/box1` (size = the three `h_wood_*` parms), D1 bevel on an angle group,
connector lines derived from the box (`line1.dist = box1/sizex*.8`, `transform4 = sizey*.5, sizez*.5`)
→ `copytopoints1` onto `ATTATCH_BAR_PTS`; connectors copied onto `OUT_front_pts` inside a for-each
(`ProcessConnectors`), where `CreateAttatchPoints` writes `colorid`/`bld_id` = iteration per wire point.
Hand holds: an L `curve1` (typed coords) swept with a 0.01 circle, copied per `ATTATCH_VERT_PTS` with
for-each id → ramp colour. `Assembley`: optional parts filtered **by `s@name`** from `PARTS_01_OUT`
(`@name=UtilityPole/StrapMetal`, `@name=StreetLight*`, `@name=UtilityPole/Bracket_001
@name=UtilityPole/Porclain_001`, `@name=UtilityPole/HandHolds`), each behind Manual/Script switches and
rotated by `rot_light`/`rot_porclain`/`rot_handholds` → `grouprename1` (`wire_pt` → `curvePoint`) →
root `seperate_curvePoints_to_two_sides` (wrangle: `P.z < 0` → group `A`, else `B`) →
`switch_DeletePoints` (`AddAttatchPoints`) → `material1` (empty) → `ZoneNamesLegal` → `OUT`.

## 4. Hard-surface technique
NURBS guide surface + carve for placement; boxes with angle-group bevels for timber; A1 sweeps for hand
holds and the light arm; hand-modelled connectors/bracket/light copied in from the parts library.

## 5. How it stays procedural
Pole, arms and attach points are procedural; the parts are not, and the light is placed by hand.
- **H1/H3 live (Streetlight_001 18+20, Bracket_002 8+10, HorizontalConnector_001 2+6,
  porclain_ins_001 8)** - real hand modelling (edits, literal edge lists) inside fixed parts.
- **R1 `parts_01_clean_up/transform2 t 0.22725406289100647 6.987626075744629 0`** - real: the street
  light is placed at an absolute 6.99 m, independent of `main_height`.
- **R1 `attach_parts/transform1 t 0 8.5 0.175`, `transform2 t 0 8.3126 0.6451 r -77.136`** - absolute
  bracket heights; checker marks them dead (see next point).
- **Probable live defect (inferred from flags, not cooked):** `parts_01_clean_up` has no Output node and
  its display flag is on `transform1` (the street light), not on `OUT`; so the subnet - and
  `PARTS_01_OUT` - carries only the light. `DETAILS_OUT` (straps, cross bolts), `HAND_HOLDS_OUT` and
  `PARTS_OUT` (`attach_parts`) are merged into `merge1` → `OUT` but never leave the subnet; the
  checker's reachability agrees (CreateDetails/AddStraps, CreateHandHolds/subnet1, attach_parts reported
  dead). The `Assembley` `@name=` filters for straps, porcelain and hand holds would then select nothing,
  making `add_cross_bolts`, `AddHandHolds*` and `AddCrossPorclian*` no-ops. Verify in Houdini.
- **R7** `MainPole/delete2`, `delete5`, `polyfill1`, `subnet3/delete1/2` - acceptable (fixed topology).
- **R2 `CreateHandHolds/curve1`** - typed L-curve; acceptable as a profile but should be an Add with parms.
- `HorizontalConnector_001` etc. contain dead duplicates (ElectricalParts lineage).
- Fused-literal expression `CreateElectricalParts/VerticalConnector_002/transform5` =
  `-ch("../transform4/rz")9` (also in ElectricalParts `Connectors/Connector_003/transform5`).

## 6. Output contract
`s@name` (after `ZoneNamesLegal`, `/` → `_`): `UtilityPole_MainPoleWood`, `UtilityPole_HorizPoleWood`,
`UtilityPole_HandHolds`, `UtilityPole_StrapMetal`, `UtilityPole_Bracket_001/002`,
`UtilityPole_Porclain_001`, `InteriorMetalSupports`, `MetalStraps`, `VertConnector_001_MetalBottom`,
`_PorclainMiddle`, `_PorclainTop`, `VertConnector_002_*` (`Wire`, `MetalCap`, ... from
`ZoneNames_Connector002`), `VertConnector_003_Metal`, `_Porclain`, `StreetLightArm`, `StreetLightCase`,
`StreetLightEmit`, `Transformer_001`, and HardwareMaker's `HW_*`. **Points:** groups `A` and `B` (wire
attach sides), groups `curvePoint*` (renamed from `wire_pt`), point attribs `colorid`, `bld_id`, `N`
(`{0,0,±1}`). Groups `metal`, `util_pole_hhold_hr`, `porclain_ins`, `streetlight`, `streetlight_emit`,
`util_pole_horiz_wood`, `util_pole_wood` feed the `MaterialIDColor` preview (`color1..5` → `switch2` →
`normal1`), but that branch ends at `normal1` and is **not** wired to `OUT` (the output path is
`Assembley → transform1 → wrangle → ... → OUT`), so the `MaterialIDColor` toggle and the root normals
have no effect on the output (read from the input lists).

## 7. Idioms
**Manual/Script twin parms + WorkMode switch** - candidate new F/C pattern (per-instance control from a
scatter's point attributes) · **guide surface carved for attach points** (B3+B4) · **zones as geometry
selectors** (`delete @name=...` in `Assembley`) · **per-iteration `i@id` → `chramp` colour** · **side
split by a wrangle into point groups `A`/`B`** for wire hookup · `*_OUT` nulls at root + clean-up
subnets (C1, "Clean-Up" stage).

## 8. Weak spots
- `switch18` reads the wrong script parm; `parts_01_clean_up` display-flag output (probable); light and
  brackets at absolute heights; 5+ dead parms; parts duplicated with ElectricalParts.
- Zone names carry `/` internally and depend on a late legaliser; numbered part names.

## 9. Cross-tool contract
(a) Nested `AB::HardwareMaker::2.0`: `FinalScale 0.2` only. (b) Consumes internally: node paths listed in
section 1, `../../ATTATCH_BAR_PTS`, `../../ATTATCH_VERT_PTS`, `../../CreateElectricalParts/*/OUT`; the
`@name=` strings above; groups `wire_pt`, `wire_pts`, `h_line_top`, `v_line_top`, `patch`, `porclain_ins`.
(c) Emits the zones and point data in section 6. **Consumers:** UtilityPolesGenerator deletes/keeps
`curvePoint*` points and deletes groups `curvePoint_*` (`/CreateRoad/CreateUtilityPoles/...`), drives
`WorkMode "1"`, `main_height = point(..., "MainPoleHeight")`, `h_wood_number`, `AddLightScript`,
`AddTransformerScript` (dead inside), `rot_porclain 0`. RoadSimpleGenerator nests it x4 (same pattern,
not studied here).

## 10. Lessons for a new tool in Jordan's style
- Give scatter-driven tools twin Manual/Script parms, and test the Script path - here it is mis-wired.
- Place everything from the guide geometry (carve fractions of the pole), including the light height.
- End every part subnet in an Output node; never rely on a display flag for a subnet's output.
- If zones select geometry internally, keep them legal from the start (no `/`), so no late rename is
  needed and consumers see the same strings the tool uses.
