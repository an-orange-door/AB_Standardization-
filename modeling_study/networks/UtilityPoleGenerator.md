# UtilityPoleGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.UtilityPoleGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/UtilityPoleGenerator_3.0/AB_8_8Sop_1UtilityPoleGenerator_8_83.0`
- operator: `AB::UtilityPoleGenerator::3.0` label "AB Utility Poles"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1021
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `WorkMode` "Work Mode" ordinal · default `0` · menu: 0 `0` Manual, 1 `1` Script
- `main_shape` "Main Shape" ordinal · default `0` · menu: 0 `0` Round, 1 `1` Square
- `uv_layout_on` "Uv Layout" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_uv_` "Vis UV" toggle · default `0`
- `MaterialIDColor` "Material ID Color" toggle · default `0`
- `AddAttatchPoints` "Add Attatch Points" toggle · default `1`
- `sepparm` "Spacer" separator · default ``
- `MainOptions` "Main Options" label · default `Main Options`
- `main_height` "Main Height" float · default `12` · range `1! 40`
- `top_bevel_amount` "Top Bevel Amount" float · default `0.025` · range `1e-05! 0.1`
- `h_wood_length` "Horiz Wood Length" float · default `3` · range `0 4`
- `h_wood_height` "Horiz Wood Height" float · default `0.1` · range `0.001! 1`
- `h_wood_depth` "Horiz Wood Depth" float · default `0.065` · range `0.001! 1`
- `h_wood_number` "Horiz Wood Amount" integer · default `3` · range `2! 4`
- `sepparm2` "Spacer" separator · default ``
- `DetailOptions` "Detail Options" label · default `Detail Options`
- `AddWoodBevels` "Add Wood Bevels" toggle · default `1`
- `h_wood_bev_amnt` "Horiz Wood Bevel Amount" float · default `0.005` · range `0 1`
- `h_wood_top_conn_amt` "Top Wood Connector Amount" integer · default `2` · range `1! 50`
- `HorizConnectorType` "Horiz Connector Type" integer · default `0` · range `0! 2!`
- `add_straps` "Add Straps" toggle · default `1`
- `strap_lngth` "Strap Length" float · default `0.65` · range `0.001 1` · hidewhen `{ add_straps != 1 }`
- `strap_rot_x` "Strap Rot X" float · default `42` · range `0 180` · hidewhen `{ add_straps != 1 }`
- `AddLightToggle` "Add Light " toggle · default `1` · hidewhen `{ WorkMode != 0 }`
- `AddLightScript` "Add Light " integer · default `0` · range `0! 1!` · hidewhen `{ WorkMode != 1 }`
- `rot_light` "Rotate Light" float · default `0` · range `-360 360` · hidewhen `{ AddLightToggle != 1 }`
- `add_transformer1` "Add Transformer" toggle · default `1` · hidewhen `{ WorkMode != 0 }`
- `AddTransformerScript` "Add Transformer" integer · default `0` · range `0! 1!` · hidewhen `{ WorkMode != 1 }`
- `transformer_adj` "Transformer Adjustment" float · default `0` · range `-0.5 0.5` · hidewhen `{ add_transformer1 != 1 }`
- `AddHandHoldsToggle` "Add Hand Holds" toggle · default `1` · range `-0.5 0.5` · hidewhen `{ WorkMode != 0 }`
- `AddHandHoldsScript` "Add Hand Holds" integer · default `0` · range `0 10` · hidewhen `{ WorkMode != 1 }`
- `rot_handholds` "Rotate Hand Holds" float · default `0` · range `-360 360` · hidewhen `{ AddHandHoldsToggle != 1 }`
- `add_cross_bolts` "Add Cross Bolts" toggle · default `1`
- `AddCrossPorclianToggle` "Add Porclain" toggle · default `1` · hidewhen `{ WorkMode != 0 }`
- `AddCrossPorclianScript` "Add Porclain" integer · default `0` · range `0! 1!` · hidewhen `{ WorkMode != 1 }`
- `rot_porclain` "Rotate Porclain" float · default `175` · range `-360 360` · hidewhen `{ AddCrossPorclianToggle != 1 }`
- `add_h_bar_details` "Add H Bar Detail" toggle · default `1`
- `sepparm3` "Spacer" separator · default ``
- `ColorOptions` "Color Options" label · default `Color Options`
- `MainPoleColor` "Main Pole" color size 3 · default `0.082 0.057892 0.033784` · range `0 1`
- `HorizontalWoodColor` "Horizontal Wood" color size 3 · default `0.107 0.075542 0.044084` · range `0 1`
- `ColorBolt` "Bolt" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `ColorNut` "Nut" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `ColorWasher` "Washer" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `InteriorMetalSupportsColor` "Interior Metal Supports" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `MetalStrapsColor` "Metal Straps" color size 3 · default `0.333 0.333 0.333` · range `0 1`

## Node type census

`xform` 82, `polyextrude::2.0` 71, `null` 68, `merge` 63, `delete` 61, `groupcreate` 48, `switch` 45, `subnet` 43, `polybevel::2.0` 42, `object_merge` 36, `fuse` 33, `attribwrangle` 23, `groupdelete` 23, `normal` 20, `color` 19, `blast` 19, `output` 18, `edit` 18, `divide` 15, `uvunwrap` 14, `block_begin` 14, `tube` 14, `attribcreate::2.0` 13, `uvtransform::2.0` 13, `convert` 10, `attribdelete` 10, `uvlayout::3.0` 10, `resample` 9, `curve` 9, `reverse` 9, `box` 9, `copytopoints` 8, `polyfill` 8, `block_end` 7, `fuse::2.0` 6, `boolean::2.0` 6, `polysplit::2.0` 6, `carve` 5, `add` 5, `grouprange` 5, `knife` 5, `dissolve::2.0` 5, `attribvop` 4, `geometryvopglobal::2.0` 4, `geometryvopoutput` 4, `copyxform` 4, `negate` 3, `circle` 3, `texture` 3, `line` 3, `polywire` 3, `mirror` 3, `uvflatten::3.0` 3, `polybridge` 3, `name` 3, `refine` 3, `sweep` 2, `skin` 2, `aanoise` 2, `vectofloat` 2, `floattovec` 2, `sphere` 2, `revolve` 2, `polydoctor` 1, `sort` 1, `AB::HardwareMaker::2.0` 1, `matnet` 1, `primitive` 1, `polybevel::3.0` 1, `ends` 1, `join` 1, `copytopoints::2.0` 1, `partition` 1, `grouprename` 1, `material` 1, `attribstringedit` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (50 nodes, context Sop)


#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../NURBS_POLE_OUT

#### `/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.5 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve2` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.375 · `secondu` = "on" · `domainu2` = 0.875 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `carve1`; 1 ← `carve2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../main_shape")`

#### `/subnet3` — `subnet`
- inputs: 0 ← `switch1`

#### `/CreateHandHolds` — `subnet`

#### `/CreateDetails` — `subnet`

#### `/mats` — `matnet`

#### `/subnet2` — `subnet`
- inputs: 0 ← `switch1`

#### `/CreateHorizonralWood` — `subnet`

#### `/CreateElectricalParts` — `subnet`

#### `/ProcessConnectors` — `subnet`

#### `/wood_clean_up` — `subnet`

#### `/parts_01_clean_up` — `subnet`

#### `/parts_02_clean_up` — `subnet`

#### `/transformer_clean_up` — `subnet`

#### `/Assembley` — `subnet`

#### `/color1` — `color`
- inputs: 0 ← `Assembley`
- parms: `group` = "metal util_pole_hhold_hr " · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = porclain_ins · `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = streetlight · `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = streetlight_emit · `class` = 1 · `color` = 1 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = "util_pole_horiz_wood util_pole_wood" · `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_nurbs_pole` — `subnet`

#### `/NURBS_POLE_OUT` — `null`
- inputs: 0 ← `create_nurbs_pole`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ATTATCH_BAR_PTS` — `null`
- inputs: 0 ← `subnet3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ATTATCH_VERT_PTS` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MainPole` — `subnet`

#### `/MAIN_POLE_OUT` — `null`
- inputs: 0 ← `MainPole`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/H_BARS_OUT` — `null`
- inputs: 0 ← `CreateHorizonralWood`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/DETAILS_OUT` — `null`
- inputs: 0 ← `CreateDetails`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HAND_HOLDS_OUT` — `null`
- inputs: 0 ← `CreateHandHolds`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform1` — `xform`
- inputs: 0 ← `Assembley`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/seperate_curvePoints_to_two_sides` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `group` = curvePoint* · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/delete1` — `delete`
- inputs: 0 ← `seperate_curvePoints_to_two_sides`
- parms [defaults: consensus(n=3347)]: `group` = "curvePoint A B" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/switch_DeletePoints` — `switch`
- inputs: 0 ← `delete1`; 1 ← `seperate_curvePoints_to_two_sides`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddAttatchPoints")`

#### `/material1` — `material`
- inputs: 0 ← `switch_DeletePoints`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/ZoneNamesLegal` — `attribstringedit`
- inputs: 0 ← `material1`
- comment: "/" is illegal in USD prim and Unreal component names -> "_"
- parms [defaults: consensus(n=2)]: `cardswitcher` = 0 0 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = name · `pointattribs` = "on" · `pointattriblist` = "" · `vertexattribs` = "off" · `vertexattriblist` = "" · `filters` = 1 · `filter0` = "on" · `regex0` = "on" · `global0` = "on" · `from0` = / · `to0` = _

#### `/OUT` — `null`
- inputs: 0 ← `ZoneNamesLegal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TOP_BAR_CONNECTIONS_OUT` — `null`
- inputs: 0 ← `ProcessConnectors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemb_transformer` — `subnet`

#### `/TRANSFORMER_OUT` — `null`
- inputs: 0 ← `assemb_transformer`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PARTS_01_OUT` — `null`
- inputs: 0 ← `parts_01_clean_up`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PARTS_02_OUT` — `null`
- inputs: 0 ← `parts_02_clean_up`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TRANSFORMER_cu_OUT` — `null`
- inputs: 0 ← `transformer_clean_up`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attach_parts` — `subnet`

#### `/PARTS_OUT` — `null`
- inputs: 0 ← `attach_parts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WOOD_OUT` — `null`
- inputs: 0 ← `wood_clean_up`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `Assembley`; 1 ← `color5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialIDColor")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/normal1` — `normal`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

### Network `/subnet3` (9 nodes, context Sop)


#### `/subnet3/carve2` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.065 · `secondu` = "on" · `domainu2` = 0.144 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet3/resample1` — `resample`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../h_wood_number")-1`

#### `/subnet3/delete1` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet3/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@N = {0,0,-1};" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet3/delete2` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet3/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `snippet` = "@N = {0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet3/merge1` — `merge`
- inputs: 0 ← `attribwrangle1`; 1 ← `attribwrangle2`

#### `/subnet3/attribvop1` — `attribvop`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/subnet3/switch1` — `switch` [display, render]
- inputs: 0 ← `merge1`; 1 ← `attribvop1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

### Network `/subnet3/attribvop1` (3 nodes, context Vop)


#### `/subnet3/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/subnet3/attribvop1/negate1` — `negate`
- inputs: 0 ← `geometryvopglobal1` (out 8)
- parms [defaults: consensus(n=8)]: `signature` = v

#### `/subnet3/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `negate1`

### Network `/CreateHandHolds` (19 nodes, context Sop)


#### `/CreateHandHolds/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 0,0,-0.25 0,0.1,-0.25 " · `close` = "off"

#### `/CreateHandHolds/transform9` — `xform`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHandHolds/subnet1` — `subnet`
- inputs: 0 ← `transform9`

#### `/CreateHandHolds/groupdelete1` — `groupdelete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHandHolds/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateHandHolds/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../ATTATCH_VERT_PTS

