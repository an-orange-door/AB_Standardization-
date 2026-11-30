# DoorGenerator 4.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.DoorGenerator.4.0.hda`
- extracted: `C:/abtmp/mx/DoorGenerator_4.0/AB_8_8Sop_1DoorGenerator_8_84.0`
- operator: `AB::DoorGenerator::4.0` label "AB Door Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 1071
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MasterDoorStyle` "Door Style" ordinal · default `0` · menu: 0 `0` Residential, 1 `1` Commercial, 2 `2` Industrial, 3 `3` Roll Up, 4 `4` Specialty
- `handle_side` "Handle Position" ordinal · default `0` · menu: 0 `0` Right, 1 `1` Left
- `door_bank_sytle` "Door Bank Style" ordinal · default `0` · menu: 0 `0`  Single, 1 `1` Double, 2 `2` Triple, 3 `3` Quad
- `uv_layout_on` "UV Layout" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_U_uv` "Vis UV" toggle · default `0`
- `ColorOn` "Vertex Color" toggle · default `1`
- `CreateMatIDColors` "ID Colors On" toggle · default `0`
- `ResidentialDoorOptions` "Residential Door Options" label · default `Residential Door Options` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorStyle` "Door Style" ordinal · default `0` · hidewhen `{ MasterDoorStyle != 0 }` · menu: 0 `0` Single Light, 1 `1` Multi Light, 2 `3` Paneled
- `RS_HandleStyle` "Handle Style" ordinal · default `0` · hidewhen `{ MasterDoorStyle != 0 }` · menu: 0 `0` Knob, 1 `1` Lever, 2 `2` Knob Fancy, 3 `` Lever Antique
- `RS_DoorWidth` "Door Width" float · default `0.914` · range `0.001 4` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorHeight` "Door Height" float · default `2.032` · range `0.001 6` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorDepth` "Door Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_doorStileWidth` "Stile Width" float · default `0.15` · range `0.001 0.2` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorBottomRail` "Bottom Rail" float · default `0.4` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorTopRail` "Top Rail" float · default `0.15` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_MultiLiteVertDivs` "Vert Mullions" integer · default `2` · range `1 10` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_MultiLiteHorizDivs` "Horiz Mullions" integer · default `4` · range `1 10` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorFrameColor` "Door Frame" color size 3 · default `0.46 0.4 0.34` · range `0 1` · hidewhen `{ MasterDoorStyle != 0 }`
- `RS_DoorGlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1` · hidewhen `{ MasterDoorStyle != 0 }`
- `sepparm2` "" separator · default `` · hidewhen `{ MasterDoorStyle != 0 }`
- `CommercialDoorOptions` "Commercial Door Options" label · default `Commercial Door Options` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorStyle` "Door Style" ordinal · default `0` · hidewhen `{ MasterDoorStyle != 1 }` · menu: 0 `0` Single Light
- `CM_DoorWidth` "Door Width" float · default `0.914` · range `0.001 4` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorHeight` "Door Height" float · default `2.134` · range `0.001 6` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorDepth` "Door Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_doorStileWidth` "Stile Width" float · default `0.15` · range `0.001 0.2` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorBottomRail` "Bottom Rail" float · default `0.4` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorTopRail` "Top Rail" float · default `0.15` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `HW_PullBarStyle` "Pull Bar Style" ordinal · default `1` · hidewhen `{ MasterDoorStyle != 1 }` · menu: 0 `0` 01, 1 `1` 02, 2 `3` 02
- `PB_01_PullBarLength` "Length" float · default `0.34` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `PB_01_PullBarDepth` "Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorFrameColor` "Door Frame" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorGlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `sepparm3` "" separator · default `` · hidewhen `{ MasterDoorStyle != 1 }`
- `IndustrialDoorOptions` "Industrial Door Options" label · default `Industrial Door Options` · hidewhen `{ MasterDoorStyle != 2 }`
- `IN_DoorStyle` "Door Style" ordinal · default `0` · hidewhen `{ MasterDoorStyle != 2 }` · menu: 0 `0` Single Light, 1 `1` Multi Light, 2 `3` Paneled, 3 `4` Paneled Window
- `IN_DoorWidth` "Door Width" float · default `0.914` · range `0.001 4` · hidewhen `{ MasterDoorStyle != 2 }`
- `IN_DoorHeight` "Door Height" float · default `2.134` · range `0.001 6` · hidewhen `{ MasterDoorStyle != 2 }`
- `IN_DoorDepth` "Door Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 2 }`
- `IN_doorStileWidth2` "Stile Width" float · default `0.15` · range `0.001 0.2` · hidewhen `{ MasterDoorStyle != 2 }`
- `IN_DoorBottomRail2` "Bottom Rail" float · default `0.4` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 2 }`
- `IN_DoorTopRail2` "Top Rail" float · default `0.15` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 2 }`
- `sepparm4` "" separator · default `` · hidewhen `{ MasterDoorStyle != 2 }`
- `RollUpDoorOptions` "Roll Up Door Options" label · default `Roll Up Door Options` · hidewhen `{ MasterDoorStyle != 3 }`
- `RU_DoorWidth` "Door Width" float · default `4` · range `0.001 4` · hidewhen `{ MasterDoorStyle != 3 }`
- `RU_DoorHeight` "Door Height" float · default `4` · range `0.001 6` · hidewhen `{ MasterDoorStyle != 3 }`
- `RU_DoorDepth` "Door Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 3 }`
- `rows` "Rows" integer · default `41` · range `1! 50` · hidewhen `{ MasterDoorStyle != 3 }`
- `sepparm5` "" separator · default `` · hidewhen `{ MasterDoorStyle != 3 }`
- `SpecialityDoorOptions` "Speciality Door Options" label · default `Speciality Door Options` · hidewhen `{ MasterDoorStyle != 4 }`
- `SpecialityDoorStyle` "Speciality Door Style" ordinal · default `0` · hidewhen `{ MasterDoorStyle != 4 }` · menu: 0 `0` Style 01, 1 `1` Style 02
- `SpecialityAddTrim` "Add Trim" toggle · default `1` · hidewhen `{ MasterDoorStyle != 4 }`
- `AddWindow` "Add Window" toggle · default `1` · hidewhen `{ MasterDoorStyle != 4 }`
- `AddHinges` "Add Hinges" toggle · default `1` · hidewhen `{ MasterDoorStyle != 4 }`
- `SpecialityDoorWidth` "Door Width" float · default `0.914` · range `0 10` · hidewhen `{ MasterDoorStyle != 4 }`
- `SpecialityDoorHeight` "Door Height" float · default `2.032` · range `0 10` · hidewhen `{ MasterDoorStyle != 4 }`
- `SpecialityDoorDepth` "Door Depth" float · default `0.06` · range `0 1` · hidewhen `{ MasterDoorStyle != 4 }`
- `SpecialityDoorColor` "Door Color" color size 3 · default `0.184 0.14076 0.09752` · range `0 1` · hidewhen `{ MasterDoorStyle != 4 }`
- `ResHandle4color` "Handle Color" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ MasterDoorStyle != 4 }`
- `ResHandle04Scale` "Handle Scale" float · default `1` · range `0.006 2` · hidewhen `{ MasterDoorStyle != 4 }`
- `color` "Color" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ MasterDoorStyle != 4 }`
- `sepparm` "" separator · default ``

## Node type census

`polyextrude::2.0` 75, `subnet` 47, `xform` 46, `blast` 46, `output` 44, `merge` 44, `knife` 41, `groupcreate` 40, `null` 36, `object_merge` 30, `switch` 30, `fuse::2.0` 27, `reverse` 24, `parameter` 24, `aanoise` 23, `edit` 21, `fit` 21, `color` 20, `normal` 20, `polysplit::2.0` 20, `delete` 18, `pow` 18, `mirror` 17, `uvunwrap` 15, `polybevel::3.0` 14, `groupdelete` 13, `polybevel::2.0` 12, `multiply` 12, `uvlayout::3.0` 11, `attribdelete` 11, `attribcreate::2.0` 11, `principledshader::2.0` 11, `colormix` 11, `global` 10, `grid` 9, `materialbuilder` 9, `collect` 9, `rampparm` 9, `uvcoords::2.0` 8, `surfaceexports` 8, `displaceexports` 8, `properties` 8, `luminance` 8, `dissolve::2.0` 7, `polybridge` 6, `voronoise` 6, `name` 5, `vectofloat` 5, `aaflownoise` 5, `convert` 4, `copytopoints::2.0` 4, `uvflatten::3.0` 4, `tangentnormal` 4, `carve` 3, `boolean::2.0` 3, `AB::DoorHardware::2.0` 3, `polyfill` 3, `add` 3, `line` 3, `worleynoise` 3, `tangentnormals` 3, `resample` 2, `divide` 2, `uvedit` 2, `uvtransform::2.0` 2, `copyxform` 2, `AB::HardwareMaker::2.0` 2, `floattovec` 2, `grouprange` 2, `material` 2, `surfacecolor::3.0` 2, `bind` 2, `layermix` 2, `veins` 2, `subnetconnector` 2, `curlnoise` 2, `min` 2, `uvquickshade` 1, `attribpromote` 1, `grouprename` 1, `curve` 1, `fuse` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `circle` 1, `box` 1, `block_end` 1, `block_begin` 1, `join` 1, `sweep::2.0` 1, `AB::FancyCurves::2.0` 1, `matnet` 1, `normalize` 1, `subinput` 1, `mtlxdisplacement` 1, `mtlxstandard_surface` 1, `pworleynoise` 1, `subtract` 1, `splatter` 1, `curvature` 1, `curlnoise2d` 1

## Nested HDA types used

- `AB::DoorHardware::2.0` ×3
- `AB::HardwareMaker::2.0` ×2
- `AB::FancyCurves::2.0` ×1

## Networks

### Network `/ (asset root)` (24 nodes, context Sop)


#### `/ResidentialDoorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ResidentialDoorOut

#### `/CommercialDoorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CommercialDoorOut

#### `/IndustrialDoorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../IndustrialDoorOut

#### `/RollUpDoorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RollUpDoorOut

#### `/SpeciialityIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SpeciialityDoorOut

#### `/switch3` — `switch`
- inputs: 0 ← `ResidentialDoorIn`; 1 ← `CommercialDoorIn`; 2 ← `IndustrialDoorIn`; 3 ← `RollUpDoorIn`; 4 ← `SpeciialityIn`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MasterDoorStyle")`

#### `/DOOR_OUT` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/createDoorBanks` — `subnet`

#### `/output0` — `output`
- inputs: 0 ← `createDoorBanks`
- parms: `outputidx` = 0

#### `/Residential` — `subnet`

#### `/Commercial` — `subnet`

#### `/ZoneNames_Residential` — `name`
- inputs: 0 ← `Residential`
- comment: Unnamed interior panels -> DoorPanel
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = @name="" · `name1` = DoorPanel

#### `/ResidentialDoorOut` — `null`
- inputs: 0 ← `ZoneNames_Residential`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ZoneNames_Commercial` — `name`
- inputs: 0 ← `Commercial`
- comment: Aluminium storefront frame: its own zone
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = @name=DoorFrame · `name1` = DoorFrameMetal

#### `/CommercialDoorOut` — `null`
- inputs: 0 ← `ZoneNames_Commercial`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial` — `subnet`

#### `/ZoneNames_Industrial` — `name`
- inputs: 0 ← `Industrial`
- comment: Material zones (s@name); metal frame
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 2 · `group1` = DoorFrame · `name1` = DoorFrameMetal · `group2` = DoorGlass · `name2` = DoorGlass

#### `/IndustrialDoorOut` — `null`
- inputs: 0 ← `ZoneNames_Industrial`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RollUp` — `subnet`

#### `/ZoneNames_RollUp` — `name`
- inputs: 0 ← `RollUp`
- comment: Material zones (s@name)
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = "" · `name1` = RollUpDoor

#### `/RollUpDoorOut` — `null`
- inputs: 0 ← `ZoneNames_RollUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality` — `subnet` [display, render]

#### `/SpeciialityDoorOut` — `null`
- inputs: 0 ← `Speciality`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/mats` — `matnet`

### Network `/createDoorBanks` (24 nodes, context Sop)


#### `/createDoorBanks/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DOOR_OUT

#### `/createDoorBanks/transform4` — `xform`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/createDoorBanks/door_right` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/createDoorBanks/mirror1` — `mirror`
- inputs: 0 ← `door_right`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/createDoorBanks/door_left` — `groupcreate`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/createDoorBanks/merge4` — `merge`
- inputs: 0 ← `door_right`; 1 ← `door_left`

#### `/createDoorBanks/transform6` — `xform`
- inputs: 0 ← `door_right`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/createDoorBanks/transform5` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/createDoorBanks/merge5` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform5`

#### `/createDoorBanks/mirror2` — `mirror`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/createDoorBanks/merge6` — `merge`
- inputs: 0 ← `transform5`; 1 ← `mirror2`

#### `/createDoorBanks/switch5` — `switch`
- inputs: 0 ← `object_merge4`; 1 ← `merge4`; 2 ← `merge5`; 3 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../door_bank_sytle")`

#### `/createDoorBanks/transform7` — `xform`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/createDoorBanks/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/createDoorBanks/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/createDoorBanks/switch1` — `switch`
- inputs: 0 ← `transform7`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/createDoorBanks/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch1`
- parms: `g0` = 0

#### `/createDoorBanks/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../vis_U_uv")`

#### `/createDoorBanks/attribdelete2` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `vtxdel` = Cd

#### `/createDoorBanks/switch4` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ColorOn")`

#### `/createDoorBanks/color1` — `color`
- inputs: 0 ← `switch4`
- parms: `deleteallcolorattribs` = "on" · `class` = 1 · `colortype` = 4 · `rampattribute` = name · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/createDoorBanks/attribpromote1` — `attribpromote`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/createDoorBanks/switch3` — `switch`
- inputs: 0 ← `switch4`; 1 ← `attribpromote1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CreateMatIDColors")`

#### `/createDoorBanks/output0` — `output` [display, render]
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/Residential` (20 nodes, context Sop)


#### `/Residential/CreateDoorParts` — `subnet`

#### `/Residential/DoorFrameOut` — `null`
- inputs: 0 ← `CreateDoorParts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateInterior` — `subnet`

#### `/Residential/DoorInteriorOut` — `null`
- inputs: 0 ← `CreateInterior`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorFrameOut

#### `/Residential/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorInteriorOut

#### `/Residential/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge4`

#### `/Residential/color_DoorFrame` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = DoorFrame · `class` = 3 · `color` = ƒ`ch("../../RS_DoorFrameColorr")` ƒ`ch("../../RS_DoorFrameColorg")` ƒ`ch("../../RS_DoorFrameColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Residential/color_DoorGlass` — `color`
- inputs: 0 ← `color_DoorFrame`
- parms: `group` = DoorGlass · `class` = 3 · `color` = ƒ`ch("../../RS_DoorGlassColorr")` ƒ`ch("../../RS_DoorGlassColorg")` ƒ`ch("../../RS_DoorGlassColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Residential/groupdelete2` — `groupdelete`
- inputs: 0 ← `color_DoorGlass`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Residential/DoorHardware2` — `AB::DoorHardware::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `RS_HandlePos` = "1" · `sepparm3` =  · `RS_HandleStyle` = ƒ`ch("../../RS_HandleStyle")` · `sepparm4` =  · `sepparm2` =  · `sepparm5` =  · `sepparm6` =  · `HW_PullBarStyle` = "3" · `sepparm` = 

#### `/Residential/transform1` — `xform`
- inputs: 0 ← `DoorHardware2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AttatchPointOut

#### `/Residential/delete1` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = AttatchPt · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Residential/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Residential/groupdelete1` — `groupdelete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=1061)]: `group1` = AttatchPt

#### `/Residential/merge2` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `groupdelete1`

#### `/Residential/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/Residential/CreateAttatchPoint` — `subnet`

#### `/Residential/AttatchPointOut` — `null`
- inputs: 0 ← `CreateAttatchPoint`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Residential/CreateDoorParts` (35 nodes, context Sop)


#### `/Residential/CreateDoorParts/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../RS_DoorWidth")` ƒ`ch("../../../RS_DoorHeight")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Residential/CreateDoorParts/NULL` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateDoorParts/knife1` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`(ch("../grid1/sizex")*.5)-ch("../../../RS_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Residential/CreateDoorParts/knife8` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*.5)+ch("../../../RS_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Residential/CreateDoorParts/knife2` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*.5)-ch("../../../RS_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Residential/CreateDoorParts/knife3` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-(ch("../grid1/sizex")*.5)+ch("../../../RS_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Residential/CreateDoorParts/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../RS_DoorDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Residential/CreateDoorParts/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/Residential/CreateDoorParts/switch1` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Residential/CreateDoorParts/DoorStileLeft` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateDoorParts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Residential/CreateDoorParts/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polyextrude3`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Residential/CreateDoorParts/switch2` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel3`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Residential/CreateDoorParts/DoorStileRight` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateDoorParts/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`(ch("../grid1/sizey")*.5)-ch("../../../RS_DoorTopRail")` 0 · `dir` = 0 1 0

#### `/Residential/CreateDoorParts/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Residential/CreateDoorParts/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polyextrude4`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Residential/CreateDoorParts/switch3` — `switch`
- inputs: 0 ← `polyextrude4`; 1 ← `polybevel4`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Residential/CreateDoorParts/DoorTopRail` — `groupcreate`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateDoorParts/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/Residential/CreateDoorParts/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`-(ch("../grid1/sizey")*.5)+ch("../../../RS_DoorBottomRail")` 0 · `dir` = 0 1 0

#### `/Residential/CreateDoorParts/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Residential/CreateDoorParts/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polyextrude5`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Residential/CreateDoorParts/switch4` — `switch`
- inputs: 0 ← `polyextrude5`; 1 ← `polybevel5`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Residential/CreateDoorParts/DoorRailBottom` — `groupcreate`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateDoorParts/merge1` — `merge`
- inputs: 0 ← `DoorStileLeft`; 1 ← `DoorStileRight`; 2 ← `DoorTopRail`; 3 ← `DoorRailBottom`

