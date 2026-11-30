# StreetLightGenerator 2.2 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.StreetLightGenerator.2.2.hda`
- extracted: `C:/abtmp/mx/StreetLightGenerator_2.2/AB_8_8Sop_1StreetLightGenerator_8_82.2`
- operator: `AB::StreetLightGenerator::2.2` label "AB Street Lights"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 1243
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `WorkMode` "Work Mode" ordinal · default `0` · menu: 0 `0` Processing, 1 `1` Output
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal
- `LightStyle` "Light Style" ordinal · default `1` · menu: 0 `usetokenvalue` [['0', 'Traffic Light'], ['1', 'Street Light']]
- `uv_layout_one` "UV Layout" toggle · default `0`
- `lightmaps_on` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `newparameter` "Use Color" toggle · default `1`
- `add_bevels` "Add Bevels" toggle · default `0`
- `sepparm8` "" separator · default ``
- `TrafficLightStyle` "Traffic Light Style" ordinal · default `0` · hidewhen `{ LightStyle != 0 }` · menu: 0 `0` Style 01, 1 `1` Style 02, 2 `2` Style 03
- `TrafficLight_01` "TrafficLight 01" label · default `TrafficLight 01` · hidewhen `{ LightStyle != 0 }`
- `labelparm` "Structure Adjustments" label · default `` · hidewhen `{ LightStyle != 0 }`
- `traffic_light_arm_lngth` "Traffic Light Arm Length" float · default `3` · range `0.11 10` · hidewhen `{ LightStyle != 0 }`
- `light_base_width` "Light Base Width" float · default `0.5` · range `0.001 1` · hidewhen `{ LightStyle != 0 }`
- `base_height` "Base Height" float · default `0.5` · range `0.0001 1` · hidewhen `{ LightStyle != 0 }`
- `light_main_height` "Light Main Height" float · default `4` · range `0.1! 20` · hidewhen `{ LightStyle != 0 }`
- `light_arm_height` "Light Arm Height" float · default `0.1` · range `0.0001! 1` · hidewhen `{ LightStyle != 0 }`
- `light_arm_length` "Light Arm Length" float · default `2` · range `0.1! 20!` · hidewhen `{ LightStyle != 0 }`
- `arm_height_offset` "Arm Height Offset" float · default `0.5` · range `-2 2` · hidewhen `{ LightStyle != 0 }`
- `light_width` "Light Width" float · default `2` · range `0 10` · hidewhen `{ LightStyle != 0 }`
- `light_length` "Light Length" float · default `1.5` · range `-1 10` · hidewhen `{ LightStyle != 0 }`
- `light_emit_depth` "Light Emitter Depth" float · default `0.2` · range `0.001 1` · hidewhen `{ LightStyle != 0 }`
- `sepparm4` "" separator · default `` · hidewhen `{ LightStyle != 0 }`
- `add_walk_sign` "Add Walk Sign" toggle · default `1` · hidewhen `{ LightStyle != 0 }`
- `walk_sign_attatch_pt` "Walk Sign Attatch Point" integer · default `0` · range `0 3` · hidewhen `{ LightStyle != 0 }`
- `add_cross_button` "Add Cross Button" toggle · default `1` · hidewhen `{ LightStyle != 0 }`
- `walk_sign_attatch_pt2` "Cross Button Attatch Point" integer · default `0` · range `0 3` · hidewhen `{ LightStyle != 0 }`
- `add_on_adj` "Ad On Adjustments" label · default `` · hidewhen `{ LightStyle != 0 }`
- `light1_adj_z2` "Light One Horiz Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light1_adj_y` "Light One Yert Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_Z` "Light Two Horiz Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_y` "Light Two Yert Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_Z2` "Sign One Horiz Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_y2` "Sign One Yert Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_Z3` "Sign Two Horiz Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_y3` "Sign Two Yert Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_Z4` "Sign Three Horiz Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `light2_adj_y4` "Sign Three Yert Adjust" float · default `0` · range `-1 1` · hidewhen `{ LightStyle != 0 }`
- `sepparm6` "" separator · default `` · hidewhen `{ TrafficLightStyle != 1 }`
- `sgn1_sizeX` "Sign One Width" float · default `0.75` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sgn1_sizeY` "Sign One Height" float · default `0.5` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sgn1_sizeZ` "Sign One Depth" float · default `0.1` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sign1_border_amt` "Sign One Border" float · default `0.05` · range `0! 0.1` · hidewhen `{ LightStyle != 0 }`
- `add_sign1_corner_bev` "Add Corner Bevels" toggle · default `1` · hidewhen `{ LightStyle != 0 }`
- `sign1_corner_bevel_amt` "Sign One Corner Bevel Amt" float · default `0.02` · range `1e-06! 0.1` · hidewhen `{ LightStyle != 0 }`
- `sign1_filletshape` "Sign Bevel Size" ordinal · default `round` · hidewhen `{ LightStyle != 0 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `sepparm` "" separator · default `` · hidewhen `{ LightStyle != 0 }`
- `sgn2_sizeX2` "Sign Two Width" float · default `0.75` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sgn1_sizeY2` "Sign Two Height" float · default `0.5` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sgn1_sizeZ2` "Sign Two Depth" float · default `0.05` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sign1_border_amt2` "Sign Two Border" float · default `0.05` · range `0! 0.1` · hidewhen `{ LightStyle != 0 }`
- `add_sign1_corner_bev2` "Add Corner Bevels" toggle · default `1` · hidewhen `{ LightStyle != 0 }`
- `sign1_corner_bevel_amt2` "Sign Two Corner Bevel Amt" float · default `0.02` · range `1e-06! 0.1` · hidewhen `{ LightStyle != 0 }`
- `sign1_filletshape2` "Sign Two Bevel Size" ordinal · default `round` · hidewhen `{ LightStyle != 0 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `sepparm2` "" separator · default `` · hidewhen `{ LightStyle != 0 }`
- `sgn2_sizeX3` "Sign Three Width" float · default `0.5` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sgn1_sizeY3` "Sign Three Height" float · default `0.5` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `sgn1_sizeZ3` "Sign Three Depth" float · default `0.1` · range `0.0001! 10` · hidewhen `{ LightStyle != 0 }`
- `add_sign1_corner_bev3` "Add Corner Bevels" toggle · default `1` · hidewhen `{ LightStyle != 0 }`
- `sign1_corner_bevel_amt3` "Sign Three Corner Bevel Amt" float · default `0.02` · range `1e-06! 0.1` · hidewhen `{ LightStyle != 0 }`
- `sign1_filletshape3` "Sign Three Bevel Size" ordinal · default `round` · hidewhen `{ LightStyle != 0 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `sign1_border_amt3` "Sign Three Border" float · default `0.1` · range `0! 0.1` · hidewhen `{ LightStyle != 0 }`
- `sepparm3` "" separator · default `` · hidewhen `{ LightStyle != 0 }`
- `TrafficLight_02` "TrafficLight 02" label · default `TrafficLight 02` · hidewhen `{ TrafficLightStyle != 1 }`
- `light_b_pole_shape2` "Pole Shape" ordinal · default `1` · hidewhen `{ TrafficLightStyle != 1 }` · menu: 0 `0` Round, 1 `1` Square
- `light_b_pole_rad` "Pole Radius" float · default `0.1` · range `0.0001 1` · hidewhen `{ TrafficLightStyle != 1 }`
- `dist` "Distance" float · default `3` · range `0.001 10` · hidewhen `{ TrafficLightStyle != 1 }`
- `sepparm9` "" separator · default `` · hidewhen `{ LightStyle != 0 }`
- `TrafficLight_03` "Traffic Light 03" label · default `Traffic Light 03` · hidewhen `{ TrafficLightStyle != 2 }`
- `sepparm10` "" separator · default `` · hidewhen `{ TrafficLightStyle != 2 }`
- `light_base_color` "Light Metal Color" color size 3 · default `0.075 0.3 0.075` · range `0 1` · hidewhen `{ LightStyle != 0 }`
- `light_emit_clr1` "Light Emit Color" color size 3 · default `1 1 1` · range `0 1` · hidewhen `{ LightStyle != 0 }`
- `sign1_Front_color` "Sign One Front" color size 3 · default `0 1 0` · range `0 1` · hidewhen `{ LightStyle != 0 }`
- `sign_one_border` "Sign One Border" color size 3 · default `1 1 1` · range `0 1` · hidewhen `{ LightStyle != 0 }`
- `sign_one_back_color` "Sign One Back" color size 3 · default `0.05 0.05 0.05` · range `0 1` · hidewhen `{ LightStyle != 0 }`
- `light_c_pole_shape` "Pole Shape" ordinal · default `1` · hidewhen `{ TrafficLightStyle != 2 }` · menu: 0 `0` Round, 1 `1` Square
- `dist2` "Distance" float · default `3` · range `0 10` · hidewhen `{ TrafficLightStyle != 2 }`
- `light_c_pole_rad2` "Pole Radius" float · default `0.1` · range `0.0001 1` · hidewhen `{ TrafficLightStyle != 2 }`
- `add_croos_light` "Add Cross Light" toggle · default `1` · hidewhen `{ TrafficLightStyle != 2 }`
- `add_cross_button2` "Add Cross Button" toggle · default `1` · hidewhen `{ TrafficLightStyle != 2 }`
- `attacth_walk_pt_1` "Walk Sight Attach Point" integer · default `0` · range `0 3` · hidewhen `{ TrafficLightStyle != 2 }`
- `attacth_walk_pt_2` "Walk Sight Attach Point" integer · default `0` · range `0 3` · hidewhen `{ TrafficLightStyle != 2 }`
- `attacth_walk_pt_3` "Cross Button Attach Point" integer · default `0` · range `0 3` · hidewhen `{ TrafficLightStyle != 2 }`
- `sepparm5` "" separator · default `` · hidewhen `{ LightStyle != 0 }`
- `sepparm7` "" separator · default `` · hidewhen `{ LightStyle != 1 }`
- `StreetLightOptions` "Street Light Options" label · default `Street Light Options` · hidewhen `{ LightStyle != 1 }`
- `StreetLightStyle` "Street Light Style" ordinal · default `0` · hidewhen `{ LightStyle != 1 }` · menu: 0 `0` Street Light 01, 1 `1` Street Light 02, 2 `2` Street Light 03, 3 `3` Street Light 04
- `SL_PoleHeight` "Pole Height" float · default `8.3` · range `0 10` · hidewhen `{ LightStyle != 1 }`
- `SL_ArmLength` "Street Light Arm Lenth" float · default `2.4` · range `0 10` · hidewhen `{ LightStyle != 1 }`
- `SL_LightLength` "Light Length Adj." float · default `0` · range `-2 2` · hidewhen `{ LightStyle != 1 }`
- `light_base_width2` "Light Base Width" float · default `0.75` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `base_height2` "Base Height" float · default `1` · range `-1 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `base_top_inset2` "Base Top Inset" float · default `0.25` · range `-1 1` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `SL_LightHeightAdj` "Light Height Adj" float · default `0.85` · range `0! 1!`
- `light_main_height2` "Light Main Height" float · default `6` · range `0.1! 20` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `light_arm_height2` "Light Arm Height" float · default `0.2` · range `0.0001! 1` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `light_width2` "Light Width" float · default `3` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `light_length2` "Light Length" float · default `1` · range `-1 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `light_emit_depth2` "Light Emitter Depth" float · default `0.1` · range `0.001 1` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `light_arm_length2` "Light Arm Length" float · default `6` · range `0.1! 20!` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `arm_height_offset2` "Arm Height Offset" float · default `1` · range `-2 2` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 0 }`
- `sepparm11` "" separator · default `` · hidewhen `{ StreetLightStyle != 0 }`
- `sepparm12` "" separator · default `` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 1 }`
- `liight_stem_style` "Light Stem Style" ordinal · default `1` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }` · menu: 0 `0` Round, 1 `1` Square
- `st_light_c_base_width` "Base Width" float · default `0.25` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `st_light_c_base_height2` "Base Height" float · default `0.025` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `stem_1_height` "Stem One Height" float · default `0.1` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `stem_1_height2` "Main Stem Height" float · default `3` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `stem_1_height3` "Light Attachment Height" float · default `0.1` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `stem_height` "Stem Height" float · default `1` · range `0.1 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `stem_depth` "Stem Depth" float · default `1` · range `0.1 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `stem_rad` "Stem Radius" float · default `0.2` · range `0! 1` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `divisions` "Radius Resolution" integer · default `12` · range `1! 20` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `radius` "Stem Radius" float · default `0.04` · range `0.001 0.1` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `liht_rad` "Light Radius" float · default `0.1` · range `0 10` · hidewhen `{ LightStyle != 1 } { StreetLightStyle != 2 }`
- `SL_DoubleSided` "Double Sided" toggle · default `0` · hidewhen `{ LightStyle != 1 }`
- `sepparm13` "" separator · default ``
- `light1_adj_z` "Light One Horiz Adjust" float · default `0` · range `-3 3` · invisible `yes`
- `light2_adj_z` "Light Two Horiz Adjust" float · default `0` · range `-3 3` · invisible `yes`
- `L_04_UE_MAT_Metal` "Metal" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/Metal_Pole_01.Metal_Pole_01'`
- `UE_MAT_Emit` "Emit" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MAT_EmirSimple_Inst.MAT_EmirSimple_Inst'`

## Node type census