#### `/CreateHandHolds/transform1` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHandHolds/attribvop1` — `attribvop`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/CreateHandHolds/attribvop2` — `attribvop`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/CreateHandHolds/switch3` — `switch`
- inputs: 0 ← `attribvop1`; 1 ← `attribvop2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

#### `/CreateHandHolds/foreach_begin1` — `block_begin`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateHandHolds/copytopoints6` — `copytopoints`
- inputs: 0 ← `normal1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateHandHolds/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateHandHolds/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints6`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHandHolds/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateHandHolds/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_Hand_Holds_Color` = 1 · `Hand_Holds_Color` = 5 · `Hand_Holds_Color1pos` = 0 · `Hand_Holds_Color1c` = 0.0820000022649765 0.051249999552965164 0.020500000566244125 · `Hand_Holds_Color1interp` = "constant" · `Hand_Holds_Color2pos` = 0.20000000298023224 · `Hand_Holds_Color2c` = 0.13600000739097595 0.08500000089406967 0.03400000184774399 · `Hand_Holds_Color2interp` = "constant" · `Hand_Holds_Color3pos` = 0.4000000059604645 · `Hand_Holds_Color3c` = 0.07999999821186066 0.0634399950504303 0.046879999339580536 · `Hand_Holds_Color3interp` = "constant" · `Hand_Holds_Color4pos` = 0.6000000238418579 · `Hand_Holds_Color4c` = 0.12800000607967377 0.10150399804115295 0.07500800490379333 · `Hand_Holds_Color4interp` = "constant" · `Hand_Holds_Color5pos` = 0.800000011920929 · `Hand_Holds_Color5c` = 0.07699999958276749 0.03849999979138374 0 · `Hand_Holds_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_Hand_Holds_Color`, `Hand_Holds_Color`, `vex_strictvariables`

#### `/CreateHandHolds/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `ptdel` = "modified_pt valid_pt id" · `primdel` = "repaired_poly valid_poly" · `dtldel` = "coverage numnonpacked"

#### `/CreateHandHolds/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/HandHolds

#### `/CreateHandHolds/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateHandHolds/subnet1` (21 nodes, context Sop)


#### `/CreateHandHolds/subnet1/polybevel3` — `polybevel::2.0` [template]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=259)]: `group` = 1 · `grouptype` = "points" · `offset` = 0.03 · `filletshape` = "chamfer" · `divisions` = 9 · `allowvertexsplits` = "on"

#### `/CreateHandHolds/subnet1/convert2` — `convert`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHandHolds/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.01 · `order` = 2 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateHandHolds/subnet1/transform10` — `xform`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHandHolds/subnet1/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `convert2`; 2 ← `transform10`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/CreateHandHolds/subnet1/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateHandHolds/subnet1/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHandHolds/subnet1/uvtexture2` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateHandHolds/subnet1/convert3` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateHandHolds/subnet1/fuse1` — `fuse`
- inputs: 0 ← `convert3`

#### `/CreateHandHolds/subnet1/polyfill3` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreateHandHolds/subnet1/delete8` — `delete`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHandHolds/subnet1/delete9` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHandHolds/subnet1/merge6` — `merge`
- inputs: 0 ← `polyfill3`; 1 ← `delete9`

#### `/CreateHandHolds/subnet1/fuse2` — `fuse`
- inputs: 0 ← `merge6`

#### `/CreateHandHolds/subnet1/polydoctor1` — `polydoctor`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=23)]: `manyedges` = "ignore" · `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/CreateHandHolds/subnet1/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polydoctor1`
- parms [defaults: consensus(n=259)]: `group` = patch · `grouptype` = 4 · `offset` = 0.0022 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CreateHandHolds/subnet1/delete10` — `delete`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHandHolds/subnet1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateHandHolds/subnet1/delete11` — `delete`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHandHolds/subnet1/merge7` — `merge` [display, render]
- inputs: 0 ← `delete11`; 1 ← `uvunwrap2`

### Network `/CreateHandHolds/attribvop1` (10 nodes, context Vop)


#### `/CreateHandHolds/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateHandHolds/attribvop1/vectofloat2` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/CreateHandHolds/attribvop1/aanoise2` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 0.748 · `rough` = 0.1

#### `/CreateHandHolds/attribvop1/add2` — `add`
- inputs: 0 ← `vectofloat2` (out 1); 1 ← `aanoise2`

#### `/CreateHandHolds/attribvop1/floattovec2` — `floattovec`
- inputs: 0 ← `vectofloat2`; 1 ← `add2`; 2 ← `vectofloat2` (out 2)

#### `/CreateHandHolds/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 0.748 · `rough` = 0.1

#### `/CreateHandHolds/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1` (out 8); 1 ← `aanoise1`

#### `/CreateHandHolds/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `add1`

#### `/CreateHandHolds/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 1 ← `geometryvopglobal1` (out 8); 2 ← `vectofloat1` (out 2)

#### `/CreateHandHolds/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec2`; 4 ← `floattovec1`

### Network `/CreateHandHolds/attribvop2` (3 nodes, context Vop)


#### `/CreateHandHolds/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateHandHolds/attribvop2/negate1` — `negate`
- inputs: 0 ← `geometryvopglobal1` (out 8)
- parms [defaults: consensus(n=8)]: `signature` = v

#### `/CreateHandHolds/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `negate1`

### Network `/CreateDetails` (43 nodes, context Sop)

- dots: __dot1 ← copytopoints3 0 1; __dot2 ← foreach_end1 0 1

#### `/CreateDetails/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/CreateDetails/transform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDetails/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../ATTATCH_BAR_PTS

#### `/CreateDetails/copytopoints2` — `copytopoints`
- inputs: 0 ← `transform4`; 1 ← `object_merge3`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateDetails/reverse2` — `reverse`
- inputs: 0 ← `copytopoints2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDetails/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../CreateHorizonralWood/HorizWood/box1/sizez")` · `points` = 2 · `order` = 4

#### `/CreateDetails/group1` — `groupcreate`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDetails/reverse3` — `reverse`
- inputs: 0 ← `reverse2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDetails/switch1` — `switch`
- inputs: 0 ← `reverse2`; 1 ← `reverse3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

#### `/CreateDetails/copytopoints3` — `copytopoints`
- inputs: 0 ← `group1`; 1 ← `switch1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateDetails/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.2 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CreateDetails/PrepPoints1` — `subnet`

#### `/CreateDetails/foreach_begin1` — `block_begin`
- inputs: 0 ← `PrepPoints1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateDetails/copytopoints4` — `copytopoints`
- inputs: 0 ← `HardwareMaker2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateDetails/delete4` — `delete`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateDetails/transform6` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 -1 · `scale` = 1

#### `/CreateDetails/PrepPoints2` — `subnet`

#### `/CreateDetails/foreach_begin2` — `block_begin`
- inputs: 0 ← `PrepPoints2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateDetails/polywire1` — `polywire`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=68)]: `radius` = 0.01 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateDetails/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateDetails/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `polywire1`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateDetails/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateDetails/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = InteriorMetalSupports

#### `/CreateDetails/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateDetails/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `group` = @name=InteriorMetalSupports · `class` = 3 · `color` = ƒ`ch("../../InteriorMetalSupportsColorr")` ƒ`ch("../../InteriorMetalSupportsColorg")` ƒ`ch("../../InteriorMetalSupportsColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDetails/normal4` — `normal`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateDetails/merge3` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `normal4`

#### `/CreateDetails/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = N

#### `/CreateDetails/AddStraps` — `subnet`

#### `/CreateDetails/merge1` — `merge`
- inputs: 0 ← `attribdelete2`; 1 ← `AddStraps`

#### `/CreateDetails/switchAddStraps` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_straps")`

#### `/CreateDetails/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `switchAddStraps`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateDetails/switchUVLayoutOn` — `switch`
- inputs: 0 ← `switchAddStraps`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/CreateDetails/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `switchUVLayoutOn`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_Strap_Color` = 1 · `Ramp_Strap_Color` = 5 · `Ramp_Strap_Color1pos` = 0 · `Ramp_Strap_Color1c` = 0.012500000186264515 0.012500000186264515 0.012500000186264515 · `Ramp_Strap_Color1interp` = "constant" · `Ramp_Strap_Color2pos` = 0.20000000298023224 · `Ramp_Strap_Color2c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Ramp_Strap_Color2interp` = "constant" · `Ramp_Strap_Color3pos` = 0.4000000059604645 · `Ramp_Strap_Color3c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Strap_Color3interp` = "constant" · `Ramp_Strap_Color4pos` = 0.6000000238418579 · `Ramp_Strap_Color4c` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `Ramp_Strap_Color4interp` = "constant" · `Ramp_Strap_Color5pos` = 0.800000011920929 · `Ramp_Strap_Color5c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Strap_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_Strap_Color`, `Ramp_Strap_Color`, `vex_strictvariables`

#### `/CreateDetails/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribwrangle3`
- parms: `primdel` = name · `dtldel` = "coverage numnonpacked"

#### `/CreateDetails/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/StrapMetal

#### `/CreateDetails/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDetails/INT_CONN_PTS_OUT` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDetails/ALL_CONN_PTS_OUT` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDetails/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateDetails/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints4`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateDetails/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateDetails/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CreateDetails/PrepPoints1` (5 nodes, context Sop)


#### `/CreateDetails/PrepPoints1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../ALL_CONN_PTS_OUT

#### `/CreateDetails/PrepPoints1/delete3` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateDetails/PrepPoints1/attribvop1` — `attribvop`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/CreateDetails/PrepPoints1/switch5` — `switch` [display, render]
- inputs: 0 ← `delete3`; 1 ← `attribvop1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateDetails/PrepPoints1/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

### Network `/CreateDetails/PrepPoints1/attribvop1` (3 nodes, context Vop)


#### `/CreateDetails/PrepPoints1/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateDetails/PrepPoints1/attribvop1/negate1` — `negate`
- inputs: 0 ← `geometryvopglobal1` (out 8)
- parms [defaults: consensus(n=8)]: `signature` = v

#### `/CreateDetails/PrepPoints1/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `negate1`

### Network `/CreateDetails/PrepPoints2` (4 nodes, context Sop)


#### `/CreateDetails/PrepPoints2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../INT_CONN_PTS_OUT

#### `/CreateDetails/PrepPoints2/sort2` — `sort`
- inputs: 0 ← `object_merge1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "vector" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 1 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateDetails/PrepPoints2/add2` — `add` [display, render]
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `add` = "group" · `closedall` = "off" · `usept0` = "off"

#### `/CreateDetails/PrepPoints2/output0` — `output`
- inputs: 0 ← `add2`
- parms: `outputidx` = 0

### Network `/CreateDetails/AddStraps` (25 nodes, context Sop)

- dots: __dot1 ← object_mergp 0 1; __dot2 ← strap_bk_pts 0 1; __dot3 ← (__dot1) 0 1

#### `/CreateDetails/AddStraps/object_mergp` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../CreateElectricalParts/ut_pole_strap_001/OUT

#### `/CreateDetails/AddStraps/transform1` — `xform`
- inputs: 0 ← `object_mergp`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0.5 0 ƒ`ch("../../../strap_rot_x")` · `s` = 1 1 1 · `scale` = 1

#### `/CreateDetails/AddStraps/delete1` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = strap_bk_pts · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateDetails/AddStraps/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateDetails/AddStraps/copytopoints6` — `copytopoints`
- inputs: 0 ← `transform1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=54)]: `targetgroup` = strap_pts

#### `/CreateDetails/AddStraps/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../INT_CONN_PTS_OUT

#### `/CreateDetails/AddStraps/strap_pts` — `groupcreate`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 4.239785611629486 23.491073608398438 1 · `t` = 2.1650011837482452 11.245536804199219 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDetails/AddStraps/delete5` — `delete`
- inputs: 0 ← `strap_pts`
- parms [defaults: consensus(n=3347)]: `group` = strap_pts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateDetails/AddStraps/strap_bk_pts` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateDetails/AddStraps/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateDetails/AddStraps/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints6`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateDetails/AddStraps/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateDetails/AddStraps/transform7` — `xform`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0.5 0 ƒ`-ch("../transform1/rz")` · `s` = 1 1 1 · `scale` = 1

#### `/CreateDetails/AddStraps/delete6` — `delete`
- inputs: 0 ← `strap_bk_pts`
- parms [defaults: consensus(n=3347)]: `group` = strap_bk_pts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateDetails/AddStraps/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateDetails/AddStraps/copytopoints8` — `copytopoints`
- inputs: 0 ← `transform7`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=54)]: `targetgroup` = strap_pts

#### `/CreateDetails/AddStraps/foreach_begin1_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateDetails/AddStraps/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `copytopoints8`; 1 ← `foreach_begin1_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateDetails/AddStraps/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateDetails/AddStraps/merge4` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end2`

#### `/CreateDetails/AddStraps/mirror1` — `mirror`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateDetails/AddStraps/groupdelete1` — `groupdelete`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateDetails/AddStraps/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MetalStraps

#### `/CreateDetails/AddStraps/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../MetalStrapsColorr")` ƒ`ch("../../../MetalStrapsColorg")` ƒ`ch("../../../MetalStrapsColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDetails/AddStraps/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/subnet2` (15 nodes, context Sop)