#### `/Residential/CreateDoorParts/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateDoorParts/knife9` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-(ch("../grid1/sizey")*.5)+ch("../../../RS_DoorBottomRail")` 0 · `dir` = 0 1 0

#### `/Residential/CreateDoorParts/reverse1` — `reverse`
- inputs: 0 ← `knife9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Residential/CreateDoorParts/OUT_DOOR_INSIDE` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateDoorParts/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Residential/CreateDoorParts/DoorFrame` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateDoorParts/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `DoorFrame`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorFrame

#### `/Residential/CreateDoorParts/normal1` — `normal` [display, render]
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Residential/CreateDoorParts/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Residential/CreateInterior` (14 nodes, context Sop)


#### `/Residential/CreateInterior/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SingleLight

#### `/Residential/CreateInterior/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MultiLight

#### `/Residential/CreateInterior/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Paneled

#### `/Residential/CreateInterior/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PaneledWindow

#### `/Residential/CreateInterior/switch_DoorStyle` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`; 3 ← `object_merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../RS_DoorStyle")`

#### `/Residential/CreateInterior/output0` — `output`
- inputs: 0 ← `switch_DoorStyle`
- parms: `outputidx` = 0

#### `/Residential/CreateInterior/CreateSingleLight` — `subnet`

#### `/Residential/CreateInterior/SingleLight` — `null`
- inputs: 0 ← `CreateSingleLight`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateInterior/CreateMultiLight` — `subnet`

#### `/Residential/CreateInterior/MultiLight` — `null`
- inputs: 0 ← `CreateMultiLight`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateInterior/CreatePaneled` — `subnet` [display, render]

#### `/Residential/CreateInterior/Paneled` — `null`
- inputs: 0 ← `CreatePaneled`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateInterior/CreatePaneled1` — `subnet`

#### `/Residential/CreateInterior/PaneledWindow` — `null`
- inputs: 0 ← `CreatePaneled1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Residential/CreateInterior/CreateSingleLight` (7 nodes, context Sop)


#### `/Residential/CreateInterior/CreateSingleLight/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../CreateDoorParts/OUT_DOOR_INSIDE

#### `/Residential/CreateInterior/CreateSingleLight/transform2` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateInterior/CreateSingleLight/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Residential/CreateInterior/CreateSingleLight/DoorGlass` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateInterior/CreateSingleLight/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `DoorGlass`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorGlass

#### `/Residential/CreateInterior/CreateSingleLight/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Residential/CreateInterior/CreateSingleLight/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Residential/CreateInterior/CreateMultiLight` (53 nodes, context Sop)


#### `/Residential/CreateInterior/CreateMultiLight/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `type` = "nurbs" · `orient` = "xy" · `size` = ƒ`bbox("../../SingleLight", D_XSIZE)` ƒ`bbox("../../SingleLight", D_YSIZE)` · `t` = ƒ`centroid("../../SingleLight", D_X)` ƒ`centroid("../../SingleLight", D_Y)` ƒ`centroid("../../SingleLight", D_Z)` · `r` = 0 180 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/Residential/CreateInterior/CreateMultiLight/IN` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/carve1` — `carve`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../../../../RS_MultiLiteVertDivs")+2` · `allubreakpoints` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/resample1` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/Residential/CreateInterior/CreateMultiLight/Vert` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN", D_XSIZE)-.01` ƒ`bbox("../IN", D_YSIZE)+10` ƒ`bbox("../IN", D_ZSIZE)+5` · `t` = 0 ƒ`centroid("../IN", D_Y)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateInterior/CreateMultiLight/delete2` — `delete`
- inputs: 0 ← `Vert`
- parms [defaults: consensus(n=3347)]: `group` = Vert · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Residential/CreateInterior/CreateMultiLight/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.02 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/reverse1` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Residential/CreateInterior/CreateMultiLight/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/translatex")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/XformFix` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../polyextrude1/translatex")*0.5)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateInterior/CreateMultiLight/BackFaces2` — `groupcreate`
- inputs: 0 ← `XformFix`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Residential/CreateInterior/CreateMultiLight/TopFaces1` — `groupcreate`
- inputs: 0 ← `BackFaces2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Residential/CreateInterior/CreateMultiLight/TopFaces2` — `groupcreate`
- inputs: 0 ← `TopFaces1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Residential/CreateInterior/CreateMultiLight/delete3` — `delete`
- inputs: 0 ← `TopFaces2`
- parms [defaults: consensus(n=3347)]: `group` = "BackFaces2 TopFaces1 TopFaces2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Residential/CreateInterior/CreateMultiLight/carve2` — `carve`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../../../../RS_MultiLiteVertDivs")+2` · `divsv` = ƒ`ch("../../../../RS_MultiLiteHorizDivs")+2` · `allubreakpoints` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/resample2` — `resample`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/Residential/CreateInterior/CreateMultiLight/Horiz` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN", D_XSIZE)+4` ƒ`bbox("../IN", D_YSIZE)-0.1` ƒ`bbox("../IN", D_ZSIZE)+5` · `t` = 0 ƒ`centroid("../IN", D_Y)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateInterior/CreateMultiLight/delete1` — `delete`
- inputs: 0 ← `Horiz`
- parms [defaults: consensus(n=3347)]: `group` = Horiz · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Residential/CreateInterior/CreateMultiLight/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.02 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/reverse2` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Residential/CreateInterior/CreateMultiLight/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude3/translatey")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/XformFix1` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../polyextrude3/translatey")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateInterior/CreateMultiLight/BackFaces1` — `groupcreate`
- inputs: 0 ← `XformFix1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Residential/CreateInterior/CreateMultiLight/SideFaces1` — `groupcreate`
- inputs: 0 ← `BackFaces1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Residential/CreateInterior/CreateMultiLight/SideFaces2` — `groupcreate`
- inputs: 0 ← `SideFaces1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Residential/CreateInterior/CreateMultiLight/delete4` — `delete`
- inputs: 0 ← `SideFaces2`
- parms [defaults: consensus(n=3347)]: `group` = "BackFaces1 SideFaces1 SideFaces2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Residential/CreateInterior/CreateMultiLight/merge2` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`

#### `/Residential/CreateInterior/CreateMultiLight/EdgeBev1` — `groupcreate`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Residential/CreateInterior/CreateMultiLight/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 1

#### `/Residential/CreateInterior/CreateMultiLight/mirror1` — `mirror`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Residential/CreateInterior/CreateMultiLight/fuse1` — `fuse::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Residential/CreateInterior/CreateMultiLight/boolean2` — `boolean::2.0`
- inputs: 0 ← `fuse1`; 1 ← `fuse1`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/IntSeam1` — `groupcreate`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN", D_XSIZE)+1` ƒ`bbox("../IN", D_YSIZE)` ƒ`bbox("../IN", D_ZSIZE)+.005` · `t` = 0 ƒ`centroid("../IN", D_Y)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateInterior/CreateMultiLight/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `IntSeam1`
- parms [defaults: consensus(n=160)]: `group` = IntSeam1

#### `/Residential/CreateInterior/CreateMultiLight/divide1` — `divide`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/groupdelete1` — `groupdelete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Residential/CreateInterior/CreateMultiLight/RS_Mullions` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateInterior/CreateMultiLight/transform1` — `xform`
- inputs: 0 ← `RS_Mullions`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateInterior/CreateMultiLight/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../IN

#### `/Residential/CreateInterior/CreateMultiLight/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Residential/CreateInterior/CreateMultiLight/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.005 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Residential/CreateInterior/CreateMultiLight/transform2` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateInterior/CreateMultiLight/RS_Glass` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateInterior/CreateMultiLight/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `RS_Glass`

#### `/Residential/CreateInterior/CreateMultiLight/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Residential/CreateInterior/CreateMultiLight/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Residential/CreateInterior/CreateMultiLight/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Residential/CreateInterior/CreateMultiLight/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Residential/CreateInterior/CreateMultiLight/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `group` = RS_Glass · `class` = 3 · `color` = ƒ`ch("../../../color_DoorGlass/colorr")` ƒ`ch("../../../color_DoorGlass/colorg")` ƒ`ch("../../../color_DoorGlass/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Residential/CreateInterior/CreateMultiLight/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = RS_Mullions · `class` = 3 · `color` = ƒ`ch("../../../color_DoorFrame/colorr")` ƒ`ch("../../../color_DoorFrame/colorg")` ƒ`ch("../../../color_DoorFrame/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Residential/CreateInterior/CreateMultiLight/grouprename1` — `grouprename`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=17)]: `renames` = 2 · `enable1` = "on" · `grouptype1` = "any" · `group1` = RS_Glass · `newname1` = Glass · `conflict1` = "warn" · `enable2` = "on" · `grouptype2` = "any" · `group2` = RS_Mullions · `newname2` = Mullions · `conflict2` = "warn"

#### `/Residential/CreateInterior/CreateMultiLight/name1` — `name`
- inputs: 0 ← `grouprename1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Glass · `name1` = Glass

#### `/Residential/CreateInterior/CreateMultiLight/output0` — `output` [display, render]
- inputs: 0 ← `name1`
- parms: `outputidx` = 0

### Network `/Residential/CreateInterior/CreatePaneled` (9 nodes, context Sop)


#### `/Residential/CreateInterior/CreatePaneled/grid1` — `grid` [display, render]
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../../SingleLight", D_XSIZE)` ƒ`bbox("../../SingleLight", D_YSIZE)` · `t` = ƒ`centroid("../../SingleLight", D_X)` ƒ`centroid("../../SingleLight", D_Y)` ƒ`centroid("../../SingleLight", D_Z)` · `r` = 0 180 0 · `rows` = 5 · `cols` = 2

#### `/Residential/CreateInterior/CreatePaneled/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = ƒ`ch("../../../../RS_DoorDepth")* 0.3` · `inset` = 0.045 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Residential/CreateInterior/CreatePaneled/transform1` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../../RS_DoorDepth")*0.1` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Residential/CreateInterior/CreatePaneled/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 2

#### `/Residential/CreateInterior/CreatePaneled/mirror1` — `mirror`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Residential/CreateInterior/CreatePaneled/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Residential/CreateInterior/CreatePaneled/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Residential/CreateInterior/CreatePaneled/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../RS_DoorFrameColorr")` ƒ`ch("../../../../RS_DoorFrameColorg")` ƒ`ch("../../../../RS_DoorFrameColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Residential/CreateInterior/CreatePaneled/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/Residential/CreateInterior/CreatePaneled1` (2 nodes, context Sop)


#### `/Residential/CreateInterior/CreatePaneled1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../../SingleLight", D_XSIZE)` ƒ`bbox("../../SingleLight", D_YSIZE)` · `t` = ƒ`centroid("../../SingleLight", D_X)` ƒ`centroid("../../SingleLight", D_Y)` ƒ`centroid("../../SingleLight", D_Z)` · `r` = 0 180 0 · `rows` = 5 · `cols` = 4

#### `/Residential/CreateInterior/CreatePaneled1/output0` — `output` [display, render]
- inputs: 0 ← `grid1`
- parms: `outputidx` = 0

### Network `/Residential/CreateAttatchPoint` (13 nodes, context Sop)


#### `/Residential/CreateAttatchPoint/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DoorFrameOut

#### `/Residential/CreateAttatchPoint/delete1` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = DoorStileLeft · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Residential/CreateAttatchPoint/delete2` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = DoorStileRight · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Residential/CreateAttatchPoint/switch_LeftOrRight` — `switch`
- inputs: 0 ← `delete1`; 1 ← `delete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../handle_side")`

#### `/Residential/CreateAttatchPoint/StileFrontFace` — `groupcreate`
- inputs: 0 ← `switch_LeftOrRight`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Residential/CreateAttatchPoint/delete3` — `delete`
- inputs: 0 ← `StileFrontFace`
- parms [defaults: consensus(n=3347)]: `group` = StileFrontFace · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Residential/CreateAttatchPoint/normal1` — `normal`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Residential/CreateAttatchPoint/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Residential/CreateAttatchPoint/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off" · `recomputenml` = "off"

#### `/Residential/CreateAttatchPoint/groupdelete1` — `groupdelete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Residential/CreateAttatchPoint/AttatchPt` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Residential/CreateAttatchPoint/attribdelete1` — `attribdelete`
- inputs: 0 ← `AttatchPt`
- parms: `vtxdel` = uv

#### `/Residential/CreateAttatchPoint/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/Commercial` (3 nodes, context Sop)


#### `/Commercial/DoorSingleLight` — `subnet` [display, render]

#### `/Commercial/DoorSingleLightOut` — `null`
- inputs: 0 ← `DoorSingleLight`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Commercial/output0` — `output`
- inputs: 0 ← `DoorSingleLightOut`
- parms: `outputidx` = 0

### Network `/Commercial/DoorSingleLight` (22 nodes, context Sop)

- dots: __dot1 ← transform1 0 1

#### `/Commercial/DoorSingleLight/CreateDoorParts` — `subnet`

#### `/Commercial/DoorSingleLight/DOOR_FRAME_OUT` — `null`
- inputs: 0 ← `CreateDoorParts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Commercial/DoorSingleLight/CreateInterior` — `subnet`

#### `/Commercial/DoorSingleLight/DOOR_INTERIOR` — `null`
- inputs: 0 ← `CreateInterior`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Commercial/DoorSingleLight/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DOOR_FRAME_OUT

#### `/Commercial/DoorSingleLight/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DOOR_INTERIOR

#### `/Commercial/DoorSingleLight/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge4`

#### `/Commercial/DoorSingleLight/color_DoorFrame` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = " @name=DoorFrame" · `class` = 3 · `color` = ƒ`ch("../../../CM_DoorFrameColorr")` ƒ`ch("../../../CM_DoorFrameColorg")` ƒ`ch("../../../CM_DoorFrameColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Commercial/DoorSingleLight/color_DoorGlass` — `color`
- inputs: 0 ← `color_DoorFrame`
- parms: `group` = @name=DoorGlass · `class` = 3 · `color` = ƒ`ch("../../../CM_DoorGlassColorr")` ƒ`ch("../../../CM_DoorGlassColorg")` ƒ`ch("../../../CM_DoorGlassColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Commercial/DoorSingleLight/groupdelete1` — `groupdelete`
- inputs: 0 ← `color_DoorGlass`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Commercial/DoorSingleLight/DoorHardware2` — `AB::DoorHardware::2.0`
- nested HDA instance, locked (matches definition)
- parms: `HW_DoorHandleStyle` = "1" · `sepparm3` =  · `sepparm4` =  · `sepparm2` =  · `sepparm5` =  · `sepparm6` =  · `HW_PullBarStyle` = ƒ`ch("../../../HW_PullBarStyle")` · `PB_01_PullBarLength` = ƒ`ch("../../../PB_01_PullBarLength")` · `PB_01_PullBarDepth` = ƒ`ch("../../../PB_01_PullBarDepth")` · `sepparm` = 

#### `/Commercial/DoorSingleLight/transform1` — `xform`
- inputs: 0 ← `DoorHardware2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Commercial/DoorSingleLight/mirror1` — `mirror`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Commercial/DoorSingleLight/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `mirror1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../handle_side")`

#### `/Commercial/DoorSingleLight/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorHandleOut

#### `/Commercial/DoorSingleLight/delete1` — `delete`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3347)]: `group` = AttatchPt · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Commercial/DoorSingleLight/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch1`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Commercial/DoorSingleLight/groupdelete3` — `groupdelete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=1061)]: `group1` = AttatchPt

#### `/Commercial/DoorSingleLight/merge2` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `groupdelete3`

#### `/Commercial/DoorSingleLight/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/Commercial/DoorSingleLight/CreateHandle` — `subnet`