`delete` 135, `merge` 97, `xform` 93, `groupcreate` 93, `polyextrude::2.0` 67, `subnet` 52, `color` 52, `switch` 50, `groupdelete` 50, `output` 40, `null` 38, `object_merge` 36, `blast` 26, `convert` 25, `edit` 25, `uvunwrap` 23, `normal` 22, `copytopoints::2.0` 21, `fuse::2.0` 19, `principledshadercore` 18, `polybevel::3.0` 17, `fuse` 16, `skin` 14, `texture` 14, `reverse` 13, `circle` 12, `attribwrangle` 12, `uvlayout::3.0` 12, `name` 11, `polybevel::2.0` 10, `carve` 10, `attribcreate::2.0` 10, `dissolve::2.0` 8, `grid` 7, `principledshader::2.0` 6, `attribcopy` 6, `bound` 5, `add` 5, `material` 5, `matnet` 5, `facet` 5, `primitive` 5, `curve` 4, `copyxform` 4, `resample` 3, `grouprange` 3, `polyfill` 3, `attribdelete` 3, `sweep` 2, `knife` 2, `revolve` 2, `polybridge` 2, `ends` 2, `AB::HardwareMaker::2.0` 2, `surfacecolor::3.0` 2, `clean` 2, `box` 2, `divide` 2, `tube` 2, `ray` 2, `revolve::2.0` 2, `sphere` 1, `polywire` 1, `polyframe` 1, `attribpromote` 1, `uvquickshade` 1, `uvtransform::2.0` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×2

## Networks

### Network `/ (asset root)` (52 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`

#### `/Streetlight_001` — `subnet`

#### `/StopLight_01` — `subnet`

#### `/light_a_assembly` — `subnet`

#### `/TRAFFIC_LIGHT_A` — `null`
- inputs: 0 ← `light_a_assembly`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/light_b_assembly` — `subnet`

#### `/TRAFFIC_LIGHT_B` — `null`
- inputs: 0 ← `light_b_assembly`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/light_c_assembly` — `subnet`

#### `/TRAFFIC_LIGHT_C` — `null`
- inputs: 0 ← `light_c_assembly`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch5` — `switch`
- inputs: 0 ← `TRAFFIC_LIGHT_A`; 1 ← `TRAFFIC_LIGHT_B`; 2 ← `TRAFFIC_LIGHT_C`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../TrafficLightStyle")`

#### `/ZoneNamesTraffic` — `name`
- inputs: 0 ← `switch5`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 7 · `group1` = "SL_emit ^@name=TrafficLightRed ^@name=TrafficLightAmber ^@name=TrafficLightGreen ^@name=TrafficLightArrow" · `name1` = TrafficLightEmit · `group2` = SG_sign_one · `name2` = SignOne · `group3` = SG_sign_two · `name3` = SignTwo · `group4` = SG_walk_main · `name4` = WalkSignalBody · `group5` = SG_walk_emit · `name5` = WalkSignalEmit · `group6` = SL_cross_button · `name6` = CrossButton · `group7` = @name="" · `name7` = TrafficLightBody

#### `/StreetlightOut_001` — `null`
- inputs: 0 ← `Streetlight_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_002` — `subnet`

#### `/ZoneNames_002` — `name`
- inputs: 0 ← `Streetlight_002`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 2 · `group1` = "" · `name1` = StreetLightBody · `group2` = SL_emit · `name2` = StreetLightEmit

#### `/StreetlightOut_002` — `null`
- inputs: 0 ← `ZoneNames_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_003` — `subnet`

#### `/ZoneNames_003` — `name`
- inputs: 0 ← `Streetlight_003`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 2 · `group1` = "" · `name1` = StreetLightBody · `group2` = SL_emit · `name2` = StreetLightEmit

#### `/StreetlightOut_003` — `null`
- inputs: 0 ← `ZoneNames_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_004` — `subnet` [display, render]

#### `/StreetlightOut_004` — `null`
- inputs: 0 ← `Streetlight_004`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch4` — `switch`
- inputs: 0 ← `StreetlightOut_001`; 1 ← `StreetlightOut_002`; 2 ← `StreetlightOut_003`; 3 ← `StreetlightOut_004`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../StreetLightStyle")`

#### `/switch6` — `switch`
- inputs: 0 ← `ZoneNamesTraffic`; 1 ← `switch4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../LightStyle")`

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch6`
- parms: `g0` = 0

#### `/switch1` — `switch`
- inputs: 0 ← `switch6`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uvs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `vtxdel` = Cd

#### `/switch3` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `switch1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../newparameter")`

#### `/OUT` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/StopLight_02` — `subnet`

#### `/StopLightOut_01` — `null`
- inputs: 0 ← `StopLight_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StopLightOut_02` — `null`
- inputs: 0 ← `StopLight_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet3` — `subnet`

#### `/StopLightOut_03` — `null`
- inputs: 0 ← `subnet3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSign_01` — `subnet`

#### `/SignOut_01` — `null`
- inputs: 0 ← `CreateSign_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sign_create_02` — `subnet`

#### `/SIGN_OUT_02` — `null`
- inputs: 0 ← `sign_create_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sign_create_03` — `subnet`

#### `/SIGN_OUT_03` — `null`
- inputs: 0 ← `sign_create_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateStopLightBase` — `subnet`

#### `/subnet2` — `subnet`

#### `/TRAFFIC_LIGHT_A_BASE` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/traffic_light_choice` — `subnet`

#### `/street_light_choice` — `subnet`

#### `/switch2` — `switch`
- inputs: 0 ← `traffic_light_choice`; 1 ← `street_light_choice`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../LightStyle")`

#### `/create_street_light_a` — `subnet`