#### `/subnet2/carve3` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.343 · `secondu` = "on" · `domainu2` = 0.875 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet2/carve4` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.2 · `secondu` = "on" · `domainu2` = 0.8 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/subnet2/switch1` — `switch`
- inputs: 0 ← `carve3`; 1 ← `carve4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

#### `/subnet2/resample2` — `resample`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 1

#### `/subnet2/transform8` — `xform`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/subnet2/delete5` — `delete`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete5`
- parms: `snippet` = "@N = {-1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet2/delete6` — `delete`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete6`
- parms: `snippet` = "@N = {1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet2/grouprange1` — `grouprange`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/subnet2/grouprange2` — `grouprange`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/subnet2/merge5` — `merge`
- inputs: 0 ← `grouprange1`; 1 ← `grouprange2`

#### `/subnet2/delete7` — `delete`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/subnet2/OUT` — `null` [display, render]
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet2/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateHorizonralWood` (21 nodes, context Sop)

- dots: __dot1 ← prep_top_line_norm 0 1

#### `/CreateHorizonralWood/HorizWood` — `subnet`

#### `/CreateHorizonralWood/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../ATTATCH_BAR_PTS

#### `/CreateHorizonralWood/copytopoints1` — `copytopoints`
- inputs: 0 ← `HorizWood`; 1 ← `object_merge4`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateHorizonralWood/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateHorizonralWood/switchUVLayoutOn` — `switch`
- inputs: 0 ← `copytopoints1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/CreateHorizonralWood/attribdelete1` — `attribdelete`
- inputs: 0 ← `switchUVLayoutOn`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CreateHorizonralWood/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateHorizonralWood/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CreateHorizonralWood/delete1` — `delete`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=3347)]: `group` = "h_line_top v_line_top" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHorizonralWood/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHorizonralWood/color1` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = ƒ`ch("../../HorizontalWoodColorr")` ƒ`ch("../../HorizontalWoodColorg")` ƒ`ch("../../HorizontalWoodColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHorizonralWood/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/HorizPoleWood

#### `/CreateHorizonralWood/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHorizonralWood/OUT_top_pts` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHorizonralWood/prep_front_line_norm` — `subnet`
- inputs: 0 ← `uvtransform4`

#### `/CreateHorizonralWood/OUT_front_pts` — `null`
- inputs: 0 ← `prep_front_line_norm`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHorizonralWood/prep_top_line_norm` — `subnet`
- inputs: 0 ← `uvtransform4`

#### `/CreateHorizonralWood/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/CreateHorizonralWood/delete2` — `delete`
- inputs: 0 ← `prep_top_line_norm`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHorizonralWood/UT_topLine` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHorizonralWood/OUT_top_line` — `null`
- inputs: 0 ← `UT_topLine`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateHorizonralWood/HorizWood` (22 nodes, context Sop)

- dots: __dot1 ← group2 0 1

#### `/CreateHorizonralWood/HorizWood/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../../h_wood_length")` ƒ`ch("../../../h_wood_height")` ƒ`ch("../../../h_wood_depth")` · `t` = 0 0 0 · `divrate` = 5 2 2

#### `/CreateHorizonralWood/HorizWood/group2` — `groupcreate`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 90

#### `/CreateHorizonralWood/HorizWood/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=259)]: `group` = group2 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../h_wood_bev_amnt")` · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CreateHorizonralWood/HorizWood/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddWoodBevels")`

#### `/CreateHorizonralWood/HorizWood/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateHorizonralWood/HorizWood/transform3` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHorizonralWood/HorizWood/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHorizonralWood/HorizWood/UtilityPoleHorizontalWood` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHorizonralWood/HorizWood/normal1` — `normal`
- inputs: 0 ← `UtilityPoleHorizontalWood`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateHorizonralWood/HorizWood/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../box1/sizex")*.8` · `points` = 2 · `order` = 4

#### `/CreateHorizonralWood/HorizWood/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateHorizonralWood/HorizWood/transform5` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../box1/sizez")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHorizonralWood/HorizWood/resample2` — `resample`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/CreateHorizonralWood/HorizWood/v_line_top` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHorizonralWood/HorizWood/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `v_line_top`
- parms: `snippet` = "@N = {0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHorizonralWood/HorizWood/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../box1/sizey")*.5` ƒ`ch("../box1/sizez")*.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHorizonralWood/HorizWood/resample1` — `resample`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../h_wood_top_conn_amt")`

#### `/CreateHorizonralWood/HorizWood/h_line_top` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHorizonralWood/HorizWood/merge2` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `h_line_top`

#### `/CreateHorizonralWood/HorizWood/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `normal1`

#### `/CreateHorizonralWood/HorizWood/OUT` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHorizonralWood/HorizWood/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CreateHorizonralWood/prep_front_line_norm` (7 nodes, context Sop)


#### `/CreateHorizonralWood/prep_front_line_norm/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = v_line_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHorizonralWood/prep_front_line_norm/group1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 100 100 0.5663411617279053 · `t` = 0 0 0.25 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHorizonralWood/prep_front_line_norm/delete4` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHorizonralWood/prep_front_line_norm/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete4`
- parms: `snippet` = "@N = {0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHorizonralWood/prep_front_line_norm/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHorizonralWood/prep_front_line_norm/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete5`
- parms: `snippet` = "@N = {0,0,-1};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHorizonralWood/prep_front_line_norm/merge1` — `merge` [display, render]
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle3`

### Network `/CreateHorizonralWood/prep_top_line_norm` (2 nodes, context Sop)


#### `/CreateHorizonralWood/prep_top_line_norm/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = h_line_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHorizonralWood/prep_top_line_norm/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `delete2`
- parms: `snippet` = "@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateElectricalParts` (11 nodes, context Sop)


#### `/CreateElectricalParts/VerticalConnector_001` — `subnet`

#### `/CreateElectricalParts/VerticalConnector_002` — `subnet`

#### `/CreateElectricalParts/ut_pole_connect_001` — `subnet`

#### `/CreateElectricalParts/Bracket_001` — `subnet`

#### `/CreateElectricalParts/Streetlight_001` — `subnet`

#### `/CreateElectricalParts/ut_pole_strap_001` — `subnet`

#### `/CreateElectricalParts/HorizontalConnector_001` — `subnet`

#### `/CreateElectricalParts/porclain_ins_001` — `subnet`

#### `/CreateElectricalParts/HorizontalConnector_002` — `subnet`

#### `/CreateElectricalParts/Transformer_001` — `subnet`

#### `/CreateElectricalParts/Bracket_002` — `subnet` [display, render]

### Network `/CreateElectricalParts/VerticalConnector_001` (50 nodes, context Sop)


#### `/CreateElectricalParts/VerticalConnector_001/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.05 · `height` = 0.02 · `rows` = 3 · `cols` = 22

#### `/CreateElectricalParts/VerticalConnector_001/group3` — `groupcreate`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 0.0221041738986969 1 · `t` = 0 0.015318945050239563 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0.02048233151435852 · `inset` = 0.003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/transform7` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 -0.007374431937932968 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_001/BASE_1_OUT` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/copy1` — `copyxform`
- inputs: 0 ← `BASE_1_OUT`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 7 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../BASE_1_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateElectricalParts/VerticalConnector_001/top_ext_edges` — `groupcreate`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.1495993286371231 0.009246572852134705 1 · `t` = 0 0.1296149492263794 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_001/bot_ext_edges` — `groupcreate`
- inputs: 0 ← `top_ext_edges`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.1495993286371231 0.029905157163739204 1 · `t` = 0 -0.023439117707312107 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_001/polyfill1` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = top_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = top

#### `/CreateElectricalParts/VerticalConnector_001/delete4` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = " top" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyfill2` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = bot_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = bot

#### `/CreateElectricalParts/VerticalConnector_001/delete2` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = bot · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = bot · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.007 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0 · `inset` = 0.027 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0 · `inset` = 0.006 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0 · `inset` = 0.003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.017 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/divide1` — `divide`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VertConnector_001/MetalBottom

#### `/CreateElectricalParts/VerticalConnector_001/delete3` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = bot · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_001/divide2` — `divide`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VertConnector_001/PorclainMiddle

#### `/CreateElectricalParts/VerticalConnector_001/merge5` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = -0.006 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0.06540287286043167 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/CreateElectricalParts/VerticalConnector_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/VerticalConnector_001/divide3` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VertConnector_001/PorclainTop

#### `/CreateElectricalParts/VerticalConnector_001/merge4` — `merge`
- inputs: 0 ← `merge5`; 1 ← `attribcreate3`

#### `/CreateElectricalParts/VerticalConnector_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/VerticalConnector_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/VerticalConnector_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateElectricalParts/VerticalConnector_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateElectricalParts/VerticalConnector_001/delete1` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_001/transform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/CreateElectricalParts/VerticalConnector_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/wire_pt` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_001/merge1` — `merge`
- inputs: 0 ← `uvlayout1`; 1 ← `wire_pt`

#### `/CreateElectricalParts/VerticalConnector_001/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/VerticalConnector_001/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/VerticalConnector_001/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `group` = wire_pt · `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateElectricalParts/VerticalConnector_001/groupdelete2` — `groupdelete` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront1 top"

#### `/CreateElectricalParts/VerticalConnector_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CreateElectricalParts/VerticalConnector_001/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/CreateElectricalParts/VerticalConnector_001/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateElectricalParts/VerticalConnector_002` (74 nodes, context Sop)


#### `/CreateElectricalParts/VerticalConnector_002/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 1.6102373600006104 0 · `r` = 0 0 0 · `scale` = 0.04 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/transform9` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = -0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0.3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/delete3` — `delete`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/primitive1` — `primitive`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateElectricalParts/VerticalConnector_002/fuse1` — `fuse`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/wire_pts` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `wire_pts`
- parms: `group` = 0 · `snippet` = "@N ={0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateElectricalParts/VerticalConnector_002/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`
- parms: `group` = 1 · `snippet` = "@N ={0,0,-1};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateElectricalParts/VerticalConnector_002/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = 0.26 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateElectricalParts/VerticalConnector_002/sphere2` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateElectricalParts/VerticalConnector_002/group1` — `groupcreate`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 3.8471813201904297 1.396941363811493 2.9949129819869995 · `t` = 0.0007292032241821289 -0.7408529818058014 0.009676516056060791 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/group2` — `groupcreate`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 3.8471813201904297 1.396941363811493 2.9949129819869995 · `t` = 0.0007292032241821289 -0.7408529818058014 0.009676516056060791 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/delete2` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/transform2` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.9422885775566101 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.4

#### `/CreateElectricalParts/VerticalConnector_002/transform3` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.7750000357627869 0 · `r` = 0 0 0 · `s` = 1 0.6354576059693601 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/polyfill1` — `polyfill`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0.087 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/transform4` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 6.2 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/transform5` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 ƒ`-ch("../transform4/rz")9` · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/merge2` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`

#### `/CreateElectricalParts/VerticalConnector_002/wire_conn_metal_cap` — `groupcreate`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/wire_conn_rubber` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/merge1` — `merge`
- inputs: 0 ← `wire_conn_metal_cap`; 1 ← `wire_conn_rubber`

#### `/CreateElectricalParts/VerticalConnector_002/transform11` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.83 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/null2` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/transform6` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.621

#### `/CreateElectricalParts/VerticalConnector_002/transform7` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.09 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.3

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyfill2` — `polyfill`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0 · `inset` = 0.15 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0.48499995470046997 · `inset` = -0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateElectricalParts/VerticalConnector_002/reverse1` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricalParts/VerticalConnector_002/reverse2` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricalParts/VerticalConnector_002/delete4` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.41439110040664673 0.3460039496421814 1 · `t` = -0.013716191053390503 0.3269980251789093 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/merge3` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `reverse2`; 2 ← `delete7`

#### `/CreateElectricalParts/VerticalConnector_002/wire_conn_porclain` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.36028188467025757 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/delete5` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/VerticalConnector_002/merge7` — `merge`
- inputs: 0 ← `polyextrude14`; 1 ← `delete5`

#### `/CreateElectricalParts/VerticalConnector_002/wire_conn_metal_post` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/merge6` — `merge`
- inputs: 0 ← `wire_conn_porclain`; 1 ← `wire_conn_metal_post`

#### `/CreateElectricalParts/VerticalConnector_002/merge4` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge6`