#### `/Commercial/DoorSingleLight/DoorHandleOut` — `null`
- inputs: 0 ← `CreateHandle`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Commercial/DoorSingleLight/CreateDoorParts` (34 nodes, context Sop)


#### `/Commercial/DoorSingleLight/CreateDoorParts/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../../CM_DoorWidth")` ƒ`ch("../../../../CM_DoorHeight")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Commercial/DoorSingleLight/CreateDoorParts/NULL` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife1` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`(ch("../grid1/sizex")*.5)-ch("../../../../CM_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife8` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*.5)+ch("../../../../CM_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife2` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*.5)-ch("../../../../CM_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife3` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-(ch("../grid1/sizex")*.5)+ch("../../../../CM_doorStileWidth")` 0 0 · `dir` = 1 0 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../CM_DoorDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Commercial/DoorSingleLight/CreateDoorParts/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/Commercial/DoorSingleLight/CreateDoorParts/switch1` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Commercial/DoorSingleLight/CreateDoorParts/DoorStileLeft` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Commercial/DoorSingleLight/CreateDoorParts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polyextrude3`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/switch2` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel3`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/DoorStileRight` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`(ch("../grid1/sizey")*.5)-ch("../../../../CM_DoorTopRail")` 0 · `dir` = 0 1 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polyextrude4`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/switch3` — `switch`
- inputs: 0 ← `polyextrude4`; 1 ← `polybevel4`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/DoorTopRail` — `groupcreate`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`-(ch("../grid1/sizey")*.5)+ch("../../../../CM_DoorBottomRail")` 0 · `dir` = 0 1 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polyextrude5`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/switch4` — `switch`
- inputs: 0 ← `polyextrude5`; 1 ← `polybevel5`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Commercial/DoorSingleLight/CreateDoorParts/DoorRailBottom` — `groupcreate`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Commercial/DoorSingleLight/CreateDoorParts/merge1` — `merge`
- inputs: 0 ← `DoorStileLeft`; 1 ← `DoorStileRight`; 2 ← `DoorTopRail`; 3 ← `DoorRailBottom`

#### `/Commercial/DoorSingleLight/CreateDoorParts/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Commercial/DoorSingleLight/CreateDoorParts/knife9` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-(ch("../grid1/sizey")*.5)+ch("../../../../CM_DoorBottomRail")` 0 · `dir` = 0 1 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/reverse1` — `reverse`
- inputs: 0 ← `knife9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Commercial/DoorSingleLight/CreateDoorParts/OUT_DOOR_INSIDE` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Commercial/DoorSingleLight/CreateDoorParts/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Commercial/DoorSingleLight/CreateDoorParts/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorFrame

#### `/Commercial/DoorSingleLight/CreateDoorParts/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Commercial/DoorSingleLight/CreateDoorParts/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Commercial/DoorSingleLight/CreateInterior` (6 nodes, context Sop)


#### `/Commercial/DoorSingleLight/CreateInterior/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateDoorParts/OUT_DOOR_INSIDE

#### `/Commercial/DoorSingleLight/CreateInterior/transform2` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Commercial/DoorSingleLight/CreateInterior/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Commercial/DoorSingleLight/CreateInterior/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorGlass

#### `/Commercial/DoorSingleLight/CreateInterior/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Commercial/DoorSingleLight/CreateInterior/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Commercial/DoorSingleLight/CreateHandle` (13 nodes, context Sop)


#### `/Commercial/DoorSingleLight/CreateHandle/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DOOR_FRAME_OUT

#### `/Commercial/DoorSingleLight/CreateHandle/delete1` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = DoorStileLeft · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Commercial/DoorSingleLight/CreateHandle/delete2` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = DoorStileRight · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Commercial/DoorSingleLight/CreateHandle/switch_LeftOrRight` — `switch`
- inputs: 0 ← `delete1`; 1 ← `delete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../handle_side")`

#### `/Commercial/DoorSingleLight/CreateHandle/StileFrontFace` — `groupcreate`
- inputs: 0 ← `switch_LeftOrRight`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Commercial/DoorSingleLight/CreateHandle/delete3` — `delete`
- inputs: 0 ← `StileFrontFace`
- parms [defaults: consensus(n=3347)]: `group` = StileFrontFace · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Commercial/DoorSingleLight/CreateHandle/normal1` — `normal`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Commercial/DoorSingleLight/CreateHandle/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Commercial/DoorSingleLight/CreateHandle/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off" · `recomputenml` = "off"

#### `/Commercial/DoorSingleLight/CreateHandle/groupdelete1` — `groupdelete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Commercial/DoorSingleLight/CreateHandle/AttatchPt` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Commercial/DoorSingleLight/CreateHandle/attribdelete1` — `attribdelete`
- inputs: 0 ← `AttatchPt`
- parms: `vtxdel` = uv

#### `/Commercial/DoorSingleLight/CreateHandle/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/Industrial` (1 nodes, context Sop)


#### `/Industrial/DoorSingleLight` — `subnet` [display, render]

### Network `/Industrial/DoorSingleLight` (10 nodes, context Sop)


#### `/Industrial/DoorSingleLight/CreateDoorParts` — `subnet`

#### `/Industrial/DoorSingleLight/DOOR_FRAME_OUT` — `null`
- inputs: 0 ← `CreateDoorParts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial/DoorSingleLight/CreateInterior` — `subnet`

#### `/Industrial/DoorSingleLight/DOOR_INTERIOR` — `null`
- inputs: 0 ← `CreateInterior`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial/DoorSingleLight/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DOOR_FRAME_OUT

#### `/Industrial/DoorSingleLight/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DOOR_INTERIOR

#### `/Industrial/DoorSingleLight/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge4`

#### `/Industrial/DoorSingleLight/color_DoorFrame` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = DoorFrame · `class` = 3 · `color` = 0.4690000116825104 0.2783540189266205 0.1444520205259323 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Industrial/DoorSingleLight/color_DoorFrame1` — `color`
- inputs: 0 ← `color_DoorFrame`
- parms: `group` = DoorGlass · `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Industrial/DoorSingleLight/output0` — `output` [display, render]
- inputs: 0 ← `color_DoorFrame1`
- parms: `outputidx` = 0

### Network `/Industrial/DoorSingleLight/CreateDoorParts` (34 nodes, context Sop)


#### `/Industrial/DoorSingleLight/CreateDoorParts/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../../IN_DoorWidth")` ƒ`ch("../../../../IN_DoorHeight")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Industrial/DoorSingleLight/CreateDoorParts/NULL` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife1` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`(ch("../grid1/sizex")*.5)-ch("../../../../IN_doorStileWidth2")` 0 0 · `dir` = 1 0 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife8` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*.5)+ch("../../../../IN_doorStileWidth2")` 0 0 · `dir` = 1 0 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife2` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*.5)-ch("../../../../IN_doorStileWidth2")` 0 0 · `dir` = 1 0 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife3` — `knife`
- inputs: 0 ← `NULL`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-(ch("../grid1/sizex")*.5)+ch("../../../../IN_doorStileWidth2")` 0 0 · `dir` = 1 0 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../IN_DoorDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Industrial/DoorSingleLight/CreateDoorParts/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/Industrial/DoorSingleLight/CreateDoorParts/switch1` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Industrial/DoorSingleLight/CreateDoorParts/DoorStileLeft` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/DoorSingleLight/CreateDoorParts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polyextrude3`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/switch2` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel3`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/DoorStileRight` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`(ch("../grid1/sizey")*.5)-ch("../../../../IN_DoorTopRail2")` 0 · `dir` = 0 1 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polyextrude4`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/switch3` — `switch`
- inputs: 0 ← `polyextrude4`; 1 ← `polybevel4`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/DoorTopRail` — `groupcreate`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`-(ch("../grid1/sizey")*.5)+ch("../../../../IN_DoorBottomRail2")` 0 · `dir` = 0 1 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- comment: Referenced from polyextrude2
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude2/group")` · `splittype` = ƒ`ch("../polyextrude2/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude2/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude2/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude2/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude2/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude2/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = ƒ`ch("../polyextrude2/inset")` · `twist` = ƒ`ch("../polyextrude2/twist")` · `divs` = ƒ`ch("../polyextrude2/divs")` · `spinetype` = ƒ`ch("../polyextrude2/spinetype")` · `xformfront` = ƒ`ch("../polyextrude2/xformfront")` · `xformspace` = ƒ`ch("../polyextrude2/xformspace")` · `rst` = ƒ`ch("../polyextrude2/rst")` · `xyz` = ƒ`ch("../polyextrude2/xyz")` · `translate` = ƒ`ch("../polyextrude2/translatex")` ƒ`ch("../polyextrude2/translatey")` ƒ`ch("../polyextrude2/translatez")` · `rotate` = ƒ`ch("../polyextrude2/rotatex")` ƒ`ch("../polyextrude2/rotatey")` ƒ`ch("../polyextrude2/rotatez")` · `scale` = ƒ`ch("../polyextrude2/scalex")` ƒ`ch("../polyextrude2/scaley")` ƒ`ch("../polyextrude2/scalez")` · `shear` = ƒ`ch("../polyextrude2/shear1")` ƒ`ch("../polyextrude2/shear2")` ƒ`ch("../polyextrude2/shear3")` · `pivot` = ƒ`ch("../polyextrude2/pivotx")` ƒ`ch("../polyextrude2/pivoty")` ƒ`ch("../polyextrude2/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude2/pivotrotatex")` ƒ`ch("../polyextrude2/pivotrotatey")` ƒ`ch("../polyextrude2/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude2/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude2/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude2/prexform_translatex")` ƒ`ch("../polyextrude2/prexform_translatey")` ƒ`ch("../polyextrude2/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude2/prexform_rotatex")` ƒ`ch("../polyextrude2/prexform_rotatey")` ƒ`ch("../polyextrude2/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude2/prexform_scalex")` ƒ`ch("../polyextrude2/prexform_scaley")` ƒ`ch("../polyextrude2/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude2/prexform_shear1")` ƒ`ch("../polyextrude2/prexform_shear2")` ƒ`ch("../polyextrude2/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude2/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude2/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude2/frontgrp")` · `outputback` = ƒ`ch("../polyextrude2/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude2/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude2/backgrp")` · `outputside` = ƒ`ch("../polyextrude2/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude2/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude2/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude2/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude2/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude2/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude2/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude2/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude2/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude2/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude2/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude2/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude2/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude2/cuspback")` · `genuvs` = ƒ`ch("../polyextrude2/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude2/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude2/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude2/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude2/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude2/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude2/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude2/interpolation")` · `spacing` = ƒ`ch("../polyextrude2/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude2/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude2/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude2/frontblend")` · `backblend` = ƒ`ch("../polyextrude2/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude2/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude2/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude2/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude2/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude2/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude2/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude2/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude2/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude2/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude2/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude2/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude2/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude2/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude2/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude2/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude2/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude2/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude2/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude2/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude2/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude2/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude2/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude2/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude2/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude2/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude2/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude2/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude2/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude2/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude2/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude2/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude2/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude2/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude2/twistramp2interp")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polyextrude5`
- comment: Referenced from polybevel2
- parms [defaults: consensus(n=259)]: `group` = ƒ`chs("../polybevel2/group")` · `grouptype` = ƒ`ch("../polybevel2/grouptype")` · `ignoresharededges` = ƒ`ch("../polybevel2/ignoresharededges")` · `ignoregrpflat` = ƒ`ch("../polybevel2/ignoregrpflat")` · `groupflatangle` = ƒ`ch("../polybevel2/groupflatangle")` · `offsetmode` = ƒ`ch("../polybevel2/offsetmode")` · `offset` = ƒ`ch("../polybevel2/offset")` · `commonlimit` = ƒ`ch("../polybevel2/commonlimit")` · `useoffsetscale` = ƒ`ch("../polybevel2/useoffsetscale")` · `offsetscaleattr` = ƒ`chs("../polybevel2/offsetscaleattr")` · `usepointscale` = ƒ`ch("../polybevel2/usepointscale")` · `pointscaleattr` = ƒ`chs("../polybevel2/pointscaleattr")` · `ptfilletshape` = ƒ`ch("../polybevel2/ptfilletshape")` · `filletshape` = ƒ`ch("../polybevel2/filletshape")` · `profilesource` = ƒ`ch("../polybevel2/profilesource")` · `profilesampling` = ƒ`ch("../polybevel2/profilesampling")` · `divisions` = ƒ`ch("../polybevel2/divisions")` · `symmterizeprofile` = ƒ`ch("../polybevel2/symmterizeprofile")` · `reverseprofile` = ƒ`ch("../polybevel2/reverseprofile")` · `profilescale` = ƒ`ch("../polybevel2/profilescale")` · `allowvertexsplits` = ƒ`ch("../polybevel2/allowvertexsplits")` · `splitsinglefolds` = ƒ`ch("../polybevel2/splitsinglefolds")` · `splitflats` = ƒ`ch("../polybevel2/splitflats")` · `usecornerprims` = ƒ`ch("../polybevel2/usecornerprims")` · `cornerprims` = ƒ`chs("../polybevel2/cornerprims")` · `useedgeprims` = ƒ`ch("../polybevel2/useedgeprims")` · `edgeprims` = ƒ`chs("../polybevel2/edgeprims")` · `profileramp1pos` = ƒ`ch("../polybevel2/profileramp1pos")` · `profileramp1value` = ƒ`ch("../polybevel2/profileramp1value")` · `profileramp1interp` = ƒ`ch("../polybevel2/profileramp1interp")` · `profileramp2pos` = ƒ`ch("../polybevel2/profileramp2pos")` · `profileramp2value` = ƒ`ch("../polybevel2/profileramp2value")` · `profileramp2interp` = ƒ`ch("../polybevel2/profileramp2interp")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/switch4` — `switch`
- inputs: 0 ← `polyextrude5`; 1 ← `polybevel5`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Industrial/DoorSingleLight/CreateDoorParts/DoorRailBottom` — `groupcreate`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/DoorSingleLight/CreateDoorParts/merge1` — `merge`
- inputs: 0 ← `DoorStileLeft`; 1 ← `DoorStileRight`; 2 ← `DoorTopRail`; 3 ← `DoorRailBottom`

#### `/Industrial/DoorSingleLight/CreateDoorParts/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Industrial/DoorSingleLight/CreateDoorParts/knife9` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-(ch("../grid1/sizey")*.5)+ch("../../../../IN_DoorBottomRail2")` 0 · `dir` = 0 1 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/reverse1` — `reverse`
- inputs: 0 ← `knife9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Industrial/DoorSingleLight/CreateDoorParts/OUT_DOOR_INSIDE` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial/DoorSingleLight/CreateDoorParts/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Industrial/DoorSingleLight/CreateDoorParts/DoorFrame` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/DoorSingleLight/CreateDoorParts/normal1` — `normal` [display, render]
- inputs: 0 ← `DoorFrame`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Industrial/DoorSingleLight/CreateDoorParts/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Industrial/DoorSingleLight/CreateInterior` (6 nodes, context Sop)


#### `/Industrial/DoorSingleLight/CreateInterior/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateDoorParts/OUT_DOOR_INSIDE

#### `/Industrial/DoorSingleLight/CreateInterior/transform2` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Industrial/DoorSingleLight/CreateInterior/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Industrial/DoorSingleLight/CreateInterior/DoorGlass` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/DoorSingleLight/CreateInterior/normal1` — `normal`
- inputs: 0 ← `DoorGlass`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Industrial/DoorSingleLight/CreateInterior/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/RollUp` (14 nodes, context Sop)


#### `/RollUp/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../RU_DoorWidth")` ƒ`ch("../../RU_DoorHeight")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../rows")` · `cols` = 2

#### `/RollUp/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RollUp/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RollUp/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "-2,1.99,0.025 -1.975,1.99,0.025 -1.97429,1.99,0.0497759 -2.025,1.99,0.05 -2.025,1.99,-0.025 -1.975,1.99,-0.025 -1.975,1.99,0 -2,1.99,0 -2,1.99,0.025 " · `close` = "on"

#### `/RollUp/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.17930662631988525 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/RollUp/fuse1` — `fuse`
- inputs: 0 ← `polyextrude3`

#### `/RollUp/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0 · `inset` = 0.005 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RollUp/blast1` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 1-8 · `negate` = "off"

#### `/RollUp/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/RollUp/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/RollUp/edit1` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/RollUp/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3.9898440837860107 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/RollUp/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RollUp/merge1` — `merge` [display, render]
- inputs: 0 ← `reverse1`; 1 ← `polyextrude5`

### Network `/Speciality` (4 nodes, context Sop)


#### `/Speciality/Speciality_02` — `subnet`

#### `/Speciality/Speciality_01` — `subnet` [display, render]

#### `/Speciality/switch1` — `switch`
- inputs: 0 ← `Speciality_01`; 1 ← `Speciality_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../SpecialityDoorStyle")`

#### `/Speciality/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02` (26 nodes, context Sop)


#### `/Speciality/Speciality_02/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MainDoorOutHR

#### `/Speciality/Speciality_02/AddCenterPanelDetail` — `subnet`

#### `/Speciality/Speciality_02/merge3` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `AddCenterPanelDetail`

#### `/Speciality/Speciality_02/CreateArchLR` — `subnet`

#### `/Speciality/Speciality_02/ArchLROut` — `null`
- inputs: 0 ← `CreateArchLR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_02/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ArchLROut

#### `/Speciality/Speciality_02/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MainDoorOutLR

#### `/Speciality/Speciality_02/switch2` — `switch`
- inputs: 0 ← `object_merge4`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Speciality/Speciality_02/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ArchHROut

#### `/Speciality/Speciality_02/switch1` — `switch`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch2/input")`

#### `/Speciality/Speciality_02/normal4` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Speciality/Speciality_02/merge1` — `merge`
- inputs: 0 ← `switch2`; 1 ← `normal4`

#### `/Speciality/Speciality_02/CreateArchHR` — `subnet`

#### `/Speciality/Speciality_02/ArchHROut` — `null`
- inputs: 0 ← `CreateArchHR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor` — `subnet`

#### `/Speciality/Speciality_02/MainDoorOutLR` — `null`
- inputs: 0 ← `CreateMainDoor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR` — `subnet`

#### `/Speciality/Speciality_02/MainDoorOutHR` — `null`
- inputs: 0 ← `CreateMainDoorHR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_02/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Speciality/Speciality_02/normal1` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Speciality/Speciality_02/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `vtxdel` = Cd

#### `/Speciality/Speciality_02/switch3` — `switch`
- inputs: 0 ← `normal1`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Speciality/Speciality_02/transform3` — `xform`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sy")` · `scale` = 1

#### `/Speciality/Speciality_02/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 3

#### `/Speciality/Speciality_02/transform2` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_02/output0` — `output` [display, render]
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02/AddCenterPanelDetail` (12 nodes, context Sop)


#### `/Speciality/Speciality_02/AddCenterPanelDetail/HardwareMaker1` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = "1" · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `RivetSwitch` = 2 · `sepparm4` =  · `sepparm5` = 

#### `/Speciality/Speciality_02/AddCenterPanelDetail/transform10` — `xform`
- inputs: 0 ← `HardwareMaker1`
- parms [defaults: consensus(n=3618)]: `t` = 5.400000095367432 0.800000011920929 9.865354537963867 · `r` = 0 0 0 · `s` = 1 1 0.78 · `scale` = 0.2

#### `/Speciality/Speciality_02/AddCenterPanelDetail/copy1` — `copyxform`
- inputs: 0 ← `transform10`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0.8 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Speciality/Speciality_02/AddCenterPanelDetail/copy2` — `copyxform`
- inputs: 0 ← `copy1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = -0.8 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Speciality/Speciality_02/AddCenterPanelDetail/mirror1` — `mirror`
- inputs: 0 ← `copy2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 0 9.800000190734863 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/AddCenterPanelDetail/reverse1` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/AddCenterPanelDetail/merge4` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `copy2`

#### `/Speciality/Speciality_02/AddCenterPanelDetail/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `class` = 3 · `color` = 0.412 0.1875 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/AddCenterPanelDetail/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Speciality/Speciality_02/AddCenterPanelDetail/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/Speciality/Speciality_02/AddCenterPanelDetail/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorFancyRivets

