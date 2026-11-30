# Study: AB::StreetLightGenerator::2.2

Source `Sops/CityProps/AB.StreetLightGenerator.2.2.hda`, 1243 nodes, nests `AB::HardwareMaker::2.0` x2
(`/Streetlight_001/HardwareMaker2`, `/Streetlight_004/HardwareMaker2`, both `FinalScale 0.26`). Not nested
by other tools in `networks/`. Description `networks/StreetLightGenerator.md`; check `.check.md`: FAIL 103
(live 101), REVIEW 152, INFO 46. **Release-prep additions 2026-11-30 (assistant):** root
`ZoneNamesTraffic`, `ZoneNames_002`, `ZoneNames_003`, and `StopLight_01/LensZones`,
`StopLight_02/LensZones` (comment "One zone per lamp, top to bottom").

## 1. What it makes
Two families by `LightStyle` (menu `usetokenvalue` 0 Traffic Light / 1 Street Light):
- **Street lights** (`StreetLightStyle` 0-3): `Streetlight_001` (155 nodes) and `Streetlight_004` (160) -
  a tapered pole (`SL_PoleHeight` 8.3 m) with cobra-head arm (`SL_ArmLength` 2.4) and base bolts;
  `Streetlight_002` (revolved post-top lamp, `create_street_light_revolved`), `Streetlight_003`
  (stem lamp, `st_light_c_*`, `stem_*`, `liht_rad`). Each → `StreetlightOut_00n` → `switch4`.
- **Traffic lights** (`TrafficLightStyle` 0-2): `light_a/b/c_assembly` → `TRAFFIC_LIGHT_A/B/C` →
  `switch5` → `ZoneNamesTraffic`; built from shared piece subnets at root: `StopLight_01/02` + `subnet3`
  (signal heads → `StopLightOut_01..03`), `CreateStopLightBase`, `subnet2`, `CreateSign_01`,
  `sign_create_02/03` (`SignOut_01`, `SIGN_OUT_02/03`), `WalkCreate_01`, `cross_button_create`,
  `CreateLightStem_01`, `create_street_light_a`.
Root `switch6` (`LightStyle`) → `switch1` (`vis_uvs`) → `switch3` (`newparameter` "Use Color") → `OUT`.
`Streetlight_001` and `_004` duplicate each other (same `subnet1/subnet2/subnet4` layout), and their lamp
head `subnet1/subnet2/subnet1` (29 nodes) is the same sub-network as `ElectricalParts
/Lights/Streetlight_001/subnet1/subnet2/subnet1` and `UtilityPoleGenerator /CreateElectricalParts
/Streetlight_001/subnet1/subnet2/subnet1` (29 nodes each) - one lamp head copied into four places.

## 2. Interface
Header `WorkMode`, `MaterialStyle`, `LightStyle`, `uv_layout_one`, `lightmaps_on`, `vis_uvs`,
`newparameter` (label "Use Color" - a default parm name left in place), `add_bevels`; then ~100 parms
gated by `hidewhen`, with heavy copy-suffix naming (`sgn1_sizeY2`, `light2_adj_Z3`, `sign1_filletshape3`,
`attacth_walk_pt_1..3`, `add_croos_light`, labels "Yert Adjust").
- **Dead (unreferenced):** `WorkMode`, `MaterialStyle`, `light2_adj_Z4`, `light2_adj_y4`,
  `add_sign1_corner_bev2/3`, `sign1_filletshape2/3`, `sgn2_sizeX3`, `sgn1_sizeY3`, `sgn1_sizeZ3`,
  `sign1_corner_bevel_amt3`, `sign1_border_amt3`, `base_top_inset2`, invisible `light1_adj_z`,
  `light2_adj_z` - i.e. **sign three is entirely unwired** and the material style switch does nothing.
- Material: `Streetlight_001/004` each have `PrincipledMaterials` and `UEMaterials` subnets but
  `switch1.input = 0` (constant) chooses Principled; the UE strings `L_04_UE_MAT_Metal`, `UE_MAT_Emit` are
  read only inside the unreachable `UEMaterials`.

## 3. Order of construction
Street light 004: pole by **A2 section stacking** - an `add1` radius profile (`pt4 x = ch("pt5x")*0.1`,
`pt5 x = ch("pt6x")*0.4`, heights typed 0.25/0.5/0.6/0.7/1.4) plus `circle` copies `transform7..19`
skinned (`skin3/4/5/6`), the shaft top at `ch("../../SL_PoleHeight")` (`scale 0.8` taper); parts named by
**attribcreate nodes named after the zone** (`MainPole`, `MainPoleCap` with `string1 = opname(".")`).
The pole is published as `MainPoleToCarve` and the arm height is a carve fraction
(`domainu2 = ch("../../SL_LightHeightAdj")`, B3). Arm: copied lamp head (`subnet1`, hand-modelled: 14 H1,
16 H3 each in _001/_004), placed on `SrtreetLightArmAttatch` (object merges of `../SrtreetLightArmAttatch`)
and lengthened by an **Edit SOP driven by a parm** (`edit1` on literal group `LightMoveGroup`, `t x =
ch("../../SL_LightLength")6495361328` - fused literal). Base bolts: `HardwareMaker2` copied to points
with `@N = {0,1,0}` → `MainPoleBase`. `CreatePointAttrs`: `delete @name=AttatchEnd` → scale 0 → fuse →
`@N {0,0,1}` (B4 attach point from a named zone). Materials → `transform21` (`-$YMIN`) → output.
Traffic light A: `TRAFFIC_LIGHT_A_BASE` → side faces of the `main_side` group split by normal (`x1 x2 z1
z2`) → collapsed to face centres (`primitive s 0`) → one face picked by `delete group 0..3` and a switch
on `walk_sign_attatch_pt` / `walk_sign_attatch_pt2` (integer chooses the mounting face) → walk sign
(`../../../WALK_01`) and cross button copied there; signal heads from `StopLightOut_03`; UV, lightmap,
normals, empty `material1`.