#### `/CreateElectricalParts/VerticalConnector_002/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/wire_conn_main_wire` — `groupcreate`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/transform13` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/CreateElectricalParts/VerticalConnector_002/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/wire_pt` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/merge9` — `merge`
- inputs: 0 ← `wire_conn_main_wire`; 1 ← `wire_pt`

#### `/CreateElectricalParts/VerticalConnector_002/merge5` — `merge`
- inputs: 0 ← `merge9`; 1 ← `transform8`

#### `/CreateElectricalParts/VerticalConnector_002/transform10` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/VerticalConnector_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeBack extrudeFront extrudeSide patch"

#### `/CreateElectricalParts/VerticalConnector_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/VerticalConnector_002/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/transform12` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 -90 · `s` = 1 1 1 · `scale` = 0.1

#### `/CreateElectricalParts/VerticalConnector_002/transform1` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMIN`

#### `/CreateElectricalParts/VerticalConnector_002/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `group` = wire_pt · `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateElectricalParts/VerticalConnector_002/output0` — `output`
- inputs: 0 ← `attribwrangle3`
- parms: `outputidx` = 0

#### `/CreateElectricalParts/VerticalConnector_002/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/VerticalConnector_002/pt_0` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/pt_1` — `groupcreate`
- inputs: 0 ← `pt_0`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/VerticalConnector_002/merge8` — `merge`
- inputs: 0 ← `pt_1`; 1 ← `wire_conn_main_wire`

### Network `/CreateElectricalParts/ut_pole_connect_001` (36 nodes, context Sop)


#### `/CreateElectricalParts/ut_pole_connect_001/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.05 · `height` = 0.02 · `rows` = 3 · `cols` = 22

#### `/CreateElectricalParts/ut_pole_connect_001/group3` — `groupcreate`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 0.0221041738986969 1 · `t` = 0 0.015318945050239563 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0.02048233151435852 · `inset` = 0.003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/transform7` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 -0.007374431937932968 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/ut_pole_connect_001/BASE_1_OUT` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `BASE_1_OUT`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateElectricalParts/ut_pole_connect_001/copy1` — `copyxform`
- inputs: 0 ← `uvflatten1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 6 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../BASE_1_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateElectricalParts/ut_pole_connect_001/top_ext_edges` — `groupcreate`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.1495993286371231 0.02678339183330536 1 · `t` = 0 0.12084654346108437 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/ut_pole_connect_001/bot_ext_edges` — `groupcreate`
- inputs: 0 ← `top_ext_edges`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.1495993286371231 0.029905157163739204 1 · `t` = 0 -0.023439117707312107 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/ut_pole_connect_001/polyfill1` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = top_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = top

#### `/CreateElectricalParts/ut_pole_connect_001/delete2` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/polyfill2` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = bot_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = bot

#### `/CreateElectricalParts/ut_pole_connect_001/delete1` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = bot · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = bot · `dist` = 0 · `inset` = -0.016 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = bot · `dist` = 0.06540287286043167 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/CreateElectricalParts/ut_pole_connect_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=259)]: `group` = extrudeBackSeam · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = -0.026 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0.06540287286043167 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/CreateElectricalParts/ut_pole_connect_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/ut_pole_connect_001/null1` — `null`
- inputs: 0 ← `bot_ext_edges`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/merge4` — `merge`
- inputs: 0 ← `polybevel3`; 1 ← `polybevel2`; 2 ← `null1`

#### `/CreateElectricalParts/ut_pole_connect_001/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/ut_pole_connect_001/mirror1` — `mirror`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateElectricalParts/ut_pole_connect_001/fuse1` — `fuse`
- inputs: 0 ← `mirror1`

#### `/CreateElectricalParts/ut_pole_connect_001/divide1` — `divide`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/transform1` — `xform`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/ut_pole_connect_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/ut_pole_connect_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/Porclain_001

#### `/CreateElectricalParts/ut_pole_connect_001/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricalParts/ut_pole_connect_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateElectricalParts/ut_pole_connect_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateElectricalParts/ut_pole_connect_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CreateElectricalParts/ut_pole_connect_001/normal1` — `normal` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/ut_pole_connect_001/OUT` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateElectricalParts/Bracket_001` (25 nodes, context Sop)


#### `/CreateElectricalParts/Bracket_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.15 0.3 0.05 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateElectricalParts/Bracket_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.032 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.06507263705134392 0 · `scale` = 1 0.3 1 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.411 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/CreateElectricalParts/Bracket_001/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeFrontSeam extrudeBackSeam" · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/Bracket_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0.07058951258659363 0.375 · `r` = 0 -180 0 · `rad` = 1 1 · `radscale` = 0.02 · `height` = 0.044 · `cols` = 12

#### `/CreateElectricalParts/Bracket_001/edit1` — `edit`
- inputs: 0 ← `tube1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Bracket_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "0 1" · `dist` = 0 · `inset` = -0.005 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.017 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.005 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/CreateElectricalParts/Bracket_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.009 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Bracket_001/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.050376782193779945 0.01203688234090805 0.25 · `t` = -0.00018839258700609207 0.08397578820586205 0.375 · `divrate` = 4 4 4

#### `/CreateElectricalParts/Bracket_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Bracket_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateElectricalParts/Bracket_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 2 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateElectricalParts/Bracket_001/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2

#### `/CreateElectricalParts/Bracket_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/Bracket_001/merge1` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `polybevel3`; 2 ← `groupdelete1`

#### `/CreateElectricalParts/Bracket_001/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/Bracket_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/Bracket_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/Bracket_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/Bracket_001

#### `/CreateElectricalParts/Bracket_001/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricalParts/Bracket_001/OUT` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/Bracket_001/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CreateElectricalParts/Streetlight_001` (54 nodes, context Sop)


#### `/CreateElectricalParts/Streetlight_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.218055,7.60286,0 0.214235,7.90588,0 0.212962,8.09494,0 0.214872,8.16879,0 0.349828,8.21971,0 1.6,8.8,0 2.5,8.8,0 2.8,8.8,0 " · `close` = "off"

#### `/CreateElectricalParts/Streetlight_001/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5-7 · `grouptype` = "points" · `t` = 0 -0.012359261512756348 0 · `s` = 1 1 1 · `p` = 1.7999999523162842 1.4000000953674316 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.04 · `order` = 2 · `divs` = 14 · `arc` = "closed" · `angle` = 0 360

#### `/CreateElectricalParts/Streetlight_001/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 46

#### `/CreateElectricalParts/Streetlight_001/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `resample1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/CreateElectricalParts/Streetlight_001/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateElectricalParts/Streetlight_001/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateElectricalParts/Streetlight_001/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateElectricalParts/Streetlight_001/reverse1` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricalParts/Streetlight_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT1

#### `/CreateElectricalParts/Streetlight_001/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT2

#### `/CreateElectricalParts/Streetlight_001/merge8` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateElectricalParts/Streetlight_001/normal1` — `normal`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/Streetlight_001/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricalParts/Streetlight_001/name1` — `name`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = StreetLightArm · `name1` = StreetLightArm

#### `/CreateElectricalParts/Streetlight_001/groupdelete3` — `groupdelete` [display, render]
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/Streetlight_001/output0` — `output`
- inputs: 0 ← `groupdelete3`
- parms: `outputidx` = 0

#### `/CreateElectricalParts/Streetlight_001/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1` — `subnet`

#### `/CreateElectricalParts/Streetlight_001/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=259)]: `group` = "p307-255-2-15-16-17-11-14-13 p2-246-1-18-36-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-53-35-2 p255-280-253-254-257-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-258-256-255 p9-10-4-7-6-5-1-253-281 p307-306-305-304-303-302-301-300-299-298-297-296-295 p307-308-281 p293-292-291-290-289-288-287-286-285-284-283-282-281 p8-9 p13-12-3-54-0-8 p293-294-295" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2` — `subnet`
- inputs: 0 ← `polybevel4`

#### `/CreateElectricalParts/Streetlight_001/blast1` — `blast`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/merge5` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `blast1`

#### `/CreateElectricalParts/Streetlight_001/switch_res` — `switch`
- inputs: 0 ← `merge5`; 1 ← `subnet1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateElectricalParts/Streetlight_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `switch_res`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateElectricalParts/Streetlight_001/extrude1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.5304648876190186 0.13094604015350342 1 · `t` = 3.227573275566101 1.2017168402671814 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/Streetlight_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `extrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrude1 · `dist` = 0.025 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateElectricalParts/Streetlight_001/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Streetlight_001/transform1` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `group` = extrude1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.922 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateElectricalParts/Streetlight_001/StreetLightEmit` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/Streetlight_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `StreetLightEmit`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateElectricalParts/Streetlight_001/delete3` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Streetlight_001/subnet3` — `subnet`

#### `/CreateElectricalParts/Streetlight_001/merge1` — `merge`
- inputs: 0 ← `delete3`; 1 ← `subnet3`

#### `/CreateElectricalParts/Streetlight_001/StreetLightCase` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/Streetlight_001/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `StreetLightCase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateElectricalParts/Streetlight_001/merge4` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvunwrap3`

#### `/CreateElectricalParts/Streetlight_001/grouprange1` — `grouprange`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateElectricalParts/Streetlight_001/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Streetlight_001/ends1` — `ends`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateElectricalParts/Streetlight_001/convert2` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateElectricalParts/Streetlight_001/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = 1 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricalParts/Streetlight_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/Streetlight_001/merge6` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `uvunwrap2`

#### `/CreateElectricalParts/Streetlight_001/group1` — `groupcreate`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.4958452731370926 0.37418854236602783 1 · `t` = 0.2520773634314537 0.20507246255874634 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/Streetlight_001/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Streetlight_001/fuse1` — `fuse`
- inputs: 0 ← `delete2`

#### `/CreateElectricalParts/Streetlight_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.007842673920094967 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/merge7` — `merge`
- inputs: 0 ← `merge6`; 1 ← `polyextrude1`

#### `/CreateElectricalParts/Streetlight_001/StreetLightArm` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/Streetlight_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `StreetLightArm`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/CreateElectricalParts/Streetlight_001/OUT1` — `null`
- inputs: 0 ← `groupdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/Streetlight_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = "extrude1 extrudeFront extrudeSide"

#### `/CreateElectricalParts/Streetlight_001/OUT2` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateElectricalParts/Streetlight_001/subnet1` (6 nodes, context Sop)


#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2` — `subnet`

#### `/CreateElectricalParts/Streetlight_001/subnet1/edit4` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 321 · `grouptype` = "points" · `t` = -0.0035552978515625 0 0 · `s` = 1 1 1 · `p` = 3.48447585105896 1.2404173612594604 2.652362525168428e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet1/fuse1` — `fuse`
- inputs: 0 ← `edit4`

#### `/CreateElectricalParts/Streetlight_001/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p253-12 p253-8"

#### `/CreateElectricalParts/Streetlight_001/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = p293-320

#### `/CreateElectricalParts/Streetlight_001/subnet1/dissolve3` — `dissolve::2.0` [display, render]
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = p320-295

### Network `/CreateElectricalParts/Streetlight_001/subnet1/subnet2` (4 nodes, context Sop)


#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1` — `subnet`

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/fuse1` — `fuse`
- inputs: 0 ← `subnet1`

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p257-258-262-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-265-261-256 p254-256"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/edit2` — `edit` [display, render]
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 278-331 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.276320219039917 0 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1` (29 nodes, context Sop)


#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,1.4,-0.2 0,1.4,0.2 0,1.6,0.2 0,1.6,-0.2 " · `close` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=259)]: `group` = "2 3" · `grouptype` = "points" · `offset` = 0.15 · `filletshape` = "chamfer" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/transform3` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 2.6000001430511475 -0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.9015254974365234 1.3783931732177734 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0.3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "3.1483,1.5,0 3.1483,1.5,0.05 3.1483,1.49766,0.0851562 3.1483,1.49063,0.115625 3.1483,1.47891,0.141406 3.1483,1.4625,0.1625 3.1483,1.44141,0.178906 3.1483,1.41562,0.190625 3.1483,1.38516,0.197656 3.1483,1.35,0.2 3.1483,1.25679,0.2 3.1483,1.25679,0 " · `close` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `curve3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/revolve1` — `revolve`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 3.3000001907348633 1.5000001192092896 0 · `dir` = 0 1 0 · `polys` = "off" · `imperfect` = "off" · `type` = "openarc" · `angle` = 0 180 · `divs` = 22 · `order` = 4 · `cap` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/convert2` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `convert2`

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `merge1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "20 41 44 47 268-289" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.278393030166626 7.450580596923828e-9 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "20 41 44 47 268-289" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0 40" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "19 40" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/fuse2` — `fuse`
- inputs: 0 ← `blast3`

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = p1-3-7-8-9-6-12-11-10-2-60-5-14-15-16-13-19-18-17-4-0-39-59-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-40-20-1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/fuse3` — `fuse`
- inputs: 0 ← `polyextrude3`

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 18-19 37 238-260 277-303" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.2845165729522705 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = "0 18-19 37 238-260 277-303" · `dist` = -0.013627156615257263 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 289-292 · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 288-289 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.4794063568115234 1.2667580842971802 1.4901161193847656e-8 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 288-289 · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 278-297 · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2149)]: `group` = p257-254-309-259-260-264-307-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-263-257 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.03 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "306e2 307e2 308e2 309e2 310e2 311e2 312e2 313e2 314e2 315e2 316e2 317e2 318e2 319e2 320e2 321e2 322e2 323e2 324e2 325e2 326e2 327e2 328e2 329e2 330e2 331e2 332e2 333e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet1/subnet2/subnet1/fuse4` — `fuse` [display, render]
- inputs: 0 ← `polyextrude6`