#### `/Speciality/Speciality_02/AddCenterPanelDetail/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02/CreateArchLR` (25 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchLR/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchLR/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p97-17-34-98 p319-255-238-318" · `grouptype` = "edges" · `offset` = 0.018 · `filletshape` = "round" · `divisions` = 1

#### `/Speciality/Speciality_02/CreateArchLR/edit1` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 17 217 234" · `grouptype` = "points" · `t` = 0 0.01726841926574707 0 · `s` = 1 1 1 · `p` = 5 3.0250000953674316 9.800000190734863 · `leadislandhint` = 234 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = "p449-447-444-445 p448-446-443-442" · `grouptype` = "edges" · `offset` = 0.009 · `filletshape` = "chamfer" · `divisions` = 1

#### `/Speciality/Speciality_02/CreateArchLR/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/seam1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p309-310-297-298-299-300-301-302-303-304-305-306 p233-316 p331-218 p235-332 p234-457 p448-17 p114-115-116 p117-118-119-120-121-122-123-124-125-126-127-128-129-99-100-101-102-103-104-105-106-107-108-109-110-111-112-113-114 p115-18 p80-93-92 p81-82-83-84-85-86-87-88-89-90-91-92 p71-70-69-68-67-66-79-78 p77-76-75-74-73-72-71 p192-191 p33-192 p35-162 p34-35 p33-34 p33-63 p35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63 p64-191 p163-65 p191-190 p164-163-162 p99-16 p1-114 p456-217 p449-448 p50-190 p331-332 p164-187 p93-188 p191-216 p67-216 p380-282-315-281-267 p408-281 p433-408 p433-284 p285-420-407 p147-50 p49-65-98-64 p379-380 p408-409 p379-252 p250-409 p280-279-278-277-276-275-274-273-272-271-270-269-268 p280-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265 p266-265 p363-266-381 p265-362 p363-364-365-366-367-368-369-370-371-372-373-374-375-376-377-347-348-349-350-351-352-353-354-355-356-357-358 p0-449 p381-404-309-308 p307-308 p306-307 p116-117 p282-266 p385-261-358-359-360-361-362-363-332 p457-452-440-469-472-461-464-436-445-448 p115-146-49-164-165-166-167-168-169-170-171-172-173-174-161-162 p81-80 p190-189-202-201-200-199-198-197-196-195-194-193-192 p77-78 p293-294-295-296-283-284-285-286-287-288-289-290-291-292-293 p409-410-411-412-413-414-415-416-417-418-419-406-407-267-364-331 p456-453-439-468-473-460-465-435-444-449 p114-147-148-149-150-151-152-153-154-155-156-157-158-159-160-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146 p379-378-391-390-389-388-387-386-385-384-383-382-381 p457-456 p348-316 p348-251 p34-131 p99-131 p68-203-190 p163-188 p405-380 p405-310 p92-187 p407-408 p380-381 p432-409 p283-432 p379-392 p313-251 p175-80 p175-162 p215-66 p192-215" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Speciality/Speciality_02/CreateArchLR/blast1` — `blast`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=1024)]: `group` = "124-125 315-316 382 384-385 387-388 390-391 393-395 397-399 401-402 404-405 407-408 410" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/blast9` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "94-95 283-284" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_02/CreateArchLR/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid" · `rect_center0` = 0.1824453694280237 0.7416732013225555 · `rect_size0` = 0.35355182038620114 0.49693673849105835

#### `/Speciality/Speciality_02/CreateArchLR/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "94-95 283-284" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "seam1 p266-265 p266-265  p266-265 p266-265 p361-266" · `alignments` = 19 · `layoutseamgroup` = "seam1 p266-265 p266-265  p266-265 p266-265 p361-266" · `lalignments` = 8 · `bboxcenter` = 1.566857635974884 0.5 · `bboxsize` = 0.9810808897018433 1 · `align_group0` = "188v0 188v3 189v0 189v3 190v0 190v3 191v0 191v3 192v0 192v3 193v0 193v3 194v0 194v3 195v0 195v3 196v0 196v3 197v0 197v3 198v0 198v3 199v0 199v3 200v0 200v3 201v0 201v3 202v0 202v3 " · `align_axis0` = "uaxis" · `align_group1` = "187v0 187v3 204v0 204v3 205v0 205v3 206v0 206v3 207v0 207v3 208v0 208v3 209v0 209v3 210v0 210v3 211v0 211v3 212v0 212v3 213v0 213v3 214v0 214v3 215v0 215v3 216v0 216v3 217v0 217v3 " · `align_axis1` = "uaxis" · `align_group2` = "1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "0v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 " · `align_axis3` = "uaxis" · `align_group4` = "78v1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0 " · `align_axis4` = "uaxis" · `align_group5` = "64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 73v0-1 74v0-1 75v0-1 76v0 93v0-1 " · `align_axis5` = "uaxis" · `align_group6` = "251v0 251v3 252v0 252v3 253v0 253v3 254v0 254v3 255v0 255v3 256v0 256v3 257v0 257v3 258v0 258v3 280v2 " · `align_axis6` = "uaxis" · `align_group7` = "265v0 265v2 266v0 266v3 267v0 267v3 268v0 268v3 269v0 269v3 270v0 270v3 271v0 271v3 272v0 272v3 273v0 273v3 274v0 274v3 275v0 275v3 276v0 276v3 277v0 277v3 278v0 " · `align_axis7` = "uaxis" · `lalign_group0` = "188v0 188v3 189v0 189v3 190v0 190v3 191v0 191v3 192v0 192v3 193v0 193v3 194v0 194v3 195v0 195v3 196v0 196v3 197v0 197v3 198v0 198v3 199v0 199v3 200v0 200v3 201v0 201v3 202v0 202v3 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "187v0 187v3 204v0 204v3 205v0 205v3 206v0 206v3 207v0 207v3 208v0 208v3 209v0 209v3 210v0 210v3 211v0 211v3 212v0 212v3 213v0 213v3 214v0 214v3 215v0 215v3 216v0 216v3 217v0 217v3 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "0v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 " · `lalign_axis3` = "uaxis" · `lalign_group4` = "78v1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0 " · `lalign_axis4` = "uaxis" · `lalign_group5` = "64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 73v0-1 74v0-1 75v0-1 76v0 93v0-1 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "251v0 251v3 252v0 252v3 253v0 253v3 254v0 254v3 255v0 255v3 256v0 256v3 257v0 257v3 258v0 258v3 280v2 " · `lalign_axis6` = "uaxis" · `lalign_group7` = "265v0 265v2 266v0 266v3 267v0 267v3 268v0 268v3 269v0 269v3 270v0 270v3 271v0 271v3 272v0 272v3 273v0 273v3 274v0 274v3 275v0 275v3 276v0 276v3 277v0 277v3 278v0 " · `lalign_axis7` = "uaxis" · `align_group8` = "96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 " · `align_axis8` = "uaxis" · `align_group9` = "108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 161v2-3 162v2-3 163v2-3 164v2-3 165v2-3 166v2-3 167v2-3 168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 " · `align_axis9` = "uaxis" · `align_group10` = "283v0 283v3 284v0 284v3 285v0 285v3 286v0 286v3 287v0 287v3 288v0 288v3 289v0 289v3 290v0 290v3 291v0 291v3 292v0 292v3 293v0 293v3 294v0 294v3 362v1-2 363v1-2 364v1-2 365v1-2 366v1-2 367v1-2 368v1-2 369v1-2 370v1-2 371v1-2 372v1-2 373v1-2 " · `align_axis10` = "uaxis" · `align_group11` = "259v0 259v3 260v0 260v3 261v0 261v3 262v0 262v3 263v0 263v2 " · `align_axis11` = "uaxis" · `align_group12` = "143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 156v0-1 157v0-1 " · `align_axis12` = "uaxis" · `align_group13` = "128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 158v0-1 " · `align_axis13` = "uaxis" · `align_group14` = "348v0 348v3 349v0 349v3 350v0 350v3 351v0 351v3 352v0 352v3 353v0 353v3 354v0 354v3 355v0 355v3 356v0 356v3 357v0 357v3 358v0 358v3 359v0 359v3 " · `align_axis14` = "uaxis" · `align_group15` = "78v1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0 " · `align_axis15` = "uaxis" · `align_group16` = "78v2 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2 " · `align_axis16` = "uaxis" · `align_group17` = "295v1-2 296v1-2 297v1-2 298v1-2 299v1-2 300v1-2 301v1-2 302v1-2 303v1-2 304v1-2 305v1-2 306v1-2 308v1-2 " · `align_axis17` = "uaxis" · `align_group18` = "0v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v2-3 " · `align_axis18` = "uaxis"

#### `/Speciality/Speciality_02/CreateArchLR/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid" · `rect_center0` = 0.5 0.25 · `rect_size0` = 1 0.5

#### `/Speciality/Speciality_02/CreateArchLR/blast8` — `blast`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=1024)]: `group` = "124-125 315-316 382 384-385 387-388 390-391 393-395 397-399 401-402 404-405 407-408 410" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Speciality/Speciality_02/CreateArchLR/uvedit1` — `uvedit`
- inputs: 0 ← `uvflatten2`
- extra files (locked/stashed data?): uvedit1.gdelta
- parms [defaults: consensus(n=11)]: `group` = "1v2-3 3v1-2 5v1-2 7v1-2 9v1-2 11v1-2 12 13v0 13v3 17v0 17v3 18v1-2 21v0 21v3 23v0 23v3 " · `grouptype` = "vertices" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1.1806837914032537 1 · `shear` = 0 0 0 · `p` = 0.003227364271879196 0.4255995750427246 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state" · `uvsew` = "off" · `apply` = 0 · `clearall` = 0

#### `/Speciality/Speciality_02/CreateArchLR/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `uvedit1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid" · `rect_center0` = 0.6836175173521042 0.7488939613103867 · `rect_size0` = 0.6327649056911469 0.5022120773792267

#### `/Speciality/Speciality_02/CreateArchLR/merge4` — `merge`
- inputs: 0 ← `uvlayout3`; 1 ← `uvlayout2`; 2 ← `uvlayout4`

#### `/Speciality/Speciality_02/CreateArchLR/normal5` — `normal`
- inputs: 0 ← `merge4`
- extra files (locked/stashed data?): normal5.data
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/Speciality/Speciality_02/CreateArchLR/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Speciality/Speciality_02/CreateArchLR/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/Speciality/Speciality_02/CreateArchLR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorWood

#### `/Speciality/Speciality_02/CreateArchLR/color3` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../SpecialityDoorColorr")` ƒ`ch("../../../../SpecialityDoorColorg")` ƒ`ch("../../../../SpecialityDoorColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateArchLR/output0` — `output` [display, render]
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02/CreateArchLR/subnet1` (2 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2` — `subnet`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2` (9 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p113-114 p122-121-120-119-118-117-116-115-114 p113-112-111-110 p123-110 p122-123 p97-98-99-100-101-102-103-104-105-106-107-108-109-125-97 p52-53-54-55-56-57-58-59-60-61-62-63-64-65-35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51 p52-51" · `grouptype` = "edges" · `offset` = 0.016 · `filletshape` = "chamfer" · `divisions` = 1

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 101 · `grouptype` = "points" · `t` = 0 -0.017343997955322266 0 · `s` = 1 1 1 · `p` = 5.000000476837158 3.3930001258850098 9.649998664855957 · `leadislandhint` = 101 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/mirror3` — `mirror`
- inputs: 0 ← `edit1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 0 9.800000190734863 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/reverse1` — `reverse`
- inputs: 0 ← `mirror3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/merge4` — `merge`
- inputs: 0 ← `edit1`; 1 ← `reverse1`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=157)]: `divisions` = 3 · `srcgroup` = "p17-97 p34-17 p98-34" · `dstgroup` = p318-238-255-319

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/edit3` — `edit`
- inputs: 0 ← `polybridge1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 385-387 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1.6194298814837331 · `p` = 5 1.5124999284744263 9.800000190734863 · `leadislandhint` = 387 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/polyextrude16` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = 385-387 · `dist` = 0.021921634674072266 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1` (10 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2` — `subnet`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-159 · `grouptype` = "points" · `t` = 0 0 0.10000038146972656 · `s` = 1 1 1 · `p` = 4.997221946716309 3.893184185028076 9.5 · `leadislandhint` = 159 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "65-66 95 97" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 97 · `grouptype` = "points" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "64 95" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=157)]: `divisions` = 2 · `srcgroup` = p127-126-97-68 · `dstgroup` = "p123-125 p122-123 p124-122"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polybridge1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 160 · `grouptype` = "points" · `t` = 0.0030722618103027344 0.07496213912963867 0 · `s` = 1 1 1 · `p` = 4.999705791473389 4.579273223876953 9.649999618530273 · `leadislandhint` = 160 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/fuse2` — `fuse::2.0` [display, render]
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

### Network `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2` (16 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/reverse3` — `reverse`
- inputs: 0 ← `subnet1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/blast1` — `blast`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1024)]: `group` = 31 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/blast8` — `blast`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1024)]: `group` = 31 · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/reverse4` — `reverse`
- inputs: 0 ← `blast8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/normal2` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.157 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/knife2` — `knife`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.900000095367432 3.945117473602295 9.551262855529785 · `dir` = -1 6.123234262925839e-17 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.099999904632568 3.9000000953674316 9.551262855529785 · `dir` = -1 6.123234262925839e-17 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = "32 36" · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/reverse6` — `reverse`
- inputs: 0 ← `blast1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/merge4` — `merge`
- inputs: 0 ← `reverse6`; 1 ← `polyextrude17`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2149)]: `group` = "p0-17 p34-18" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `polyextrude18`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 186 · `grouptype` = "points" · `t` = -0.020446300506591797 0.015457630157470703 0 · `s` = 1 1 1 · `p` = 5.12044620513916 4.373711109161377 9.351263046264648 · `leadislandhint` = 186 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/edit3` — `edit` [display, render]
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit3.data, edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-159 · `grouptype` = "points" · `t` = 0 0 0.14873695373535156 · `s` = 1 1 1 · `p` = 4.997221946716309 3.893184185028076 9.351263046264648 · `leadislandhint` = 159 · `distmetric` = "surface"

### Network `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1` (18 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/blast2` — `blast`
- extra files (locked/stashed data?): blast2.data
- parms [defaults: consensus(n=1024)]: `group` = "54 161 268 375 482 589 696 803 910 1017 1124 1231 1338 1445 1552 1659 1766 1873 1980 2087 2194 2301 2408 2515 2622 2729 2836 2943 3050 3157 3264 3371 3478 3585 3692 3799 3906 4013 4120 4227 4334 4441 4548 4655 4762 4869 4976 5083 5190 5297 5404 5511 5618 5725 5832 5939 6046 6153 6260 6367 6474 6581 6688 6795 6902 7009" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 5 3 0 · `dir` = 0 1 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=160)]: `group` = "p67-66 p0-1"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = "p66-67 p71-70 p75-74 p79-78 p83-82 p87-86 p91-90 p95-94 p99-98 p103-102 p107-106 p111-110 p115-114 p119-118 p123-122"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=1024)]: `group` = "0-30 32" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/mirror1` — `mirror`
- inputs: 0 ← `blast4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 4.938044548034668 9.5271577835083 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `blast4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `mirror1`

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p35-34 · `dstgroup` = p70-71

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = p1-35-69-37-39-41-43-45-47-49-51-53-55-57-59-61-63-65-67-33-31-29-27-25-23-21-19-17-15-13-11-9-7-5-3-1 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = 0 · `inset` = 0.236 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = -0.14873695373535156 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0027780532836914063 0 -0.3988618850708008 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 6.24647331237793 3 10.098861694335938

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1024)]: `group` = 0-34 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = 0.00289154052734375 -0.10994386672973633 0 · `s` = 1 1 1 · `p` = 3.753413200378418 3.1099438667297363 9.699999809265137 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchLR/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve4` — `dissolve::2.0` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=160)]: `group` = "p18-51 p0-52"

### Network `/Speciality/Speciality_02/CreateArchHR` (28 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=2149)]: `group` = 337-349 · `dist` = 0.04302215576171875 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=385)]: `group` = "p413-411-408-407-431-429-427-425-423-421-419-417-415-413 p412-414-416-418-420-422-424-426-428-430-432-410-409-412" · `grouptype` = "edges" · `offset` = 0.008 · `filletshape` = "round" · `divisions` = 4

#### `/Speciality/Speciality_02/CreateArchHR/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = p361-362-363-364-365-366-367-368-369-359-360-361 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4

#### `/Speciality/Speciality_02/CreateArchHR/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=385)]: `group` = "p339-125-148-173-209-184-124 p127-185-210-174-149-126-338 p341-129-152-177-213-188-130 p131-189-214-178-153-128-340 p354-318-316-314-312-310-308-306-304-302-300-298-296-294-292-290-247 p248-291-293-295-297-299-301-303-305-307-309-311-313-315-317-319-353 p351-284-282-280-278-276-274-272-270-268-266-264-262-260-258-256-249 p250-257-259-261-263-265-267-269-271-273-275-277-279-281-283-285-352 p232-321-323 p288-286-241 p242-287-289 p322-320-243 p244-235 p255-236 p254-237 p238-253" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 2

#### `/Speciality/Speciality_02/CreateArchHR/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=385)]: `group` = "p115-109-333 p108-334 p114-108 p331-105 p111-105 p332-106 p113-106 p107-324 p107-112" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 2

#### `/Speciality/Speciality_02/CreateArchHR/mirror2` — `mirror`
- inputs: 0 ← `polybevel4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 4.9059648513793945 10.01428508758545 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateArchHR/mirror3` — `mirror`
- inputs: 0 ← `mirror2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5.98256778717041 3.0030786991119385 9.800000190734863 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateArchHR/reverse1` — `reverse`
- inputs: 0 ← `mirror3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchHR/merge4` — `merge`
- inputs: 0 ← `mirror2`; 1 ← `reverse1`