#### `/STREET_LIGHT_A_BASE` — `null`
- inputs: 0 ← `create_street_light_a`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WalkCreate_01` — `subnet`

#### `/WALK_01` — `null`
- inputs: 0 ← `WalkCreate_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateLightStem_01` — `subnet`

#### `/LIGHT_STEM_OUT` — `null`
- inputs: 0 ← `CreateLightStem_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/cross_button_create` — `subnet`

#### `/CROSS_BUTTON` — `null`
- inputs: 0 ← `cross_button_create`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Streetlight_001` (155 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/Streetlight_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.04 · `order` = 2 · `divs` = 14 · `arc` = "closed" · `angle` = 0 360

#### `/Streetlight_001/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0.25 0 · `pt2` = 0 0.5 0 · `pt3` = 0 0.6 0 · `pt4` = ƒ`ch("pt5x")*0.1` 0.7 0 · `pt5` = ƒ`ch("pt6x")*0.4` 1.4 0 · `pt6` = ƒ`ch("../../SL_ArmLength")` 1.4 0

#### `/Streetlight_001/convert8` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Streetlight_001/resample1` — `resample`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 46

#### `/Streetlight_001/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `resample1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/Streetlight_001/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Streetlight_001/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_001/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Streetlight_001/reverse1` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_001/subnet1` — `subnet`

#### `/Streetlight_001/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=259)]: `group` = "p307-255-2-15-16-17-11-14-13 p2-246-1-18-36-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-53-35-2 p255-280-253-254-257-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-258-256-255 p9-10-4-7-6-5-1-253-281 p307-306-305-304-303-302-301-300-299-298-297-296-295 p307-308-281 p293-292-291-290-289-288-287-286-285-284-283-282-281 p8-9 p13-12-3-54-0-8 p293-294-295" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/Streetlight_001/subnet2` — `subnet`
- inputs: 0 ← `polybevel4`

#### `/Streetlight_001/blast1` — `blast`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "off"

#### `/Streetlight_001/merge5` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `blast1`

#### `/Streetlight_001/switch_res` — `switch`
- inputs: 0 ← `merge5`; 1 ← `subnet1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `switch_res`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_001/subnet4` — `subnet`
- inputs: 0 ← `fuse2`

#### `/Streetlight_001/fuse6` — `fuse::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_001/polyfill1` — `polyfill`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/Streetlight_001/delete11` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Streetlight_001/StreetLightEmit` — `groupcreate`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_001/delete10` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/StreetLightCase` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_001/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `StreetLightCase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Streetlight_001/merge4` — `merge`
- inputs: 0 ← `StreetLightEmit`; 1 ← `uvunwrap3`

#### `/Streetlight_001/grouprange1` — `grouprange`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Streetlight_001/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/ends1` — `ends`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Streetlight_001/convert2` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_001/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = 1 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Streetlight_001/delete8` — `delete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/delete9` — `delete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/AttatchEnd` — `groupcreate`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 1 0 0 · `angle` = 0

#### `/Streetlight_001/merge20` — `merge`
- inputs: 0 ← `delete8`; 1 ← `AttatchEnd`

#### `/Streetlight_001/merge6` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `merge20`

#### `/Streetlight_001/group1` — `groupcreate`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.4958452731370926 0.37418854236602783 1 · `t` = 0.2520773634314537 0.20507246255874634 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_001/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/fuse1` — `fuse`
- inputs: 0 ← `delete2`

#### `/Streetlight_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.007842673920094967 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Streetlight_001/merge7` — `merge`
- inputs: 0 ← `merge6`; 1 ← `polyextrude1`

#### `/Streetlight_001/SrtreetLightArmAttatch2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../StreetLightArmOut

#### `/Streetlight_001/SrtreetLightArmAttatch1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SrtreetLightArmAttatch

#### `/Streetlight_001/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `SrtreetLightArmAttatch2`; 1 ← `SrtreetLightArmAttatch1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Streetlight_001/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../StreetLightLightOut

#### `/Streetlight_001/delete5` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = @name=AttatchEnd · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/transform6` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Streetlight_001/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse3`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_001/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Streetlight_001/merge8` — `merge`
- inputs: 0 ← `copytopoints2`; 1 ← `copytopoints1`

#### `/Streetlight_001/StreetLightArm` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_001/transform5` — `xform`
- inputs: 0 ← `StreetLightArm`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/Streetlight_001/color2` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_001/name3` — `name`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = AttatchEnd · `name1` = AttatchEnd

#### `/Streetlight_001/groupdelete7` — `groupdelete`
- inputs: 0 ← `name3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_001/normal4` — `normal`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_001/StreetLightArmOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MainPoleToCarve

#### `/Streetlight_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = "extrude1 extrudeFront extrudeSide"

#### `/Streetlight_001/transform2` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_001/transform13` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.0417610090225935 -0.030443578958511353 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_001/name2` — `name`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = StreetLightCase · `name1` = StreetLightCase

#### `/Streetlight_001/groupdelete6` — `groupdelete`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_001/normal3` — `normal`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_001/color8` — `color`
- inputs: 0 ← `normal3`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_001/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = @name=StreetLightEmit · `class` = 3 · `color` = 1 0.7925679683685303 0.5979999899864197 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_001/StreetLightLightOut` — `null`
- inputs: 0 ← `color9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_001/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MainPoleOut

#### `/Streetlight_001/merge13` — `merge`
- inputs: 0 ← `merge8`; 1 ← `object_merge3`

#### `/Streetlight_001/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PoleBaseOut

#### `/Streetlight_001/merge18` — `merge`
- inputs: 0 ← `merge13`; 1 ← `object_merge4`

#### `/Streetlight_001/clean1` — `clean`
- inputs: 0 ← `merge18`
- parms: `fusepts` = "on" · `make_manifold` = "on"

#### `/Streetlight_001/fuse4` — `fuse::2.0`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/Streetlight_001/ZoneNames` — `name`
- inputs: 0 ← `fuse4`
- comment: Lens polygon -> StreetLightEmit; arm end cap -> StreetLightArm
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 2 · `group1` = @name=patch · `name1` = StreetLightEmit · `group2` = @name=AttatchEnd · `name2` = StreetLightArm

#### `/Streetlight_001/PrincipledMaterials` — `subnet`
- inputs: 0 ← `ZoneNames`

#### `/Streetlight_001/UEMaterials` — `subnet`
- inputs: 0 ← `fuse4`

#### `/Streetlight_001/switch1` — `switch` [display, render]
- inputs: 0 ← `PrincipledMaterials`; 1 ← `UEMaterials`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_001/transform21` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_001/output0` — `output`
- inputs: 0 ← `transform21`
- parms: `outputidx` = 0

#### `/Streetlight_001/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.1 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/Streetlight_001/reverse3` — `reverse`
- inputs: 0 ← `circle2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_001/transform4` — `xform`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../SL_PoleHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8

#### `/Streetlight_001/merge9` — `merge`
- inputs: 0 ← `reverse3`; 1 ← `transform4`

#### `/Streetlight_001/skin2` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Streetlight_001/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.75 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Streetlight_001/carve2` — `carve`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.775 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Streetlight_001/delete6` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete6`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_001/SrtreetLightArmAttatch` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_001/transform7` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/merge10` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform7`; 2 ← `transform8`; 3 ← `transform9`

#### `/Streetlight_001/skin3` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Streetlight_001/MainPoleToCarve` — `null`
- inputs: 0 ← `skin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_001/uvtexture2` — `texture`
- inputs: 0 ← `MainPoleToCarve`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 6 1

#### `/Streetlight_001/convert3` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_001/color3` — `color`
- inputs: 0 ← `convert3`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_001/MainPole` — `attribcreate::2.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Streetlight_001/uvtexture3` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 0.05 1

#### `/Streetlight_001/convert4` — `convert`
- inputs: 0 ← `uvtexture3`
- comment: Referenced from convert3
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/Streetlight_001/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.08485488891601545 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.79 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/merge12` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform10`; 2 ← `transform11`; 3 ← `transform12`

#### `/Streetlight_001/skin4` — `skin`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Streetlight_001/uvtexture4` — `texture`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 0.5 1

#### `/Streetlight_001/convert5` — `convert`
- inputs: 0 ← `uvtexture4`
- comment: Referenced from convert3
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = 10 · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/Streetlight_001/merge21` — `merge`
- inputs: 0 ← `convert4`; 1 ← `convert5`

#### `/Streetlight_001/color4` — `color`
- inputs: 0 ← `merge21`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_001/MainPoleCap` — `attribcreate::2.0`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Streetlight_001/merge11` — `merge`
- inputs: 0 ← `MainPole`; 1 ← `MainPoleCap`

#### `/Streetlight_001/normal5` — `normal`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_001/MainPoleOut` — `null`
- inputs: 0 ← `normal5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_001/circle3` — `circle`
- comment: Referenced from circle2
- parms [defaults: consensus(n=289)]: `type` = ƒ`ch("../circle2/type")` · `orient` = ƒ`ch("../circle2/orient")` · `rad` = ƒ`ch("../circle2/radx")` ƒ`ch("../circle2/rady")` · `t` = ƒ`ch("../circle2/tx")` ƒ`ch("../circle2/ty")` ƒ`ch("../circle2/tz")` · `r` = ƒ`ch("../circle2/rx")` ƒ`ch("../circle2/ry")` ƒ`ch("../circle2/rz")` · `scale` = ƒ`ch("../circle2/scale")` · `order` = ƒ`ch("../circle2/order")` · `divs` = ƒ`ch("../circle2/divs")` · `arc` = ƒ`ch("../circle2/arc")` · `angle` = ƒ`ch("../circle2/beginangle")` ƒ`ch("../circle2/endangle")` · `imperfect` = ƒ`ch("../circle2/imperfect")`

#### `/Streetlight_001/transform14` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform15` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.08 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform16` — `xform`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.48 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/merge14` — `merge`
- inputs: 0 ← `circle3`; 1 ← `transform14`; 2 ← `transform15`; 3 ← `transform16`

#### `/Streetlight_001/skin5` — `skin`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Streetlight_001/transform17` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/transform18` — `xform`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.02 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/merge15` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`; 2 ← `transform18`

#### `/Streetlight_001/skin6` — `skin`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Streetlight_001/uvtexture5` — `texture`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_001/convert6` — `convert`
- inputs: 0 ← `uvtexture5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/Streetlight_001/uvtexture6` — `texture`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_001/convert7` — `convert`
- inputs: 0 ← `uvtexture6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_001/merge16` — `merge`
- inputs: 0 ← `convert6`; 1 ← `convert7`

#### `/Streetlight_001/bound1` — `bound`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=101)]: `minpad` = 0.05 0.02 ƒ`ch("minpadx")` · `maxpad` = ƒ`ch("minpadx")` 0 ƒ`ch("minpadx")`

#### `/Streetlight_001/color6` — `color`
- inputs: 0 ← `merge16`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_001/group2` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Streetlight_001/delete7` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.1 · `filletshape` = "round" · `divisions` = 12

#### `/Streetlight_001/reverse4` — `reverse`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Streetlight_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Streetlight_001/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.0075 · `filletshape` = "round" · `divisions` = 2

#### `/Streetlight_001/color7` — `color`
- inputs: 0 ← `polybevel5`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Streetlight_001/merge17` — `merge`
- inputs: 0 ← `color6`; 1 ← `uvunwrap1`

#### `/Streetlight_001/transform19` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.75 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `transform19`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_001/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.26 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/Streetlight_001/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Streetlight_001/groupdelete5` — `groupdelete`
- inputs: 0 ← `merge17`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_001/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainPoleBase

#### `/Streetlight_001/normal2` — `normal`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_001/merge19` — `merge`
- inputs: 0 ← `normal2`; 1 ← `copytopoints3`

#### `/Streetlight_001/PoleBaseOut` — `null`
- inputs: 0 ← `merge19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_001/transform20` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

### Network `/Streetlight_001/subnet1` (6 nodes, context Sop)


#### `/Streetlight_001/subnet1/subnet2` — `subnet`

#### `/Streetlight_001/subnet1/edit4` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 321 · `grouptype` = "points" · `t` = -0.0035552978515625 0 0 · `s` = 1 1 1 · `p` = 3.48447585105896 1.2404173612594604 2.652362525168428e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet1/fuse1` — `fuse`
- inputs: 0 ← `edit4`

#### `/Streetlight_001/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p253-12 p253-8"

#### `/Streetlight_001/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = p293-320

#### `/Streetlight_001/subnet1/dissolve3` — `dissolve::2.0` [display, render]
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = p320-295

### Network `/Streetlight_001/subnet1/subnet2` (4 nodes, context Sop)


#### `/Streetlight_001/subnet1/subnet2/subnet1` — `subnet`

#### `/Streetlight_001/subnet1/subnet2/fuse1` — `fuse`
- inputs: 0 ← `subnet1`

#### `/Streetlight_001/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p257-258-262-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-265-261-256 p254-256"

#### `/Streetlight_001/subnet1/subnet2/edit2` — `edit` [display, render]
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 278-331 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.276320219039917 0 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Streetlight_001/subnet1/subnet2/subnet1` (29 nodes, context Sop)


#### `/Streetlight_001/subnet1/subnet2/subnet1/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,1.4,-0.2 0,1.4,0.2 0,1.6,0.2 0,1.6,-0.2 " · `close` = "on"

#### `/Streetlight_001/subnet1/subnet2/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=259)]: `group` = "2 3" · `grouptype` = "points" · `offset` = 0.15 · `filletshape` = "chamfer" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Streetlight_001/subnet1/subnet2/subnet1/transform3` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 2.6000001430511475 -0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Streetlight_001/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.9015254974365234 1.3783931732177734 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0.3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Streetlight_001/subnet1/subnet2/subnet1/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "3.1483,1.5,0 3.1483,1.5,0.05 3.1483,1.49766,0.0851562 3.1483,1.49063,0.115625 3.1483,1.47891,0.141406 3.1483,1.4625,0.1625 3.1483,1.44141,0.178906 3.1483,1.41562,0.190625 3.1483,1.38516,0.197656 3.1483,1.35,0.2 3.1483,1.25679,0.2 3.1483,1.25679,0 " · `close` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `curve3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet1/subnet2/subnet1/revolve1` — `revolve`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 3.3000001907348633 1.5000001192092896 0 · `dir` = 0 1 0 · `polys` = "off" · `imperfect` = "off" · `type` = "openarc" · `angle` = 0 180 · `divs` = 22 · `order` = 4 · `cap` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/convert2` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_001/subnet1/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `convert2`

#### `/Streetlight_001/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `merge1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "20 41 44 47 268-289" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.278393030166626 7.450580596923828e-9 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "20 41 44 47 268-289" · `negate` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0 40" · `negate` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/Streetlight_001/subnet1/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "19 40" · `negate` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/fuse2` — `fuse`
- inputs: 0 ← `blast3`

#### `/Streetlight_001/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = p1-3-7-8-9-6-12-11-10-2-60-5-14-15-16-13-19-18-17-4-0-39-59-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-40-20-1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/fuse3` — `fuse`
- inputs: 0 ← `polyextrude3`

#### `/Streetlight_001/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 18-19 37 238-260 277-303" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.2845165729522705 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = "0 18-19 37 238-260 277-303" · `dist` = -0.013627156615257263 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 289-292 · `negate` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 288-289 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.4794063568115234 1.2667580842971802 1.4901161193847656e-8 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 288-289 · `negate` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 278-297 · `negate` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2149)]: `group` = p257-254-309-259-260-264-307-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-263-257 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.03 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "306e2 307e2 308e2 309e2 310e2 311e2 312e2 313e2 314e2 315e2 316e2 317e2 318e2 319e2 320e2 321e2 322e2 323e2 324e2 325e2 326e2 327e2 328e2 329e2 330e2 331e2 332e2 333e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet1/subnet2/subnet1/fuse4` — `fuse` [display, render]
- inputs: 0 ← `polyextrude6`

### Network `/Streetlight_001/subnet2` (16 nodes, context Sop)


#### `/Streetlight_001/subnet2/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "on"

#### `/Streetlight_001/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/Streetlight_001/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet2/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/subnet2/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/subnet2/edit4` — `edit`
- inputs: 0 ← `delete2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "points" · `t` = -0.0054857730865478516 0 0 · `s` = 1 1 1 · `p` = 3.478823661804199 1.2404173612594604 5.250730623629352e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=157)]: `divisions` = 2 · `srcgroup` = p42-41-55 · `dstgroup` = "p40-39 p53-40"

#### `/Streetlight_001/subnet2/blast3` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = 36 · `grouptype` = "points" · `negate` = "off"

#### `/Streetlight_001/subnet2/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 37 · `grouptype` = "points" · `negate` = "off"

#### `/Streetlight_001/subnet2/edit5` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.469827175140381 1.2404173612594604 -0.024417154490947723 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet2/blast5` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = 23 · `negate` = "off"

#### `/Streetlight_001/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "10 22" · `negate` = "off"

#### `/Streetlight_001/subnet2/blast7` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = 10 · `negate` = "off"

#### `/Streetlight_001/subnet2/edit6` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 21 · `grouptype` = "points" · `t` = -0.0013289451599121094 0 0 · `s` = 1 1 1 · `p` = 3.4590024948120117 1.2404173612594604 7.748603820800781e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet2/merge5` — `merge`
- inputs: 0 ← `polybridge1`; 1 ← `edit6`

#### `/Streetlight_001/subnet2/edit7` — `edit` [display, render]
- inputs: 0 ← `merge5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 56 · `grouptype` = "points" · `t` = 0.001764535903930664 0 0 · `s` = 1 1 1 · `p` = 3.4715733528137207 1.2404173612594604 1.4901161193847656e-8 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Streetlight_001/subnet4` (11 nodes, context Sop)

- dots: __dot1 ← polyextrude2 0 1

#### `/Streetlight_001/subnet4/extrude1` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.5304648876190186 0.13094604015350342 1 · `t` = 3.227573275566101 1.2017168402671814 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_001/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `extrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrude1 · `dist` = 0.025 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Streetlight_001/subnet4/delete3` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/subnet4/subnet3` — `subnet`

#### `/Streetlight_001/subnet4/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_001/subnet4/transform1` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `group` = extrude1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.922 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_001/subnet4/merge1` — `merge`
- inputs: 0 ← `delete3`; 1 ← `subnet3`; 2 ← `transform1`

#### `/Streetlight_001/subnet4/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = 1182-1203 · `dist` = 0 · `inset` = 0.014 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet4/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_001/subnet4/polyextrude5` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.009 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_001/subnet4/output0` — `output`
- inputs: 0 ← `polyextrude5`
- parms: `outputidx` = 0

### Network `/Streetlight_001/subnet4/subnet3` (7 nodes, context Sop)


#### `/Streetlight_001/subnet4/subnet3/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.4851059383816189 0.7451967663235146 0.3516762223508633 · `t` = 2.5917630195617676 1.321920394897461 0.1028950922191143 · `scale` = 0.09 · `divrate` = 4 4 4

#### `/Streetlight_001/subnet4/subnet3/edit3` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p7-4 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5521788597106934 1.3410675525665283 0.1028950959444046 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_001/subnet4/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.038 · `filletshape` = "round" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/Streetlight_001/subnet4/subnet3/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Streetlight_001/subnet4/subnet3/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = "p6-9-17-18-19-20-21-7-16-15-14-13-12-8-3-2-6 p10-5-1-0-11-27-28-29-30-31-4-26-25-24-23-22-10" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Streetlight_001/subnet4/subnet3/switch_hr_lr_1` — `switch`
- inputs: 0 ← `polybevel3`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_001/subnet4/subnet3/copy1` — `copyxform` [display, render]
- inputs: 0 ← `switch_hr_lr_1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 -0.1 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

### Network `/Streetlight_001/PrincipledMaterials` (3 nodes, context Sop)


#### `/Streetlight_001/PrincipledMaterials/material1` — `material`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 3 · `group1` = "@name=AttatchEnd @name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MainPole @name=MainPoleBase @name=StreetLightArm @name=StreetLightCase" · `shop_materialpath1` = ../mats/StreetLightMetal · `group2` = @name=StreetLightEmit · `shop_materialpath2` = ../mats/StreetLightEmit · `group3` = @name=MainPoleCap · `shop_materialpath3` = ../mats/StreetLightMetalTop

#### `/Streetlight_001/PrincipledMaterials/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/Streetlight_001/PrincipledMaterials/mats` — `matnet`

### Network `/Streetlight_001/PrincipledMaterials/mats` (4 nodes, context Vop)


#### `/Streetlight_001/PrincipledMaterials/mats/surfacecolor1` — `surfacecolor::3.0`

#### `/Streetlight_001/PrincipledMaterials/mats/StreetLightMetal` — `principledshader::2.0`
- inputs: 1 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/Streetlight_001/PrincipledMaterials/mats/StreetLightEmit` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/Streetlight_001/PrincipledMaterials/mats/StreetLightMetalTop` — `principledshader::2.0`
- inputs: 1 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/Streetlight_001/UEMaterials` (3 nodes, context Sop)


#### `/Streetlight_001/UEMaterials/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MainPole @name=MainPoleBase @name=MainPoleCap @name=StreetLightArm @name=StreetLightCase" · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/Metals/StreetLightsMetal.StreetLightsMetal'

#### `/Streetlight_001/UEMaterials/unreal_material1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=StreetLightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_VertexColors.Emit_VertexColors'

#### `/Streetlight_001/UEMaterials/output0` — `output`
- inputs: 0 ← `unreal_material1`
- parms: `outputidx` = 0

### Network `/StopLight_01` (64 nodes, context Sop)

- dots: __dot1 ← copy1 0 1

#### `/StopLight_01/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateStopLightBase/BaseLightOut

#### `/StopLight_01/LightBaseIn` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StopLight_01/copy1` — `copyxform`
- inputs: 0 ← `LightBaseIn`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`-bbox("../LightBaseIn", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/StopLight_01/delete13` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = light_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/StopLight_01/divide1` — `divide`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/StopLight_01/bound1` — `bound`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0.1 0 · `maxpad` = 0.1 0.1 0

#### `/StopLight_01/delete17` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.027 · `filletshape` = "round" · `divisions` = 3

#### `/StopLight_01/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/StopLight_01/delete15` — `delete`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3347)]: `group` = light_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_01/light_metal` — `groupcreate`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/delete1` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/delete5` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_metal_01` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/delete6` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/merge1` — `merge`
- inputs: 0 ← `lens_metal_01`; 1 ← `lens_01`

#### `/StopLight_01/delete2` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/delete8` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete6` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_metal_02` — `groupcreate`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/delete7` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/merge2` — `merge`
- inputs: 0 ← `lens_metal_02`; 1 ← `lens_02`

#### `/StopLight_01/delete3` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/delete10` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete7` — `groupdelete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_metal_03` — `groupcreate`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/delete9` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_03` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/merge10` — `merge`
- inputs: 0 ← `lens_metal_03`; 1 ← `lens_03`

#### `/StopLight_01/delete4` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/delete16` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete8` — `groupdelete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_metal_04` — `groupcreate`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/delete11` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/lens_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/merge11` — `merge`
- inputs: 0 ← `lens_metal_04`; 1 ← `lens_04`

#### `/StopLight_01/merge3` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge2`; 2 ← `merge10`; 3 ← `merge11`

#### `/StopLight_01/merge9` — `merge`
- inputs: 0 ← `light_metal`; 1 ← `merge3`

#### `/StopLight_01/transform7` — `xform`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/StopLight_01/color5` — `color`
- inputs: 0 ← `transform7`
- parms: `group` = lens_01 · `class` = 3 · `color` = 1 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_01/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = lens_02 · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_01/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = lens_03 · `class` = 3 · `color` = 1 0.797 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_01/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = lens_04 · `class` = 3 · `color` = 0 0.797 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_01/color1` — `color`
- inputs: 0 ← `color8`
- parms: `group` = "lens_metal_0* light_metal" · `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_01/LensZones` — `name`
- inputs: 0 ← `color1`
- comment: One zone per lamp, top to bottom
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 4 · `group1` = lens_01 · `name1` = TrafficLightRed · `group2` = lens_02 · `name2` = TrafficLightAmber · `group3` = lens_03 · `name3` = TrafficLightGreen · `group4` = lens_04 · `name4` = TrafficLightArrow

#### `/StopLight_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `LensZones`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/StopLight_01/transform8` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5

#### `/StopLight_01/delete18` — `delete`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3347)]: `group` = lens_0* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete` — `groupdelete`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/delete19` — `delete`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3347)]: `group` = lens_0* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_01/groupdelete9` — `groupdelete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_01/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_01/merge4` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main`

#### `/StopLight_01/normal1` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/StopLight_01/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/light_a_assembly` (18 nodes, context Sop)

- network boxes: `__netbox1`

#### `/light_a_assembly/object_merge11` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TRAFFIC_LIGHT_A_BASE

#### `/light_a_assembly/subnet1` — `subnet`
- inputs: 0 ← `object_merge11`

#### `/light_a_assembly/merge1` — `merge`
- inputs: 0 ← `subnet1`; 1 ← `object_merge11`

#### `/light_a_assembly/switch2` — `switch`
- inputs: 0 ← `object_merge11`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_walk_sign")`

#### `/light_a_assembly/subnet2` — `subnet`
- inputs: 0 ← `object_merge11`

#### `/light_a_assembly/merge2` — `merge`
- inputs: 0 ← `switch2`; 1 ← `subnet2`

#### `/light_a_assembly/switch1` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_cross_button")`

#### `/light_a_assembly/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StopLightOut_03

#### `/light_a_assembly/merge6` — `merge`
- inputs: 0 ← `switch1`; 1 ← `object_merge12`

#### `/light_a_assembly/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/light_a_assembly/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/light_a_assembly/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_one")`

#### `/light_a_assembly/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/light_a_assembly/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/light_a_assembly/normal1` — `normal`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/light_a_assembly/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/light_a_assembly/OUT` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/light_a_assembly/mats` — `matnet`

### Network `/light_a_assembly/subnet1` (21 nodes, context Sop)


#### `/light_a_assembly/subnet1/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = main_side · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet1/facet1` — `facet`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/light_a_assembly/subnet1/x1` — `groupcreate`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/light_a_assembly/subnet1/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/light_a_assembly/subnet1/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/light_a_assembly/subnet1/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/light_a_assembly/subnet1/delete2` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet1/normal1` — `normal`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/light_a_assembly/subnet1/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/light_a_assembly/subnet1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../WALK_01

#### `/light_a_assembly/subnet1/delete3` — `delete`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet1/delete4` — `delete`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet1/delete5` — `delete`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet1/delete6` — `delete`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet1/switch2` — `switch`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../walk_sign_attatch_pt")`

#### `/light_a_assembly/subnet1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `switch2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/light_a_assembly/subnet1/switch3` — `switch`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = 3

#### `/light_a_assembly/subnet1/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `switch3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/light_a_assembly/subnet1/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `copytopoints2`

#### `/light_a_assembly/subnet1/switch1` — `switch`
- inputs: 0 ← `copytopoints1`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/light_a_assembly/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/light_a_assembly/subnet2` (18 nodes, context Sop)


#### `/light_a_assembly/subnet2/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = main_side · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet2/facet1` — `facet`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/light_a_assembly/subnet2/x1` — `groupcreate`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/light_a_assembly/subnet2/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/light_a_assembly/subnet2/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/light_a_assembly/subnet2/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/light_a_assembly/subnet2/delete2` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet2/normal1` — `normal`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/light_a_assembly/subnet2/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/light_a_assembly/subnet2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../CROSS_BUTTON

#### `/light_a_assembly/subnet2/transform1` — `xform`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/light_a_assembly/subnet2/delete3` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet2/delete4` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet2/delete5` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet2/delete6` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_a_assembly/subnet2/switch2` — `switch`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../walk_sign_attatch_pt2")`

#### `/light_a_assembly/subnet2/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `switch2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/light_a_assembly/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `copytopoints1`
- parms: `outputidx` = 0

### Network `/light_a_assembly/create_light_map` (4 nodes, context Sop)


#### `/light_a_assembly/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/light_a_assembly/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/light_a_assembly/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/light_a_assembly/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/light_a_assembly/mats` (6 nodes, context Vop)


#### `/light_a_assembly/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_a_assembly/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_a_assembly/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_a_assembly/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_a_assembly/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_a_assembly/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

### Network `/light_b_assembly` (20 nodes, context Sop)

- network boxes: `__netbox1`

#### `/light_b_assembly/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StopLightOut_02

#### `/light_b_assembly/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../light_b_pole_rad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/light_b_assembly/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../circle1/scale")0000000000000001` · `order` = 4 · `divs` = 4 · `arc` = "closed" · `angle` = 0 360

#### `/light_b_assembly/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 45 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_b_assembly/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `transform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../light_b_pole_shape2")`

#### `/light_b_assembly/reverse1` — `reverse`
- inputs: 0 ← `switch1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/light_b_assembly/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/light_b_assembly/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMAX`

#### `/light_b_assembly/transform3` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8

#### `/light_b_assembly/merge1` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform2`

#### `/light_b_assembly/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_b_assembly/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/light_b_assembly/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/light_b_assembly/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_one")`

#### `/light_b_assembly/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/light_b_assembly/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/light_b_assembly/normal1` — `normal`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/light_b_assembly/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/light_b_assembly/OUT` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/light_b_assembly/mats` — `matnet`

### Network `/light_b_assembly/create_light_map` (4 nodes, context Sop)


#### `/light_b_assembly/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/light_b_assembly/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/light_b_assembly/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/light_b_assembly/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/light_b_assembly/mats` (6 nodes, context Vop)


#### `/light_b_assembly/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_b_assembly/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_b_assembly/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_b_assembly/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_b_assembly/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_b_assembly/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

### Network `/light_c_assembly` (44 nodes, context Sop)

- network boxes: `__netbox1`

#### `/light_c_assembly/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StopLightOut_02

#### `/light_c_assembly/IN` — `null`
- inputs: 0 ← `object_merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/light_c_assembly/transform1` — `xform`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../IN", D_XSIZE)*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/transform5` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform5`

#### `/light_c_assembly/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../light_c_pole_rad2")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/light_c_assembly/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../circle1/scale")0000000000000001` · `order` = 4 · `divs` = 4 · `arc` = "closed" · `angle` = 0 360

#### `/light_c_assembly/transform3` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 45 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../light_c_pole_shape")`

#### `/light_c_assembly/reverse1` — `reverse`
- inputs: 0 ← `switch1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/light_c_assembly/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../dist2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/light_c_assembly/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMAX`

#### `/light_c_assembly/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/merge2` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform2`

#### `/light_c_assembly/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WALK_01

#### `/light_c_assembly/transform7` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/transform12` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0.036 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/subnet1` — `subnet`
- inputs: 0 ← `transform2`

#### `/light_c_assembly/copytopoints34` — `copytopoints::2.0`
- inputs: 0 ← `transform12`; 1 ← `subnet1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/light_c_assembly/transform9` — `xform`
- inputs: 0 ← `copytopoints34`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/transform13` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../transform12/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/subnet3` — `subnet`
- inputs: 0 ← `transform2`

#### `/light_c_assembly/copytopoints35` — `copytopoints::2.0`
- inputs: 0 ← `transform13`; 1 ← `subnet3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/light_c_assembly/merge3` — `merge`
- inputs: 0 ← `transform9`; 1 ← `copytopoints35`

#### `/light_c_assembly/transform10` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.3829817473888397 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/merge5` — `merge`
- inputs: 0 ← `merge2`; 1 ← `transform10`

#### `/light_c_assembly/switch2` — `switch`
- inputs: 0 ← `merge2`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_croos_light")`

#### `/light_c_assembly/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CROSS_BUTTON

#### `/light_c_assembly/subnet2` — `subnet`
- inputs: 0 ← `transform2`

#### `/light_c_assembly/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `object_merge2`; 1 ← `subnet2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/light_c_assembly/transform11` — `xform`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.8545798063278198 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/merge4` — `merge`
- inputs: 0 ← `switch2`; 1 ← `transform11`

#### `/light_c_assembly/switch3` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_cross_button2")`

#### `/light_c_assembly/transform6` — `xform`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/light_c_assembly/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/light_c_assembly/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/light_c_assembly/switch5` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_one")`

#### `/light_c_assembly/create_light_map` — `subnet`
- inputs: 0 ← `switch5`

#### `/light_c_assembly/switch4` — `switch`
- inputs: 0 ← `switch5`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/light_c_assembly/normal1` — `normal`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/light_c_assembly/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/light_c_assembly/OUT` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/light_c_assembly/mats` — `matnet`

### Network `/light_c_assembly/subnet1` (14 nodes, context Sop)


#### `/light_c_assembly/subnet1/facet1` — `facet`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/light_c_assembly/subnet1/x1` — `groupcreate`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/light_c_assembly/subnet1/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/light_c_assembly/subnet1/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/light_c_assembly/subnet1/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/light_c_assembly/subnet1/delete2` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet1/normal1` — `normal`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/light_c_assembly/subnet1/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/light_c_assembly/subnet1/transform7` — `xform`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/light_c_assembly/subnet1/delete3` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet1/delete4` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet1/delete5` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet1/delete6` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet1/switch2` — `switch` [display, render]
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../attacth_walk_pt_2")`

### Network `/light_c_assembly/subnet3` (14 nodes, context Sop)


#### `/light_c_assembly/subnet3/facet1` — `facet`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/light_c_assembly/subnet3/x1` — `groupcreate`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/light_c_assembly/subnet3/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/light_c_assembly/subnet3/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/light_c_assembly/subnet3/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/light_c_assembly/subnet3/delete2` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet3/normal1` — `normal`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/light_c_assembly/subnet3/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/light_c_assembly/subnet3/transform7` — `xform`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/light_c_assembly/subnet3/delete3` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet3/delete4` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet3/delete5` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet3/delete6` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet3/switch2` — `switch` [display, render]
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../attacth_walk_pt_1")`

### Network `/light_c_assembly/subnet2` (14 nodes, context Sop)


#### `/light_c_assembly/subnet2/facet1` — `facet`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/light_c_assembly/subnet2/x1` — `groupcreate`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/light_c_assembly/subnet2/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/light_c_assembly/subnet2/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/light_c_assembly/subnet2/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/light_c_assembly/subnet2/delete2` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet2/normal1` — `normal`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/light_c_assembly/subnet2/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/light_c_assembly/subnet2/transform7` — `xform`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/light_c_assembly/subnet2/delete3` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet2/delete4` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet2/delete5` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet2/delete6` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/light_c_assembly/subnet2/switch2` — `switch` [display, render]
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../attacth_walk_pt_3")`

### Network `/light_c_assembly/create_light_map` (4 nodes, context Sop)


#### `/light_c_assembly/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/light_c_assembly/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/light_c_assembly/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/light_c_assembly/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/light_c_assembly/mats` (6 nodes, context Vop)


#### `/light_c_assembly/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_c_assembly/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_c_assembly/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_c_assembly/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_c_assembly/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/light_c_assembly/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

### Network `/Streetlight_002` (17 nodes, context Sop)


#### `/Streetlight_002/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LIGHT_STEM_OUT

#### `/Streetlight_002/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = lightAttatchPoint · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved` — `subnet`

#### `/Streetlight_002/transform1` — `xform`
- inputs: 0 ← `create_street_light_revolved`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$YMIN` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_002/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@N = {0.0,1.0,0.0};    " · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_002/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Streetlight_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_002/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_002/merge1` — `merge`
- inputs: 0 ← `SL_main`; 1 ← `copytopoints1`

#### `/Streetlight_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Streetlight_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Streetlight_002/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_one")`

#### `/Streetlight_002/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/Streetlight_002/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/Streetlight_002/groupdelete2` — `groupdelete`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 lightAttatchPoint"

#### `/Streetlight_002/normal1` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Streetlight_002/OUT` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Streetlight_002/create_street_light_revolved` (6 nodes, context Sop)


#### `/Streetlight_002/create_street_light_revolved/tube3` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = ƒ`ch("../tube4/rad1")` ƒ`ch("../tube4/rad2")` · `radscale` = ƒ`ch("../tube4/radscale")` · `height` = ƒ`ch("../tube4/height")` · `cols` = 12

#### `/Streetlight_002/create_street_light_revolved/tube4` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 2 1.5 · `radscale` = 0.1 · `height` = 0.4 · `cols` = 4

#### `/Streetlight_002/create_street_light_revolved/transform2` — `xform`
- inputs: 0 ← `tube4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 45 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_002/create_street_light_revolved/switch1` — `switch`
- inputs: 0 ← `tube3`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_002/create_street_light_revolved/create_extrudes` — `subnet`
- inputs: 0 ← `switch1`

#### `/Streetlight_002/create_street_light_revolved/output0` — `output` [display, render]
- inputs: 0 ← `create_extrudes`
- parms: `outputidx` = 0

### Network `/Streetlight_002/create_street_light_revolved/create_extrudes` (23 nodes, context Sop)


#### `/Streetlight_002/create_street_light_revolved/create_extrudes/group_by_normals` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/delete2` — `delete`
- inputs: 0 ← `group_by_normals`
- parms [defaults: consensus(n=3347)]: `group` = " group_by_normals" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.03 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.086 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/delete3` — `delete`
- inputs: 0 ← `group_by_normals`
- parms [defaults: consensus(n=3347)]: `group` = " group_by_normals" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/group1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = emit · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/delete1` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = emit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.038 · `inset` = 0.062 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.062 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/polyextrude5` — `polyextrude::2.0` [template]
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `polyextrude5`; 2 ← `delete6`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/delete4` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = emit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/groupdelete` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/merge1` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main`

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = SL_main · `class` = 3 · `color` = ƒ`ch("../../../../light_base_colorr")` ƒ`ch("../../../../light_base_colorg")` ƒ`ch("../../../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = SL_emit · `class` = 3 · `color` = 1 0.553 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_002/create_street_light_revolved/create_extrudes/output0` — `output` [display, render]
- inputs: 0 ← `color2`
- parms: `outputidx` = 0

### Network `/Streetlight_002/create_light_map` (4 nodes, context Sop)


#### `/Streetlight_002/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/Streetlight_002/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Streetlight_002/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/Streetlight_002/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/Streetlight_003` (40 nodes, context Sop)


#### `/Streetlight_003/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LIGHT_STEM_OUT

#### `/Streetlight_003/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = lightAttatchPoint · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Streetlight_003/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../stem_height")` · `pt2` = ƒ`-ch("../../stem_depth")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt2z")+.2`

#### `/Streetlight_003/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_003/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Streetlight_003/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = "Pw tangentu" · `vtxdel` = N

#### `/Streetlight_003/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../stem_rad")` · `filletshape` = "round" · `divisions` = ƒ`ch("../../divisions")`

#### `/Streetlight_003/convert1` — `convert`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Streetlight_003/convert2` — `convert`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_003/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_003/polyframe1` — `polyframe`
- inputs: 0 ← `fuse2`

#### `/Streetlight_003/polywire1` — `polywire`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Streetlight_003/color1` — `color`
- inputs: 0 ← `polywire1`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_003/attribdelete1` — `attribdelete`
- inputs: 0 ← `color1`
- parms: `ptdel` = "Pw tangentu N"

#### `/Streetlight_003/merge1` — `merge`
- inputs: 0 ← `attribdelete2`; 1 ← `attribdelete1`

#### `/Streetlight_003/sphere1` — `sphere`
- parms: `type` = "nurbs" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = ƒ`ch("../../liht_rad")` · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Streetlight_003/carve1` — `carve`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Streetlight_003/polyfill1` — `polyfill`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Streetlight_003/delete3` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_003/color3` — `color`
- inputs: 0 ← `delete3`
- parms: `class` = 3 · `color` = 1 1 0.359 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_003/groupdelete2` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_003/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_003/delete2` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_003/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0 · `inset` = 0.039 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_003/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_003/color2` — `color`
- inputs: 0 ← `polyextrude2`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_003/groupdelete3` — `groupdelete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_003/SL_main1` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_003/merge3` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main1`

#### `/Streetlight_003/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `merge3`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=335)]: `targetgroup` = 3 · `idattrib` = variant