### Network `/CreateElectricalParts/Streetlight_001/subnet2` (16 nodes, context Sop)


#### `/CreateElectricalParts/Streetlight_001/subnet2/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/CreateElectricalParts/Streetlight_001/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Streetlight_001/subnet2/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Streetlight_001/subnet2/edit4` — `edit`
- inputs: 0 ← `delete2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "points" · `t` = -0.0054857730865478516 0 0 · `s` = 1 1 1 · `p` = 3.478823661804199 1.2404173612594604 5.250730623629352e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=157)]: `divisions` = 2 · `srcgroup` = p42-41-55 · `dstgroup` = "p40-39 p53-40"

#### `/CreateElectricalParts/Streetlight_001/subnet2/blast3` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = 36 · `grouptype` = "points" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 37 · `grouptype` = "points" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2/edit5` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.469827175140381 1.2404173612594604 -0.024417154490947723 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet2/blast5` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = 23 · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "10 22" · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2/blast7` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = 10 · `negate` = "off"

#### `/CreateElectricalParts/Streetlight_001/subnet2/edit6` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 21 · `grouptype` = "points" · `t` = -0.0013289451599121094 0 0 · `s` = 1 1 1 · `p` = 3.4590024948120117 1.2404173612594604 7.748603820800781e-7 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet2/merge5` — `merge`
- inputs: 0 ← `polybridge1`; 1 ← `edit6`

#### `/CreateElectricalParts/Streetlight_001/subnet2/edit7` — `edit` [display, render]
- inputs: 0 ← `merge5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 56 · `grouptype` = "points" · `t` = 0.001764535903930664 0 0 · `s` = 1 1 1 · `p` = 3.4715733528137207 1.2404173612594604 1.4901161193847656e-8 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CreateElectricalParts/Streetlight_001/subnet3` (7 nodes, context Sop)


#### `/CreateElectricalParts/Streetlight_001/subnet3/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.4851059383816189 0.7451967663235146 0.3516762223508633 · `t` = 2.5917630195617676 1.321920394897461 0.1028950922191143 · `scale` = 0.09 · `divrate` = 4 4 4

#### `/CreateElectricalParts/Streetlight_001/subnet3/edit3` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p7-4 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5521788597106934 1.3410675525665283 0.1028950959444046 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Streetlight_001/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.038 · `filletshape` = "round" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet3/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet3/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = "p6-9-17-18-19-20-21-7-16-15-14-13-12-8-3-2-6 p10-5-1-0-11-27-28-29-30-31-4-26-25-24-23-22-10" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Streetlight_001/subnet3/switch_hr_lr_1` — `switch`
- inputs: 0 ← `polybevel3`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateElectricalParts/Streetlight_001/subnet3/copy1` — `copyxform` [display, render]
- inputs: 0 ← `switch_hr_lr_1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 -0.1 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

### Network `/CreateElectricalParts/ut_pole_strap_001` (19 nodes, context Sop)


#### `/CreateElectricalParts/ut_pole_strap_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.04 ƒ`ch("../../../strap_lngth")` 0.005 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateElectricalParts/ut_pole_strap_001/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=259)]: `group` = "p2-1 p3-0" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/ut_pole_strap_001/bev_edge` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateElectricalParts/ut_pole_strap_001/fuse1` — `fuse`
- inputs: 0 ← `bev_edge`

#### `/CreateElectricalParts/ut_pole_strap_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = bev_edge · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/ut_pole_strap_001/transform2` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX+ch("../box1/sizex")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/ut_pole_strap_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.015 · `height` = 0.01 · `cols` = 12

#### `/CreateElectricalParts/ut_pole_strap_001/transform1` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMAX(ch("../box1/sizez")*.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/CreateElectricalParts/ut_pole_strap_001/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/ut_pole_strap_001/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../../../strap_lngth")+(ch("../box1/sizex")*2)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/ut_pole_strap_001/delete1` — `delete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/ut_pole_strap_001/group1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateElectricalParts/ut_pole_strap_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=259)]: `group` = group1 · `grouptype` = 4 · `offset` = 0.007 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/ut_pole_strap_001/merge1` — `merge`
- inputs: 0 ← `transform2`; 1 ← `polybevel3`

#### `/CreateElectricalParts/ut_pole_strap_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/ut_pole_strap_001/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/ut_pole_strap_001/OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/ut_pole_strap_001/divide1` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/ut_pole_strap_001/transform3` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../box1/sizez")` 0 0 · `r` = ƒ`ch("../box1/sizex")` 0 0 · `s` = 1 1 1 · `scale` = 0.213

### Network `/CreateElectricalParts/HorizontalConnector_001` (99 nodes, context Sop)


#### `/CreateElectricalParts/HorizontalConnector_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.0352 · `height` = 0.093 · `cols` = 16

#### `/CreateElectricalParts/HorizontalConnector_001/delete1` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/HorizontalConnector_001/grouprange1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 2 · `selecttotal1` = 4

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.01 · `inset` = 0.01 · `divs` = 4 · `spinetype` = "curved" · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1.05 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `backmagnitude` = 1.1 · `frontstiffness` = 0.2135

#### `/CreateElectricalParts/HorizontalConnector_001/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.006 · `inset` = 0.009 · `divs` = 5 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `frontmagnitude` = 0.0001 · `backmagnitude` = 0.0001

#### `/CreateElectricalParts/HorizontalConnector_001/divide1` — `divide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/merge1` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `polybevel1`

#### `/CreateElectricalParts/HorizontalConnector_001/fuse1` — `fuse`
- inputs: 0 ← `merge1`

#### `/CreateElectricalParts/HorizontalConnector_001/transform1` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 1.0172706538146484e-5 -67.42 -1.033108929699345e-5 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 -0.02500000037252903 0 · `rad` = 1 1 · `radscale` = 0.0069 · `height` = 0.194 · `cols` = 24

#### `/CreateElectricalParts/HorizontalConnector_001/boolean1` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `tube2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/fuse2` — `fuse`
- inputs: 0 ← `polybevel3`

#### `/CreateElectricalParts/HorizontalConnector_001/divide2` — `divide`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/normal1` — `normal`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/null1` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/subnet1` — `subnet`
- inputs: 0 ← `tube2`

#### `/CreateElectricalParts/HorizontalConnector_001/boolean2` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `subnet1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,-0.4,0 0,-0.3,0 0,-0.2,0 0,-0.123632,0.0239173 0,-0.0731138,0.0434279 0,-0.027065,0.0444452 0,-0.0265343,0.0271101 0,-0.025473,-0.0252491 0,-0.0258268,-0.0424073 0,-0.0525371,-0.0443531 0,-0.0746482,-0.0383389 0,-0.159555,-0.00932906 0,-0.20024,-0.00985973 0,-0.300182,-0.0108753 " · `close` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "5 8" · `grouptype` = "points" · `t` = 0 -0.0012047309428453445 0 · `s` = 1 1 1.05486860476753 · `p` = 0 -0.026445899158716202 0.0010189507156610489 · `leadislandhint` = "" · `distmetric` = "surface" · `rad` = 0.1

#### `/CreateElectricalParts/HorizontalConnector_001/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/CreateElectricalParts/HorizontalConnector_001/refine1` — `refine`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.0002 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreateElectricalParts/HorizontalConnector_001/transform3` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.002 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/transform2` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.4193801060318947 0 · `r` = 0 90 180 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform2`

#### `/CreateElectricalParts/HorizontalConnector_001/polywire1` — `polywire`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=68)]: `radius` = 0.006 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateElectricalParts/HorizontalConnector_001/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/CreateElectricalParts/HorizontalConnector_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/HorizontalConnector_001/merge3` — `merge`
- inputs: 0 ← `polywire1`; 1 ← `uvunwrap1`

#### `/CreateElectricalParts/HorizontalConnector_001/divide3` — `divide`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/normal2` — `normal`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/null2` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "1,0,0 1.7,0,0 2.1,0.3,0 3,0.3,0 " · `close` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/pt_bev` — `groupcreate`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1-2 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `pt_bev`
- parms [defaults: consensus(n=259)]: `group` = pt_bev · `grouptype` = "points" · `offset` = 0.13 · `filletshape` = "chamfer" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.5 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=259)]: `group` = "0 23" · `grouptype` = "points" · `offset` = 0.158 · `filletshape` = "chamfer" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.06 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/transform4` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.01 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/tube3` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.1336 · `height` = 1 · `cols` = 12

#### `/CreateElectricalParts/HorizontalConnector_001/transform5` — `xform`
- inputs: 0 ← `tube3`
- parms [defaults: consensus(n=3618)]: `t` = 1.3000000715255737 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/fuse4` — `fuse`
- inputs: 0 ← `transform4`

#### `/CreateElectricalParts/HorizontalConnector_001/fuse5` — `fuse`
- inputs: 0 ← `transform5`

#### `/CreateElectricalParts/HorizontalConnector_001/boolean3` — `boolean::2.0`
- inputs: 0 ← `fuse4`; 1 ← `fuse5`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 1.100000023841858 0 0 · `divrate` = 4 4 4

#### `/CreateElectricalParts/HorizontalConnector_001/edit2` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1-2 5-6" · `grouptype` = "points" · `t` = 0.10000002384185791 0 0 · `s` = 1 1 0.8010582640345718 · `p` = 1.600000023841858 0.15000000596046448 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=259)]: `group` = "p0-4 p7-3" · `grouptype` = "edges" · `offset` = 0.198 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/transform7` — `xform`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=3618)]: `t` = -0.5978682637214661 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/boolean4` — `boolean::2.0`
- inputs: 0 ← `polybevel7`; 1 ← `transform7`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/fuse7` — `fuse`
- inputs: 0 ← `boolean4`

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel10` — `polybevel::2.0`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=259)]: `group` = abseams · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/group3` — `groupcreate`
- inputs: 0 ← `polybevel10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel11` — `polybevel::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=259)]: `group` = group3 · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/null3` — `null`
- inputs: 0 ← `polybevel11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/transform10` — `xform`
- inputs: 0 ← `null3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.30000001192092896 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/merge5` — `merge`
- inputs: 0 ← `null3`; 1 ← `transform10`

#### `/CreateElectricalParts/HorizontalConnector_001/knife2` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 1.6263 -1.3636602957944888e-8 0.0030467023607343435 · `dir` = 1 0 0

#### `/CreateElectricalParts/HorizontalConnector_001/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.415 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=2149)]: `group` = "0 1" · `dist` = 0 · `inset` = -0.028 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.044 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.067 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel8` — `polybevel::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.031 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/HorizontalConnector_001/transform6` — `xform`
- inputs: 0 ← `boolean3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/knife3` — `knife`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.948 0.17999990284442902 -1.2844875174351095e-14 · `dir` = 1 1.1920928955078125e-7 1.4272088421024912e-14