## 4. Hard-surface technique
A2 section stacks for poles; A4-style Add profiles with chained ratios; A1 sweeps for arms; face-centre
attach points (TrashCan idiom); D1 angle-group bevels (`EdgeBev1`) on bases; NURBS-then-convert with
rowcol UVs; hand-modelled lamp head reused by copy.

## 5. How it stays procedural
Poles, bases, traffic-light assembly and attach points are procedural; lamp heads are not.
- **H1 (live 50) / H3 (live 52)** sit almost entirely in `Streetlight_001/subnet1,2,4` and
  `Streetlight_004/subnet1,2,4` (the copied lamp head + bracket) and `Streetlight_004/edit1` +
  `LightMoveGroup` - real; the Edit SOP is used as a *parametric* deformer (its `t` is an expression), but
  its group is a literal point list, so it binds to the copied mesh.
- **R1 (60)** - pole section-stack scales are B7 ratios (fine); `CreateStopLightBase/transform*` and
  `Streetlight_001/transform*` carry absolute pushes (real B7 inconsistency, as PoleGenerator caps).
- **R2 (7)** - Add profiles with typed heights (0.25/0.5/0.6/0.7/1.4) beside ratio x-values: the pole
  profile's heights do not scale with `SL_PoleHeight` (real; only the top is placed by parm).
- **R9 (4)** - `Streetlight_001/circle3` and `Streetlight_004/circle3` reference `beginangle`/`endangle`
  on `circle2`, parms that the Circle SOP no longer has (renamed `angle` - inference: version drift), so
  both evaluate to 0 - real, and duplicated in both variants.
- Fused literals: `light_b_assembly/circle2.scale` and `light_c_assembly/circle2.scale` =
  `ch("../circle1/scale")0000000000000001`, and `Streetlight_004/edit1` above.

## 6. Output contract
`s@name` - street lights: `MainPole`, `MainPoleCap`, `MainPoleBase`, `StreetLightArm`, `StreetLightCase`,
`StreetLightEmit`, `AttatchEnd`, `HW_Bolt/Nut/Washer` (001/004); `StreetLightBody`, `StreetLightEmit`
(002/003 via recent `ZoneNames_002/003`). Traffic: `TrafficLightRed/Amber/Green/Arrow` (recent
`LensZones`), then `ZoneNamesTraffic` maps `SL_emit` (minus the four lens names) → `TrafficLightEmit`,
`SG_sign_one → SignOne`, `SG_sign_two → SignTwo`, `SG_walk_main → WalkSignalBody`, `SG_walk_emit →
WalkSignalEmit`, `SL_cross_button → CrossButton`, unnamed (`@name=""`) → `TrafficLightBody`.
`shop_materialpath` (Principled) or `unreal_material` (dead branch), `Cd` (unless "Use Color" off),
`uv`/`uv1`, vertex N. Point attach data (`AttatchEnd` → `@N`) is internal; nothing is exported as a
second output.

## 7. Idioms
**Zone named after its attribcreate node** (`string1 = opname(".")` on nodes called `MainPole`,
`MainPoleCap`) - C4 extended to `s@name` · **carve fraction of the published pole for the arm height**
(B3) · **integer parm picks one of four face-centre attach points** · **Edit SOP with an expression
translate as a parametric stretch** (candidate, but fragile) · **piece subnets → `*Out` nulls →
assembly subnets** (C1) · Principled/UE material subnets behind a switch (E, but unwired here).

## 8. Weak spots
- `MaterialStyle`, `WorkMode` and all of sign three dead; ~15 dead parms; copy-suffix parm names.
- Lamp head duplicated 4x across three HDAs; two near-identical street light variants.
- Absolute Add-profile heights; three fused-literal expressions.

## 9. Cross-tool contract
(a) Nested `AB::HardwareMaker::2.0` x2: `FinalScale 0.26`. (b) Consumes by name: `@name=AttatchEnd`
(attach), `@name=StreetLightEmit` (colour), `@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MainPole
@name=MainPoleBase @name=MainPoleCap @name=StreetLightArm @name=StreetLightCase` (material slot 1 and
`unreal_material`), `@name=AttatchEnd ... StreetLightArm/Case` (`material` groups), groups `SL_emit`,
`SG_*`, `main_side`, `x1 x2 z1 z2`, `LightMoveGroup`, `lens_01..04`, `lens_metal_0*`, `light_metal`;
node paths `../../TRAFFIC_LIGHT_A_BASE`, `../../StopLightOut_03`, `../../../WALK_01`. (c) Emits the
zones in section 6; `StreetLightArm/Case/Emit` are the same strings ElectricalParts and UtilityPole emit
(shared vocabulary by copy).

## 10. Lessons for a new tool in Jordan's style
- Put a shared sub-part (the cobra head) in one nested HDA; four copies already diverge.
- Drive pole profile heights as fractions of the pole height, not typed metres.
- Wire the MaterialStyle switch to the parm, or remove the parm; same for every per-variant block.
- Use named zones for attachment (`AttatchEnd` → point) - but spell them once, correctly.