#### `/Streetlight_003/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_003/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_003/merge2` — `merge`
- inputs: 0 ← `SL_main`; 1 ← `copytopoints2`

#### `/Streetlight_003/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Streetlight_003/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Streetlight_003/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_one")`

#### `/Streetlight_003/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/Streetlight_003/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/Streetlight_003/create_final_groups` — `subnet`
- inputs: 0 ← `switch4`

#### `/Streetlight_003/OUT` — `output` [display, render]
- inputs: 0 ← `create_final_groups`
- parms: `outputidx` = 0

### Network `/Streetlight_003/create_light_map` (4 nodes, context Sop)


#### `/Streetlight_003/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/Streetlight_003/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Streetlight_003/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/Streetlight_003/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/Streetlight_003/create_final_groups` (10 nodes, context Sop)


#### `/Streetlight_003/create_final_groups/groupdelete4` — `groupdelete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 lightAttatchPoint"

#### `/Streetlight_003/create_final_groups/normal2` — `normal`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Streetlight_003/create_final_groups/delete4` — `delete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3347)]: `group` = SL_emit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_003/create_final_groups/delete5` — `delete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3347)]: `group` = SL_emit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_003/create_final_groups/groupdelete` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_003/create_final_groups/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_003/create_final_groups/groupdelete9` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_003/create_final_groups/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_003/create_final_groups/merge4` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main`