#### `/CreateElectricalParts/HorizontalConnector_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = 11 · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel12` — `polybevel::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=259)]: `group` = "p111-110 p108-109" · `grouptype` = "edges" · `offset` = 0.1 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel13` — `polybevel::2.0`
- inputs: 0 ← `polybevel12`
- parms [defaults: consensus(n=259)]: `group` = p1-0 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/fuse8` — `fuse`
- inputs: 0 ← `polybevel13`

#### `/CreateElectricalParts/HorizontalConnector_001/tube4` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "x" · `cap` = "on" · `t` = 2.1239125728607178 0 0.0008728933171369135 · `rad` = 1 1 · `radscale` = 0.6 · `height` = 1 · `cols` = 24

#### `/CreateElectricalParts/HorizontalConnector_001/group1` — `groupcreate`
- inputs: 0 ← `tube4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.8952133655548096 2.8999048471450806 2.050700545310974 · `t` = 3.0409661531448364 -0.056492507457733154 0.06744319200515747 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/HorizontalConnector_001/transform11` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `group` = group1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/knife1` — `knife`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.200000047683716 1 0 · `dir` = 1 0 0

#### `/CreateElectricalParts/HorizontalConnector_001/group2` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.5699789524078369 2.8999048471450806 2.050700545310974 · `t` = 2.215010404586792 0 0.06744319200515747 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/HorizontalConnector_001/transform12` — `xform`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3618)]: `group` = group2 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.88 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/polybevel9` — `polybevel::2.0`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=259)]: `group` = "p41-40-39-38-37-36-35-34-33-32-31-30-29-28-27-26-25-24-47-46-45-44-43-42-41 p64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69-68-67-66-65-64 p14-15-16-17-18-19-20-21-22-23-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14" · `grouptype` = "edges" · `offset` = 0.12 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_001/merge4` — `merge`
- inputs: 0 ← `knife2`; 1 ← `groupdelete1`; 2 ← `fuse8`; 3 ← `polybevel9`

#### `/CreateElectricalParts/HorizontalConnector_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/HorizontalConnector_001/metal` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/HorizontalConnector_001/fuse6` — `fuse`
- inputs: 0 ← `metal`

#### `/CreateElectricalParts/HorizontalConnector_001/divide4` — `divide`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `divide4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/HorizontalConnector_001/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../porclain_ins_001/OUT

#### `/CreateElectricalParts/HorizontalConnector_001/transform13` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 2.722738742828369 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/merge6` — `merge`
- inputs: 0 ← `normal3`; 1 ← `transform13`

#### `/CreateElectricalParts/HorizontalConnector_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateElectricalParts/HorizontalConnector_001/switch1` — `switch`
- inputs: 0 ← `merge6`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../uv_layout_on")`

#### `/CreateElectricalParts/HorizontalConnector_001/transform14` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/transform15` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updateaffectednmls` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/transform16` — `xform`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.03521378431469202 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 0.3 · `updateaffectednmls` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/OUT` — `null`
- inputs: 0 ← `transform16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/HorizontalConnector_001/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CreateElectricalParts/HorizontalConnector_001/subnet1` (2 nodes, context Sop)


#### `/CreateElectricalParts/HorizontalConnector_001/subnet1/transform2` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.04478359967470169 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_001/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `transform2`; 1 ← `(0)`

### Network `/CreateElectricalParts/porclain_ins_001` (39 nodes, context Sop)


#### `/CreateElectricalParts/porclain_ins_001/curve4` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "3,0,0 3,0.3,0 3,0.6,0 3.2,0.9,0 3.4,1.1,0 3.7,1.2,0 3.9,1.2,0 4,1.2,0 4,1.1,0 4,1.1,0 4,1.1,0 " · `close` = "off"

#### `/CreateElectricalParts/porclain_ins_001/resample2` — `resample`
- inputs: 0 ← `curve4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/CreateElectricalParts/porclain_ins_001/refine2` — `refine`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreateElectricalParts/porclain_ins_001/curve5` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "4,1.1,0 4,0.9,0 4,0.7,0 4,0.5,0 4,0.3,0 4,0.1,0 4,0,0 " · `close` = "off" · `order` = 2

#### `/CreateElectricalParts/porclain_ins_001/convert2` — `convert`
- inputs: 0 ← `curve5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateElectricalParts/porclain_ins_001/resample4` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 8

#### `/CreateElectricalParts/porclain_ins_001/merge6` — `merge`
- inputs: 0 ← `refine2`; 1 ← `resample4`

#### `/CreateElectricalParts/porclain_ins_001/convert3` — `convert`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateElectricalParts/porclain_ins_001/join1` — `join`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateElectricalParts/porclain_ins_001/revolve1` — `revolve`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 1 0 0 · `polys` = "on" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/CreateElectricalParts/porclain_ins_001/convert1` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/CreateElectricalParts/porclain_ins_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "660-689 720-749 780-809" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/CreateElectricalParts/porclain_ins_001/fuse8` — `fuse`
- inputs: 0 ← `polyextrude9`

#### `/CreateElectricalParts/porclain_ins_001/polybevel12` — `polybevel::2.0`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=259)]: `group` = extrudeBackSeam · `grouptype` = 4 · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/porclain_ins_001/blast1` — `blast`
- inputs: 0 ← `polybevel12`
- parms [defaults: consensus(n=1024)]: `group` = 0-29 · `negate` = "off"

#### `/CreateElectricalParts/porclain_ins_001/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 600-629 · `negate` = "off"

#### `/CreateElectricalParts/porclain_ins_001/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = p829-828-827-826-825-824-823-822-821-820-819-818-817-816-815-814-813-812-811-810-839-838-837-836-835-834-833-832-831-830-829 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/porclain_ins_001/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = p17-18-19-20-21-22-23-24-25-26-27-28-29-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/porclain_ins_001/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=160)]: `group` = p607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-600-601-602-603-604-605-606-607

#### `/CreateElectricalParts/porclain_ins_001/reverse1` — `reverse`
- inputs: 0 ← `dissolve1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricalParts/porclain_ins_001/group1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p571-570-599-598-597-596-595-594-593-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-571 p421-420-449-448-447-446-445-444-443-442-441-440-439-438-437-436-435-434-433-432-431-430-429-428-427-426-425-424-423-422-421 p1383-27-57-87-117-147-177-207-237-267-297-327-357-387-417-447-477-507-537-567-597-1024-627-1017-864-865-1084-657-1077-1144-687-1137-924-925-1204-717-1197-1264-747-1257-984-985-1324-777-1317-807-1377 p28-29-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28 p1398-12-42-72-102-132-162-192-222-252-282-312-342-372-402-432-462-492-522-552-582-1039-612-1002-834-835-1099-642-1062-1159-672-1122-894-895-1219-702-1182-1279-732-1242-954-955-1339-762-1302-792-1362 p1047-1046-1045-1044-1043-1042-1041-1040-1039-1038-1037-1036-1035-1034-1033-1032-1031-1030-1029-1028-1027-1026-1025-1024-1023-1022-1021-1020-1049-1048-1047 p818-820-822-824-826-828-830-832-834-836-838-840-842-844-846-848-850-852-854-856-858-860-862-864-866-868-810-811-814-816-818 p878-880-882-884-886-888-890-892-894-896-898-900-902-904-906-908-910-912-914-916-918-920-922-924-926-928-870-871-874-876-878 p821-819-817-815-812-813-869-867-865-863-861-859-857-855-853-851-849-847-845-843-841-839-837-835-833-831-829-827-825-823-821 p881-879-877-875-872-873-929-927-925-923-921-919-917-915-913-911-909-907-905-903-901-899-897-895-893-891-889-887-885-883-881 p940-942-944-946-948-950-952-954-956-958-960-962-964-966-968-970-972-974-976-978-980-982-984-986-988-930-931-934-936-938-940 p967-965-963-961-959-957-955-953-951-949-947-945-943-941-939-937-935-932-933-989-987-985-983-981-979-977-975-973-971-969-967 p1308-1307-1306-1305-1304-1303-1302-1301-1300-1299-1298-1297-1296-1295-1294-1293-1292-1291-1290-1319-1318-1317-1316-1315-1314-1313-1312-1311-1310-1309-1308 p798-797-796-795-794-793-792-791-790-789-788-787-786-785-784-783-782-781-780-809-808-807-806-805-804-803-802-801-800-799-798" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/porclain_ins_001/transform13` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `t` = -0.2765166759490967 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/porclain_ins_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = group1 · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateElectricalParts/porclain_ins_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateElectricalParts/porclain_ins_001/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/porclain_ins_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/CreateElectricalParts/porclain_ins_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`

#### `/CreateElectricalParts/porclain_ins_001/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribdelete1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CreateElectricalParts/porclain_ins_001/porclain_ins` — `groupcreate`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/porclain_ins_001/transform1` — `xform`
- inputs: 0 ← `porclain_ins`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/porclain_ins_001/blast3` — `blast`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1024)]: `group` = "1292-1296 1307-1311" · `negate` = "on"

#### `/CreateElectricalParts/porclain_ins_001/transform2` — `xform`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/porclain_ins_001/fuse1` — `fuse`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/CreateElectricalParts/porclain_ins_001/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateElectricalParts/porclain_ins_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/porclain_ins_001/wire_pt` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/porclain_ins_001/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `wire_pt`

#### `/CreateElectricalParts/porclain_ins_001/OUT` — `null` [display, render]
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/porclain_ins_001/WIRE_PT_OUT` — `null`
- inputs: 0 ← `wire_pt`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateElectricalParts/HorizontalConnector_002` (35 nodes, context Sop)


#### `/CreateElectricalParts/HorizontalConnector_002/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.0352 · `height` = 0.093 · `cols` = 16

#### `/CreateElectricalParts/HorizontalConnector_002/delete1` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/HorizontalConnector_002/grouprange1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 2 · `selecttotal1` = 4

#### `/CreateElectricalParts/HorizontalConnector_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.01 · `inset` = 0.01 · `divs` = 4 · `spinetype` = "curved" · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1.05 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `backmagnitude` = 1.1 · `frontstiffness` = 0.2135

#### `/CreateElectricalParts/HorizontalConnector_002/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/HorizontalConnector_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.006 · `inset` = 0.009 · `divs` = 5 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `frontmagnitude` = 0.0001 · `backmagnitude` = 0.0001

#### `/CreateElectricalParts/HorizontalConnector_002/divide1` — `divide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/HorizontalConnector_002/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_002/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/HorizontalConnector_002/merge1` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `polybevel1`

#### `/CreateElectricalParts/HorizontalConnector_002/fuse1` — `fuse`
- inputs: 0 ← `merge1`

#### `/CreateElectricalParts/HorizontalConnector_002/transform1` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 1.0172706538146484e-5 -67.42 -1.033108929699345e-5 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_002/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 -0.02500000037252903 0 · `rad` = 1 1 · `radscale` = 0.0069 · `height` = 0.194 · `cols` = 24

#### `/CreateElectricalParts/HorizontalConnector_002/subnet1` — `subnet`
- inputs: 0 ← `tube2`

#### `/CreateElectricalParts/HorizontalConnector_002/boolean2` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `subnet1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/CreateElectricalParts/HorizontalConnector_002/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/HorizontalConnector_002/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,-0.4,0 0,-0.3,0 0,-0.2,0 0,-0.123632,0.0239173 0,-0.0731138,0.0434279 0,-0.027065,0.0444452 0,-0.0265343,0.0271101 0,-0.025473,-0.0252491 0,-0.0258268,-0.0424073 0,-0.0525371,-0.0443531 0,-0.0746482,-0.0383389 0,-0.159555,-0.00932906 0,-0.20024,-0.00985973 0,-0.300182,-0.0108753 " · `close` = "off"

#### `/CreateElectricalParts/HorizontalConnector_002/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "5 8" · `grouptype` = "points" · `t` = 0 -0.0012047309428453445 0 · `s` = 1 1 1.05486860476753 · `p` = 0 -0.026445899158716202 0.0010189507156610489 · `leadislandhint` = "" · `distmetric` = "surface" · `rad` = 0.1

#### `/CreateElectricalParts/HorizontalConnector_002/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/CreateElectricalParts/HorizontalConnector_002/refine1` — `refine`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.0002 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreateElectricalParts/HorizontalConnector_002/transform3` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.002 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_002/transform2` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.4193801060318947 0 · `r` = 0 90 180 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateElectricalParts/HorizontalConnector_002/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform2`

#### `/CreateElectricalParts/HorizontalConnector_002/polywire1` — `polywire`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=68)]: `radius` = 0.006 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateElectricalParts/HorizontalConnector_002/metal_wire` — `groupcreate`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/HorizontalConnector_002/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/CreateElectricalParts/HorizontalConnector_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/HorizontalConnector_002/porclain` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/HorizontalConnector_002/merge3` — `merge`
- inputs: 0 ← `metal_wire`; 1 ← `porclain`