#### `/Speciality/Speciality_02/CreateArchHR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_02/CreateArchHR/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `packbetween` = "on" · `padding` = 4 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Speciality/Speciality_02/CreateArchHR/null1` — `null`
- inputs: 0 ← `uvlayout1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/blast1` — `blast`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1024)]: `group` = "78-81 105 113 136 208 227 264-266 305-307 321-322 666-667 670-671 734-735 738-739 742-743 746-750 753-754 757-758 760 763 842-845 869 877 900 972 991 1028-1030 1069-1071 1085-1086 1430-1431 1434-1435 1498-1499 1502-1503 1506-1507 1510-1514 1517-1518 1521-1522 1524 1527 1606-1609 1633 1641 1664 1736 1755 1792-1794 1833-1835 1849-1850 2194-2195 2198-2199 2262-2263 2266-2267 2270-2271 2274-2278 2281-2282 2285-2286 2288 2291 2370-2373 2397 2405 2428 2500 2519 2556-2558 2597-2599 2613-2614 2958-2959 2962-2963 3026-3027 3030-3031 3034-3035 3038-3042 3045-3046 3049-3050 3052 3055" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/blast2` — `blast`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1024)]: `group` = "78-81 105 113 136 208 227 264-266 305-307 321-322 666-667 670-671 734-735 738-739 742-743 746-750 753-754 757-758 760 763 842-845 869 877 900 972 991 1028-1030 1069-1071 1085-1086 1430-1431 1434-1435 1498-1499 1502-1503 1506-1507 1510-1514 1517-1518 1521-1522 1524 1527 1606-1609 1633 1641 1664 1736 1755 1792-1794 1833-1835 1849-1850 2194-2195 2198-2199 2262-2263 2266-2267 2270-2271 2274-2278 2281-2282 2285-2286 2288 2291 2370-2373 2397 2405 2428 2500 2519 2556-2558 2597-2599 2613-2614 2958-2959 2962-2963 3026-3027 3030-3031 3034-3035 3038-3042 3045-3046 3049-3050 3052 3055" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0 15 29 42 47 63 76-81 156-157 176-177 295-296 299-302 306 308 321 333 335 346 359 383-385 432-433 458-459 462-463 506-507 510-511 540 551-552 563-564 575-576 587 716-726 741 755 768 773 789 802-807 882-883 902-903 1021-1022 1025-1028 1032 1034 1047 1059 1061 1072 1085 1109-1111 1158-1159 1184-1185 1188-1189 1232-1233 1236-1237 1266 1277-1278 1289-1290 1301-1302 1313 1442-1452 1467 1481 1494 1499 1515 1528-1533 1608-1609 1628-1629 1747-1748 1751-1754 1758 1760 1773 1785 1787 1798 1811 1835-1837 1884-1885 1910-1911 1914-1915 1958-1959 1962-1963 1992 2003-2004 2015-2016 2027-2028 2039 2168-2178 2193 2207 2220 2225 2241 2254-2259 2334-2335 2354-2355 2473-2474 2477-2480 2484 2486 2499 2511 2513 2524 2537 2561-2563 2610-2611 2636-2637 2640-2641 2684-2685 2688-2689 2718 2729-2730 2741-2742 2753-2754 2765 2894-2903" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/merge1` — `merge`
- inputs: 0 ← `blast4`; 1 ← `blast2`

#### `/Speciality/Speciality_02/CreateArchHR/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateArchHR/blast3` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0 15 29 42 47 63 76-81 156-157 176-177 295-296 299-302 306 308 321 333 335 346 359 383-385 432-433 458-459 462-463 506-507 510-511 540 551-552 563-564 575-576 587 716-726 741 755 768 773 789 802-807 882-883 902-903 1021-1022 1025-1028 1032 1034 1047 1059 1061 1072 1085 1109-1111 1158-1159 1184-1185 1188-1189 1232-1233 1236-1237 1266 1277-1278 1289-1290 1301-1302 1313 1442-1452 1467 1481 1494 1499 1515 1528-1533 1608-1609 1628-1629 1747-1748 1751-1754 1758 1760 1773 1785 1787 1798 1811 1835-1837 1884-1885 1910-1911 1914-1915 1958-1959 1962-1963 1992 2003-2004 2015-2016 2027-2028 2039 2168-2178 2193 2207 2220 2225 2241 2254-2259 2334-2335 2354-2355 2473-2474 2477-2480 2484 2486 2499 2511 2513 2524 2537 2561-2563 2610-2611 2636-2637 2640-2641 2684-2685 2688-2689 2718 2729-2730 2741-2742 2753-2754 2765 2894-2903" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/color2` — `color`
- inputs: 0 ← `blast3`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateArchHR/merge5` — `merge`
- inputs: 0 ← `color2`; 1 ← `color1`

#### `/Speciality/Speciality_02/CreateArchHR/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/Speciality/Speciality_02/CreateArchHR/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Speciality/Speciality_02/CreateArchHR/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/Speciality/Speciality_02/CreateArchHR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorWood

#### `/Speciality/Speciality_02/CreateArchHR/color3` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../SpecialityDoorColorr")` ƒ`ch("../../../../SpecialityDoorColorg")` ƒ`ch("../../../../SpecialityDoorColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateArchHR/output1` — `output` [display, render]
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1` (9 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/knife1` — `knife`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 5 2.468867063522339 9.81411075592041 · `dir` = -1 6.123234262925839e-17 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 4.382187843322754 2.467942476272583 9.800000190734863 · `dir` = -6.123234262925839e-17 -1.1920928955078125e-7 1

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0 · `inset` = 0.1 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = 325 · `dist` = -0.027993202209472656 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=2149)]: `group` = 367 · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude18`
- parms [defaults: consensus(n=1024)]: `group` = "42 327 341 355" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/edit1` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 409 · `grouptype` = "points" · `t` = -0.0012326240539550781 -0.005777835845947266 0 · `s` = 1 1 1 · `p` = 4.281595706939697 3.465444564819336 9.900001525878906 · `leadislandhint` = 409 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `edit1`
- extra files (locked/stashed data?): fuse1.data
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3` (12 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = 435e0:0.911255 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 483e2:0.904317 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 453e0:0.884678 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 521e2:0.872242 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 566e1:0.486324 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 542e1:0.535265 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/blast1` — `blast`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=1024)]: `group` = "621 625 633 637 645 649 657 661 669 673 681 685 693 697" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "609 613" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = "435-466 468 470-471 473 475-476 520 524 528 530 532 534 536 538 540 542 544 546 548 550 552 554 556 558 560 562 564 566 568 570 572 574 576 578 580 582 584 586 588 590 592 596 600 602" · `dist` = 0.014284133911132813 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/edit1` — `edit`
- inputs: 0 ← `polyextrude16`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "73 260 451 453 633-634 684-685 930-931 934-935" · `grouptype` = "points" · `t` = 0.0014793872833251953 0 0 · `s` = 1 1 1 · `p` = 3.7822742462158203 2.9318289756774902 9.80714225769043 · `leadislandhint` = 935 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/blast8` — `blast` [display, render]
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = "749 754 761 763 835 840 847 849" · `negate` = "off"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1` (7 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/knife1` — `knife`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 3.200000047683716 9.800000190734863 · `dir` = -6.123234262925839e-17 -1 -4.758703227824074e-17

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 3.063373327255249 9.800000190734863 · `dir` = -6.123234262925839e-17 -1 -4.758703227824074e-17

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.002384662628174 3.084275722503662 9.800000190734863 · `dir` = -6.123234262925839e-17 -1 -4.758703227824074e-17

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 3.174999952316284 9.800000190734863 · `dir` = -6.123234262925839e-17 -1 -4.758703227824074e-17

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2149)]: `group` = "415 418-419 425 433-434" · `dist` = 0.02822113037109375 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3` (19 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p97-17-34-98 p319-255-238-318" · `grouptype` = "edges" · `offset` = 0.018 · `filletshape` = "round" · `divisions` = 1

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/edit1` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 17 217 234" · `grouptype` = "points" · `t` = 0 0.01726841926574707 0 · `s` = 1 1 1 · `p` = 5 3.0250000953674316 9.800000190734863 · `leadislandhint` = 234 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = "p449-447-444-445 p448-446-443-442" · `grouptype` = "edges" · `offset` = 0.009 · `filletshape` = "chamfer" · `divisions` = 1

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/seam1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p309-310-297-298-299-300-301-302-303-304-305-306 p233-316 p331-218 p235-332 p234-457 p448-17 p114-115-116 p117-118-119-120-121-122-123-124-125-126-127-128-129-99-100-101-102-103-104-105-106-107-108-109-110-111-112-113-114 p115-18 p80-93-92 p81-82-83-84-85-86-87-88-89-90-91-92 p71-70-69-68-67-66-79-78 p77-76-75-74-73-72-71 p192-191 p33-192 p35-162 p34-35 p33-34 p33-63 p35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63 p64-191 p163-65 p191-190 p164-163-162 p99-16 p1-114 p456-217 p449-448 p50-190 p331-332 p164-187 p93-188 p191-216 p67-216 p380-282-315-281-267 p408-281 p433-408 p433-284 p285-420-407 p147-50 p49-65-98-64 p379-380 p408-409 p379-252 p250-409 p280-279-278-277-276-275-274-273-272-271-270-269-268 p280-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265 p266-265 p363-266-381 p265-362 p363-364-365-366-367-368-369-370-371-372-373-374-375-376-377-347-348-349-350-351-352-353-354-355-356-357-358 p0-449 p381-404-309-308 p307-308 p306-307 p116-117 p282-266 p385-261-358-359-360-361-362-363-332 p457-452-440-469-472-461-464-436-445-448 p115-146-49-164-165-166-167-168-169-170-171-172-173-174-161-162 p81-80 p190-189-202-201-200-199-198-197-196-195-194-193-192 p77-78 p293-294-295-296-283-284-285-286-287-288-289-290-291-292-293 p409-410-411-412-413-414-415-416-417-418-419-406-407-267-364-331 p456-453-439-468-473-460-465-435-444-449 p114-147-148-149-150-151-152-153-154-155-156-157-158-159-160-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146 p379-378-391-390-389-388-387-386-385-384-383-382-381 p457-456 p348-316 p348-251 p34-131 p99-131 p68-203-190 p163-188 p405-380 p405-310 p92-187 p407-408 p380-381 p432-409 p283-432 p379-392 p313-251 p175-80 p175-162 p215-66 p192-215" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/blast1` — `blast`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=1024)]: `group` = "124-125 315-316 382 384-385 387-388 390-391 393-395 397-399 401-402 404-405 407-408 410" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/blast9` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "94-95 283-284" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid" · `rect_center0` = 0.1824453694280237 0.7416732013225555 · `rect_size0` = 0.35355182038620114 0.49693673849105835

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "94-95 283-284" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "seam1 p266-265 p266-265  p266-265 p266-265 p361-266" · `alignments` = 19 · `layoutseamgroup` = "seam1 p266-265 p266-265  p266-265 p266-265 p361-266" · `lalignments` = 8 · `bboxcenter` = 1.566857635974884 0.5 · `bboxsize` = 0.9810808897018433 1 · `align_group0` = "188v0 188v3 189v0 189v3 190v0 190v3 191v0 191v3 192v0 192v3 193v0 193v3 194v0 194v3 195v0 195v3 196v0 196v3 197v0 197v3 198v0 198v3 199v0 199v3 200v0 200v3 201v0 201v3 202v0 202v3 " · `align_axis0` = "uaxis" · `align_group1` = "187v0 187v3 204v0 204v3 205v0 205v3 206v0 206v3 207v0 207v3 208v0 208v3 209v0 209v3 210v0 210v3 211v0 211v3 212v0 212v3 213v0 213v3 214v0 214v3 215v0 215v3 216v0 216v3 217v0 217v3 " · `align_axis1` = "uaxis" · `align_group2` = "1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "0v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 " · `align_axis3` = "uaxis" · `align_group4` = "78v1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0 " · `align_axis4` = "uaxis" · `align_group5` = "64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 73v0-1 74v0-1 75v0-1 76v0 93v0-1 " · `align_axis5` = "uaxis" · `align_group6` = "251v0 251v3 252v0 252v3 253v0 253v3 254v0 254v3 255v0 255v3 256v0 256v3 257v0 257v3 258v0 258v3 280v2 " · `align_axis6` = "uaxis" · `align_group7` = "265v0 265v2 266v0 266v3 267v0 267v3 268v0 268v3 269v0 269v3 270v0 270v3 271v0 271v3 272v0 272v3 273v0 273v3 274v0 274v3 275v0 275v3 276v0 276v3 277v0 277v3 278v0 " · `align_axis7` = "uaxis" · `lalign_group0` = "188v0 188v3 189v0 189v3 190v0 190v3 191v0 191v3 192v0 192v3 193v0 193v3 194v0 194v3 195v0 195v3 196v0 196v3 197v0 197v3 198v0 198v3 199v0 199v3 200v0 200v3 201v0 201v3 202v0 202v3 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "187v0 187v3 204v0 204v3 205v0 205v3 206v0 206v3 207v0 207v3 208v0 208v3 209v0 209v3 210v0 210v3 211v0 211v3 212v0 212v3 213v0 213v3 214v0 214v3 215v0 215v3 216v0 216v3 217v0 217v3 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "0v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 " · `lalign_axis3` = "uaxis" · `lalign_group4` = "78v1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0 " · `lalign_axis4` = "uaxis" · `lalign_group5` = "64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 73v0-1 74v0-1 75v0-1 76v0 93v0-1 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "251v0 251v3 252v0 252v3 253v0 253v3 254v0 254v3 255v0 255v3 256v0 256v3 257v0 257v3 258v0 258v3 280v2 " · `lalign_axis6` = "uaxis" · `lalign_group7` = "265v0 265v2 266v0 266v3 267v0 267v3 268v0 268v3 269v0 269v3 270v0 270v3 271v0 271v3 272v0 272v3 273v0 273v3 274v0 274v3 275v0 275v3 276v0 276v3 277v0 277v3 278v0 " · `lalign_axis7` = "uaxis" · `align_group8` = "96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 " · `align_axis8` = "uaxis" · `align_group9` = "108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 161v2-3 162v2-3 163v2-3 164v2-3 165v2-3 166v2-3 167v2-3 168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 " · `align_axis9` = "uaxis" · `align_group10` = "283v0 283v3 284v0 284v3 285v0 285v3 286v0 286v3 287v0 287v3 288v0 288v3 289v0 289v3 290v0 290v3 291v0 291v3 292v0 292v3 293v0 293v3 294v0 294v3 362v1-2 363v1-2 364v1-2 365v1-2 366v1-2 367v1-2 368v1-2 369v1-2 370v1-2 371v1-2 372v1-2 373v1-2 " · `align_axis10` = "uaxis" · `align_group11` = "259v0 259v3 260v0 260v3 261v0 261v3 262v0 262v3 263v0 263v2 " · `align_axis11` = "uaxis" · `align_group12` = "143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 156v0-1 157v0-1 " · `align_axis12` = "uaxis" · `align_group13` = "128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 158v0-1 " · `align_axis13` = "uaxis" · `align_group14` = "348v0 348v3 349v0 349v3 350v0 350v3 351v0 351v3 352v0 352v3 353v0 353v3 354v0 354v3 355v0 355v3 356v0 356v3 357v0 357v3 358v0 358v3 359v0 359v3 " · `align_axis14` = "uaxis" · `align_group15` = "78v1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0 " · `align_axis15` = "uaxis" · `align_group16` = "78v2 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2 " · `align_axis16` = "uaxis" · `align_group17` = "295v1-2 296v1-2 297v1-2 298v1-2 299v1-2 300v1-2 301v1-2 302v1-2 303v1-2 304v1-2 305v1-2 306v1-2 308v1-2 " · `align_axis17` = "uaxis" · `align_group18` = "0v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v2-3 " · `align_axis18` = "uaxis"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid" · `rect_center0` = 0.5 0.25 · `rect_size0` = 1 0.5

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/blast8` — `blast`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=1024)]: `group` = "124-125 315-316 382 384-385 387-388 390-391 393-395 397-399 401-402 404-405 407-408 410" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvedit1` — `uvedit`
- inputs: 0 ← `uvflatten2`
- extra files (locked/stashed data?): uvedit1.gdelta
- parms [defaults: consensus(n=11)]: `group` = "1v2-3 3v1-2 5v1-2 7v1-2 9v1-2 11v1-2 12 13v0 13v3 17v0 17v3 18v1-2 21v0 21v3 23v0 23v3 " · `grouptype` = "vertices" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1.1806837914032537 1 · `shear` = 0 0 0 · `p` = 0.003227364271879196 0.4255995750427246 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state" · `uvsew` = "off" · `apply` = 0 · `clearall` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `uvedit1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid" · `rect_center0` = 0.6836175173521042 0.7488939613103867 · `rect_size0` = 0.6327649056911469 0.5022120773792267

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/merge4` — `merge`
- inputs: 0 ← `uvlayout3`; 1 ← `uvlayout2`; 2 ← `uvlayout4`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/normal5` — `normal` [display, render]
- inputs: 0 ← `merge4`
- extra files (locked/stashed data?): normal5.data
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1` (2 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2` (9 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p113-114 p122-121-120-119-118-117-116-115-114 p113-112-111-110 p123-110 p122-123 p97-98-99-100-101-102-103-104-105-106-107-108-109-125-97 p52-53-54-55-56-57-58-59-60-61-62-63-64-65-35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51 p52-51" · `grouptype` = "edges" · `offset` = 0.016 · `filletshape` = "chamfer" · `divisions` = 1

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 101 · `grouptype` = "points" · `t` = 0 -0.017343997955322266 0 · `s` = 1 1 1 · `p` = 5.000000476837158 3.3930001258850098 9.649998664855957 · `leadislandhint` = 101 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/mirror3` — `mirror`
- inputs: 0 ← `edit1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 0 9.800000190734863 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/reverse1` — `reverse`
- inputs: 0 ← `mirror3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/merge4` — `merge`
- inputs: 0 ← `edit1`; 1 ← `reverse1`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=157)]: `divisions` = 3 · `srcgroup` = "p17-97 p34-17 p98-34" · `dstgroup` = p318-238-255-319

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/edit3` — `edit`
- inputs: 0 ← `polybridge1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 385-387 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1.6194298814837331 · `p` = 5 1.5124999284744263 9.800000190734863 · `leadislandhint` = 387 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/polyextrude16` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = 385-387 · `dist` = 0.021921634674072266 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1` (10 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-159 · `grouptype` = "points" · `t` = 0 0 0.10000038146972656 · `s` = 1 1 1 · `p` = 4.997221946716309 3.893184185028076 9.5 · `leadislandhint` = 159 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "65-66 95 97" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 97 · `grouptype` = "points" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "64 95" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=157)]: `divisions` = 2 · `srcgroup` = p127-126-97-68 · `dstgroup` = "p123-125 p122-123 p124-122"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polybridge1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 160 · `grouptype` = "points" · `t` = 0.0030722618103027344 0.07496213912963867 0 · `s` = 1 1 1 · `p` = 4.999705791473389 4.579273223876953 9.649999618530273 · `leadislandhint` = 160 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/fuse2` — `fuse::2.0` [display, render]
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2` (16 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/reverse3` — `reverse`
- inputs: 0 ← `subnet1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/blast1` — `blast`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1024)]: `group` = 31 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/blast8` — `blast`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1024)]: `group` = 31 · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/reverse4` — `reverse`
- inputs: 0 ← `blast8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/normal2` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.157 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/knife2` — `knife`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.900000095367432 3.945117473602295 9.551262855529785 · `dir` = -1 6.123234262925839e-17 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.099999904632568 3.9000000953674316 9.551262855529785 · `dir` = -1 6.123234262925839e-17 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = "32 36" · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/reverse6` — `reverse`
- inputs: 0 ← `blast1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/merge4` — `merge`
- inputs: 0 ← `reverse6`; 1 ← `polyextrude17`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2149)]: `group` = "p0-17 p34-18" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `polyextrude18`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 186 · `grouptype` = "points" · `t` = -0.020446300506591797 0.015457630157470703 0 · `s` = 1 1 1 · `p` = 5.12044620513916 4.373711109161377 9.351263046264648 · `leadislandhint` = 186 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/edit3` — `edit` [display, render]
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit3.data, edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-159 · `grouptype` = "points" · `t` = 0 0 0.14873695373535156 · `s` = 1 1 1 · `p` = 4.997221946716309 3.893184185028076 9.351263046264648 · `leadislandhint` = 159 · `distmetric` = "surface"

### Network `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1` (18 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast2` — `blast`
- extra files (locked/stashed data?): blast2.data
- parms [defaults: consensus(n=1024)]: `group` = "54 161 268 375 482 589 696 803 910 1017 1124 1231 1338 1445 1552 1659 1766 1873 1980 2087 2194 2301 2408 2515 2622 2729 2836 2943 3050 3157 3264 3371 3478 3585 3692 3799 3906 4013 4120 4227 4334 4441 4548 4655 4762 4869 4976 5083 5190 5297 5404 5511 5618 5725 5832 5939 6046 6153 6260 6367 6474 6581 6688 6795 6902 7009" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 5 3 0 · `dir` = 0 1 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=160)]: `group` = "p67-66 p0-1"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = "p66-67 p71-70 p75-74 p79-78 p83-82 p87-86 p91-90 p95-94 p99-98 p103-102 p107-106 p111-110 p115-114 p119-118 p123-122"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=1024)]: `group` = "0-30 32" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/mirror1` — `mirror`
- inputs: 0 ← `blast4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 4.938044548034668 9.5271577835083 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `blast4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `mirror1`

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p35-34 · `dstgroup` = p70-71

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = p1-35-69-37-39-41-43-45-47-49-51-53-55-57-59-61-63-65-67-33-31-29-27-25-23-21-19-17-15-13-11-9-7-5-3-1 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = 0 · `inset` = 0.236 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = -0.14873695373535156 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0027780532836914063 0 -0.3988618850708008 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 6.24647331237793 3 10.098861694335938

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1024)]: `group` = 0-34 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = 0.00289154052734375 -0.10994386672973633 0 · `s` = 1 1 1 · `p` = 3.753413200378418 3.1099438667297363 9.699999809265137 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateArchHR/subnet1/subnet3/subnet1/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve4` — `dissolve::2.0` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=160)]: `group` = "p18-51 p0-52"