#### `/Streetlight_003/create_final_groups/output0` — `output` [display, render]
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/Streetlight_004` (160 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- sticky note `__stickynote5`: type = postitnote
matchesdef = 0

- sticky note `__stickynote6`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/Streetlight_004/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.04 · `order` = 2 · `divs` = 14 · `arc` = "closed" · `angle` = 0 360

#### `/Streetlight_004/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0.25 0 · `pt2` = 0 0.5 0 · `pt3` = 0 0.6 0 · `pt4` = ƒ`ch("pt5x")*0.1` 0.7 0 · `pt5` = ƒ`ch("pt6x")*0.4` 1.4 0 · `pt6` = ƒ`ch("../../SL_ArmLength")` 1.4 0

#### `/Streetlight_004/convert8` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Streetlight_004/resample1` — `resample`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 46

#### `/Streetlight_004/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `resample1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/Streetlight_004/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Streetlight_004/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_004/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Streetlight_004/reverse1` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_004/subnet1` — `subnet`

#### `/Streetlight_004/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=259)]: `group` = "p307-255-2-15-16-17-11-14-13 p2-246-1-18-36-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-53-35-2 p255-280-253-254-257-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-258-256-255 p9-10-4-7-6-5-1-253-281 p307-306-305-304-303-302-301-300-299-298-297-296-295 p307-308-281 p293-292-291-290-289-288-287-286-285-284-283-282-281 p8-9 p13-12-3-54-0-8 p293-294-295" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/Streetlight_004/subnet2` — `subnet`
- inputs: 0 ← `polybevel4`

#### `/Streetlight_004/blast1` — `blast`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "off"

#### `/Streetlight_004/merge5` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `blast1`

#### `/Streetlight_004/switch_res` — `switch`
- inputs: 0 ← `merge5`; 1 ← `subnet1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_004/fuse2` — `fuse::2.0`
- inputs: 0 ← `switch_res`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_004/subnet4` — `subnet`
- inputs: 0 ← `fuse2`

#### `/Streetlight_004/fuse6` — `fuse::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_004/polyfill1` — `polyfill`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/Streetlight_004/LightMoveGroup` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "46-63 66-255 267-289 305-327 332-354 359-381 386-408 419-441 516-538 551-573 586-608 633-655 1030-1031 1033-1076 1080 1083 1085-1151 1156-1178 1180-1187 1189 1191-1205 1207-1214 1216 1218-1232" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_004/edit1` — `edit`
- inputs: 0 ← `LightMoveGroup`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = LightMoveGroup · `grouptype` = "points" · `t` = ƒ`ch("../../SL_LightLength")6495361328` 0 0 · `s` = 1 1 1 · `p` = 3.390519857406616 1.3271291255950928 0 · `leadislandhint` = 1075 · `distmetric` = "surface"

#### `/Streetlight_004/delete11` — `delete`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Streetlight_004/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY + 0.5` 0 · `s` = 1 1 1 · `p` = 0 ƒ`$CEY` 0

#### `/Streetlight_004/uvtexture7` — `texture`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_004/switch3` — `switch`
- inputs: 0 ← `uvtransform1`; 1 ← `uvtexture7`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_004/StreetLightEmit` — `groupcreate`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_004/delete10` — `delete`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/StreetLightCase` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_004/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `StreetLightCase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Streetlight_004/merge4` — `merge`
- inputs: 0 ← `StreetLightEmit`; 1 ← `uvunwrap3`

#### `/Streetlight_004/grouprange1` — `grouprange`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Streetlight_004/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/ends1` — `ends`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Streetlight_004/convert2` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_004/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = 1 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_004/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Streetlight_004/delete8` — `delete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/delete9` — `delete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/AttatchEnd` — `groupcreate`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 1 0 0 · `angle` = 0

#### `/Streetlight_004/merge20` — `merge`
- inputs: 0 ← `delete8`; 1 ← `AttatchEnd`

#### `/Streetlight_004/merge6` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `merge20`

#### `/Streetlight_004/group1` — `groupcreate`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.4958452731370926 0.37418854236602783 1 · `t` = 0.2520773634314537 0.20507246255874634 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_004/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/fuse1` — `fuse`
- inputs: 0 ← `delete2`

#### `/Streetlight_004/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.007842673920094967 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Streetlight_004/merge7` — `merge`
- inputs: 0 ← `merge6`; 1 ← `polyextrude1`

#### `/Streetlight_004/SrtreetLightArmAttatch2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../StreetLightArmOut

#### `/Streetlight_004/SrtreetLightArmAttatch1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SrtreetLightArmAttatch

#### `/Streetlight_004/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `SrtreetLightArmAttatch2`; 1 ← `SrtreetLightArmAttatch1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Streetlight_004/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../StreetLightLightOut

#### `/Streetlight_004/CreatePointAttrs` — `subnet`
- inputs: 0 ← `copytopoints2`

#### `/Streetlight_004/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge2`; 1 ← `CreatePointAttrs`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Streetlight_004/merge8` — `merge`
- inputs: 0 ← `copytopoints2`; 1 ← `copytopoints1`

#### `/Streetlight_004/StreetLightArm` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_004/transform5` — `xform`
- inputs: 0 ← `StreetLightArm`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_004/groupdelete2` — `groupdelete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/Streetlight_004/color2` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_004/name3` — `name`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = AttatchEnd · `name1` = AttatchEnd

#### `/Streetlight_004/groupdelete7` — `groupdelete`
- inputs: 0 ← `name3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_004/normal4` — `normal`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_004/StreetLightArmOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_004/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MainPoleToCarve

#### `/Streetlight_004/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = "extrude1 extrudeFront extrudeSide"

#### `/Streetlight_004/transform2` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_004/transform13` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.0417610090225935 -0.030443578958511353 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_004/name2` — `name`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = StreetLightCase · `name1` = StreetLightCase

#### `/Streetlight_004/groupdelete6` — `groupdelete`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_004/normal3` — `normal`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_004/color8` — `color`
- inputs: 0 ← `normal3`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_004/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = @name=StreetLightEmit · `class` = 3 · `color` = 1 0.7925679683685303 0.5979999899864197 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_004/StreetLightLightOut` — `null`
- inputs: 0 ← `color9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_004/transform1` — `xform`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_004/merge1` — `merge`
- inputs: 0 ← `merge8`; 1 ← `transform1`

#### `/Streetlight_004/switch2` — `switch`
- inputs: 0 ← `merge8`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../SL_DoubleSided")`

#### `/Streetlight_004/transform22` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.662 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_004/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MainPoleOut

#### `/Streetlight_004/merge13` — `merge`
- inputs: 0 ← `transform22`; 1 ← `object_merge3`

#### `/Streetlight_004/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PoleBaseOut

#### `/Streetlight_004/merge18` — `merge`
- inputs: 0 ← `merge13`; 1 ← `object_merge4`

#### `/Streetlight_004/clean1` — `clean`
- inputs: 0 ← `merge18`
- parms: `fusepts` = "on" · `make_manifold` = "on"

#### `/Streetlight_004/fuse4` — `fuse::2.0`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/Streetlight_004/ZoneNames` — `name`
- inputs: 0 ← `fuse4`
- comment: Lens polygon -> StreetLightEmit; arm end cap -> StreetLightArm
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 2 · `group1` = @name=patch · `name1` = StreetLightEmit · `group2` = @name=AttatchEnd · `name2` = StreetLightArm

#### `/Streetlight_004/PrincipledMaterials` — `subnet`
- inputs: 0 ← `ZoneNames`

#### `/Streetlight_004/UEMaterials` — `subnet`
- inputs: 0 ← `fuse4`

#### `/Streetlight_004/switch1` — `switch`
- inputs: 0 ← `PrincipledMaterials`; 1 ← `UEMaterials`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_004/transform21` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Streetlight_004/output0` — `output` [display, render]
- inputs: 0 ← `transform21`
- parms: `outputidx` = 0

#### `/Streetlight_004/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.1 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/Streetlight_004/reverse3` — `reverse`
- inputs: 0 ← `circle2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_004/transform4` — `xform`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../SL_PoleHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8

#### `/Streetlight_004/merge9` — `merge`
- inputs: 0 ← `reverse3`; 1 ← `transform4`