#### `/CreateElectricalParts/HorizontalConnector_002/divide3` — `divide`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/HorizontalConnector_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/HorizontalConnector_002/normal2` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/CreateElectricalParts/HorizontalConnector_002/transform4` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_002/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_002/OUT` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateElectricalParts/HorizontalConnector_002/subnet1` (2 nodes, context Sop)


#### `/CreateElectricalParts/HorizontalConnector_002/subnet1/transform2` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.04478359967470169 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/HorizontalConnector_002/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `transform2`; 1 ← `(0)`

### Network `/CreateElectricalParts/Transformer_001` (27 nodes, context Sop)

- dots: __dot1 ← polyextrude10 0 1; __dot2 ← polyextrude6 0 1

#### `/CreateElectricalParts/Transformer_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.274 · `height` = 1.5 · `cols` = 40

#### `/CreateElectricalParts/Transformer_001/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Transformer_001/delete7` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Transformer_001/delete3` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Transformer_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateElectricalParts/Transformer_001/delete5` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Transformer_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/CreateElectricalParts/Transformer_001/fuse5` — `fuse`
- inputs: 0 ← `polyextrude8`

#### `/CreateElectricalParts/Transformer_001/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Transformer_001/delete4` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Transformer_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on"

#### `/CreateElectricalParts/Transformer_001/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `polybevel7`; 2 ← `polyextrude7`

#### `/CreateElectricalParts/Transformer_001/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Transformer_001/merge5` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `polybevel6`

#### `/CreateElectricalParts/Transformer_001/transform2` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = -0.022203445434570313 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateElectricalParts/Transformer_001/divide2` — `divide`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/Transformer_001/seams1` — `groupcreate`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateElectricalParts/Transformer_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `seams1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateElectricalParts/Transformer_001/normal3` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/Transformer_001/delete6` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricalParts/Transformer_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Transformer_001/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Transformer_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/Transformer_001/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricalParts/Transformer_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Transformer_001

#### `/CreateElectricalParts/Transformer_001/Transformer_001` — `groupcreate`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricalParts/Transformer_001/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateElectricalParts/Bracket_002` (45 nodes, context Sop)


#### `/CreateElectricalParts/Bracket_002/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.03867848217487335 0.9990644454956055 0.07680421695113182 · `t` = 0.23066075146198273 9.299532413482666 0.0005114581435918808 · `divrate` = 4 4 4

#### `/CreateElectricalParts/Bracket_002/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.4500000327825546 0.1355428695678711 0.10000000149011612 · `t` = 0.42500001937150955 9.625 0 · `divrate` = 4 4 4

#### `/CreateElectricalParts/Bracket_002/edit1` — `edit`
- inputs: 0 ← `box2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.4000000059604645 9.755271911621094 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateElectricalParts/Bracket_002/blast1` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 5 · `negate` = "on"

#### `/CreateElectricalParts/Bracket_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.15 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_002/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.902115 · `pathtype` = "quadcut"

#### `/CreateElectricalParts/Bracket_002/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 8e2:0.111391 · `pathtype` = "quadcut"

#### `/CreateElectricalParts/Bracket_002/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 13e1:0.733423 · `pathtype` = "quadcut"

#### `/CreateElectricalParts/Bracket_002/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.25 9.680272102355957 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/CreateElectricalParts/Bracket_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "11 20" · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricalParts/Bracket_002/box3` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.1499999314546585 0.10000038146972656 0.05000000074505806 · `t` = 0.675000011920929 9.749999523162842 0 · `divrate` = 4 4 4

#### `/CreateElectricalParts/Bracket_002/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `box3`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.165419 · `pathtype` = "quadcut"

#### `/CreateElectricalParts/Bracket_002/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e0:0.826328 · `pathtype` = "quadcut"

#### `/CreateElectricalParts/Bracket_002/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e1:0.046062 · `pathtype` = "quadcut"

#### `/CreateElectricalParts/Bracket_002/blast2` — `blast`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=1024)]: `group` = "2 13 21" · `negate` = "off"

#### `/CreateElectricalParts/Bracket_002/polybridge1` — `polybridge`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p8-16-23-12 · `dstgroup` = "p19-9 p20-19 p13-20"

#### `/CreateElectricalParts/Bracket_002/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=259)]: `group` = "p3-7 p4-0" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/Bracket_002/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=259)]: `group` = "p6-22-26-34-7-35-27-15-11-28-36-4-37-29-17-5-8-16-23-12-6 p2-21-25-33-3-32-24-14-10-31-39-0-38-30-18-1-9-19-20-13-2 p6-2 p13-12 p8-9 p1-5" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/Bracket_002/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/CreateElectricalParts/Bracket_002/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0.699999988079071 9.75 0 · `rad` = 1 1 · `radscale` = 0.027 · `height` = 1 · `cols` = 20

#### `/CreateElectricalParts/Bracket_002/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `tube2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "on" · `usebbseamedges` = "on" · `useabseamedges` = "on"

#### `/CreateElectricalParts/Bracket_002/fuse4` — `fuse`
- inputs: 0 ← `boolean1`

#### `/CreateElectricalParts/Bracket_002/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = abseams · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Bracket_002/divide1` — `divide`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateElectricalParts/Bracket_002/switch_HR` — `switch`
- inputs: 0 ← `polybridge1`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateElectricalParts/Bracket_002/null1` — `null`
- inputs: 0 ← `switch_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateElectricalParts/Bracket_002/blast3` — `blast`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=1024)]: `group` = "3 12 20" · `negate` = "off"

#### `/CreateElectricalParts/Bracket_002/polybridge2` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p16-8 p23-16 p12-23" · `dstgroup` = p9-19-20-13

#### `/CreateElectricalParts/Bracket_002/reverse1` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricalParts/Bracket_002/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=259)]: `group` = "p2-9 p1-8" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "off"

#### `/CreateElectricalParts/Bracket_002/fuse1` — `fuse`
- inputs: 0 ← `polybevel1`

#### `/CreateElectricalParts/Bracket_002/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "p32-14-21-20-0-1-25-24-12-29 p28-33-47-45-44-46-32 p29-39-37-36-38-28 p2-15-5-4-13-3-2 p16-30-41-40-42-43-31-34-49-48-50-51-35-18-22-23-10-8-26-27-24 p26-25 p21-22 p23-20 p17-6-7-19-15 p5-0 p10-11-9-17" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateElectricalParts/Bracket_002/fuse2` — `fuse`
- inputs: 0 ← `polybevel2`

#### `/CreateElectricalParts/Bracket_002/switch1` — `switch`
- inputs: 0 ← `reverse1`; 1 ← `fuse2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateElectricalParts/Bracket_002/merge3` — `merge`
- inputs: 0 ← `null1`; 1 ← `polybridge2`; 2 ← `switch1`

#### `/CreateElectricalParts/Bracket_002/mirror1` — `mirror`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 9.35 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateElectricalParts/Bracket_002/normal1` — `normal`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateElectricalParts/Bracket_002/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = -0.01609077677130699 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricalParts/Bracket_002/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 1.8539325594902039

#### `/CreateElectricalParts/Bracket_002/groupdelete2` — `groupdelete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricalParts/Bracket_002/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/Bracket_002

#### `/CreateElectricalParts/Bracket_002/transform2` — `xform`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateElectricalParts/Bracket_002/color1` — `color`
- inputs: 0 ← `transform2`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricalParts/Bracket_002/OUT` — `null` [display, render]
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessConnectors` (20 nodes, context Sop)


#### `/ProcessConnectors/object_merge2` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/VerticalConnector_001/OUT

#### `/ProcessConnectors/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateHorizonralWood/OUT_front_pts

#### `/ProcessConnectors/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PARTS_IN

#### `/ProcessConnectors/add1` — `add`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/ProcessConnectors/foreach_begin1` — `block_begin`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessConnectors/copytopoints1` — `copytopoints`
- inputs: 0 ← `object_merge4`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=54)]: `targetgroup` = "" · `setpt` = "*,^v,^Alpha ^N"

#### `/ProcessConnectors/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/VerticalConnector_002/OUT

#### `/ProcessConnectors/ZoneNames_Connector002` — `name`
- inputs: 0 ← `object_merge3`
- comment: Material zones; "/" becomes "_" at the tool output
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 5 · `group1` = wire_conn_main_wire · `name1` = VertConnector_002/Wire · `group2` = wire_conn_metal_cap · `name2` = VertConnector_002/MetalCap · `group3` = wire_conn_metal_post · `name3` = VertConnector_002/MetalPost · `group4` = wire_conn_porclain · `name4` = VertConnector_002/Porclain · `group5` = wire_conn_rubber · `name5` = VertConnector_002/Rubber

#### `/ProcessConnectors/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/HorizontalConnector_001/OUT

#### `/ProcessConnectors/ZoneNames_Connector003` — `name`
- inputs: 0 ← `object_merge1`
- comment: Material zones; "/" becomes "_" at the tool output
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 2 · `group1` = "" · `name1` = VertConnector_003/Metal · `group2` = porclain_ins · `name2` = VertConnector_003/Porclain

#### `/ProcessConnectors/switch2` — `switch`
- inputs: 0 ← `object_merge2`; 1 ← `ZoneNames_Connector002`; 2 ← `ZoneNames_Connector003`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../HorizConnectorType")`

#### `/ProcessConnectors/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/ProcessConnectors/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessConnectors/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessConnectors/CreateAttatchPoints` — `subnet`
- inputs: 0 ← `foreach_end1`

#### `/ProcessConnectors/merge3` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `CreateAttatchPoints`

#### `/ProcessConnectors/switchAddAttatchPoints` — `switch`
- inputs: 0 ← `foreach_end1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddAttatchPoints")`

#### `/ProcessConnectors/output0` — `output`
- inputs: 0 ← `switchAddAttatchPoints`
- parms: `outputidx` = 0

#### `/ProcessConnectors/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessConnectors/PARTS_IN` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessConnectors/CreateAttatchPoints` (9 nodes, context Sop)


#### `/ProcessConnectors/CreateAttatchPoints/add2` — `add` [template]
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

#### `/ProcessConnectors/CreateAttatchPoints/delete2` — `delete` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = wire_pt · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessConnectors/CreateAttatchPoints/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessConnectors/CreateAttatchPoints/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `add2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant · `applyattribs1` = "*,^v,^Alpha,^N,^up,^pscale,^scale,^orient,^rot,^pivot,^trans,^transform N"

#### `/ProcessConnectors/CreateAttatchPoints/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/ProcessConnectors/CreateAttatchPoints/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints2`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessConnectors/CreateAttatchPoints/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessConnectors/CreateAttatchPoints/partitionPts` — `partition`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=51)]: `entity` = "point" · `rule` = curvePoint_`@id

#### `/ProcessConnectors/CreateAttatchPoints/output0` — `output`
- inputs: 0 ← `partitionPts`
- parms: `outputidx` = 0

### Network `/wood_clean_up` (8 nodes, context Sop)


#### `/wood_clean_up/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_POLE_OUT

#### `/wood_clean_up/MAIN_POLE_OUT` — `null`
- inputs: 0 ← `object_merge5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/wood_clean_up/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../H_BARS_OUT

#### `/wood_clean_up/H_BARS_OUT` — `null`
- inputs: 0 ← `object_merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/wood_clean_up/merge3` — `merge`
- inputs: 0 ← `MAIN_POLE_OUT`; 1 ← `H_BARS_OUT`

#### `/wood_clean_up/color1` — `color`
- inputs: 0 ← `merge3`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/wood_clean_up/switch3` — `switch`
- inputs: 0 ← `merge3`; 1 ← `color1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/wood_clean_up/OUT` — `null` [display, render]
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts_01_clean_up` (10 nodes, context Sop)


#### `/parts_01_clean_up/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../DETAILS_OUT

#### `/parts_01_clean_up/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../HAND_HOLDS_OUT

#### `/parts_01_clean_up/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PARTS_OUT

#### `/parts_01_clean_up/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/Streetlight_001/OUT

#### `/parts_01_clean_up/transform2` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0.22725406289100647 6.987626075744629 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts_01_clean_up/transform1` — `xform` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts_01_clean_up/merge1` — `merge`
- inputs: 0 ← `object_merge7`; 1 ← `object_merge8`; 2 ← `object_merge11`; 3 ← `transform1`

#### `/parts_01_clean_up/uv_clean_up` — `subnet`
- inputs: 0 ← `merge1`