### Network `/Speciality/Speciality_02/CreateMainDoor` (6 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoor/subnet4` — `subnet`

#### `/Speciality/Speciality_02/CreateMainDoor/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_02/CreateMainDoor/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- extra files (locked/stashed data?): uvlayout1.data
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Speciality/Speciality_02/CreateMainDoor/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/Speciality/Speciality_02/CreateMainDoor/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorWood

#### `/Speciality/Speciality_02/CreateMainDoor/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02/CreateMainDoor/subnet4` (9 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/normal1` — `normal`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2149)]: `group` = p23-24-25-26-27-10-11-12-13-18-19-20-21-22-14-15-16-17-23 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.15000057220458984 · `pivot` = -1 1.5 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/mirror1` — `mirror`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 0 9.800000190734863 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/blast1` — `blast`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=1024)]: `group` = 212-229 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/reverse1` — `reverse`
- inputs: 0 ← `blast1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/merge1` — `merge`
- inputs: 0 ← `polyextrude2`; 1 ← `reverse1`

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/polybevel1` — `polybevel::3.0` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=385)]: `group` = "p223-224-225-226-227 p236-237-238-239-222-223 p227-228-229-230-231-232-233-234-235-236 p27-26-25-24-23 p18-13-12-11-10-27 p23-17-16-15-14-22-21-20-19-18 p227-23 p27-223 p18-236 p232-22" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

### Network `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1` (22 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1.6 2.4 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 4 · `cols` = 3

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/transform13` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/transform14` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = 5 0.4000000059604645 9.699999809265137 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=2149)]: `group` = "p8-11 p5-8 p2-5 p3-0 p6-3 p9-6" · `dist` = 0.19999980926513672 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = p16-0-1-2-15 · `dist` = 0.4000000059604645 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "p9-19 p10-9 p11-10 p12-11" · `dist` = 0.19999980926513672 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "p12-29 p13-12 p14-13 p15-14 p20-15 p16-24 p17-16 p18-17 p19-18 p25-19" · `dist` = 0.24369525909423828 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/blast3` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 0-19 · `negate` = "on"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = 0-5 · `splittype` = "elements" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = 14-19 · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = 38-43 · `dist` = -0.1 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = 62-67 · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = 86-91 · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = 110-115 · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = 134-139 · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = 158-163 · `dist` = -0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/blast6` — `blast`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=1024)]: `group` = 0-13 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/blast7` — `blast`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=1024)]: `group` = 0-13 · `negate` = "on"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/merge2` — `merge`
- inputs: 0 ← `blast7`; 1 ← `blast6`

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/edit2` — `edit`
- inputs: 0 ← `merge2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 64-87 · `grouptype` = "points" · `t` = 0 0 0.05000114440917969 · `s` = 1 1 1 · `p` = 5 1.6000001430511475 9.59999942779541 · `leadislandhint` = 87 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/transform1` — `xform`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.17500019073486328 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_02/CreateMainDoor/subnet4/subnet1/reverse2` — `reverse` [display, render]
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/Speciality/Speciality_02/CreateMainDoorHR` (24 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1` — `subnet`

#### `/Speciality/Speciality_02/CreateMainDoorHR/mirror2` — `mirror`
- inputs: 0 ← `subnet1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 0 9.800000190734863 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateMainDoorHR/reverse1` — `reverse`
- inputs: 0 ← `mirror2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateMainDoorHR/merge4` — `merge`
- inputs: 0 ← `subnet1`; 1 ← `reverse1`

#### `/Speciality/Speciality_02/CreateMainDoorHR/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = p1065-1081-1073-955-637-636-759-767-751-743-635-738-776-783-741-631-630-629-628-794-801-815-808-634-749-757-773-765-633-632-952-1079-1087-1071-1063-953-1117-1123-1111-1105-948-949-950-951-1055-1096-1090-1053-954-1057-1065 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.14999771118164063 · `pivot` = 1.0000004768371582 1.5000001192092896 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/normal1` — `normal`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/connSeam1` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p16-2 p7-125 p141-2 p133-149 p205-204 p219-218-141 p205-125 p204-133 p219-149 p323-16 p439-327 p323-455 p463-447 p512-513 p526-527 p455-526 p439-513 p447-512 p463-527 p624-638 p747-629 p624-763 p771-755 p826-827 p840-841 p763-840 p747-827 p755-826 p771-841 p638-945 p949-1061 p1077-945 p1069-1085 p1135-1134 p1149-1148-1077 p1135-1061 p1134-1069 p1149-1085 p7-629 p327-949 p3-17 p124-8 p3-140 p148-132 p202-203 p216-217 p140-216 p124-203 p132-202 p148-217 p17-324 p328-438 p454-324 p446-462 p511-510 p525-524-454 p511-438 p510-446 p525-462 p639-625 p630-746 p762-625 p754-770 p825-824 p839-838-762 p825-746 p824-754 p839-770 p946-639 p1060-950 p946-1076 p1084-1068 p1132-1133 p1146-1147 p1076-1146 p1060-1133 p1068-1132 p1084-1147 p630-8 p950-328 p1-0 p126-6 p0-142 p150-134 p206-207 p220-221 p142-220 p126-207 p134-206 p150-221 p322-1 p326-440 p456-322 p448-464 p515-514 p529-528-456 p515-440 p514-448 p529-464 p622-623 p628-748 p764-622 p756-772 p829-828 p843-842-764 p829-748 p828-756 p843-772 p623-944 p1062-948 p944-1078 p1086-1070 p1136-1137 p1150-1151 p1078-1150 p1062-1137 p1070-1136 p1086-1151 p6-628 p948-326 p4-5 p123-9 p4-139 p147-131 p198-199 p214-215 p139-214 p123-199 p131-198 p147-215 p5-325 p329-437 p453-325 p445-461 p507-506 p523-522-453 p507-437 p506-445 p523-461 p627-626 p631-745 p761-626 p753-769 p821-820 p837-836-761 p821-745 p820-753 p837-769 p947-627 p1059-951 p947-1075 p1083-1067 p1128-1129 p1144-1145 p1075-1144 p1059-1129 p1067-1128 p1083-1145 p631-9 p951-329 p15-114 p736-637 p230-231 p853-852 p158-165 p787-780 p240-241 p863-862 p117-5 p627-739 p5-17 p639-627 p17-16 p638-639 p16-1 p623-638 p173-187 p809-795 p247-246 p868-869 p1-166 p788-623 p265-264 p886-887 p180-10 p632-802 p293-4 p626-915 p292-5 p627-914 p325-593 p1215-947 p590-324 p946-1212 p17-591 p1213-639 p355-367 p989-977 p366-354 p976-988 p51-39 p661-673 p38-50 p672-660 p52-40 p662-674 p53-41 p663-675 p49-37 p659-671 p285-3 p625-907 p284-17 p639-906 p283-16 p638-905 p106-94-82-70-58-46-34-287-310-22-309-282-2 p285-308-25-311-288-37 p49-61-73-85-97-109 p284-307-24-312-289-36-48-60-72-84-96-108 p283-306-23-313-286-35-47-59-71-83-95-107 p17-291-314-27-321-294-39 p51-63-75-87-99-111 p110-98-86-74-62-50 p38-295-318-26-317-290-3 p590-617-342-618-595-354 p366-378-390-402-414-426 p429-417-405-393-381-369-357-596-619-345-616-593 p428-416-404-392-380-368-356-597-620-344-615-592-5 p427-415-403-391-379-367 p355-594-621-343-614-591 p425-413-401-389-377-365-353-588-611-341-608-585-324 p424-412-400-388-376-364-352-589-612-340-607-584-17 p323-582-609-338-610-587-350-362-374-386-398-410-422 p423-411-399-387-375-363-351-586-613-339-606-583-16 p420-408-396-384-372-360-348-581-604-336-599-576-16 p323-577-600-337-603-580-349-361-373-385-397-409-421 p418-406-394-382-370-358-346-579-602-334-601-574-322 p419-407-395-383-371-359-347-578-605-335-598-575-1-275-298-19-305-278-31-43-55-67-79-91-103 p16-276-299-20-304-281-32-44-56-68-80-92-104 p2-277-300-21-303-280-33-45-57-69-81-93-105 p102-90-78-66-54-42-30-279-302-18-301-274-0" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Speciality/Speciality_02/CreateMainDoorHR/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `connSeam1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_02/CreateMainDoorHR/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- extra files (locked/stashed data?): uvlayout2.data
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `separatoredges` = connSeam1 · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Speciality/Speciality_02/CreateMainDoorHR/blast1` — `blast`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1024)]: `group` = "1 3 5 7 9 11 101-118 121-123 125-127 129-146 148-154 156-157 159-165 167-181 184-186 189-195 198-200 203-249 299 303 307 399-416 419-421 423-425 427-444 446-452 454-455 457-463 465-479 482-484 487-493 496-498 501-548 564 580 597 599 601 603 605 607 697-714 717-719 721-723 725-742 744-750 752-753 755-761 763-777 780-782 785-791 794-796 799-845 895 899 903 995-1012 1015-1017 1019-1021 1023-1040 1042-1048 1050-1051 1053-1059 1061-1075 1078-1080 1083-1089 1092-1094 1097-1144 1160 1176 1192-1204 1207-1229 1232-1241" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/blast2` — `blast`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1024)]: `group` = "1 3 5 7 9 11 101-118 121-123 125-127 129-146 148-154 156-157 159-165 167-181 184-186 189-195 198-200 203-249 299 303 307 399-416 419-421 423-425 427-444 446-452 454-455 457-463 465-479 482-484 487-493 496-498 501-548 564 580 597 599 601 603 605 607 697-714 717-719 721-723 725-742 744-750 752-753 755-761 763-777 780-782 785-791 794-796 799-845 895 899 903 995-1012 1015-1017 1019-1021 1023-1040 1042-1048 1050-1051 1053-1059 1061-1075 1078-1080 1083-1089 1092-1094 1097-1144 1160 1176 1192-1204 1207-1229 1232-1241" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/blast3` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0-6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52 54 56 58 60 62 64 66 68 70 72 74 76 78-81 83 85 87 89 91 93-110 113-114 117-118 121-122 125-126 129-130 133-134 137-138 141-142 145-146 149-150 153-154 157-160 162-163 165-166 168 170 172 174 176 178 180 182 184 186 188 190 192 194 196 198 200 202 204 206 208 210 212 214 216 218 220 222 224 226 228 230 232 234 236 238 240-243 245 247 249 251 253 255-272 274-275 278-279 282-283 286-287 289-290 293-294 297-298 301-302 304-305 308-309 312-313 316-324 326 328 330 332 334 336 338 340 342 344 346 348 350 352 354 356 358 360 362 364 366 368 370 372 374 376 378 380 382 384 386 388 390 392 394 396-399 401 403 405 407 409 411-428 431-432 435-436 439-440 443-444 447-448 451-452 455-456 459-460 463-464 467-468 471-472 475-478 480-481 483-484 486 488 490 492 494 496 498 500 502 504 506 508 510 512 514 516 518 520 522 524 526 528 530 532 534 536 538 540 542 544 546 548 550 552 554 556 558-561 563 565 567 569 571 573-590 592-593 596-597 600-601 604-605 607-608 611-612 615-616 619-620 622-623 626-627 630-631 634-639" · `negate` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0-6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52 54 56 58 60 62 64 66 68 70 72 74 76 78-81 83 85 87 89 91 93-110 113-114 117-118 121-122 125-126 129-130 133-134 137-138 141-142 145-146 149-150 153-154 157-160 162-163 165-166 168 170 172 174 176 178 180 182 184 186 188 190 192 194 196 198 200 202 204 206 208 210 212 214 216 218 220 222 224 226 228 230 232 234 236 238 240-243 245 247 249 251 253 255-272 274-275 278-279 282-283 286-287 289-290 293-294 297-298 301-302 304-305 308-309 312-313 316-324 326 328 330 332 334 336 338 340 342 344 346 348 350 352 354 356 358 360 362 364 366 368 370 372 374 376 378 380 382 384 386 388 390 392 394 396-399 401 403 405 407 409 411-428 431-432 435-436 439-440 443-444 447-448 451-452 455-456 459-460 463-464 467-468 471-472 475-478 480-481 483-484 486 488 490 492 494 496 498 500 502 504 506 508 510 512 514 516 518 520 522 524 526 528 530 532 534 536 538 540 542 544 546 548 550 552 554 556 558-561 563 565 567 569 571 573-590 592-593 596-597 600-601 604-605 607-608 611-612 615-616 619-620 622-623 626-627 630-631 634-639" · `negate` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/merge1` — `merge`
- inputs: 0 ← `blast3`; 1 ← `blast2`

#### `/Speciality/Speciality_02/CreateMainDoorHR/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateMainDoorHR/color2` — `color`
- inputs: 0 ← `blast4`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateMainDoorHR/merge5` — `merge`
- inputs: 0 ← `color2`; 1 ← `color1`

#### `/Speciality/Speciality_02/CreateMainDoorHR/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Speciality/Speciality_02/CreateMainDoorHR/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/Speciality/Speciality_02/CreateMainDoorHR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorWood

#### `/Speciality/Speciality_02/CreateMainDoorHR/color3` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../SpecialityDoorColorr")` ƒ`ch("../../../../SpecialityDoorColorg")` ƒ`ch("../../../../SpecialityDoorColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_02/CreateMainDoorHR/output0` — `output` [display, render]
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_02/CreateMainDoorHR/subnet1` (7 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5` — `subnet`

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `subnet5`
- parms [defaults: consensus(n=2149)]: `group` = "222-226 233 235 237 239 241-254 256 258-260 262 264 266 268 270 277 279 282-291 297 299 302 304 306 308 310 312-314 316-318 320" · `dist` = 0.017747879028320313 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=385)]: `group` = "p40-43-42-41-40 p48-51-50-49-48 p56-59-58-57-56" · `grouptype` = "edges" · `offset` = 0.011 · `filletshape` = "round" · `divisions` = 4

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/knife1` — `knife`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 5 1.5 9.858874320983887 · `dir` = -1 6.123234262925839e-17 0

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/mirror2` — `mirror`
- inputs: 0 ← `knife1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 0 9.875 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/reverse1` — `reverse`
- inputs: 0 ← `mirror2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/merge4` — `merge` [display, render]
- inputs: 0 ← `knife1`; 1 ← `reverse1`