#### `/Streetlight_004/skin2` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Streetlight_004/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.75 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Streetlight_004/carve2` — `carve`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = ƒ`ch("../../SL_LightHeightAdj")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Streetlight_004/delete6` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete6`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_004/SrtreetLightArmAttatch` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_004/transform7` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/merge10` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform7`; 2 ← `transform8`; 3 ← `transform9`

#### `/Streetlight_004/skin3` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Streetlight_004/MainPoleToCarve` — `null`
- inputs: 0 ← `skin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_004/uvtexture2` — `texture`
- inputs: 0 ← `MainPoleToCarve`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 6 1

#### `/Streetlight_004/convert3` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_004/color3` — `color`
- inputs: 0 ← `convert3`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_004/MainPole` — `attribcreate::2.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Streetlight_004/uvtexture3` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 0.05 1

#### `/Streetlight_004/convert4` — `convert`
- inputs: 0 ← `uvtexture3`
- comment: Referenced from convert3
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/Streetlight_004/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.08485488891601545 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.79 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/merge12` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform10`; 2 ← `transform11`; 3 ← `transform12`

#### `/Streetlight_004/skin4` — `skin`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Streetlight_004/uvtexture4` — `texture`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 0.5 1

#### `/Streetlight_004/convert5` — `convert`
- inputs: 0 ← `uvtexture4`
- comment: Referenced from convert3
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = 10 · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/Streetlight_004/merge21` — `merge`
- inputs: 0 ← `convert4`; 1 ← `convert5`

#### `/Streetlight_004/color4` — `color`
- inputs: 0 ← `merge21`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Streetlight_004/MainPoleCap` — `attribcreate::2.0`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Streetlight_004/merge11` — `merge`
- inputs: 0 ← `MainPole`; 1 ← `MainPoleCap`

#### `/Streetlight_004/normal5` — `normal`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_004/MainPoleOut` — `null`
- inputs: 0 ← `normal5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Streetlight_004/circle3` — `circle`
- comment: Referenced from circle2
- parms [defaults: consensus(n=289)]: `type` = ƒ`ch("../circle2/type")` · `orient` = ƒ`ch("../circle2/orient")` · `rad` = ƒ`ch("../circle2/radx")` ƒ`ch("../circle2/rady")` · `t` = ƒ`ch("../circle2/tx")` ƒ`ch("../circle2/ty")` ƒ`ch("../circle2/tz")` · `r` = ƒ`ch("../circle2/rx")` ƒ`ch("../circle2/ry")` ƒ`ch("../circle2/rz")` · `scale` = ƒ`ch("../circle2/scale")` · `order` = ƒ`ch("../circle2/order")` · `divs` = ƒ`ch("../circle2/divs")` · `arc` = ƒ`ch("../circle2/arc")` · `angle` = ƒ`ch("../circle2/beginangle")` ƒ`ch("../circle2/endangle")` · `imperfect` = ƒ`ch("../circle2/imperfect")`

#### `/Streetlight_004/transform14` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform15` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.08 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform16` — `xform`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.48 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/merge14` — `merge`
- inputs: 0 ← `circle3`; 1 ← `transform14`; 2 ← `transform15`; 3 ← `transform16`

#### `/Streetlight_004/skin5` — `skin`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Streetlight_004/transform17` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/transform18` — `xform`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.02 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/merge15` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`; 2 ← `transform18`

#### `/Streetlight_004/skin6` — `skin`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Streetlight_004/uvtexture5` — `texture`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_004/convert6` — `convert`
- inputs: 0 ← `uvtexture5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/Streetlight_004/uvtexture6` — `texture`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Streetlight_004/convert7` — `convert`
- inputs: 0 ← `uvtexture6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_004/merge16` — `merge`
- inputs: 0 ← `convert6`; 1 ← `convert7`

#### `/Streetlight_004/bound1` — `bound`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=101)]: `minpad` = 0.05 0.02 ƒ`ch("minpadx")` · `maxpad` = ƒ`ch("minpadx")` 0 ƒ`ch("minpadx")`

#### `/Streetlight_004/color6` — `color`
- inputs: 0 ← `merge16`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_004/group2` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Streetlight_004/delete7` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.1 · `filletshape` = "round" · `divisions` = 12

#### `/Streetlight_004/reverse4` — `reverse`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Streetlight_004/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Streetlight_004/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Streetlight_004/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.0075 · `filletshape` = "round" · `divisions` = 2

#### `/Streetlight_004/color7` — `color`
- inputs: 0 ← `polybevel5`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/Streetlight_004/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Streetlight_004/merge17` — `merge`
- inputs: 0 ← `color6`; 1 ← `uvunwrap1`

#### `/Streetlight_004/transform19` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.75 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `transform19`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_004/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.26 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/Streetlight_004/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Streetlight_004/groupdelete5` — `groupdelete`
- inputs: 0 ← `merge17`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Streetlight_004/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainPoleBase

#### `/Streetlight_004/normal2` — `normal`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Streetlight_004/merge19` — `merge`
- inputs: 0 ← `normal2`; 1 ← `copytopoints3`

#### `/Streetlight_004/PoleBaseOut` — `null`
- inputs: 0 ← `merge19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Streetlight_004/subnet1` (6 nodes, context Sop)


#### `/Streetlight_004/subnet1/subnet2` — `subnet`

#### `/Streetlight_004/subnet1/edit4` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 321 · `grouptype` = "points" · `t` = -0.0035552978515625 0 0 · `s` = 1 1 1 · `p` = 3.48447585105896 1.2404173612594604 2.652362525168428e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet1/fuse1` — `fuse`
- inputs: 0 ← `edit4`

#### `/Streetlight_004/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p253-12 p253-8"

#### `/Streetlight_004/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = p293-320

#### `/Streetlight_004/subnet1/dissolve3` — `dissolve::2.0` [display, render]
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = p320-295

### Network `/Streetlight_004/subnet1/subnet2` (4 nodes, context Sop)


#### `/Streetlight_004/subnet1/subnet2/subnet1` — `subnet`

#### `/Streetlight_004/subnet1/subnet2/fuse1` — `fuse`
- inputs: 0 ← `subnet1`

#### `/Streetlight_004/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p257-258-262-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-265-261-256 p254-256"

#### `/Streetlight_004/subnet1/subnet2/edit2` — `edit` [display, render]
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 278-331 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.276320219039917 0 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Streetlight_004/subnet1/subnet2/subnet1` (29 nodes, context Sop)


#### `/Streetlight_004/subnet1/subnet2/subnet1/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,1.4,-0.2 0,1.4,0.2 0,1.6,0.2 0,1.6,-0.2 " · `close` = "on"

#### `/Streetlight_004/subnet1/subnet2/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=259)]: `group` = "2 3" · `grouptype` = "points" · `offset` = 0.15 · `filletshape` = "chamfer" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Streetlight_004/subnet1/subnet2/subnet1/transform3` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 2.6000001430511475 -0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Streetlight_004/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.9015254974365234 1.3783931732177734 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0.3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Streetlight_004/subnet1/subnet2/subnet1/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "3.1483,1.5,0 3.1483,1.5,0.05 3.1483,1.49766,0.0851562 3.1483,1.49063,0.115625 3.1483,1.47891,0.141406 3.1483,1.4625,0.1625 3.1483,1.44141,0.178906 3.1483,1.41562,0.190625 3.1483,1.38516,0.197656 3.1483,1.35,0.2 3.1483,1.25679,0.2 3.1483,1.25679,0 " · `close` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `curve3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet1/subnet2/subnet1/revolve1` — `revolve`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 3.3000001907348633 1.5000001192092896 0 · `dir` = 0 1 0 · `polys` = "off" · `imperfect` = "off" · `type` = "openarc" · `angle` = 0 180 · `divs` = 22 · `order` = 4 · `cap` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/convert2` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Streetlight_004/subnet1/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `convert2`

#### `/Streetlight_004/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `merge1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "20 41 44 47 268-289" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.278393030166626 7.450580596923828e-9 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "20 41 44 47 268-289" · `negate` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0 40" · `negate` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/Streetlight_004/subnet1/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "19 40" · `negate` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/fuse2` — `fuse`
- inputs: 0 ← `blast3`

#### `/Streetlight_004/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = p1-3-7-8-9-6-12-11-10-2-60-5-14-15-16-13-19-18-17-4-0-39-59-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-40-20-1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/fuse3` — `fuse`
- inputs: 0 ← `polyextrude3`

#### `/Streetlight_004/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 18-19 37 238-260 277-303" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.2845165729522705 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = "0 18-19 37 238-260 277-303" · `dist` = -0.013627156615257263 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 289-292 · `negate` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 288-289 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.4794063568115234 1.2667580842971802 1.4901161193847656e-8 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 288-289 · `negate` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 278-297 · `negate` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2149)]: `group` = p257-254-309-259-260-264-307-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-263-257 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.03 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "306e2 307e2 308e2 309e2 310e2 311e2 312e2 313e2 314e2 315e2 316e2 317e2 318e2 319e2 320e2 321e2 322e2 323e2 324e2 325e2 326e2 327e2 328e2 329e2 330e2 331e2 332e2 333e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet1/subnet2/subnet1/fuse4` — `fuse` [display, render]
- inputs: 0 ← `polyextrude6`

### Network `/Streetlight_004/subnet2` (16 nodes, context Sop)


#### `/Streetlight_004/subnet2/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "on"

#### `/Streetlight_004/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/Streetlight_004/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet2/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/subnet2/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/subnet2/edit4` — `edit`
- inputs: 0 ← `delete2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "points" · `t` = -0.0054857730865478516 0 0 · `s` = 1 1 1 · `p` = 3.478823661804199 1.2404173612594604 5.250730623629352e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=157)]: `divisions` = 2 · `srcgroup` = p42-41-55 · `dstgroup` = "p40-39 p53-40"

#### `/Streetlight_004/subnet2/blast3` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = 36 · `grouptype` = "points" · `negate` = "off"

#### `/Streetlight_004/subnet2/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 37 · `grouptype` = "points" · `negate` = "off"

#### `/Streetlight_004/subnet2/edit5` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.469827175140381 1.2404173612594604 -0.024417154490947723 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet2/blast5` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = 23 · `negate` = "off"

#### `/Streetlight_004/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "10 22" · `negate` = "off"

#### `/Streetlight_004/subnet2/blast7` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = 10 · `negate` = "off"

#### `/Streetlight_004/subnet2/edit6` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 21 · `grouptype` = "points" · `t` = -0.0013289451599121094 0 0 · `s` = 1 1 1 · `p` = 3.4590024948120117 1.2404173612594604 7.748603820800781e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet2/merge5` — `merge`
- inputs: 0 ← `polybridge1`; 1 ← `edit6`

#### `/Streetlight_004/subnet2/edit7` — `edit` [display, render]
- inputs: 0 ← `merge5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 56 · `grouptype` = "points" · `t` = 0.001764535903930664 0 0 · `s` = 1 1 1 · `p` = 3.4715733528137207 1.2404173612594604 1.4901161193847656e-8 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Streetlight_004/subnet4` (11 nodes, context Sop)

- dots: __dot1 ← polyextrude2 0 1

#### `/Streetlight_004/subnet4/extrude1` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.5304648876190186 0.13094604015350342 1 · `t` = 3.227573275566101 1.2017168402671814 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Streetlight_004/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `extrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrude1 · `dist` = 0.025 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Streetlight_004/subnet4/delete3` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/subnet4/subnet3` — `subnet`

#### `/Streetlight_004/subnet4/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/subnet4/transform1` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `group` = extrude1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.922 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/subnet4/merge1` — `merge`
- inputs: 0 ← `delete3`; 1 ← `subnet3`; 2 ← `transform1`

#### `/Streetlight_004/subnet4/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = 1182-1203 · `dist` = 0 · `inset` = 0.014 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet4/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Streetlight_004/subnet4/polyextrude5` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.009 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Streetlight_004/subnet4/output0` — `output`
- inputs: 0 ← `polyextrude5`
- parms: `outputidx` = 0

### Network `/Streetlight_004/subnet4/subnet3` (7 nodes, context Sop)


#### `/Streetlight_004/subnet4/subnet3/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.4851059383816189 0.7451967663235146 0.3516762223508633 · `t` = 2.5917630195617676 1.321920394897461 0.1028950922191143 · `scale` = 0.09 · `divrate` = 4 4 4

#### `/Streetlight_004/subnet4/subnet3/edit3` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p7-4 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5521788597106934 1.3410675525665283 0.1028950959444046 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Streetlight_004/subnet4/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.038 · `filletshape` = "round" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/Streetlight_004/subnet4/subnet3/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Streetlight_004/subnet4/subnet3/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = "p6-9-17-18-19-20-21-7-16-15-14-13-12-8-3-2-6 p10-5-1-0-11-27-28-29-30-31-4-26-25-24-23-22-10" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Streetlight_004/subnet4/subnet3/switch_hr_lr_1` — `switch`
- inputs: 0 ← `polybevel3`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Streetlight_004/subnet4/subnet3/copy1` — `copyxform` [display, render]
- inputs: 0 ← `switch_hr_lr_1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 -0.1 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

### Network `/Streetlight_004/CreatePointAttrs` (5 nodes, context Sop)


#### `/Streetlight_004/CreatePointAttrs/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=AttatchEnd · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Streetlight_004/CreatePointAttrs/transform6` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Streetlight_004/CreatePointAttrs/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Streetlight_004/CreatePointAttrs/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `fuse3`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Streetlight_004/CreatePointAttrs/output0` — `output`
- inputs: 0 ← `attribwrangle1`
- parms: `outputidx` = 0

### Network `/Streetlight_004/PrincipledMaterials` (3 nodes, context Sop)


#### `/Streetlight_004/PrincipledMaterials/material1` — `material`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 3 · `group1` = "@name=AttatchEnd @name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MainPole @name=MainPoleBase @name=StreetLightArm @name=StreetLightCase" · `shop_materialpath1` = ../mats/StreetLightMetal · `group2` = @name=StreetLightEmit · `shop_materialpath2` = ../mats/StreetLightEmit · `group3` = @name=MainPoleCap · `shop_materialpath3` = ../mats/StreetLightMetalTop