#### `/parts_01_clean_up/OUT` — `null`
- inputs: 0 ← `uv_clean_up`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/parts_01_clean_up/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts_01_clean_up/uv_clean_up` (6 nodes, context Sop)


#### `/parts_01_clean_up/uv_clean_up/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/parts_01_clean_up/uv_clean_up/switch1` — `switch`
- inputs: 0 ← `(0)`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../uv_layout_on")`

#### `/parts_01_clean_up/uv_clean_up/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 0.99 0.99 0.99 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/parts_01_clean_up/uv_clean_up/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/parts_01_clean_up/uv_clean_up/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvtransform1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/parts_01_clean_up/uv_clean_up/OUT` — `null` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts_02_clean_up` (6 nodes, context Sop)


#### `/parts_02_clean_up/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../TOP_BAR_CONNECTIONS_OUT

#### `/parts_02_clean_up/color1` — `color`
- inputs: 0 ← `object_merge9`
- parms: `group` = metal · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/parts_02_clean_up/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = porclain_ins · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/parts_02_clean_up/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=301)]: `t` = 1 -1 0 · `s` = 1 1 1

#### `/parts_02_clean_up/uvtransform2` — `uvtransform::2.0` [display, render]
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 0.99 0.99 0.99 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/parts_02_clean_up/OUT` — `null`
- inputs: 0 ← `uvtransform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/transformer_clean_up` (14 nodes, context Sop)


#### `/transformer_clean_up/object_merge10` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../TRANSFORMER_OUT

#### `/transformer_clean_up/transform1` — `xform`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=3618)]: `t` = -0.02 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$CEY` ƒ`$CEZ`

#### `/transformer_clean_up/copy1` — `copyxform`
- inputs: 0 ← `transform1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/transformer_clean_up/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/transformer_clean_up/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 0.99 0.99 0.99 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transformer_clean_up/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = 1 1 1

#### `/transformer_clean_up/switch2` — `switch`
- inputs: 0 ← `copy1`; 1 ← `uvtransform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/transformer_clean_up/switch1` — `switch`
- inputs: 0 ← `transform1`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/transformer_clean_up/transform3` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transformer_clean_up/color8` — `color`
- inputs: 0 ← `transform3`
- parms: `group` = "util_pole_bracket util_pole_strap" · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/transformer_clean_up/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = util_pole_transformer_001 · `color` = 1 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/transformer_clean_up/switch8` — `switch`
- inputs: 0 ← `transform3`; 1 ← `color9`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../wood_clean_up/switch3/input")`

#### `/transformer_clean_up/output0` — `output`
- inputs: 0 ← `switch8`
- parms: `outputidx` = 0

#### `/transformer_clean_up/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Assembley` (44 nodes, context Sop)


#### `/Assembley/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../WOOD_OUT

#### `/Assembley/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../TRANSFORMER_cu_OUT

#### `/Assembley/merge5` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge6`

#### `/Assembley/switch17` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_transformer1")`

#### `/Assembley/switch18` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddLightScript")`

#### `/Assembley/switch19` — `switch`
- inputs: 0 ← `switch17`; 1 ← `switch18`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WorkMode")`

#### `/Assembley/null5` — `null`
- inputs: 0 ← `switch19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembley/AllPartsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PARTS_01_OUT

#### `/Assembley/delete9` — `delete`
- inputs: 0 ← `AllPartsIn1`
- parms [defaults: consensus(n=3347)]: `group` = @name=UtilityPole/StrapMetal · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Assembley/merge7` — `merge`
- inputs: 0 ← `null5`; 1 ← `delete9`

#### `/Assembley/switch7` — `switch`
- inputs: 0 ← `null5`; 1 ← `merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_cross_bolts")`

#### `/Assembley/null2` — `null`
- inputs: 0 ← `switch7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembley/AllPartsIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PARTS_01_OUT

#### `/Assembley/delete11` — `delete`
- inputs: 0 ← `AllPartsIn2`
- parms [defaults: consensus(n=3347)]: `group` = @name=StreetLight* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Assembley/transform4` — `xform`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`ch("../../rot_light")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/Assembley/merge11` — `merge`
- inputs: 0 ← `null2`; 1 ← `transform4`

#### `/Assembley/switch4` — `switch`
- inputs: 0 ← `null2`; 1 ← `merge11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddLightToggle")`

#### `/Assembley/switch10` — `switch`
- inputs: 0 ← `null2`; 1 ← `merge11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddLightScript")`

#### `/Assembley/switch13` — `switch`
- inputs: 0 ← `switch4`; 1 ← `switch10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WorkMode")`

#### `/Assembley/null1` — `null`
- inputs: 0 ← `switch13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembley/AllPartsIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PARTS_01_OUT

#### `/Assembley/delete12` — `delete`
- inputs: 0 ← `AllPartsIn3`
- parms [defaults: consensus(n=3347)]: `group` = "@name=UtilityPole/Bracket_001 @name=UtilityPole/Porclain_001" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Assembley/transform3` — `xform`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`ch("../../rot_porclain")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/Assembley/merge8` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform3`

#### `/Assembley/switch8` — `switch`
- inputs: 0 ← `null1`; 1 ← `merge8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddCrossPorclianToggle")`

#### `/Assembley/switch12` — `switch`
- inputs: 0 ← `null1`; 1 ← `merge8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddCrossPorclianScript")`

#### `/Assembley/switch11` — `switch`
- inputs: 0 ← `switch8`; 1 ← `switch12`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WorkMode")`

#### `/Assembley/null4` — `null`
- inputs: 0 ← `switch11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembley/AllPartsIn4` — `object_merge` [display, render, template]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PARTS_01_OUT

#### `/Assembley/delete13` — `delete`
- inputs: 0 ← `AllPartsIn4`
- parms [defaults: consensus(n=3347)]: `group` = @name=UtilityPole/HandHolds · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Assembley/transform5` — `xform`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`ch("../../rot_handholds")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/Assembley/merge12` — `merge`
- inputs: 0 ← `null4`; 1 ← `transform5`

#### `/Assembley/switch15` — `switch`
- inputs: 0 ← `null4`; 1 ← `merge12`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddHandHoldsToggle")`

#### `/Assembley/switch16` — `switch`
- inputs: 0 ← `null4`; 1 ← `merge12`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddHandHoldsScript")`

#### `/Assembley/switch14` — `switch`
- inputs: 0 ← `switch15`; 1 ← `switch16`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WorkMode")`

#### `/Assembley/null3` — `null`
- inputs: 0 ← `switch14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembley/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PARTS_02_OUT

#### `/Assembley/merge1` — `merge`
- inputs: 0 ← `null3`; 1 ← `object_merge5`

#### `/Assembley/switch9` — `switch`
- inputs: 0 ← `null3`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_h_bar_details")`

#### `/Assembley/grouprename1` — `grouprename`
- inputs: 0 ← `switch9`
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = wire_pt · `newname1` = curvePoint · `conflict1` = "warn"

#### `/Assembley/attribdelete1` — `attribdelete`
- inputs: 0 ← `grouprename1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Assembley/OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembley/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/Assembley/switchAddTransformer` — `switch`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_transformer1")`

### Network `/create_nurbs_pole` (8 nodes, context Sop)


#### `/create_nurbs_pole/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "nurbs" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 0.15 0.25 · `radscale` = 1 · `height` = ƒ`ch("../../main_height")` · `cols` = 12

#### `/create_nurbs_pole/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "nurbs" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 0.15 0.25 · `radscale` = 1 · `height` = ƒ`ch("../../main_height")` · `cols` = 4 · `orderu` = 2

#### `/create_nurbs_pole/transform2` — `xform`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 45 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_nurbs_pole/switch1` — `switch`
- inputs: 0 ← `tube1`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

#### `/create_nurbs_pole/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_nurbs_pole/uvtexture1` — `texture`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/create_nurbs_pole/OUT` — `null`
- inputs: 0 ← `uvtexture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_nurbs_pole/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/MainPole` (34 nodes, context Sop)


#### `/MainPole/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../NURBS_POLE_OUT

#### `/MainPole/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/MainPole/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 -1 1

#### `/MainPole/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$YMIN` 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1 · `p` = 0 ƒ`$YMIN` 0

#### `/MainPole/switch1` — `switch`
- inputs: 0 ← `uvtransform2`; 1 ← `uvtransform3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/MainPole/convert1` — `convert`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/MainPole/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX+.5` ƒ`-$YMIN` 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0

#### `/MainPole/convert2` — `convert`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/MainPole/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX+.5` ƒ`-$YMIN` 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0

#### `/MainPole/switch5` — `switch`
- inputs: 0 ← `uvtransform4`; 1 ← `uvtransform5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

#### `/MainPole/fuse1` — `fuse`
- inputs: 0 ← `switch5`

#### `/MainPole/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/MainPole/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MainPole/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MainPole/merge1` — `merge`
- inputs: 0 ← `fuse1`; 1 ← `delete2`

#### `/MainPole/fuse2` — `fuse`
- inputs: 0 ← `merge1`

#### `/MainPole/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = patch · `grouptype` = 4 · `offset` = ƒ`ch("../../top_bevel_amount")` · `filletshape` = "round" · `divisions` = 9 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/MainPole/delete3` — `delete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3347)]: `group` = "patch bevelprims" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MainPole/divide1` — `divide`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 100 3 100 · `removesh` = "off"

#### `/MainPole/fuse3` — `fuse`
- inputs: 0 ← `divide1`

#### `/MainPole/switch2` — `switch`
- inputs: 0 ← `delete3`; 1 ← `fuse3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/MainPole/delete4` — `delete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3347)]: `group` = "patch bevelprims" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MainPole/delete5` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MainPole/merge2` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete5`

#### `/MainPole/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/MainPole/merge3` — `merge`
- inputs: 0 ← `switch2`; 1 ← `uvunwrap1`

#### `/MainPole/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/MainPole/normal2` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/MainPole/normal3` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

#### `/MainPole/switch6` — `switch`
- inputs: 0 ← `normal2`; 1 ← `normal3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../main_shape")`

#### `/MainPole/divide2` — `divide`
- inputs: 0 ← `switch6`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/MainPole/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UtilityPole/MainPoleWood

#### `/MainPole/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `color` = ƒ`ch("../../MainPoleColorr")` ƒ`ch("../../MainPoleColorg")` ƒ`ch("../../MainPoleColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/MainPole/OUT` — `null` [display, render]
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/assemb_transformer` (11 nodes, context Sop)


#### `/assemb_transformer/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/Bracket_002/OUT

#### `/assemb_transformer/transform1` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0.4587037265300751 9.350260853767395 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemb_transformer/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/Transformer_001/OUT

#### `/assemb_transformer/transform5` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 1.0256968438625336 9.261025428771973 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemb_transformer/merge4` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform5`

#### `/assemb_transformer/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/assemb_transformer/switch3` — `switch`
- inputs: 0 ← `merge4`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/assemb_transformer/transform4` — `xform`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../transformer_adj")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$CEY` ƒ`$CEZ`

#### `/assemb_transformer/OUT` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemb_transformer/uvtransform1` — `uvtransform::2.0`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/assemb_transformer/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/attach_parts` (8 nodes, context Sop)


#### `/attach_parts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/Bracket_001

#### `/attach_parts/transform1` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 8.5 0.17499999701976776 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attach_parts/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateElectricalParts/ut_pole_connect_001/OUT

#### `/attach_parts/transform2` — `xform`
- inputs: 0 ← `object_merge11`
- parms [defaults: consensus(n=3618)]: `t` = 0 8.31256103515625 0.6450580954551697 · `r` = -77.13637581812915 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attach_parts/merge3` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/attach_parts/transform3` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 22 0 · `s` = 1 1 1 · `scale` = 1

#### `/attach_parts/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/attach_parts/OUT` — `null` [display, render]
- inputs: 0 ← `uvlayout1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full

### `/seperate_curvePoints_to_two_sides` · `snippet` (attribwrangle)
```c
string curvePointSide(vector pos)
{
    if(pos.z<0)
    {
        return "A";
    }else{
        return "B";
    }
}

string name = curvePointSide(@P);
setpointgroup(0, name, @ptnum, 1, "set");
```

### `/CreateHandHolds/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateHandHolds/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_Hand_Holds_Color"));
v@Cd=vector(chramp('Hand_Holds_Color', r));
```

### `/CreateDetails/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateDetails/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_Strap_Color"));
v@Cd=vector(chramp('Ramp_Strap_Color', r));
```

### `/CreateDetails/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateDetails/AddStraps/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateDetails/AddStraps/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessConnectors/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessConnectors/CreateAttatchPoints/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```