### Network `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5` (15 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4` — `subnet`

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=744)]: `splitloc` = 13e2:0.132253 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 209e0:0.857078 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 212e1:0.130968 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 216e0:0.858857 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 211e1:0.129993 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 230e0:0.138098 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 237e0:0.839067 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 243e2:0.819096 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 250e1:0.844146 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 256e2:0.191708 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = 221e3:0.936404 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = 290e2:0.931819 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 300e2:0.071571 · `pathtype` = "quadcut"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/polysplit15` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit14`
- extra files (locked/stashed data?): polysplit15.data
- parms [defaults: consensus(n=744)]: `splitloc` = 311e0:0.072688 · `pathtype` = "quadcut"

### Network `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4` (22 nodes, context Sop)


#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1.6 2.4 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 4 · `cols` = 3

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/transform13` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/transform14` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = 5 0.4000000059604645 9.699999809265137 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=2149)]: `group` = "p8-11 p5-8 p2-5 p3-0 p6-3 p9-6" · `dist` = 0.19999980926513672 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = p16-0-1-2-15 · `dist` = 0.4000000059604645 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "p9-19 p10-9 p11-10 p12-11" · `dist` = 0.19999980926513672 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "p12-29 p13-12 p14-13 p15-14 p20-15 p16-24 p17-16 p18-17 p19-18 p25-19" · `dist` = 0.24369525909423828 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/blast3` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 0-19 · `negate` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = 0-5 · `splittype` = "elements" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = 14-19 · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = 38-43 · `dist` = -0.1 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = 62-67 · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = 86-91 · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = 110-115 · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = 134-139 · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = 158-163 · `dist` = -0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/blast6` — `blast`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=1024)]: `group` = 0-13 · `negate` = "off"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/blast7` — `blast`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=1024)]: `group` = 0-13 · `negate` = "on"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/merge2` — `merge`
- inputs: 0 ← `blast7`; 1 ← `blast6`

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/edit2` — `edit`
- inputs: 0 ← `merge2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 64-87 · `grouptype` = "points" · `t` = 0 0 0.05000114440917969 · `s` = 1 1 1 · `p` = 5 1.6000001430511475 9.59999942779541 · `leadislandhint` = 87 · `distmetric` = "surface"

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/transform1` — `xform`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.17500019073486328 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_02/CreateMainDoorHR/subnet1/subnet5/subnet4/reverse2` — `reverse` [display, render]
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/Speciality/Speciality_01` (99 nodes, context Sop)

- dots: __dot1 ← knife3 0 1; __dot2 ← IN 0 1

#### `/Speciality/Speciality_01/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../SpecialityDoorWidth")+.1` · `points` = 7 · `order` = 4

#### `/Speciality/Speciality_01/grouprange1` — `grouprange`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/Speciality/Speciality_01/attribvop1` — `attribvop`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=121)]: `bindgroup` = grouprange1 · `bindgrouptype` = "points" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = 0.673 · `rough` = 0.48
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `vex_strictvariables`

#### `/Speciality/Speciality_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../SpecialityDoorWidth")*0.5` · `order` = 4 · `divs` = 44 · `arc` = "openarc" · `angle` = 0 180

#### `/Speciality/Speciality_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../SpecialityDoorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `remove` = "on" · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`-(ch("../../../SpecialityDoorWidth")*0.5)` 0 0 · `pt1` = ƒ`ch("pt0x")` ƒ`-ch("../../../SpecialityDoorHeight")+ch("../circle1/scale")` 0 · `pt2` = ƒ`-ch("pt1x")` ƒ`ch("pt1y")` 0 · `pt3` = ƒ`(ch("../../../SpecialityDoorWidth")*0.5)` 0 0

#### `/Speciality/Speciality_01/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CircleOut

#### `/Speciality/Speciality_01/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `add1`

#### `/Speciality/Speciality_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.6 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/transform2` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_01/transform3` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Speciality/Speciality_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 12 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Speciality/Speciality_01/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude5`; 1 ← `polyextrude4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Speciality/Speciality_01/transform5` — `xform`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.25 0.25 1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/Speciality/Speciality_01/transform4` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/boolean2` — `boolean::2.0`
- inputs: 0 ← `transform5`; 1 ← `transform4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Speciality/Speciality_01/group1` — `groupcreate`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Speciality/Speciality_01/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Speciality/Speciality_01/knife1` — `knife`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMIN)+0.002` 0 0 · `dir` = 1 0 0

#### `/Speciality/Speciality_01/null1` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_01/group2` — `groupcreate`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Speciality/Speciality_01/delete6` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Speciality/Speciality_01/switch2` — `switch`
- inputs: 0 ← `delete6`; 1 ← `delete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddWindow")`

#### `/Speciality/Speciality_01/foreach_begin1` — `block_begin`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Speciality/Speciality_01/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_01/knife3` — `knife`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMIN)+0.002` 0 0 · `dir` = 1 0 0

#### `/Speciality/Speciality_01/knife2` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMAX)-0.002` 0 0 · `dir` = 1 0 0

#### `/Speciality/Speciality_01/InteriorSlab` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Speciality/Speciality_01/knife4` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMAX)-0.002` 0 0 · `dir` = 1 0 0

#### `/Speciality/Speciality_01/merge2` — `merge`
- inputs: 0 ← `knife1`; 1 ← `InteriorSlab`; 2 ← `knife4`

#### `/Speciality/Speciality_01/foreach_end1` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Speciality/Speciality_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_01/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../SpecialityDoorDepth")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/delete2` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = InteriorSlab · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Speciality/Speciality_01/delete3` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = InteriorSlab · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Speciality/Speciality_01/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Speciality/Speciality_01/merge3` — `merge`
- inputs: 0 ← `delete2`; 1 ← `polyextrude7`

#### `/Speciality/Speciality_01/mirror1` — `mirror`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_01/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../../SpecialityDoorHeight")-(ch("../../../SpecialityDoorWidth")*0.5)` · `points` = 2 · `order` = 2

#### `/Speciality/Speciality_01/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CircleOut

#### `/Speciality/Speciality_01/transform6` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `line2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 1 · `idattrib` = name

#### `/Speciality/Speciality_01/grouprange2` — `grouprange`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Speciality/Speciality_01/delete4` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = grouprange2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Speciality/Speciality_01/transform7` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/merge4` — `merge`
- inputs: 0 ← `delete4`; 1 ← `transform7`

#### `/Speciality/Speciality_01/add2` — `add`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/Speciality/Speciality_01/convert1` — `convert`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Speciality/Speciality_01/convert2` — `convert`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Speciality/Speciality_01/merge5` — `merge`
- inputs: 0 ← `convert1`; 1 ← `line2`; 2 ← `convert2`