#### `/Streetlight_004/PrincipledMaterials/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/Streetlight_004/PrincipledMaterials/mats` — `matnet`

### Network `/Streetlight_004/PrincipledMaterials/mats` (4 nodes, context Vop)


#### `/Streetlight_004/PrincipledMaterials/mats/surfacecolor1` — `surfacecolor::3.0`

#### `/Streetlight_004/PrincipledMaterials/mats/StreetLightMetal` — `principledshader::2.0`
- inputs: 1 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/Streetlight_004/PrincipledMaterials/mats/StreetLightEmit` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/Streetlight_004/PrincipledMaterials/mats/StreetLightMetalTop` — `principledshader::2.0`
- inputs: 1 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/Streetlight_004/UEMaterials` (3 nodes, context Sop)


#### `/Streetlight_004/UEMaterials/UE_MAT_Metal` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MainPole @name=MainPoleBase @name=MainPoleCap @name=StreetLightArm @name=StreetLightCase" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../../L_04_UE_MAT_Metal")`

#### `/Streetlight_004/UEMaterials/UE_MAT_Emit` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `UE_MAT_Metal`
- parms [defaults: consensus(n=1005)]: `group` = @name=StreetLightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../../UE_MAT_Emit")`

#### `/Streetlight_004/UEMaterials/output0` — `output`
- inputs: 0 ← `UE_MAT_Emit`
- parms: `outputidx` = 0

### Network `/StopLight_02` (64 nodes, context Sop)


#### `/StopLight_02/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateStopLightBase/BaseLightOut

#### `/StopLight_02/LightBaseIn` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StopLight_02/copy1` — `copyxform`
- inputs: 0 ← `LightBaseIn`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`-bbox("../LightBaseIn", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/StopLight_02/delete13` — `delete`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3347)]: `group` = light_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/StopLight_02/divide1` — `divide`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/StopLight_02/bound1` — `bound`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 ƒ`ch("minpadx")` 0 · `maxpad` = ƒ`ch("minpadx")` ƒ`ch("minpadx")` 0

#### `/StopLight_02/delete17` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.027 · `filletshape` = "round" · `divisions` = 3

#### `/StopLight_02/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/StopLight_02/delete15` — `delete`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3347)]: `group` = light_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_02/light_metal` — `groupcreate`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/delete1` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/delete5` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_metal_01` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/delete6` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/merge1` — `merge`
- inputs: 0 ← `lens_metal_01`; 1 ← `lens_01`

#### `/StopLight_02/delete2` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/delete8` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete6` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_metal_02` — `groupcreate`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/delete7` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/merge2` — `merge`
- inputs: 0 ← `lens_metal_02`; 1 ← `lens_02`

#### `/StopLight_02/delete3` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/delete10` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete7` — `groupdelete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_metal_03` — `groupcreate`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/delete9` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_03` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/merge10` — `merge`
- inputs: 0 ← `lens_metal_03`; 1 ← `lens_03`

#### `/StopLight_02/delete4` — `delete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/delete16` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete8` — `groupdelete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_metal_04` — `groupcreate`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/delete11` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = light_lens · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/lens_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/merge11` — `merge`
- inputs: 0 ← `lens_metal_04`; 1 ← `lens_04`

#### `/StopLight_02/merge3` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge2`; 2 ← `merge10`; 3 ← `merge11`

#### `/StopLight_02/merge9` — `merge`
- inputs: 0 ← `light_metal`; 1 ← `merge3`

#### `/StopLight_02/transform7` — `xform`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/StopLight_02/color5` — `color`
- inputs: 0 ← `transform7`
- parms: `group` = lens_01 · `class` = 3 · `color` = 1 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_02/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = lens_02 · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_02/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = lens_03 · `class` = 3 · `color` = 1 0.797 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_02/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = lens_04 · `class` = 3 · `color` = 0 0.797 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_02/color1` — `color`
- inputs: 0 ← `color8`
- parms: `group` = "lens_metal_* light_metal" · `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StopLight_02/LensZones` — `name`
- inputs: 0 ← `color1`
- comment: One zone per lamp, top to bottom
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 4 · `group1` = lens_01 · `name1` = TrafficLightRed · `group2` = lens_02 · `name2` = TrafficLightAmber · `group3` = lens_03 · `name3` = TrafficLightGreen · `group4` = lens_04 · `name4` = TrafficLightArrow

#### `/StopLight_02/transform8` — `xform`
- inputs: 0 ← `LensZones`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5

#### `/StopLight_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/StopLight_02/delete18` — `delete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3347)]: `group` = lens_0* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete` — `groupdelete`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/delete19` — `delete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3347)]: `group` = lens_0* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StopLight_02/groupdelete9` — `groupdelete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/StopLight_02/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StopLight_02/merge26` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main`

#### `/StopLight_02/normal1` — `normal`
- inputs: 0 ← `merge26`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/StopLight_02/output0` — `output` [display, render]
- inputs: 0 ← `merge26`
- parms: `outputidx` = 0

### Network `/subnet3` (21 nodes, context Sop)


#### `/subnet3/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../subnet2/LOWER_ARM_OUT

#### `/subnet3/delete11` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet3/convert3` — `convert`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/subnet3/carve6` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet3/carve5` — `carve`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet3/resample1` — `resample`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 5

#### `/subnet3/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet3/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StopLightOut_01

#### `/subnet3/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `object_merge8`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "0 " · `idattrib` = variant

#### `/subnet3/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StopLightOut_02

#### `/subnet3/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `object_merge9`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 3 · `idattrib` = variant

#### `/subnet3/transform3` — `xform`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../light1_adj_y")` ƒ`ch("../../light1_adj_z2")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/subnet3/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SIGN_OUT_02

#### `/subnet3/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `object_merge11`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 1 · `idattrib` = variant

#### `/subnet3/transform5` — `xform`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../light2_adj_y3")` ƒ`ch("../../light2_adj_Z3")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/subnet3/transform1` — `xform`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../light2_adj_y")` ƒ`ch("../../light2_adj_Z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/subnet3/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SignOut_01

#### `/subnet3/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `object_merge10`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 4 · `idattrib` = variant

#### `/subnet3/transform4` — `xform`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../light2_adj_y2")` ƒ`ch("../../light2_adj_Z2")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/subnet3/merge5` — `merge` [display, render]
- inputs: 0 ← `transform3`; 1 ← `transform5`; 2 ← `transform1`; 3 ← `transform4`

#### `/subnet3/output0` — `output`
- inputs: 0 ← `merge5`
- parms: `outputidx` = 0

### Network `/CreateSign_01` (15 nodes, context Sop)


#### `/CreateSign_01/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../sgn1_sizeX")` ƒ`ch("../../sgn1_sizeY")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateSign_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../sign1_corner_bevel_amt")` · `filletshape` = ƒ`ch("../../sign1_filletshape")` · `divisions` = 6

#### `/CreateSign_01/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_sign1_corner_bev")`

#### `/CreateSign_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../sgn1_sizeZ")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signBack · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = signFron1 · `outputsidegrp` = "on" · `sidegrp` = SignSide

#### `/CreateSign_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = signFron1 · `dist` = 0 · `inset` = ƒ`ch("../../sign1_border_amt")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signFront2 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = signFrontBorder

#### `/CreateSign_01/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateSign_01/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateSign_01/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete1`

#### `/CreateSign_01/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = signFrontBorder · `class` = 3 · `color` = ƒ`ch("../../sign_one_borderr")` ƒ`ch("../../sign_one_borderg")` ƒ`ch("../../sign_one_borderb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateSign_01/color1` — `color`
- inputs: 0 ← `color2`
- parms: `group` = signFront2 · `class` = 3 · `color` = ƒ`ch("../../sign1_Front_colorr")` ƒ`ch("../../sign1_Front_colorg")` ƒ`ch("../../sign1_Front_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateSign_01/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = " SignSide signBack" · `class` = 3 · `color` = ƒ`ch("../../sign_one_back_colorr")` ƒ`ch("../../sign_one_back_colorg")` ƒ`ch("../../sign_one_back_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateSign_01/transform1` — `xform`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSign_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateSign_01/SG_sign_one` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSign_01/output0` — `output`
- inputs: 0 ← `SG_sign_one`
- parms: `outputidx` = 0

### Network `/sign_create_02` (15 nodes, context Sop)


#### `/sign_create_02/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../sgn2_sizeX2")` ƒ`ch("../../sgn1_sizeY2")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/sign_create_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../sign1_corner_bevel_amt2")` · `filletshape` = ƒ`ch("../../sign1_filletshape")` · `divisions` = 6

#### `/sign_create_02/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_sign1_corner_bev")`

#### `/sign_create_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../sgn1_sizeZ2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signBack · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = signFron1 · `outputsidegrp` = "on" · `sidegrp` = SignSide

#### `/sign_create_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = signFron1 · `dist` = 0 · `inset` = ƒ`ch("../../sign1_border_amt2")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signFront2 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = signFrontBorder

#### `/sign_create_02/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/sign_create_02/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/sign_create_02/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete1`

#### `/sign_create_02/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = signFrontBorder · `class` = 3 · `color` = ƒ`ch("../../sign_one_borderr")` ƒ`ch("../../sign_one_borderg")` ƒ`ch("../../sign_one_borderb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sign_create_02/color1` — `color`
- inputs: 0 ← `color2`
- parms: `group` = signFront2 · `class` = 3 · `color` = ƒ`ch("../../sign1_Front_colorr")` ƒ`ch("../../sign1_Front_colorg")` ƒ`ch("../../sign1_Front_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sign_create_02/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = " SignSide signBack" · `class` = 3 · `color` = ƒ`ch("../../sign_one_back_colorr")` ƒ`ch("../../sign_one_back_colorg")` ƒ`ch("../../sign_one_back_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sign_create_02/transform1` — `xform`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/sign_create_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/sign_create_02/SG_sign_two` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/sign_create_02/output0` — `output` [display, render]
- inputs: 0 ← `SG_sign_two`
- parms: `outputidx` = 0

### Network `/sign_create_03` (15 nodes, context Sop)


#### `/sign_create_03/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../sgn1_sizeX")` ƒ`ch("../../sgn1_sizeY")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/sign_create_03/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../sign1_corner_bevel_amt")` · `filletshape` = ƒ`ch("../../sign1_filletshape")` · `divisions` = 6

#### `/sign_create_03/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_sign1_corner_bev")`

#### `/sign_create_03/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../sgn1_sizeZ")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signBack · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = signFron1 · `outputsidegrp` = "on" · `sidegrp` = SignSide

#### `/sign_create_03/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = signFron1 · `dist` = 0 · `inset` = ƒ`ch("../../sign1_border_amt")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signFront2 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = signFrontBorder

#### `/sign_create_03/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/sign_create_03/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/sign_create_03/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete1`

#### `/sign_create_03/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = signFrontBorder · `class` = 3 · `color` = ƒ`ch("../../sign_one_borderr")` ƒ`ch("../../sign_one_borderg")` ƒ`ch("../../sign_one_borderb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sign_create_03/color1` — `color`
- inputs: 0 ← `color2`
- parms: `group` = signFront2 · `class` = 3 · `color` = ƒ`ch("../../sign1_Front_colorr")` ƒ`ch("../../sign1_Front_colorg")` ƒ`ch("../../sign1_Front_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sign_create_03/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = " SignSide signBack" · `class` = 3 · `color` = ƒ`ch("../../sign_one_back_colorr")` ƒ`ch("../../sign_one_back_colorg")` ƒ`ch("../../sign_one_back_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sign_create_03/transform1` — `xform`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/sign_create_03/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/sign_create_03/SG_sign_three` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/sign_create_03/output0` — `output`
- inputs: 0 ← `SG_sign_three`
- parms: `outputidx` = 0

### Network `/CreateStopLightBase` (33 nodes, context Sop)

- dots: __dot1 ← ray1 0 1

#### `/CreateStopLightBase/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.2 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/CreateStopLightBase/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateStopLightBase/transform1` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateStopLightBase/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateStopLightBase/bound19` — `bound`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.02 ƒ`ch("minpadx")` 0 · `maxpad` = ƒ`ch("minpadx")` ƒ`ch("minpadx")` 0

#### `/CreateStopLightBase/ray1` — `ray`
- inputs: 0 ← `attribwrangle3`; 1 ← `bound19`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateStopLightBase/transform9` — `xform`
- inputs: 0 ← `bound19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 22 0 0 · `s` = 1 1 1 · `scale` = 2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateStopLightBase/ray2` — `ray`
- inputs: 0 ← `attribwrangle3`; 1 ← `transform9`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateStopLightBase/transform10` — `xform`
- inputs: 0 ← `ray2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateStopLightBase/transform3` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateStopLightBase/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.128 · `r` = 0 0 0 · `s` = 1 1 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateStopLightBase/merge5` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `transform10`; 2 ← `transform3`; 3 ← `transform4`

#### `/CreateStopLightBase/skinw1` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateStopLightBase/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.02 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateStopLightBase/transform6` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.02 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateStopLightBase/merge6` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`; 2 ← `transform6`

#### `/CreateStopLightBase/skinw2` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 3 · `polys` = "off"

#### `/CreateStopLightBase/convert4` — `convert`
- inputs: 0 ← `skinw2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert5/divu")` · `divv` = 5 · `orderu` = 4

#### `/CreateStopLightBase/uvtexture1` — `texture`
- inputs: 0 ← `skinw1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateStopLightBase/convert5` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/CreateStopLightBase/fuse5` — `fuse::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateStopLightBase/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateStopLightBase/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateStopLightBase/LightRing` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStopLightBase/light_lens` — `groupcreate`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStopLightBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `light_lens`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateStopLightBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateStopLightBase/merge7` — `merge`
- inputs: 0 ← `LightRing`; 1 ← `uvunwrap2`

#### `/CreateStopLightBase/delete14` — `delete`
- inputs: 0 ← `bound19`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStopLightBase/light_base` — `groupcreate`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStopLightBase/merge8` — `merge`
- inputs: 0 ← `light_base`; 1 ← `merge7`

#### `/CreateStopLightBase/BaseLightOut` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateStopLightBase/output0` — `output` [display, render]
- inputs: 0 ← `BaseLightOut`
- parms: `outputidx` = 0

### Network `/subnet2` (52 nodes, context Sop)


#### `/subnet2/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../light_base_width")` ƒ`ch("../../light_base_width")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../base_height")` · `inset` = ƒ`ch("../grid1/sizex")*.35` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../light_main_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = main_side

#### `/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../light_arm_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0.153 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet2/delete1` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = ƒ`ch("../../light_arm_length")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../arm_height_offset")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 3 · `dist` = 0 · `inset` = -0.001 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = ƒ`ch("../../light_width")` 1 1 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../light_length")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/subnet2/delete3` — `delete`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/delete6` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../light_emit_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet2/color1` — `color`
- inputs: 0 ← `polyextrude8`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_emit_clr1r")` ƒ`ch("../../light_emit_clr1g")` ƒ`ch("../../light_emit_clr1b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet2/delete2` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/LIGHT_POLE_OUT` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet2/delete4` — `delete`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/merge2` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete5`

#### `/subnet2/merge1` — `merge`
- inputs: 0 ← `LIGHT_POLE_OUT`; 1 ← `merge2`

#### `/subnet2/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet2/object_merge13` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LIGHT_POLE_OUT

#### `/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `object_merge13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/subnet2/delete8` — `delete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3347)]: `group` = main_side · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/delete9` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/convert2` — `convert`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/subnet2/carve2` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.6 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet2/delete10` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/carve1` — `carve`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.179 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet2/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `carve1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet2/carve4` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.05 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet2/transform2` — `xform`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/subnet2/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = 0 · `idattrib` = variant

#### `/subnet2/convert1` — `convert`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../traffic_light_arm_lngth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet2/color3` — `color`
- inputs: 0 ← `polyextrude9`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet2/light_metal` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet2/light_emit_main` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet2/merge3` — `merge`
- inputs: 0 ← `light_metal`; 1 ← `light_emit_main`

#### `/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/subnet2/bev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 44 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/subnet2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bev1`
- parms [defaults: consensus(n=385)]: `group` = bev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/subnet2/switch1` — `switch`
- inputs: 0 ← `bev1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_bevels")`

#### `/subnet2/LOWER_ARM_OUT` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet2/merge4` — `merge`
- inputs: 0 ← `LOWER_ARM_OUT`; 1 ← `switch1`

#### `/subnet2/delete11` — `delete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3347)]: `group` = light_emit_main · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/groupdelete` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/subnet2/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet2/delete12` — `delete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3347)]: `group` = light_emit_main · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/groupdelete9` — `groupdelete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/subnet2/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet2/merge5` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main`

#### `/subnet2/output0` — `output`
- inputs: 0 ← `merge5`
- parms: `outputidx` = 0

### Network `/traffic_light_choice` (5 nodes, context Sop)


#### `/traffic_light_choice/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TRAFFIC_LIGHT_A

#### `/traffic_light_choice/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TRAFFIC_LIGHT_B

#### `/traffic_light_choice/object_merge4` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TRAFFIC_LIGHT_C

#### `/traffic_light_choice/switch5` — `switch`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../TrafficLightStyle")`

#### `/traffic_light_choice/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

### Network `/street_light_choice` (5 nodes, context Sop)


#### `/street_light_choice/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../STREET_LIGHT_A_BASE

#### `/street_light_choice/object_merge6` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StreetlightOut_002

#### `/street_light_choice/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StreetlightOut_003

#### `/street_light_choice/switch6` — `switch`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`; 2 ← `object_merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../StreetLightStyle")`

#### `/street_light_choice/output0` — `output`
- inputs: 0 ← `switch6`
- parms: `outputidx` = 0

### Network `/create_street_light_a` (42 nodes, context Sop)


#### `/create_street_light_a/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../light_base_width2")` ƒ`ch("../../light_base_width2")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/create_street_light_a/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.274 · `filletshape` = "round" · `divisions` = 8

#### `/create_street_light_a/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../base_height2")` · `inset` = 0.25 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_street_light_a/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../light_main_height2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = main_side

#### `/create_street_light_a/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../light_arm_height2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/create_street_light_a/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0.153 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_street_light_a/delete12` — `delete`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/delete15` — `delete`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = ƒ`ch("../../light_arm_length2")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../arm_height_offset2")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_street_light_a/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = 3 · `dist` = 0 · `inset` = -0.001 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = ƒ`ch("../../light_width2")` 1 1 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_street_light_a/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../light_length2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/create_street_light_a/delete7` — `delete`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/delete13` — `delete`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/delete16` — `delete`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/merge8` — `merge`
- inputs: 0 ← `delete7`; 1 ← `delete16`

#### `/create_street_light_a/merge7` — `merge`
- inputs: 0 ← `delete12`; 1 ← `merge8`

#### `/create_street_light_a/color4` — `color`
- inputs: 0 ← `merge7`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_street_light_a/delete14` — `delete`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../light_emit_depth2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_street_light_a/color5` — `color`
- inputs: 0 ← `polyextrude10`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_emit_clr1r")` ƒ`ch("../../light_emit_clr1g")` ƒ`ch("../../light_emit_clr1b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_street_light_a/light_metal1` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_street_light_a/light_emit_main1` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_street_light_a/merge9` — `merge`
- inputs: 0 ← `light_metal1`; 1 ← `light_emit_main1`

#### `/create_street_light_a/attribpromote4` — `attribpromote`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/create_street_light_a/fuse4` — `fuse::2.0`
- inputs: 0 ← `attribpromote4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_street_light_a/bev2` — `groupcreate`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 44 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/create_street_light_a/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `bev2`
- parms [defaults: consensus(n=385)]: `group` = bev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/create_street_light_a/switch4` — `switch`
- inputs: 0 ← `bev2`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_bevels")`

#### `/create_street_light_a/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_street_light_a/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/create_street_light_a/switch3` — `switch` [display, render]
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_one")`

#### `/create_street_light_a/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/create_street_light_a/switch5` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/create_street_light_a/normal1` — `normal`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/create_street_light_a/delete1` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = light_emit_main1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/groupdelete` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_street_light_a/SL_emit` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_street_light_a/delete3` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = light_emit_main1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_street_light_a/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_street_light_a/SL_main` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_street_light_a/merge1` — `merge`
- inputs: 0 ← `SL_emit`; 1 ← `SL_main`

#### `/create_street_light_a/OUT` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/create_street_light_a/create_light_map` (4 nodes, context Sop)


#### `/create_street_light_a/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/create_street_light_a/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/create_street_light_a/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/create_street_light_a/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/WalkCreate_01` (30 nodes, context Sop)


#### `/WalkCreate_01/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.5 0.5 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/WalkCreate_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.06 · `filletshape` = ƒ`ch("../../sign1_filletshape")` · `divisions` = 6

#### `/WalkCreate_01/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/WalkCreate_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.025 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signBack · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = signFron1 · `outputsidegrp` = "on" · `sidegrp` = SignSide

#### `/WalkCreate_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = signBack · `dist` = 0.17 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = wlkMetback · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = wlkMetbacksides

#### `/WalkCreate_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = signFron1 · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signFront2 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = signFrontBorder

#### `/WalkCreate_01/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WalkCreate_01/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = signFront2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WalkCreate_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.033417463302612305 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = walkSignGraphic · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = walkSignGraphicSides

#### `/WalkCreate_01/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `polyextrude4`

#### `/WalkCreate_01/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = signFrontBorder · `class` = 3 · `color` = ƒ`ch("../../sign_one_borderr")` ƒ`ch("../../sign_one_borderg")` ƒ`ch("../../sign_one_borderb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WalkCreate_01/color1` — `color`
- inputs: 0 ← `color2`
- parms: `group` = signFront2 · `class` = 3 · `color` = ƒ`ch("../../sign1_Front_colorr")` ƒ`ch("../../sign1_Front_colorg")` ƒ`ch("../../sign1_Front_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WalkCreate_01/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = " SignSide signBack" · `class` = 3 · `color` = ƒ`ch("../../sign_one_back_colorr")` ƒ`ch("../../sign_one_back_colorg")` ƒ`ch("../../sign_one_back_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WalkCreate_01/transform1` — `xform`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WalkCreate_01/color4` — `color`
- inputs: 0 ← `transform1`
- parms: `group` = "wlkMetback wlkMetbacksides" · `class` = 3 · `color` = 1 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WalkCreate_01/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = "SignSide signFrontBorder walkSignGraphicSides" · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WalkCreate_01/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = walkSignGraphic · `class` = 3 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WalkCreate_01/delete4` — `delete`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=3347)]: `group` = signBack · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WalkCreate_01/delete3` — `delete`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=3347)]: `group` = signBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WalkCreate_01/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("inset")` · `inset` = 0.012 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WalkCreate_01/merge2` — `merge`
- inputs: 0 ← `delete4`; 1 ← `polyextrude5`

#### `/WalkCreate_01/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMIN`

#### `/WalkCreate_01/delete5` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = walkSignGraphic · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WalkCreate_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WalkCreate_01/SG_walk_main` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WalkCreate_01/delete6` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = walkSignGraphic · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WalkCreate_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WalkCreate_01/SG_walk_emit` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WalkCreate_01/merge3` — `merge`
- inputs: 0 ← `SG_walk_main`; 1 ← `SG_walk_emit`

#### `/WalkCreate_01/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/CreateLightStem_01` (15 nodes, context Sop)


#### `/CreateLightStem_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 14 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../st_light_c_base_width")` 0 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../../st_light_c_base_height2")` 0 · `pt2` = 0.05 ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("../../stem_1_height")` 0 · `pt4` = 0.02 ƒ`ch("../../stem_1_height")` 0 · `pt5` = ƒ`ch("pt4x")` ƒ`ch("../../stem_1_height")+.04` 0 · `pt6` = ƒ`ch("pt2x")` ƒ`ch("pt5y")` 0 · `weight6` = 1.9247714679303534 · `pt7` = ƒ`ch("pt6x")+.02` ƒ`ch("pt5y")` 0 · `pt8` = ƒ`ch("pt7x")` ƒ`ch("pt7y")+.02` 0 · `pt9` = ƒ`ch("pt2x")` ƒ`ch("pt7y")+.02` 0 · `pt10` = ƒ`ch("pt2x")` ƒ`ch("pt7y")+ch("../../stem_1_height2")` 0 · `pt11` = ƒ`ch("pt10x")+.05` ƒ`ch("pt10y")+.05` 0 · `pt12` = ƒ`ch("pt11x")` ƒ`ch("pt11y")+ch("../../stem_1_height3")` 0 · `pt13` = 0 ƒ`ch("pt12y")` 0

#### `/CreateLightStem_01/add2` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateLightStem_01/revolve1` — `revolve::2.0`
- inputs: 0 ← `add2`
- parms: `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/CreateLightStem_01/revolve2` — `revolve::2.0`
- inputs: 0 ← `add2`
- parms: `sepparm3` =  · `divs` = 4 · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/CreateLightStem_01/transform1` — `xform`
- inputs: 0 ← `revolve2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 45 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateLightStem_01/switch1` — `switch`
- inputs: 0 ← `revolve1`; 1 ← `transform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../liight_stem_style")`

#### `/CreateLightStem_01/grouprange1` — `grouprange`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateLightStem_01/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateLightStem_01/lightAttatchPoint` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateLightStem_01/merge1` — `merge`
- inputs: 0 ← `switch1`; 1 ← `lightAttatchPoint`

#### `/CreateLightStem_01/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateLightStem_01/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateLightStem_01/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../light_base_colorr")` ƒ`ch("../../light_base_colorg")` ƒ`ch("../../light_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateLightStem_01/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/CreateLightStem_01/LIGHT_STEM_OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/cross_button_create` (27 nodes, context Sop)


#### `/cross_button_create/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.2 0.4 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/cross_button_create/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 6

#### `/cross_button_create/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/cross_button_create/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = signBack · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = signFron1 · `outputsidegrp` = "on" · `sidegrp` = SignSide

#### `/cross_button_create/cross_button_back` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cross_button_create/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = signFron1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/cross_button_create/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.827

#### `/cross_button_create/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.255 · `filletshape` = "round" · `divisions` = 14

#### `/cross_button_create/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0063085537403821945 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/cross_button_create/cross_button_plate` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cross_button_create/merge1` — `merge`
- inputs: 0 ← `cross_button_back`; 1 ← `cross_button_plate`

#### `/cross_button_create/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.05 · `order` = 4 · `divs` = 14 · `arc` = "closed" · `angle` = 0 360

#### `/cross_button_create/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/cross_button_create/transform2` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/cross_button_create/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/cross_button_create/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/cross_button_create/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `circle1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/cross_button_create/reverse1` — `reverse`
- inputs: 0 ← `copytopoints1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/cross_button_create/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.007 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/cross_button_create/cross_button` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cross_button_create/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `cross_button`

#### `/cross_button_create/color1` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = "cross_button_back cross_button" · `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/cross_button_create/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = cross_button_plate · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/cross_button_create/transform3` — `xform`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMIN`

#### `/cross_button_create/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/cross_button_create/SL_cross_button` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cross_button_create/output0` — `output` [display, render]
- inputs: 0 ← `SL_cross_button`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