#### `/Speciality/Speciality_01/join1` — `join`
- inputs: 0 ← `merge5`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Speciality/Speciality_01/transform9` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Speciality/Speciality_01/FancyCurves2` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm` =  · `MoldingStyle` = "1" · `sepparm2` =  · `SecondReturnSize` = 0.04

#### `/Speciality/Speciality_01/transform8` — `xform`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/sweep1` — `sweep::2.0`
- inputs: 0 ← `transform9`; 1 ← `transform8`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/Speciality/Speciality_01/CircleOut` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_01/fuse3` — `fuse::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Speciality/Speciality_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_01/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Speciality/Speciality_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorWood

#### `/Speciality/Speciality_01/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SpecialityDoorColorr")` ƒ`ch("../../../SpecialityDoorColorg")` ƒ`ch("../../../SpecialityDoorColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_01/DoorHardware1` — `AB::DoorHardware::2.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm3` =  · `RS_HandleStyle` = "3" · `sepparm4` =  · `sepparm2` =  · `color2` = 0.12600000202655792 0.07874999940395355 0.03150000050663948 · `sepparm5` =  · `ResHandle4color` = ƒ`ch("../../../ResHandle4colorr")` ƒ`ch("../../../ResHandle4colorg")` ƒ`ch("../../../ResHandle4colorb")` · `ResHandle04Scale` = ƒ`ch("../../../ResHandle04Scale")` · `sepparm6` =  · `sepparm` = 

#### `/Speciality/Speciality_01/transform11` — `xform`
- inputs: 0 ← `DoorHardware1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN+.04-(ch("../../../SpecialityDoorWidth")*0.5)` 1 ƒ`ch("../../../SpecialityDoorDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/merge9` — `merge`
- inputs: 0 ← `color1`; 1 ← `transform12`

#### `/Speciality/Speciality_01/material1` — `material`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = @name=DoorHandle_04 · `shop_materialpath1` = ../../../mats/Metal_GalvanizedRusty_01 · `group2` = @name=DoorWood · `shop_materialpath2` = ../../../mats/Wood_01

#### `/Speciality/Speciality_01/DoorOut` — `null`
- inputs: 0 ← `material1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_01/convert3` — `convert`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Speciality/Speciality_01/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Speciality/Speciality_01/polyfill1` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/Speciality/Speciality_01/delete5` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Speciality/Speciality_01/divide1` — `divide`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/Speciality/Speciality_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Speciality/Speciality_01/merge7` — `merge`
- inputs: 0 ← `fuse4`; 1 ← `uvunwrap2`

#### `/Speciality/Speciality_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Speciality/Speciality_01/normal2` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Speciality/Speciality_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorTrim

#### `/Speciality/Speciality_01/color2` — `color`
- inputs: 0 ← `attribcreate2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../colorr")` ƒ`ch("../../../colorg")` ƒ`ch("../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Speciality/Speciality_01/material2` — `material`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/Concrete_01

#### `/Speciality/Speciality_01/TrimOut` — `null`
- inputs: 0 ← `material2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Speciality/Speciality_01/merge6` — `merge`
- inputs: 0 ← `DoorOut`; 1 ← `TrimOut`

#### `/Speciality/Speciality_01/switch1` — `switch`
- inputs: 0 ← `DoorOut`; 1 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../SpecialityAddTrim")`

#### `/Speciality/Speciality_01/transform10` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/HardwareMaker1` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = "3" · `FinalScale` = 1 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `HingeSwitch` = 1

#### `/Speciality/Speciality_01/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../../SpecialityDoorHeight")-(ch("../../../SpecialityDoorWidth")*0.5)` · `points` = 3 · `order` = 2

#### `/Speciality/Speciality_01/carve1` — `carve`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Speciality/Speciality_01/transform1` — `xform`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../../../SpecialityDoorWidth")*0.5)` ƒ`-$CEY-0.25` ƒ`ch("../polyextrude6/dist")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Speciality/Speciality_01/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker1`; 1 ← `transform1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Speciality/Speciality_01/mirror2` — `mirror`
- inputs: 0 ← `copytopoints2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Speciality/Speciality_01/switch4` — `switch`
- inputs: 0 ← `mirror2`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../handle_side")`

#### `/Speciality/Speciality_01/merge8` — `merge` [display, render]
- inputs: 0 ← `transform10`; 1 ← `switch4`

#### `/Speciality/Speciality_01/switch3` — `switch`
- inputs: 0 ← `transform10`; 1 ← `merge8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddHinges")`

#### `/Speciality/Speciality_01/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/Speciality/Speciality_01/attribvop1` (10 nodes, context Vop)


#### `/Speciality/Speciality_01/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Speciality/Speciality_01/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/Speciality/Speciality_01/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Speciality/Speciality_01/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Speciality/Speciality_01/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Speciality/Speciality_01/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Speciality/Speciality_01/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/Speciality/Speciality_01/attribvop1/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `aanoise1`

#### `/Speciality/Speciality_01/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/Speciality/Speciality_01/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/mats` (11 nodes, context Vop)


#### `/mats/materialbuilder1` — `materialbuilder`

#### `/mats/StairtopWalls` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

#### `/mats/Metal_GalvanizedRusty_01` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

#### `/mats/Concrete_01` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp2c` = 1 1 1
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/mats/mtlxsubnet` — `subnet`
- spare parms: `tabmenumask`

#### `/mats/Metal_Shiny_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ior` = 3 · `rough` = 0.2 · `metallic` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Wood_01` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1` = 3
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `ramp1`, `GrainNoiseFreq`, `GrainNoiseOffset`, `amp`, `rough`, `maxoctave`

#### `/mats/Concrete_02` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp2c` = 1 1 1
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/mats/Wood_02` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1` = 3 · `ramp2` = 5
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `ramp1`, `GrainNoiseFreq`, `GrainNoiseOffset`, `amp`, `rough`, `maxoctave`, `ramp2`

#### `/mats/Starter` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp2` = 5
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `ramp2`

#### `/mats/Starter1` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp2` = 5
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `ramp2`

### Network `/mats/materialbuilder1` (5 nodes, context Vop)


#### `/mats/materialbuilder1/surface_globals` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/materialbuilder1/displacement_globals` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = displace

#### `/mats/materialbuilder1/surface_output` — `output`
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/materialbuilder1/displacement_output` — `output`
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/materialbuilder1/output_collect` — `collect`
- inputs: 0 ← `surface_output`; 1 ← `displacement_output`
- parms [defaults: consensus(n=28)]: `inputnum` = 2

### Network `/mats/StairtopWalls` (32 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/StairtopWalls/uv` — `uvcoords::2.0`

#### `/mats/StairtopWalls/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/StairtopWalls/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/StairtopWalls/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/StairtopWalls/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/StairtopWalls/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/StairtopWalls/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/StairtopWalls/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/mats/StairtopWalls/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/mats/StairtopWalls/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.2 · `destmin` = 0 · `destmax` = 1

#### `/mats/StairtopWalls/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/StairtopWalls/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.3 · `destmax` = 0.6

#### `/mats/StairtopWalls/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/StairtopWalls/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/StairtopWalls/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/StairtopWalls/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/StairtopWalls/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/mats/StairtopWalls/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 7 ← `fit2`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_texture` = $AB_TEX/Concrete_Plain_Basecolor.tga · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Concrete_Plain_Roughness.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Concrete_Plain_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/StairtopWalls/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/StairtopWalls/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.4 · `destmax` = 0.65

#### `/mats/StairtopWalls/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/StairtopWalls/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/mats/StairtopWalls/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/StairtopWalls/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/mats/StairtopWalls/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/mats/StairtopWalls/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/mats/StairtopWalls/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/mats/StairtopWalls/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/StairtopWalls/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/mats/StairtopWalls/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/StairtopWalls/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/StairtopWalls/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

### Network `/mats/Metal_GalvanizedRusty_01` (35 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/Metal_GalvanizedRusty_01/uv` — `uvcoords::2.0`

#### `/mats/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Metal_GalvanizedRusty_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/Metal_GalvanizedRusty_01/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/Metal_GalvanizedRusty_01/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/mats/Metal_GalvanizedRusty_01/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/mats/Metal_GalvanizedRusty_01/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.2 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Metal_GalvanizedRusty_01/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/mats/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `metallic` = 1 · `basecolor_useTexture` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.3 · `destmax` = 0.6

#### `/mats/Metal_GalvanizedRusty_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/colormix2` — `colormix`
- inputs: 2 ← `aanoise4`
- parms [defaults: consensus(n=42)]: `primary` = 0.23199999332427979 0.1269039809703827 0.021807994693517685 · `secondary` = 0.1379999965429306 0.07721099257469177 0.016422001644968987

#### `/mats/Metal_GalvanizedRusty_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.4 · `destmax` = 0.65

#### `/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix2`; 7 ← `fit5`; 219 ← `aanoise4`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/mats/Metal_GalvanizedRusty_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Metal_GalvanizedRusty_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/mats/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/mats/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/mats/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Metal_GalvanizedRusty_01/worleynoise1` — `worleynoise`
- inputs: 0 ← `global1` (out 3)
- parms: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 100 100 100 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

### Network `/mats/Concrete_01` (31 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/Concrete_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/Concrete_01/ramp1` — `rampparm` [display, render]
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/Concrete_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Concrete_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.3 0.3 0.3 · `amp` = 1 · `rough` = 0.5

#### `/mats/Concrete_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/Concrete_01/luminance1` — `luminance`
- inputs: 0 ← `fit5`

#### `/mats/Concrete_01/colormix2` — `colormix`
- inputs: 2 ← `luminance1`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Concrete_01/multiply3` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `colormix2`

#### `/mats/Concrete_01/veins1` — `veins`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=5)]: `pos` = 0 0 0 · `vproj` = 0 · `voffset` = 0 0 0 · `vdir` = 1 0 0 · `vspacing` = 2 · `vatten` = 2 · `vfreq` = 0.2 · `nfreq` = 1 1 1 · `namp` = 2 · `evensoft` = "on"

#### `/mats/Concrete_01/colormix1` — `colormix`
- inputs: 2 ← `veins1`
- parms [defaults: consensus(n=42)]: `primary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `secondary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344

#### `/mats/Concrete_01/multiply1` — `multiply`
- inputs: 0 ← `multiply3`; 1 ← `colormix1`

#### `/mats/Concrete_01/luminance3` — `luminance`
- inputs: 0 ← `multiply1`

#### `/mats/Concrete_01/fit1` — `fit`
- inputs: 0 ← `luminance3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.35 · `destmax` = 0.65

#### `/mats/Concrete_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 10 10 10 · `amp` = 10 · `rough` = 0.5

#### `/mats/Concrete_01/multiply2` — `multiply`
- inputs: 0 ← `global1` (out 8); 1 ← `aanoise4`

#### `/mats/Concrete_01/normalize1` — `normalize`
- inputs: 0 ← `multiply2`

#### `/mats/Concrete_01/tangentnormals1` — `tangentnormals`
- inputs: 0 ← `global1` (out 3); 1 ← `normalize1`
- parms: `Compiler` = 0

#### `/mats/Concrete_01/fit6` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/mats/Concrete_01/colormix3` — `colormix`
- inputs: 0 ← `global1` (out 8); 1 ← `tangentnormals1`; 2 ← `fit6`
- parms [defaults: consensus(n=42)]: `primary` = 1 0.7 1 · `secondary` = 0.3 0.3 1

#### `/mats/Concrete_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `multiply1`; 7 ← `fit1`; 219 ← `colormix3`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.35 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Concrete_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/mats/Concrete_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Concrete_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/mats/Concrete_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Concrete_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Concrete_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Concrete_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/mats/Concrete_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Concrete_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/mats/Concrete_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/mats/Concrete_01/uvcoords2` — `uvcoords::2.0`

### Network `/mats/mtlxsubnet` (5 nodes, context Vop)


#### `/mats/mtlxsubnet/inputs` — `subinput` [display, render]

#### `/mats/mtlxsubnet/mtlxdisplacement` — `mtlxdisplacement`
- parms [defaults: consensus(n=3)]: `signature` = default · `displacement` = 0 · `displacement_vector3` = 0 0 0 · `scale` = 1

#### `/mats/mtlxsubnet/mtlxstandard_surface1` — `mtlxstandard_surface`
- parms: `signature` = default

#### `/mats/mtlxsubnet/surface_output` — `subnetconnector`
- inputs: 0 ← `mtlxstandard_surface1`
- parms [defaults: consensus(n=6)]: `connectorkind` = "output" · `parmaccess` = "" · `parmname` = surface · `parmlabel` = Surface · `parmtype` = "surface" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `useasparmdefiner` = "off" · `parmuniform` = "on"

#### `/mats/mtlxsubnet/displacement_output` — `subnetconnector`
- inputs: 0 ← `mtlxdisplacement`
- parms [defaults: consensus(n=6)]: `connectorkind` = "output" · `parmaccess` = "" · `parmname` = displacement · `parmlabel` = Displacement · `parmtype` = "displacement" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `useasparmdefiner` = "off" · `parmuniform` = "on"

### Network `/mats/Wood_01` (32 nodes, context Vop)


#### `/mats/Wood_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Wood_01/worleynoise1` — `worleynoise`
- inputs: 0 ← `global1` (out 3)
- parms: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 6 1 6 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

#### `/mats/Wood_01/pow3` — `pow`
- inputs: 0 ← `worleynoise1`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/mats/Wood_01/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = GrainNoiseFreq · `parmlabel` = "Grain Noise Frequency" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 3 0.1 1 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_01/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = GrainNoiseOffset · `parmlabel` = "Grain Noise Offset" · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_01/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_01/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.45 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_01/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_01/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `global1` (out 3); 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 0 · `freq` = 3 0.1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.45 · `flow` = 1 · `flowrate` = 1 · `advect` = 1

#### `/mats/Wood_01/multiply4` — `multiply`
- inputs: 0 ← `global1` (out 3); 1 ← `aaflownoise1`

#### `/mats/Wood_01/voronoise1` — `voronoise`
- inputs: 0 ← `multiply4`
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 10 10 10 · `freq_p` = 10 10 10 · `freq_n` = 1 1 1 · `freq_c` = 4 10 10 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/mats/Wood_01/pow2` — `pow` [display, render]
- inputs: 0 ← `voronoise1`
- parms [defaults: consensus(n=46)]: `exp` = 2

#### `/mats/Wood_01/voronoise2` — `voronoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 1 1 1 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/mats/Wood_01/multiply5` — `multiply`
- inputs: 0 ← `pow2`; 1 ← `voronoise2`

#### `/mats/Wood_01/min1` — `min`
- inputs: 0 ← `pow3`; 1 ← `multiply5`

#### `/mats/Wood_01/pow4` — `pow`
- inputs: 0 ← `min1`
- parms [defaults: consensus(n=46)]: `exp` = 0.8

#### `/mats/Wood_01/ramp2` — `rampparm`
- inputs: 0 ← `pow4`
- parms [defaults: consensus(n=86)]: `parmname` = ramp1 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/mats/Wood_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1100 100 100 · `amp` = 1 · `rough` = 0.5

#### `/mats/Wood_01/tangentnormal1` — `tangentnormal`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=5)]: `tstyle` = uv · `onspace` = 0 · `flipX` = "off" · `flipY` = "off" · `heightScale` = 1

#### `/mats/Wood_01/principledshader2` — `principledshader::2.0`
- inputs: 1 ← `ramp2`; 146 ← `multiply5`; 219 ← `tangentnormal1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `coat` = 1 · `coatrough` = 0.2 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Wood_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Wood_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Wood_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Wood_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Wood_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Wood_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Wood_01/tangentnormals1` — `tangentnormals`
- inputs: 0 ← `global1` (out 3); 1 ← `tangentnormal1`
- parms: `Compiler` = 0

#### `/mats/Wood_01/pow1` — `pow`
- inputs: 0 ← `voronoise2`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/mats/Wood_01/curlnoise1` — `curlnoise`
- inputs: 1 ← `global1` (out 3)
- parms: `signature` = default · `type` = pnoise · `pos` = 0 0 0 · `pos_vp` = 0 0 0 0 · `freq` = 10 10 10 · `freq_vp` = 1 1 1 1 · `offset` = 0 0 0 · `offset_vp` = 0 0 0 0 · `amp` = 1 · `rough` = 0.938 · `atten` = 1 · `turb` = 3 · `h` = 0.0001 · `radius` = 1 · `dist` = 1 · `normal` = 0 0 0 · `sdf` = "" · `bounce` = "off"

#### `/mats/Wood_01/aanoise2` — `aanoise`
- inputs: 0 ← `curlnoise1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq_ff` = 100 · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0

#### `/mats/Wood_01/voronoise3` — `voronoise`
- inputs: 0 ← `curlnoise1`
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 1 1 1 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/mats/Wood_01/vectofloat1` — `vectofloat`
- inputs: 0 ← `curlnoise1`

### Network `/mats/Concrete_02` (41 nodes, context Vop)


#### `/mats/Concrete_02/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/Concrete_02/ramp1` — `rampparm` [display, render]
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/Concrete_02/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Concrete_02/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 4 4 4 · `amp` = 1 · `rough` = 0.5

#### `/mats/Concrete_02/pworleynoise1` — `pworleynoise`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=4)]: `signature` = v · `four` = 1 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 10 10 10 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `periodx` = 0 · `periody` = 0 · `periodz` = 10 · `periodw` = 0 · `metric` = wnoise

#### `/mats/Concrete_02/colormix5` — `colormix`
- inputs: 2 ← `pworleynoise1`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Concrete_02/aanoise5` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 2 2 2 · `amp` = 1.5 · `rough` = 0.8

#### `/mats/Concrete_02/pow3` — `pow`
- inputs: 0 ← `aanoise5`
- parms [defaults: consensus(n=46)]: `exp` = 1.4

#### `/mats/Concrete_02/splatter1` — `splatter`
- inputs: 0 ← `global1` (out 3); 3 ← `pow3`
- parms [defaults: consensus(n=2)]: `mainfreq` = 8 · `secfreq` = 1 · `thresh` = 0.5 · `niter` = 1 · `filter` = gauss

#### `/mats/Concrete_02/colormix4` — `colormix`
- inputs: 1 ← `colormix5`; 2 ← `splatter1`
- parms [defaults: consensus(n=42)]: `primary` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `secondary` = 0.3 0.3 1

#### `/mats/Concrete_02/pow2` — `pow`
- inputs: 0 ← `pworleynoise1`
- parms [defaults: consensus(n=46)]: `exp` = 2

#### `/mats/Concrete_02/colormix1` — `colormix`
- inputs: 2 ← `pow2`
- parms [defaults: consensus(n=42)]: `primary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `secondary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344

#### `/mats/Concrete_02/multiply1` — `multiply`
- inputs: 0 ← `colormix4`; 1 ← `colormix1`

#### `/mats/Concrete_02/fit1` — `fit`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `destmin_v` = 0.3 0.3 0.3 · `destmax_v` = 0.6 0.5 0.6

#### `/mats/Concrete_02/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 8)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 5 0.1 5 · `amp` = 1 · `rough` = 0.5

#### `/mats/Concrete_02/luminance3` — `luminance`
- inputs: 0 ← `aanoise3`

#### `/mats/Concrete_02/colormix6` — `colormix`
- inputs: 0 ← `fit1`; 2 ← `luminance3`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224

#### `/mats/Concrete_02/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix6`; 219 ← `aanoise3`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.45 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on" · `dispInput_enable` = "on"

#### `/mats/Concrete_02/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/mats/Concrete_02/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Concrete_02/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/mats/Concrete_02/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Concrete_02/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Concrete_02/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Concrete_02/aanoise2` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/mats/Concrete_02/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Concrete_02/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 0.6

#### `/mats/Concrete_02/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/mats/Concrete_02/fit5` — `fit`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/Concrete_02/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/mats/Concrete_02/luminance1` — `luminance`
- inputs: 0 ← `fit5`

#### `/mats/Concrete_02/colormix2` — `colormix`
- inputs: 2 ← `luminance1`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Concrete_02/multiply3` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `colormix2`

#### `/mats/Concrete_02/veins1` — `veins`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=5)]: `pos` = 0 0 0 · `vproj` = 0 · `voffset` = 0 0 0 · `vdir` = 1 0 0 · `vspacing` = 2 · `vatten` = 2 · `vfreq` = 0.2 · `nfreq` = 1 1 1 · `namp` = 2 · `evensoft` = "on"

#### `/mats/Concrete_02/uvcoords2` — `uvcoords::2.0`

#### `/mats/Concrete_02/subtract1` — `subtract`
- inputs: 0 ← `pow2`

#### `/mats/Concrete_02/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/mats/Concrete_02/floattovec1` — `floattovec`
- inputs: 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/mats/Concrete_02/curvature1` — `curvature`
- inputs: 0 ← `global1` (out 3); 1 ← `global1` (out 8)
- parms: `mode` = 1 · `space` = 0 · `smooth` = "on" · `tolerance` = 1e-5 · `convexscale` = 1 · `convexbias` = 0.5 · `concavescale` = 1 · `concavebias` = 0.72 · `biasmap` = 0.916

#### `/mats/Concrete_02/aanoise6` — `aanoise`
- parms [defaults: consensus(n=111)]: `signature` = ff · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Concrete_02/multiply4` — `multiply`

### Network `/mats/Wood_02` (36 nodes, context Vop)


#### `/mats/Wood_02/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Wood_02/aaflownoise2` — `aaflownoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 0.1 3 0.1 · `freq_fp` = 1 1 1 1 · `amp` = 10 · `rough` = 0.503 · `flow` = 10 · `flowrate` = 10 · `advect` = 10

#### `/mats/Wood_02/pow5` — `pow`
- inputs: 0 ← `aaflownoise2`
- parms [defaults: consensus(n=46)]: `exp` = 0.4

#### `/mats/Wood_02/fit1` — `fit`
- inputs: 0 ← `pow5`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0.5 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/mats/Wood_02/ramp1` — `rampparm`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp2 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/mats/Wood_02/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = GrainNoiseFreq · `parmlabel` = "Grain Noise Frequency" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 3 0.1 1 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_02/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = GrainNoiseOffset · `parmlabel` = "Grain Noise Offset" · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_02/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_02/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.45 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_02/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Wood_02/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `global1` (out 3); 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 0 · `freq` = 3 0.1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.45 · `flow` = 1 · `flowrate` = 1 · `advect` = 1

#### `/mats/Wood_02/multiply4` — `multiply`
- inputs: 0 ← `global1` (out 3); 1 ← `aaflownoise1`

#### `/mats/Wood_02/voronoise1` — `voronoise`
- inputs: 0 ← `multiply4`
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 10 10 10 · `freq_p` = 10 10 10 · `freq_n` = 1 1 1 · `freq_c` = 4 10 10 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/mats/Wood_02/pow2` — `pow` [display, render]
- inputs: 0 ← `voronoise1`
- parms [defaults: consensus(n=46)]: `exp` = 2

#### `/mats/Wood_02/voronoise2` — `voronoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 1 1 1 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/mats/Wood_02/multiply5` — `multiply`
- inputs: 0 ← `pow2`; 1 ← `voronoise2`

#### `/mats/Wood_02/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1100 100 100 · `amp` = 1 · `rough` = 0.5

#### `/mats/Wood_02/tangentnormal1` — `tangentnormal`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=5)]: `tstyle` = uv · `onspace` = 0 · `flipX` = "off" · `flipY` = "off" · `heightScale` = 1

#### `/mats/Wood_02/principledshader2` — `principledshader::2.0`
- inputs: 1 ← `ramp1`; 146 ← `multiply5`; 219 ← `tangentnormal1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `coat` = 1 · `coatrough` = 0.2 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Wood_02/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Wood_02/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Wood_02/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Wood_02/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Wood_02/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Wood_02/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Wood_02/worleynoise1` — `worleynoise`
- inputs: 0 ← `global1` (out 3)
- parms: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

#### `/mats/Wood_02/pow3` — `pow`
- inputs: 0 ← `worleynoise1`
- parms [defaults: consensus(n=46)]: `exp` = 0.135

#### `/mats/Wood_02/min1` — `min`
- inputs: 0 ← `pow3`; 1 ← `multiply5`

#### `/mats/Wood_02/pow4` — `pow`
- inputs: 0 ← `min1`
- parms [defaults: consensus(n=46)]: `exp` = 0.8

#### `/mats/Wood_02/ramp2` — `rampparm`
- inputs: 0 ← `pow4`
- parms [defaults: consensus(n=86)]: `parmname` = ramp1 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/mats/Wood_02/tangentnormals1` — `tangentnormals`
- inputs: 0 ← `global1` (out 3); 1 ← `tangentnormal1`
- parms: `Compiler` = 0

#### `/mats/Wood_02/pow1` — `pow`
- inputs: 0 ← `voronoise2`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/mats/Wood_02/curlnoise1` — `curlnoise`
- inputs: 1 ← `global1` (out 3)
- parms: `signature` = default · `type` = pnoise · `pos` = 0 0 0 · `pos_vp` = 0 0 0 0 · `freq` = 10 10 10 · `freq_vp` = 1 1 1 1 · `offset` = 0 0 0 · `offset_vp` = 0 0 0 0 · `amp` = 1 · `rough` = 0.938 · `atten` = 1 · `turb` = 3 · `h` = 0.0001 · `radius` = 1 · `dist` = 1 · `normal` = 0 0 0 · `sdf` = "" · `bounce` = "off"

#### `/mats/Wood_02/aanoise2` — `aanoise`
- inputs: 0 ← `curlnoise1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq_ff` = 100 · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0

#### `/mats/Wood_02/voronoise3` — `voronoise`
- inputs: 0 ← `curlnoise1`
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 1 1 1 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/mats/Wood_02/vectofloat1` — `vectofloat`
- inputs: 0 ← `curlnoise1`

### Network `/mats/Starter` (14 nodes, context Vop)


#### `/mats/Starter/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Starter/aaflownoise2` — `aaflownoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 0.1 3 0.1 · `freq_fp` = 1 1 1 1 · `amp` = 10 · `rough` = 0.503 · `flow` = 10 · `flowrate` = 10 · `advect` = 10

#### `/mats/Starter/pow5` — `pow`
- inputs: 0 ← `aaflownoise2`
- parms [defaults: consensus(n=46)]: `exp` = 0.4

#### `/mats/Starter/fit1` — `fit`
- inputs: 0 ← `pow5`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0.5 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/mats/Starter/ramp1` — `rampparm`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp2 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/mats/Starter/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1100 100 100 · `amp` = 1 · `rough` = 0.5

#### `/mats/Starter/tangentnormal1` — `tangentnormal`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=5)]: `tstyle` = uv · `onspace` = 0 · `flipX` = "off" · `flipY` = "off" · `heightScale` = 1

#### `/mats/Starter/principledshader2` — `principledshader::2.0`
- inputs: 1 ← `ramp1`; 219 ← `tangentnormal1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `coat` = 1 · `coatrough` = 0.2 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Starter/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Starter/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Starter/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Starter/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Starter/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Starter/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

### Network `/mats/Starter1` (18 nodes, context Vop)


#### `/mats/Starter1/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Starter1/curlnoise2d1` — `curlnoise2d`
- inputs: 1 ← `global1` (out 3)
- parms [defaults: consensus(n=1)]: `type` = pnoise · `pos` = 0 0 0 · `freq` = 10 1 10 · `offset` = 0 0 0 · `amp` = 1 · `rough` = 0.5 · `atten` = 1 · `turb` = 7 · `h` = 0.0001 · `radius` = 1 · `dist` = 1 · `sdf` = ""

#### `/mats/Starter1/fit2` — `fit`
- inputs: 0 ← `curlnoise2d1`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `srcmax_v` = 0.1 0.1 0.1

#### `/mats/Starter1/vectofloat1` — `vectofloat`
- inputs: 0 ← `fit2`

#### `/mats/Starter1/pow1` — `pow`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=46)]: `exp` = 0.1

#### `/mats/Starter1/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1100 100 100 · `amp` = 1 · `rough` = 0.5

#### `/mats/Starter1/tangentnormal1` — `tangentnormal`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=5)]: `tstyle` = uv · `onspace` = 0 · `flipX` = "off" · `flipY` = "off" · `heightScale` = 1

#### `/mats/Starter1/principledshader2` — `principledshader::2.0`
- inputs: 1 ← `pow1`; 219 ← `tangentnormal1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `coat` = 1 · `coatrough` = 0.2 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Starter1/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Starter1/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Starter1/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/mats/Starter1/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Starter1/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Starter1/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Starter1/aaflownoise2` — `aaflownoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 0.1 3 0.1 · `freq_fp` = 1 1 1 1 · `amp` = 10 · `rough` = 0.503 · `flow` = 10 · `flowrate` = 10 · `advect` = 10

#### `/mats/Starter1/pow5` — `pow`
- inputs: 0 ← `aaflownoise2`
- parms [defaults: consensus(n=46)]: `exp` = 0.4

#### `/mats/Starter1/fit1` — `fit`
- inputs: 0 ← `pow5`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0.5 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/mats/Starter1/ramp1` — `rampparm`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp2 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

## Code (wrangles, Python, multi-line strings) in full
