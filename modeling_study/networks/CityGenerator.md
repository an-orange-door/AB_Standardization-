# CityGenerator 2.5 — network description

- source: `U:/Git/AssetBashTools/Sops/CityGen/AB.CityGenerator.2.5.hda`
- extracted: `C:/abtmp/mx/CityGenerator_2.5/AB_8_8Sop_1CityGenerator_8_82.5`
- operator: `AB::CityGenerator::2.5` label "AB City Generator"
- inputlabel 1 Assemble Blocks Node
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- outputlabel 1 Downtown Buildings Out
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 2143
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ViewMode` "View Mode" ordinal · default `0` · menu: 0 `0` Proxies, 1 `1` Color Coded, 2 `2` Color By Building, 3 `3` Final
- `vis_uv` "Vis. UVs" toggle · default `0` · hidewhen `{ work_mode == 1 }`
- `turn_off_color` "Use Color" toggle · default `1` · hidewhen `{ work_mode == 1 }`
- `HighResOptions` "High Res Options" label · default `High Res Options`
- `sepparm` "Spacer" separator · default ``
- `SkyscraperOptions` "Skyscraper Options" label · default ``
- `sepparm7` "Spacer" separator · default ``
- `SC_MainModSize_HR` "Main Mod Size" vector2 size 2 · default `6 16` · range `-1 1`
- `SC_CornerSize_HR` "Corner Size" vector2 size 2 · default `2 6` · range `-1 1`
- `SC_GroundFloorHeight_HR` "Ground Floor Height" vector2 size 2 · default `6 20` · range `-1 1`
- `SC_MidFloorHeight_HR` "Mid Floor Height" vector2 size 2 · default `5 8` · range `-1 1`
- `SC_TopFloorHeight_HR` "Top Floor Height" vector2 size 2 · default `8 16` · range `-1 1`
- `SC_TopHeight_HR` "Top Height" vector2 size 2 · default `4 10` · range `-1 1`
- `SC_RoofDepth_HR` "Roof Depth" vector2 size 2 · default `0.5 2` · range `-1 1`
- `SC_GroundFloorWindowHeight_HR3` "GF Window Height" vector2 size 2 · default `0.3 2` · range `-1 1`
- `SC_WindowInset_HR3` "Window Inset" vector2 size 2 · default `0.5 2` · range `-1 1`
- `SC_DoorHeight_HR3` "Door Height" vector2 size 2 · default `4 6` · range `-1 1`
- `sepparm3` "Spacer" separator · default ``
- `ExtraLargeBuildings` "Extra Large Buildings" label · default ``
- `sepparm4` "Spacer" separator · default ``
- `XL_MainModSize_HR` "Main Mod Size" vector2 size 2 · default `8 15` · range `-1 1`
- `XL_CornerSize_HR` "Corner Size" vector2 size 2 · default `1 5` · range `-1 1`
- `XL_GroundFloorHeight_HR` "Ground Floor Height" vector2 size 2 · default `5 10` · range `-1 1`
- `XL_MidFloorHeight_HR` "Mid Floor Height" vector2 size 2 · default `3 5` · range `-1 1`
- `XL_TopFloorHeight_HR` "Top Floor Height" vector2 size 2 · default `4 10` · range `-1 1`
- `XL_TopHeight_HR` "Top Height" vector2 size 2 · default `2 8` · range `-1 1`
- `XL_RoofDepth_HR` "Roof Depth" vector2 size 2 · default `0.5 2` · range `-1 1`
- `XL_GroundFloorWindowHeight_HR` "GF Window Height" vector2 size 2 · default `0.3 3` · range `-1 1`
- `XL_WindowInset_HR` "Window Inset" vector2 size 2 · default `0.5 3` · range `-1 1`
- `XL_DoorHeight_HR` "Door Height" vector2 size 2 · default `3 6` · range `-1 1`
- `sepparm2` "Spacer" separator · default ``
- `LargeBuildings3` "Large Buildings" label · default ``
- `sepparm5` "Spacer" separator · default ``
- `LG_MainModSize_HR` "Main Mod Size" vector2 size 2 · default `6 12` · range `-1 1`
- `LG_CornerSize_HR` "Corner Size" vector2 size 2 · default `1 4` · range `-1 1`
- `LG_GroundFloorHeight_HR` "Ground Floor Height" vector2 size 2 · default `5 10` · range `-1 1`
- `LG_MidFloorHeight_HR` "Mid Floor Height" vector2 size 2 · default `3 5` · range `-1 1`
- `LG_TopFloorHeight_HR` "Top Floor Height" vector2 size 2 · default `4 10` · range `-1 1`
- `LG_TopHeight_HR` "Top Height" vector2 size 2 · default `2 4` · range `-1 1`
- `LG_RoofDepth_HR` "Roof Depth" vector2 size 2 · default `0.5 2` · range `-1 1`
- `LG_GroundFloorWindowHeight_HR` "GF Window Height" vector2 size 2 · default `0.3 2` · range `-1 1`
- `LG_WindowInset_HR` "Window Inset" vector2 size 2 · default `0.5 2` · range `-1 1`
- `LG_DoorHeight_HR` "Door Height" vector2 size 2 · default `3 4` · range `-1 1`
- `sepparm8` "Spacer" separator · default ``
- `MediumBuildings` "Medium Buildings" label · default ``
- `sepparm9` "Spacer" separator · default ``
- `MD_MainModSize_HR` "Main Mod Size" vector2 size 2 · default `4 8` · range `-1 1`
- `MD_CornerSize_HR` "Corner Size" vector2 size 2 · default `1 3` · range `-1 1`
- `MD_GroundFloorHeight_HR` "Ground Floor Height" vector2 size 2 · default `5 8` · range `-1 1`
- `MD_MidFloorHeight_HR` "Mid Floor Height" vector2 size 2 · default `3 5` · range `-1 1`
- `MD_TopFloorHeight_HR` "Top Floor Height" vector2 size 2 · default `4 10` · range `-1 1`
- `MD_TopHeight_HR` "Top Height" vector2 size 2 · default `2 4` · range `-1 1`
- `MD_RoofDepth_HR` "Roof Depth" vector2 size 2 · default `0.5 2` · range `-1 1`
- `MD_GroundFloorWindowHeight_HR` "GF Window Height" vector2 size 2 · default `0.5 2` · range `-1 1`
- `MD_WindowInset_HR` "Window Inset" vector2 size 2 · default `0.5 2` · range `-1 1`
- `MD_DoorHeight_HR` "Door Height" vector2 size 2 · default `3 4` · range `-1 1`
- `sepparm11` "Spacer" separator · default ``
- `SmallBuildings` "Small Buildings" label · default ``
- `sepparm10` "Spacer" separator · default ``
- `SM_MainModSize_HR` "Main Mod Size" vector2 size 2 · default `2 6` · range `-1 1`
- `SM_CornerSize_HR` "Corner Size" vector2 size 2 · default `0.25 1` · range `-1 1`
- `SM_GroundFloorHeight_HR` "Ground Floor Height" vector2 size 2 · default `3.5 5` · range `-1 1`
- `SM_MidFloorHeight_HR` "Mid Floor Height" vector2 size 2 · default `3 4` · range `-1 1`
- `SM_TopFloorHeight_HR` "Top Floor Height" vector2 size 2 · default `3 5` · range `-1 1`
- `SM_TopHeight_HR` "Top Height" vector2 size 2 · default `1 2` · range `-1 1`
- `SM_RoofDepth_HR` "Roof Depth" vector2 size 2 · default `0.5 1` · range `-1 1`
- `SM_GroundFloorWindowHeight_HR` "GF Window Height" vector2 size 2 · default `0.3 1` · range `-1 1`
- `SM_WindowInset_HR` "Window Inset" vector2 size 2 · default `0.5 1` · range `-1 1`
- `SM_DoorHeight_HR` "Door Height" vector2 size 2 · default `3 4` · range `-1 1`
- `sepparm6` "Spacer" separator · default ``
- `GeneralBuildingOption` "General Building Option" label · default `General Building Option`
- `Gen_MainModuleSize` "Main Module Size" vector2 size 2 · default `4 10` · range `1! 20`
- `Gen_CornerSize` "Corner Size" vector2 size 2 · default `4 10` · range `0.1! 2`
- `Gen_GroundFloorHeight` "GF Height" vector2 size 2 · default `4.5 10` · range `-1 1`
- `Gen_GroundFloorBelowWindows` "GF Below Windows" vector2 size 2 · default `4.5 10` · range `0.5! 1.5`
- `Gen_MidFloorHeight` "MF Height" vector2 size 2 · default `3 5` · range `-1 1`
- `Gen_TopFloorHeight` "TF Height" vector2 size 2 · default `4 10` · range `-1 1`
- `Gen_TopHeight` "Top Height" vector2 size 2 · default `2 4` · range `-1 1`
- `Gen_RoofDepth` "Roof Depth" vector2 size 2 · default `0.5 2` · range `-1 1`
- `Gen_GroundFloorWindowHeight` "GF Window Height" vector2 size 2 · default `0.3 2` · range `-1 1`
- `Gen_WindowInset` "Window Inset" vector2 size 2 · default `0.5 2` · range `-1 1`
- `Gen_DoorHeight` "Door Height" vector2 size 2 · default `3 4` · range `-1 1`
- `HeightOptions` "Height Options" label · default `Height Options`
- `HeightStyle` "Height Style" ordinal · default `0` · menu: 0 `0` Ramp, 1 `1` Radial, 2 `2` Point
- `MainHeightRamp` "Main Height Ramp" ramp_rgb · default `2` · range `1! 10` · hidewhen `{ HeightStyle != 0 }`
- `HeightRampMult` "Height Ramp Mult" ramp_rgb · default `4` · range `1! 10` · hidewhen `{ HeightStyle != 0 }`

## Node type census

`delete` 330, `attribcreate::2.0` 151, `color` 138, `merge` 133, `null` 127, `groupdelete` 115, `groupcreate` 102, `polyextrude::2.0` 95, `attribdelete` 82, `attribwrangle` 76, `subnet` 68, `output` 68, `attribrandomize` 55, `object_merge` 55, `xform` 55, `block_begin` 44, `clip::2.0` 42, `block_end` 36, `uvunwrap` 35, `reverse` 28, `grouprange` 28, `resample` 27, `fuse::2.0` 24, `normal` 20, `switch` 18, `carve` 17, `convert` 17, `sort` 16, `attribpromote` 14, `copytopoints::2.0` 12, `sweep::2.0` 10, `connectivity` 9, `copyxform` 8, `polyfill` 8, `sphere` 7, `polydoctor` 7, `join` 7, `groupexpression` 6, `attribadjustinteger` 6, `facet` 5, `ends` 5, `line` 5, `vectofloat` 3, `bound` 2, `attribvop` 2, `geometryvopglobal::2.0` 2, `multiply` 2, `add` 2, `rampparm` 2, `pack` 2, `divide` 2, `floattoint` 1, `importprim` 1, `colormix` 1, `bind` 1, `constant` 1, `scatter::2.0` 1, `geometryvopoutput` 1, `uvcoords::2.0` 1, `floattovec` 1, `parameter` 1, `texture` 1, `partition` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (22 nodes, context Sop)


#### `/ProcessBuildings` — `subnet`

#### `/ProcessBuildingsOut` — `null`
- inputs: 0 ← `ProcessBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `ProcessBuildingsOut`
- parms: `outputidx` = 0

#### `/process_intake` — `subnet`
- inputs: 0 ← `(0)` (out 1)

#### `/PROCESS_BLOCK` — `null`
- inputs: 0 ← `process_intake`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PreProcessBlocks` — `subnet` [display, render]

#### `/PreProcessBlocksOut` — `null`
- inputs: 0 ← `PreProcessBlocks`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_building_planes` — `subnet`

#### `/PROCESSED_PLANES_OUT` — `null`
- inputs: 0 ← `process_building_planes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ProcessBuildingsOut

#### `/delete3` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = MR_* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/divide2` — `divide`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/pack2` — `pack`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/output1` — `output`
- inputs: 0 ← `pack2`
- parms: `outputidx` = 1

#### `/delete1` — `delete`
- inputs: 0 ← `ProcessBuildingsOut`
- parms [defaults: consensus(n=3347)]: `group` = @name=*_Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ProcessBuildingsOut

#### `/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = LR_* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ProcessBuildingsOut

#### `/delete4` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = HR_* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/divide3` — `divide`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/pack3` — `pack`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/output2` — `output`
- inputs: 0 ← `pack3`
- parms: `outputidx` = 2

### Network `/ProcessBuildings` (7 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings` — `subnet`

#### `/ProcessBuildings/BUILDINGS_BASE_OUT` — `null`
- inputs: 0 ← `CreateBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/output0` — `output`
- inputs: 0 ← `BUILDINGS_BASE_OUT`
- parms: `outputidx` = 0

#### `/ProcessBuildings/ProcessBuildingPlanes` — `subnet`

#### `/ProcessBuildings/ProcessBuildingPlanesOut` — `null`
- inputs: 0 ← `ProcessBuildingPlanes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights` — `subnet` [display, render]

#### `/ProcessBuildings/ProcessBuildingHeightsOut` — `null`
- inputs: 0 ← `ProcessBuildingHeights`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessBuildings/CreateBuildings` (36 nodes, context Sop)

- dots: __dot1 ← Process_LR 0 1; __dot2 ← Process_HR 0 1; __dot3 ← Process_MR 0 1

#### `/ProcessBuildings/CreateBuildings/CreateProxies` — `subnet`

#### `/ProcessBuildings/CreateBuildings/BuildingProxies` — `null`
- inputs: 0 ← `CreateProxies`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/VisualizeParts` — `subnet`

#### `/ProcessBuildings/CreateBuildings/BuildingColorCoded` — `null`
- inputs: 0 ← `VisualizeParts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor` — `subnet`

#### `/ProcessBuildings/CreateBuildings/BuildingColorByBuilding` — `null`
- inputs: 0 ← `VisualizeBuildingColor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/subnet1` — `subnet` [display, render]

#### `/ProcessBuildings/CreateBuildings/BuildingFinal1` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/switch4` — `switch`
- inputs: 0 ← `BuildingProxies`; 1 ← `BuildingColorCoded`; 2 ← `BuildingColorByBuilding`; 3 ← `BuildingFinal1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../ViewMode")`

#### `/ProcessBuildings/CreateBuildings/output0` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ProcessBuildingHeightsOut

#### `/ProcessBuildings/CreateBuildings/AR_GroundFloorHeight` — `attribrandomize`
- inputs: 0 ← `object_merge9`
- parms: `class` = "primitive" · `name` = GroundFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../Gen_GroundFloorHeightx")` 0 0 0 · `max` = ƒ`ch("../../../Gen_GroundFloorHeighty")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_MidFloorHeight` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorHeight`
- parms: `class` = "primitive" · `name` = MidFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../Gen_MidFloorHeightx")` 0 0 0 · `max` = ƒ`ch("../../../Gen_MidFloorHeighty")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_TopFloorHeight` — `attribrandomize`
- inputs: 0 ← `AR_MidFloorHeight`
- parms: `class` = "primitive" · `name` = TopFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../Gen_TopFloorHeightx")` 0 0 0 · `max` = ƒ`ch("../../../Gen_TopFloorHeighty")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_TopHeight` — `attribrandomize`
- inputs: 0 ← `AR_TopFloorHeight`
- parms: `class` = "primitive" · `name` = TopHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../Gen_TopHeightx")` 0 0 0 · `max` = ƒ`ch("../../../Gen_TopHeighty")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_RoofDepth` — `attribrandomize`
- inputs: 0 ← `AR_TopHeight`
- parms: `class` = "primitive" · `name` = RoofDepth · `dimensions` = 1 · `min` = 0.5 0 0 0 · `max` = 2 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_MainModSize` — `attribrandomize`
- inputs: 0 ← `AR_RoofDepth`
- parms: `class` = "primitive" · `name` = MainModSize · `dimensions` = 1 · `min` = ƒ`ch("../../../Gen_MainModuleSizex")` 0 0 0 · `max` = ƒ`ch("../../../Gen_MainModuleSizey")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_BelowGroundFloorWindowHeight` — `attribrandomize`
- inputs: 0 ← `AR_MainModSize`
- parms: `class` = "primitive" · `name` = GroundFloorWindowHeight · `dimensions` = 1 · `min` = 0.3 0 0 0 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_WindowInset` — `attribrandomize`
- inputs: 0 ← `AR_BelowGroundFloorWindowHeight`
- parms: `class` = "primitive" · `name` = WindowInset · `dimensions` = 1 · `min` = 0.3 0 0 0 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_DoorHeight` — `attribrandomize`
- inputs: 0 ← `AR_WindowInset`
- parms: `class` = "primitive" · `name` = DoorHeight · `dimensions` = 1 · `min` = 2.5 0 0 0 · `max` = 4 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/AR_CornerSize` — `attribadjustinteger`
- inputs: 0 ← `AR_DoorHeight`
- parms: `attrib` = CornerSize · `class` = "primitive" · `valuetype` = "rand" · `sepparm` =  · `singlevalue` = 1 · `minvalue` = 1 · `outlierseed` = 91 · `nvalues` = 1 · `componentscope_cmap` = "a" · `randomseed` = 22 · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `bounddir` = "x" · `scaletype` = "BUTTONS_decompose_transforms" · `enable_postprocess` = "on" · `doclampmin` = "on" · `clampminvalue` = 1 · `doclampmax` = "on" · `clampmaxvalue` = 3 · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear" · `value0` = 0 · `valuetype0` = "const" · `weight0` = 1 · `values0` = ""

#### `/ProcessBuildings/CreateBuildings/attribdelete1` — `attribdelete`
- inputs: 0 ← `AR_CornerSize`
- parms: `ptdel` = "BlockNumber Cd tangentu"

#### `/ProcessBuildings/CreateBuildings/BuildingPlanesOut` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR` — `subnet`

#### `/ProcessBuildings/CreateBuildings/Building_MR_Out` — `null`
- inputs: 0 ← `CreateBuilding_MR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR` — `subnet`

#### `/ProcessBuildings/CreateBuildings/Building_HR_Out` — `null`
- inputs: 0 ← `CreateBuilding_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR` — `subnet`

#### `/ProcessBuildings/CreateBuildings/Building_LR_Out` — `null`
- inputs: 0 ← `CreateBuilding_LR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/Process_LR` — `subnet`

#### `/ProcessBuildings/CreateBuildings/Process_MR` — `subnet`

#### `/ProcessBuildings/CreateBuildings/merge1` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `(__dot3)`; 2 ← `(__dot2)`

#### `/ProcessBuildings/CreateBuildings/Process_HR` — `subnet`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors` — `subnet`
- inputs: 0 ← `merge1`

#### `/ProcessBuildings/CreateBuildings/BuildingFinal` — `null`
- inputs: 0 ← `ApplyFinalColors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/subnet2` — `subnet`
- inputs: 0 ← `ApplyFinalColors`

### Network `/ProcessBuildings/CreateBuildings/CreateProxies` (54 nodes, context Sop)

- dots: __dot1 ← Roof 0 1; __dot5 ← polyextrude9 0 1; __dot6 ← merge13 0 1

#### `/ProcessBuildings/CreateBuildings/CreateProxies/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingPlanesOut

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete6` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = @name=TriangleLots · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/attribdelete6` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = Cd

#### `/ProcessBuildings/CreateBuildings/CreateProxies/foreach_CreateProxys1` — `block_begin`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessBuildings/CreateBuildings/CreateProxies/resample2` — `resample` [bypass]
- inputs: 0 ← `foreach_CreateProxys1`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`rint(prim("../foreach_CreateProxys1", 0, "MainModSize", 0))` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateProxies/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`rint(prim("../foreach_CreateProxys1", 0, "GroundFloorHeight", 0))` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete30` — `delete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `delete30`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`rint(prim("../foreach_CreateProxys1", 0, "MidFloorHeight", 0))` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/color5` — `color`
- inputs: 0 ← `polyextrude11`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/copy2` — `copyxform`
- inputs: 0 ← `color5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../foreach_CreateProxys1", 0, "NumberOfFloors", 0)+1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../polyextrude11/dist")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateProxies/groupdelete5` — `groupdelete`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateProxies/fuse2` — `fuse::2.0`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/polyfill2` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/Top` — `groupcreate`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete29` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `delete29`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`rint(prim("../foreach_CreateProxys1", 0, "TopFloorHeight", 0))` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/color7` — `color`
- inputs: 0 ← `polyextrude10`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete31` — `delete`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/TopFloors` — `groupcreate`
- inputs: 0 ← `delete31`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete33` — `delete`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `delete33`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`rint(prim("../foreach_CreateProxys1", 0, "TopHeight", 0))` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/color6` — `color`
- inputs: 0 ← `polyextrude8`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseCityOut

#### `/ProcessBuildings/CreateBuildings/CreateProxies/groupdelete6` — `groupdelete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=1061)]: `group1` = extrudeFront

#### `/ProcessBuildings/CreateBuildings/CreateProxies/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Building`@BuildingID

#### `/ProcessBuildings/CreateBuildings/CreateProxies/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateProxies/foreach_CreateProxys_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/ProcessBuildings/CreateBuildings/CreateProxies/group1` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete4` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/Top1` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateProxies/merge12` — `merge`
- inputs: 0 ← `(__dot6)`; 1 ← `TopFloors`; 2 ← `Top1`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/color8` — `color`
- inputs: 0 ← `(__dot5)`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete32` — `delete`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/GroundFloors` — `groupcreate`
- inputs: 0 ← `delete32`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateProxies/merge13` — `merge`
- inputs: 0 ← `GroundFloors`; 1 ← `MidFloors`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/merge14` — `merge`
- inputs: 0 ← `merge12`; 1 ← `(__dot1)`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete1` — `delete`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=3347)]: `group` = Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete2` — `delete`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=3347)]: `group` = Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/merge1` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `merge1`; 1 ← `foreach_CreateProxys_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/foreach_end4` — `block_end`
- inputs: 0 ← `attribwrangle8`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateProxys1 · `templatepath` = ../foreach_CreateProxys1

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp` — `subnet`
- inputs: 0 ← `attribcreate2`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete7` — `delete`
- inputs: 0 ← `CleanUp`
- parms [defaults: consensus(n=3347)]: `group` = @name=Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0.5 0.5 0.5 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0.6779999732971191 0.8389999866485596 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 0.33493196964263916 0.414465993642807 0.49399998784065247 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0.1939079910516739 0.23995400965213776 0.28600001335144043 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete8` — `delete`
- inputs: 0 ← `CleanUp`
- parms [defaults: consensus(n=3347)]: `group` = @name=Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0.11458198726177216 0.14179100096225739 0.16899999976158142 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/merge2` — `merge`
- inputs: 0 ← `attribwrangle1`; 1 ← `attribwrangle4`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/normal1` — `normal` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateProxies/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/Roof` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateProxies/BaseCityOut` — `null`
- inputs: 0 ← `foreach_end4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp` (9 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/attribdelete7` — `attribdelete`
- inputs: 0 ← `(0)`
- parms: `ptdel` = "buildingHeight uv" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/delete3` — `delete`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=3347)]: `group` = "GroundFloors MidFloors TopFloors Top1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/delete6` — `delete`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=3347)]: `group` = "GroundFloors MidFloors TopFloors Top1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/Walls` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/Roof` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/merge2` — `merge`
- inputs: 0 ← `Walls`; 1 ← `Roof`

#### `/ProcessBuildings/CreateBuildings/CreateProxies/CleanUp/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/VisualizeParts` (6 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/VisualizeParts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateBuilding_LR/CreateBuildings/ColorCoded_LR

#### `/ProcessBuildings/CreateBuildings/VisualizeParts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateBuilding_MR/CreateBuildings/ColorCoded_MR

#### `/ProcessBuildings/CreateBuildings/VisualizeParts/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateBuilding_HR/LargeBuildingsOut

#### `/ProcessBuildings/CreateBuildings/VisualizeParts/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`

#### `/ProcessBuildings/CreateBuildings/VisualizeParts/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/VisualizeParts/normal1` — `normal`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

### Network `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor` (6 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_LR_Out

#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_MR_Out

#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_HR_Out

#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`

#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/normal1` — `normal` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/subnet1` (2 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/subnet1/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingFinal

#### `/ProcessBuildings/CreateBuildings/subnet1/output0` — `output`
- inputs: 0 ← `object_merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR` (5 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingPlanesOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/delete11` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = @name=TriangleLots · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/delete10` — `delete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3347)]: `group` = @name=MedResLots · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings` — `subnet`
- inputs: 0 ← `delete10`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/output0` — `output` [display, render]
- inputs: 0 ← `CreateBuildings`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings` (79 nodes, context Sop)

- dots: __dot1 ← IN 0 1; __dot2 ← GroupByColor 0 1; __dot3 ← delete5 0 1; __dot4 ← merge2 0 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/fuse1` — `fuse::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_CreateBuildings` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/IN` — `null`
- inputs: 0 ← `foreach_CreateBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/resample1` — `resample`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateBuildings", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CornerPts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/color1` — `color`
- inputs: 0 ← `CornerPts`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CornerPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/carve1` — `carve`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribpromote1` — `attribpromote`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupByColor` — `attribwrangle`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/polydoctor1` — `polydoctor`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/connectivity1` — `connectivity`
- inputs: 0 ← `polydoctor1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/convert1` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/join1` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/resample2` — `resample`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/resample3` — `resample`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 6 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_end2` — `block_end`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/Walls` — `groupcreate`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete2` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/Corners` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/merge1` — `merge`
- inputs: 0 ← `Walls`; 1 ← `Corners`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateNUp` — `attribwrangle`
- inputs: 0 ← `merge1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/BLD_FOOTPRINT_IN` — `null`
- inputs: 0 ← `CreateNUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateGroundFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/MF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateMidFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/TF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateTopFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/TP_MAIN_OUT` — `null`
- inputs: 0 ← `CreateTop`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/merge2` — `merge` [display, render]
- inputs: 0 ← `GF_MAIN_OUT`; 1 ← `MF_MAIN_OUT`; 2 ← `TF_MAIN_OUT`; 3 ← `TP_MAIN_OUT`; 4 ← `CreateRoof`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete10` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete12` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete11` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete9` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_end3` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/merge6` — `merge`
- inputs: 0 ← `uvunwrap3`; 1 ← `uvunwrap2`; 2 ← `foreach_end3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete6` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/sort1` — `sort`
- inputs: 0 ← `delete6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/WindowsLit` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete7` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/LR_WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete8` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/LR_WindowsUnLit` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/merge4` — `merge`
- inputs: 0 ← `LR_WindowsLit`; 1 ← `LR_WindowsUnLit`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/merge5` — `merge`
- inputs: 0 ← `merge4`; 1 ← `(__dot3)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_CreateBuildings_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge5`; 1 ← `foreach_CreateBuildings_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/IN1` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/OUT` — `null`
- inputs: 0 ← `switch_UE_Attributes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `OUT`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateBuildings · `templatepath` = ../foreach_CreateBuildings

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/ColorCoded_MR` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/Skyscrapers` — `groupexpression`
- inputs: 0 ← `ColorCoded_MR`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@TotalBuildingHeight > 50" · `mergeop1` = "replace"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete3` — `delete`
- inputs: 0 ← `Skyscrapers`
- parms [defaults: consensus(n=3347)]: `group` = Skyscrapers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings` — `subnet`
- inputs: 0 ← `delete3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete4` — `delete`
- inputs: 0 ← `Skyscrapers`
- parms [defaults: consensus(n=3347)]: `group` = Skyscrapers · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers` — `subnet`
- inputs: 0 ← `delete4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/merge3` — `merge`
- inputs: 0 ← `GroupBuildings`; 1 ← `GroupSkyscrapers`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/ColorCodedByBuilding_LR` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/output0` — `output`
- inputs: 0 ← `ColorCodedByBuilding_LR`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `IN`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/BuidlingTrimLineOut` — `null`
- inputs: 0 ← `CreateNUp1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/delete5` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor` (54 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color1` — `color`
- inputs: 0 ← `MR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/groupdelete6` — `groupdelete`
- inputs: 0 ← `MR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color3` — `color`
- inputs: 0 ← `MR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete9` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color8` — `color` [display, render]
- inputs: 0 ← `MR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color2` — `color`
- inputs: 0 ← `MR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color4` — `color`
- inputs: 0 ← `MR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color5` — `color`
- inputs: 0 ← `MR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/MR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/color6` — `color`
- inputs: 0 ← `MR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors` (25 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/MR_MF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/MR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/color3` — `color`
- inputs: 0 ← `MR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/delete9` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/MR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/color8` — `color`
- inputs: 0 ← `MR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/merge1` — `merge`
- inputs: 0 ← `MR_MF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateBuildings", 0, "NumberOfFloors", 0)+1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateMidFloors/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor` (24 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/MR_TF_Corners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/color1` — `color`
- inputs: 0 ← `MR_TF_Corners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/MR_TF_Corners1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/MR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/color3` — `color`
- inputs: 0 ← `MR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/delete9` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/MR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/color8` — `color`
- inputs: 0 ← `MR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/merge1` — `merge`
- inputs: 0 ← `MR_TF_Corners1`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTopFloor/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/MR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/MR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/merge1` — `merge`
- inputs: 0 ← `MR_CornersTop`; 1 ← `MR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof` (14 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/MR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/MR_Parapet` — `attribcreate::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/merge1` — `merge`
- inputs: 0 ← `MR_Roof`; 1 ← `MR_Parapet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/color1` — `color` [display, render]
- inputs: 0 ← `merge1`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/GroupByColor1` — `attribwrangle`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/delete5` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_0_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/delete6` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/delete7` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/delete8` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/delete9` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/MR_Buildings_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/MR_Buildings_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/MR_Buildings_03` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/MR_Buildings_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/MR_Buildings_05` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/merge1` — `merge`
- inputs: 0 ← `MR_Buildings_01`; 1 ← `MR_Buildings_02`; 2 ← `MR_Buildings_03`; 3 ← `MR_Buildings_04`; 4 ← `MR_Buildings_05`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/GroupByColor1` — `attribwrangle`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/delete5` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_0_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/delete6` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/delete7` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/delete8` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/delete9` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/MR_Skyscrapers_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/MR_Skyscrapers_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/MR_Skyscrapers_03` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/MR_Skyscrapers_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/MR_Skyscrapers_05` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/merge1` — `merge`
- inputs: 0 ← `MR_Skyscrapers_01`; 1 ← `MR_Skyscrapers_02`; 2 ← `MR_Skyscrapers_03`; 3 ← `MR_Skyscrapers_04`; 4 ← `MR_Skyscrapers_05`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR` (427 nodes, context Sop)

- dots: __dot1 ← IN 0 1; __dot10 ← IN4 0 1; __dot11 ← GroupByColor2 0 1; __dot12 ← delete36 0 1; __dot13 ← merge18 0 1; __dot14 ← delete43 0 1; __dot15 ← GroupByColor3 0 1; __dot16 ← IN6 0 1; __dot17 ← GroupByColor4 0 1; __dot18 ← delete51 0 1; __dot19 ← merge27 0 1; __dot2 ← GroupByColor 0 1; __dot20 ← IN8 0 1; __dot3 ← delete5 0 1; __dot4 ← merge2 0 1; __dot5 ← IN3 0 1; __dot6 ← merge7 0 1; __dot7 ← delete18 0 1; __dot8 ← GroupByColor1 0 1; __dot9 ← merge14 0 1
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

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SmallBuildigsOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MediumBuildigsOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LargeBuildingsOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../XtraLargeBuildingsOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SkyScrapersOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge12` — `merge`
- inputs: 0 ← `object_merge6`; 1 ← `object_merge5`; 2 ← `object_merge2`; 3 ← `object_merge3`; 4 ← `object_merge4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings` — `subnet`
- inputs: 0 ← `merge12`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/ColorCodedByBuilding_HR` — `null`
- inputs: 0 ← `GroupBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/normal1` — `normal`
- inputs: 0 ← `ColorCodedByBuilding_HR`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ProcessBuildingHeightsOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_TriangleLots` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = @name=TriangleLots · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_HighResLots` — `delete`
- inputs: 0 ← `delete_TriangleLots`
- parms [defaults: consensus(n=3347)]: `group` = @name=HighResLots · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_01` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToLarge

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateLargeBuildings` — `block_begin`
- inputs: 0 ← `BuildingPlanesIN_01`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN` — `null`
- inputs: 0 ← `foreach_CreateLargeBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample1` — `resample`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateLargeBuildings", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CornerPts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color1` — `color`
- inputs: 0 ← `CornerPts`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CornerPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/carve1` — `carve`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribpromote1` — `attribpromote`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor` — `attribwrangle`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/polydoctor1` — `polydoctor`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/connectivity1` — `connectivity`
- inputs: 0 ← `polydoctor1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/convert1` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/join1` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample2` — `resample`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample3` — `resample`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 6 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end2` — `block_end`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Walls` — `groupcreate`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete2` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Corners` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge1` — `merge`
- inputs: 0 ← `Walls`; 1 ← `Corners`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp` — `attribwrangle`
- inputs: 0 ← `merge1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BLD_FOOTPRINT_IN` — `null`
- inputs: 0 ← `CreateNUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateGroundFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/MF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateMidFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateTopFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TP_MAIN_OUT` — `null`
- inputs: 0 ← `CreateTop`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge2` — `merge`
- inputs: 0 ← `GF_MAIN_OUT`; 1 ← `MF_MAIN_OUT`; 2 ← `TF_MAIN_OUT`; 3 ← `TP_MAIN_OUT`; 4 ← `CreateRoof`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete21` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete12` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete22` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete9` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end3` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge6` — `merge`
- inputs: 0 ← `uvunwrap3`; 1 ← `delete22`; 2 ← `foreach_end3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete6` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sort1` — `sort`
- inputs: 0 ← `delete6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/WindowsLit` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete7` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete8` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsUnLit` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge4` — `merge`
- inputs: 0 ← `LR_WindowsLit`; 1 ← `LR_WindowsUnLit`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge5` — `merge`
- inputs: 0 ← `merge4`; 1 ← `(__dot3)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateBuildings_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge5`; 1 ← `foreach_CreateBuildings_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN1` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OUT` — `null`
- inputs: 0 ← `switch_UE_Attributes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `OUT`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateLargeBuildings · `templatepath` = ../foreach_CreateLargeBuildings

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `IN`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuidlingTrimLineOut` — `null`
- inputs: 0 ← `CreateNUp1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LargeBuildingsOut` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete5` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToAttributes

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_Skyscrapers` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = PlanesToSkyscrapers · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MainModSize_SC` — `attribrandomize`
- inputs: 0 ← `delete_Skyscrapers`
- parms: `class` = "primitive" · `name` = MainModSize · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_MainModSize_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SC_MainModSize_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_SC` — `attribadjustinteger`
- inputs: 0 ← `AR_MainModSize_SC`
- parms: `attrib` = CornerSize · `class` = "primitive" · `valuetype` = "rand" · `sepparm` =  · `singlevalue` = 1 · `minvalue` = 1 · `outlierseed` = 91 · `nvalues` = 1 · `componentscope_cmap` = "a" · `randomseed` = 22 · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `bounddir` = "x" · `scaletype` = "BUTTONS_decompose_transforms" · `enable_postprocess` = "on" · `doclampmin` = "on" · `clampminvalue` = ƒ`ch("../../../../SC_CornerSize_HRx")` · `doclampmax` = "on" · `clampmaxvalue` = ƒ`ch("../../../../SC_CornerSize_HRy")` · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear" · `value0` = 0 · `valuetype0` = "const" · `weight0` = 1 · `values0` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorHeight_SC` — `attribrandomize`
- inputs: 0 ← `AR_CornerSize_SC`
- parms: `class` = "primitive" · `name` = GroundFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_GroundFloorHeight_HRx")h("../../../../SC_MidFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SC_GroundFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MidFloorHeight_SC` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorHeight_SC`
- parms: `class` = "primitive" · `name` = MidFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_MidFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SC_MidFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopFloorHeight_SC` — `attribrandomize`
- inputs: 0 ← `AR_MidFloorHeight_SC`
- parms: `class` = "primitive" · `name` = TopFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_TopFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SC_TopFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopHeight_SC` — `attribrandomize`
- inputs: 0 ← `AR_TopFloorHeight_SC`
- parms: `class` = "primitive" · `name` = TopHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_TopHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SC_TopHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_RoofDepth_SC` — `attribrandomize`
- inputs: 0 ← `AR_TopHeight_SC`
- parms: `class` = "primitive" · `name` = RoofDepth · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_RoofDepth_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SC_RoofDepth_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorWindowHeight_SC` — `attribrandomize`
- inputs: 0 ← `AR_RoofDepth_SC`
- parms: `class` = "primitive" · `name` = GroundFloorWindowHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_GroundFloorWindowHeight_HR3x")` 0 0 0 · `max` = ƒ`ch("../../../../SC_GroundFloorWindowHeight_HR3y")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_WindowInset_SC` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorWindowHeight_SC`
- parms: `class` = "primitive" · `name` = WindowInset · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_WindowInset_HR3x")` 0 0 0 · `max` = ƒ`ch("../../../../SC_WindowInset_HR3y")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_DoorHeight_SC` — `attribrandomize`
- inputs: 0 ← `AR_WindowInset_SC`
- parms: `class` = "primitive" · `name` = DoorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SC_DoorHeight_HR3x")` 0 0 0 · `max` = ƒ`ch("../../../../SC_DoorHeight_HR3y")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OutToSkyscrapers` — `null`
- inputs: 0 ← `AR_DoorHeight_SC`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToAttributes

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_SmallLots` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = LotsSmall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MainModSize_SM` — `attribrandomize`
- inputs: 0 ← `delete_SmallLots`
- parms: `class` = "primitive" · `name` = MainModSize · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_MainModSize_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_MainModSize_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_SM` — `attribadjustinteger`
- inputs: 0 ← `AR_MainModSize_SM`
- parms: `attrib` = CornerSize · `class` = "primitive" · `valuetype` = "rand" · `sepparm` =  · `singlevalue` = 1 · `minvalue` = 1 · `outlierseed` = 91 · `nvalues` = 1 · `componentscope_cmap` = "a" · `randomseed` = 22 · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `bounddir` = "x" · `scaletype` = "BUTTONS_decompose_transforms" · `enable_postprocess` = "on" · `doclampmin` = "on" · `clampminvalue` = ƒ`ch("../../../../SM_CornerSize_HRx")` · `doclampmax` = "on" · `clampmaxvalue` = ƒ`ch("../../../../SM_CornerSize_HRy")` · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear" · `value0` = 0 · `valuetype0` = "const" · `weight0` = 1 · `values0` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorHeight_SM` — `attribrandomize`
- inputs: 0 ← `AR_CornerSize_SM`
- parms: `class` = "primitive" · `name` = GroundFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_GroundFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_GroundFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MidFloorHeight_SM` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorHeight_SM`
- parms: `class` = "primitive" · `name` = MidFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_MidFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_MidFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopFloorHeight_SM` — `attribrandomize`
- inputs: 0 ← `AR_MidFloorHeight_SM`
- parms: `class` = "primitive" · `name` = TopFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_TopFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_TopFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopHeight_SM` — `attribrandomize`
- inputs: 0 ← `AR_TopFloorHeight_SM`
- parms: `class` = "primitive" · `name` = TopHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_TopHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_TopHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_RoofDepth_SM` — `attribrandomize`
- inputs: 0 ← `AR_TopHeight_SM`
- parms: `class` = "primitive" · `name` = RoofDepth · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_RoofDepth_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_RoofDepth_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorWindowHeight_SM` — `attribrandomize`
- inputs: 0 ← `AR_RoofDepth_SM`
- parms: `class` = "primitive" · `name` = GroundFloorWindowHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_GroundFloorWindowHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_GroundFloorWindowHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_WindowInset_SM` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorWindowHeight_SM`
- parms: `class` = "primitive" · `name` = WindowInset · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_WindowInset_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_WindowInset_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_DoorHeight_SM` — `attribrandomize`
- inputs: 0 ← `AR_WindowInset_SM`
- parms: `class` = "primitive" · `name` = DoorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../SM_DoorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../SM_DoorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OutToSmall` — `null`
- inputs: 0 ← `AR_DoorHeight_SM`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToAttributes

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_Skyscrapers1` — `delete`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=3347)]: `group` = PlanesToSkyscrapers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_MediumLots` — `delete`
- inputs: 0 ← `delete_Skyscrapers1`
- parms [defaults: consensus(n=3347)]: `group` = LotsMedium · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MainModSize_MD` — `attribrandomize`
- inputs: 0 ← `delete_MediumLots`
- parms: `class` = "primitive" · `name` = MainModSize · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_MainModSize_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_MainModSize_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_MD` — `attribadjustinteger`
- inputs: 0 ← `AR_MainModSize_MD`
- parms: `attrib` = CornerSize · `class` = "primitive" · `valuetype` = "rand" · `sepparm` =  · `singlevalue` = 1 · `minvalue` = 1 · `outlierseed` = 91 · `nvalues` = 1 · `componentscope_cmap` = "a" · `randomseed` = 22 · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `bounddir` = "x" · `scaletype` = "BUTTONS_decompose_transforms" · `enable_postprocess` = "on" · `doclampmin` = "on" · `clampminvalue` = ƒ`ch("../../../../MD_CornerSize_HRx")` · `doclampmax` = "on" · `clampmaxvalue` = ƒ`ch("../../../../MD_CornerSize_HRy")` · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear" · `value0` = 0 · `valuetype0` = "const" · `weight0` = 1 · `values0` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorHeight_MD` — `attribrandomize`
- inputs: 0 ← `AR_CornerSize_MD`
- parms: `class` = "primitive" · `name` = GroundFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_GroundFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_GroundFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MidFloorHeight_MD` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorHeight_MD`
- parms: `class` = "primitive" · `name` = MidFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_MidFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_MidFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopFloorHeight_MD` — `attribrandomize`
- inputs: 0 ← `AR_MidFloorHeight_MD`
- parms: `class` = "primitive" · `name` = TopFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_TopFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_TopFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopHeight_MD` — `attribrandomize`
- inputs: 0 ← `AR_TopFloorHeight_MD`
- parms: `class` = "primitive" · `name` = TopHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_TopHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_TopHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_RoofDepth_MD` — `attribrandomize`
- inputs: 0 ← `AR_TopHeight_MD`
- parms: `class` = "primitive" · `name` = RoofDepth · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_RoofDepth_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_RoofDepth_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorWindowHeight_MD` — `attribrandomize`
- inputs: 0 ← `AR_RoofDepth_MD`
- parms: `class` = "primitive" · `name` = GroundFloorWindowHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_GroundFloorWindowHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_GroundFloorWindowHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_WindowInset_MD` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorWindowHeight_MD`
- parms: `class` = "primitive" · `name` = WindowInset · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_WindowInset_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_WindowInset_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_DoorHeight_MD` — `attribrandomize`
- inputs: 0 ← `AR_WindowInset_MD`
- parms: `class` = "primitive" · `name` = DoorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../MD_DoorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../MD_DoorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OutToMedium` — `null`
- inputs: 0 ← `AR_DoorHeight_MD`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToAttributes

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_Skyscrapers2` — `delete`
- inputs: 0 ← `object_merge11`
- parms [defaults: consensus(n=3347)]: `group` = PlanesToSkyscrapers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_LargeLots` — `delete`
- inputs: 0 ← `delete_Skyscrapers2`
- parms [defaults: consensus(n=3347)]: `group` = LotsLarge · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MainModSize_LG` — `attribrandomize`
- inputs: 0 ← `delete_LargeLots`
- parms: `class` = "primitive" · `name` = MainModSize · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_MainModSize_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_MainModSize_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_LG` — `attribadjustinteger`
- inputs: 0 ← `AR_MainModSize_LG`
- parms: `attrib` = CornerSize · `class` = "primitive" · `valuetype` = "rand" · `sepparm` =  · `singlevalue` = 1 · `minvalue` = 1 · `outlierseed` = 91 · `nvalues` = 1 · `componentscope_cmap` = "a" · `randomseed` = 22 · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `bounddir` = "x" · `scaletype` = "BUTTONS_decompose_transforms" · `enable_postprocess` = "on" · `doclampmin` = "on" · `clampminvalue` = ƒ`ch("../../../../XL_CornerSize_HRx")` · `doclampmax` = "on" · `clampmaxvalue` = ƒ`ch("../../../../XL_CornerSize_HRy")` · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear" · `value0` = 0 · `valuetype0` = "const" · `weight0` = 1 · `values0` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorHeight_LG` — `attribrandomize`
- inputs: 0 ← `AR_CornerSize_LG`
- parms: `class` = "primitive" · `name` = GroundFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_GroundFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_GroundFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MidFloorHeight_LG` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorHeight_LG`
- parms: `class` = "primitive" · `name` = MidFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_MidFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_MidFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopFloorHeight_LG` — `attribrandomize`
- inputs: 0 ← `AR_MidFloorHeight_LG`
- parms: `class` = "primitive" · `name` = TopFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_TopFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_TopFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopHeight_LG` — `attribrandomize`
- inputs: 0 ← `AR_TopFloorHeight_LG`
- parms: `class` = "primitive" · `name` = TopHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_TopHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_TopHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_RoofDepth_LG` — `attribrandomize`
- inputs: 0 ← `AR_TopHeight_LG`
- parms: `class` = "primitive" · `name` = RoofDepth · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_RoofDepth_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_RoofDepth_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorWindowHeight_LG` — `attribrandomize`
- inputs: 0 ← `AR_RoofDepth_LG`
- parms: `class` = "primitive" · `name` = GroundFloorWindowHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_GroundFloorWindowHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_GroundFloorWindowHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_WindowInset_LG` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorWindowHeight_LG`
- parms: `class` = "primitive" · `name` = WindowInset · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_WindowInset_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_WindowInset_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_DoorHeight_LG` — `attribrandomize`
- inputs: 0 ← `AR_WindowInset_LG`
- parms: `class` = "primitive" · `name` = DoorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../LG_DoorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../LG_DoorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OutToLarge` — `null`
- inputs: 0 ← `AR_DoorHeight_LG`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToAttributes

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_Skyscrapers3` — `delete`
- inputs: 0 ← `object_merge12`
- parms [defaults: consensus(n=3347)]: `group` = PlanesToSkyscrapers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete_ExtraLargeLots` — `delete`
- inputs: 0 ← `delete_Skyscrapers3`
- parms [defaults: consensus(n=3347)]: `group` = LotsXtraLarge · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MainModSize_XL` — `attribrandomize`
- inputs: 0 ← `delete_ExtraLargeLots`
- parms: `class` = "primitive" · `name` = MainModSize · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_MainModSize_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_MainModSize_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_XL` — `attribadjustinteger`
- inputs: 0 ← `AR_MainModSize_XL`
- parms: `attrib` = CornerSize · `class` = "primitive" · `valuetype` = "rand" · `sepparm` =  · `singlevalue` = 1 · `minvalue` = 1 · `outlierseed` = 91 · `nvalues` = 1 · `componentscope_cmap` = "a" · `randomseed` = 22 · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `bounddir` = "x" · `scaletype` = "BUTTONS_decompose_transforms" · `enable_postprocess` = "on" · `doclampmin` = "on" · `clampminvalue` = ƒ`ch("../../../../XL_CornerSize_HRx")` · `doclampmax` = "on" · `clampmaxvalue` = ƒ`ch("../../../../XL_CornerSize_HRy")` · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear" · `value0` = 0 · `valuetype0` = "const" · `weight0` = 1 · `values0` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorHeight_XL` — `attribrandomize`
- inputs: 0 ← `AR_CornerSize_XL`
- parms: `class` = "primitive" · `name` = GroundFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_GroundFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_GroundFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_MidFloorHeight_XL` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorHeight_XL`
- parms: `class` = "primitive" · `name` = MidFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_MidFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_MidFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopFloorHeight_XL` — `attribrandomize`
- inputs: 0 ← `AR_MidFloorHeight_XL`
- parms: `class` = "primitive" · `name` = TopFloorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_TopFloorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_TopFloorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_TopHeight_XL` — `attribrandomize`
- inputs: 0 ← `AR_TopFloorHeight_XL`
- parms: `class` = "primitive" · `name` = TopHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_TopHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_TopHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_RoofDepth_XL` — `attribrandomize`
- inputs: 0 ← `AR_TopHeight_XL`
- parms: `class` = "primitive" · `name` = RoofDepth · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_RoofDepth_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_RoofDepth_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_GroundFloorWindowHeight_XL` — `attribrandomize`
- inputs: 0 ← `AR_RoofDepth_XL`
- parms: `class` = "primitive" · `name` = GroundFloorWindowHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_GroundFloorWindowHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_GroundFloorWindowHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_WindowInset_XL` — `attribrandomize`
- inputs: 0 ← `AR_GroundFloorWindowHeight_XL`
- parms: `class` = "primitive" · `name` = WindowInset · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_WindowInset_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_WindowInset_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_DoorHeight_XL` — `attribrandomize`
- inputs: 0 ← `AR_WindowInset_XL`
- parms: `class` = "primitive" · `name` = DoorHeight · `dimensions` = 1 · `min` = ƒ`ch("../../../../XL_DoorHeight_HRx")` 0 0 0 · `max` = ƒ`ch("../../../../XL_DoorHeight_HRy")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2430 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OutToXtraLarge` — `null`
- inputs: 0 ← `AR_DoorHeight_XL`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_02` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToXtraLarge

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateLargeExrtaBuildings` — `block_begin`
- inputs: 0 ← `BuildingPlanesIN_02`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN3` — `null`
- inputs: 0 ← `foreach_CreateLargeExrtaBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample6` — `resample`
- inputs: 0 ← `IN3`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateLargeExrtaBuildings", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sphere2` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `sphere2`; 1 ← `(__dot5)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CornerPts1` — `groupcreate`
- inputs: 0 ← `resample6`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color4` — `color`
- inputs: 0 ← `CornerPts1`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color3` — `color`
- inputs: 0 ← `color4`
- parms: `group` = CornerPts* · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/carve2` — `carve`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribpromote2` — `attribpromote`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor1` — `attribwrangle`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete3` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/fuse3` — `fuse::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/polydoctor2` — `polydoctor`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/connectivity2` — `connectivity`
- inputs: 0 ← `polydoctor2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/convert2` — `convert`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/join2` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample5` — `resample`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample4` — `resample`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 6 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end4` — `block_end`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end4`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Walls1` — `groupcreate`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete27` — `delete`
- inputs: 0 ← `(__dot8)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Corners1` — `groupcreate`
- inputs: 0 ← `delete27`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge9` — `merge`
- inputs: 0 ← `Walls1`; 1 ← `Corners1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp2` — `attribwrangle`
- inputs: 0 ← `merge9`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BLD_FOOTPRINT_IN1` — `null`
- inputs: 0 ← `CreateNUp2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GF_MAIN_OUT1` — `null`
- inputs: 0 ← `CreateGroundFloor1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/MF_MAIN_OUT1` — `null`
- inputs: 0 ← `CreateMidFloors1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TF_MAIN_OUT1` — `null`
- inputs: 0 ← `CreateTopFloor1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TP_MAIN_OUT1` — `null`
- inputs: 0 ← `CreateTop1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge7` — `merge`
- inputs: 0 ← `GF_MAIN_OUT1`; 1 ← `MF_MAIN_OUT1`; 2 ← `TF_MAIN_OUT1`; 3 ← `TP_MAIN_OUT1`; 4 ← `CreateRoof1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete24` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete15` — `delete`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete29` — `delete`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete28` — `delete`
- inputs: 0 ← `(__dot6)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin3` — `block_begin`
- inputs: 0 ← `delete28`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end6` — `block_end`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge10` — `merge`
- inputs: 0 ← `uvunwrap5`; 1 ← `delete29`; 2 ← `foreach_end6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete25` — `delete`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sort2` — `sort`
- inputs: 0 ← `delete25`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/WindowsLit1` — `grouprange`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete26` — `delete`
- inputs: 0 ← `WindowsLit1`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsLit1` — `attribcreate::2.0`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete30` — `delete`
- inputs: 0 ← `WindowsLit1`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsUnLit1` — `attribcreate::2.0`
- inputs: 0 ← `delete30`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge8` — `merge`
- inputs: 0 ← `LR_WindowsLit1`; 1 ← `LR_WindowsUnLit1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge11` — `merge`
- inputs: 0 ← `merge8`; 1 ← `(__dot7)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateBuildings_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end5

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `merge11`; 1 ← `foreach_CreateBuildings_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN2` — `null`
- inputs: 0 ← `attribwrangle5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OUT1` — `null`
- inputs: 0 ← `switch_UE_Attributes1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp3` — `attribwrangle`
- inputs: 0 ← `IN3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuidlingTrimLineOut1` — `null`
- inputs: 0 ← `CreateNUp3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete18` — `delete`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `OUT1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT1", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateLargeExrtaBuildings · `templatepath` = ../foreach_CreateLargeExrtaBuildings

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/XtraLargeBuildingsOut` — `null`
- inputs: 0 ← `foreach_end5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_03` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToSkyscrapers

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateSkyscrapers_01` — `block_begin`
- inputs: 0 ← `BuildingPlanesIN_03`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN4` — `null`
- inputs: 0 ← `foreach_CreateSkyscrapers_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample8` — `resample`
- inputs: 0 ← `IN4`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateSkyscrapers_01", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sphere3` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `sphere3`; 1 ← `(__dot10)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CornerPts2` — `groupcreate`
- inputs: 0 ← `resample8`; 1 ← `copytopoints3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color5` — `color`
- inputs: 0 ← `CornerPts2`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = CornerPts* · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/carve3` — `carve`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribpromote3` — `attribpromote`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor2` — `attribwrangle`
- inputs: 0 ← `attribpromote3`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete31` — `delete`
- inputs: 0 ← `GroupByColor2`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete31`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/polydoctor3` — `polydoctor`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/connectivity3` — `connectivity`
- inputs: 0 ← `polydoctor3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin6` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/convert3` — `convert`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/join3` — `join`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample9` — `resample`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample7` — `resample`
- inputs: 0 ← `resample9`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 6 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end7` — `block_end`
- inputs: 0 ← `resample7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity3/attribname")` · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_end7`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Walls2` — `groupcreate`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete40` — `delete`
- inputs: 0 ← `(__dot11)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Corners2` — `groupcreate`
- inputs: 0 ← `delete40`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge16` — `merge`
- inputs: 0 ← `Walls2`; 1 ← `Corners2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp4` — `attribwrangle`
- inputs: 0 ← `merge16`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BLD_FOOTPRINT_IN2` — `null`
- inputs: 0 ← `CreateNUp4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TF_MAIN_OUT2` — `null`
- inputs: 0 ← `CreateTopFloor2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GF_MAIN_OUT2` — `null`
- inputs: 0 ← `CreateGroundFloor2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/MF_MAIN_OUT2` — `null`
- inputs: 0 ← `CreateMidFloors2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TP_MAIN_OUT2` — `null`
- inputs: 0 ← `CreateTop2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge14` — `merge`
- inputs: 0 ← `GF_MAIN_OUT2`; 1 ← `MF_MAIN_OUT2`; 2 ← `TF_MAIN_OUT2`; 3 ← `TP_MAIN_OUT2`; 4 ← `CreateRoof2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete35` — `delete`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete32` — `delete`
- inputs: 0 ← `delete35`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `delete32`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete37` — `delete`
- inputs: 0 ← `delete35`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete38` — `delete`
- inputs: 0 ← `(__dot9)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete38`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap7` — `uvunwrap`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end8` — `block_end`
- inputs: 0 ← `uvunwrap7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge13` — `merge`
- inputs: 0 ← `uvunwrap6`; 1 ← `delete37`; 2 ← `foreach_end8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete39` — `delete`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sort3` — `sort`
- inputs: 0 ← `delete39`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/WindowsLit2` — `grouprange`
- inputs: 0 ← `sort3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete34` — `delete`
- inputs: 0 ← `WindowsLit2`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsLit2` — `attribcreate::2.0`
- inputs: 0 ← `delete34`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete33` — `delete`
- inputs: 0 ← `WindowsLit2`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsUnLit2` — `attribcreate::2.0`
- inputs: 0 ← `delete33`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge15` — `merge`
- inputs: 0 ← `LR_WindowsLit2`; 1 ← `LR_WindowsUnLit2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge17` — `merge`
- inputs: 0 ← `merge15`; 1 ← `(__dot12)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateBuildings_metadata3` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end9

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `merge17`; 1 ← `foreach_CreateBuildings_metadata3`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN5` — `null`
- inputs: 0 ← `attribwrangle7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `IN5`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp5` — `attribwrangle`
- inputs: 0 ← `IN4`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuidlingTrimLineOut2` — `null`
- inputs: 0 ← `CreateNUp5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete36` — `delete`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/switch_UE_Attributes2` — `switch`
- inputs: 0 ← `IN5`; 1 ← `attribwrangle8`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OUT2` — `null`
- inputs: 0 ← `switch_UE_Attributes2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `OUT2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT2", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end9` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateSkyscrapers_01 · `templatepath` = ../foreach_CreateSkyscrapers_01

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/SkyScrapersOut` — `null`
- inputs: 0 ← `foreach_end9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_04` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToMedium

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateMediumBuildings` — `block_begin`
- inputs: 0 ← `BuildingPlanesIN_04`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN6` — `null`
- inputs: 0 ← `foreach_CreateMediumBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample12` — `resample`
- inputs: 0 ← `IN6`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateMediumBuildings", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sphere4` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `sphere4`; 1 ← `(__dot16)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CornerPts3` — `groupcreate`
- inputs: 0 ← `resample12`; 1 ← `copytopoints4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color8` — `color`
- inputs: 0 ← `CornerPts3`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color7` — `color`
- inputs: 0 ← `color8`
- parms: `group` = CornerPts* · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/carve4` — `carve`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribpromote4` — `attribpromote`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor3` — `attribwrangle`
- inputs: 0 ← `attribpromote4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete44` — `delete`
- inputs: 0 ← `GroupByColor3`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/fuse5` — `fuse::2.0`
- inputs: 0 ← `delete44`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/polydoctor4` — `polydoctor`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/connectivity4` — `connectivity`
- inputs: 0 ← `polydoctor4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin8` — `block_begin`
- inputs: 0 ← `connectivity4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end12

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/convert4` — `convert`
- inputs: 0 ← `foreach_begin8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/join4` — `join`
- inputs: 0 ← `convert4`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample10` — `resample`
- inputs: 0 ← `join4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample11` — `resample`
- inputs: 0 ← `resample10`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 6 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end12` — `block_end`
- inputs: 0 ← `resample11`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity4/attribname")` · `blockpath` = ../foreach_begin8 · `templatepath` = ../foreach_begin8

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribdelete4` — `attribdelete`
- inputs: 0 ← `foreach_end12`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Walls3` — `groupcreate`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete49` — `delete`
- inputs: 0 ← `(__dot15)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Corners3` — `groupcreate`
- inputs: 0 ← `delete49`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge19` — `merge`
- inputs: 0 ← `Walls3`; 1 ← `Corners3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp7` — `attribwrangle`
- inputs: 0 ← `merge19`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BLD_FOOTPRINT_IN3` — `null`
- inputs: 0 ← `CreateNUp7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GF_MAIN_OUT3` — `null`
- inputs: 0 ← `CreateGroundFloor3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/MF_MAIN_OUT3` — `null`
- inputs: 0 ← `CreateMidFloors3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TF_MAIN_OUT3` — `null`
- inputs: 0 ← `CreateTopFloor3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TP_MAIN_OUT3` — `null`
- inputs: 0 ← `CreateTop3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge18` — `merge`
- inputs: 0 ← `GF_MAIN_OUT3`; 1 ← `MF_MAIN_OUT3`; 2 ← `TF_MAIN_OUT3`; 3 ← `TP_MAIN_OUT3`; 4 ← `CreateRoof3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete48` — `delete`
- inputs: 0 ← `merge18`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete46` — `delete`
- inputs: 0 ← `delete48`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `delete46`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete50` — `delete`
- inputs: 0 ← `delete48`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete47` — `delete`
- inputs: 0 ← `(__dot13)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin7` — `block_begin`
- inputs: 0 ← `delete47`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end11

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap9` — `uvunwrap`
- inputs: 0 ← `foreach_begin7`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end11` — `block_end`
- inputs: 0 ← `uvunwrap9`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge20` — `merge`
- inputs: 0 ← `uvunwrap8`; 1 ← `delete50`; 2 ← `foreach_end11`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete45` — `delete`
- inputs: 0 ← `merge20`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sort4` — `sort`
- inputs: 0 ← `delete45`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/WindowsLit3` — `grouprange`
- inputs: 0 ← `sort4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete41` — `delete`
- inputs: 0 ← `WindowsLit3`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsLit3` — `attribcreate::2.0`
- inputs: 0 ← `delete41`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete42` — `delete`
- inputs: 0 ← `WindowsLit3`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsUnLit3` — `attribcreate::2.0`
- inputs: 0 ← `delete42`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge21` — `merge`
- inputs: 0 ← `LR_WindowsLit3`; 1 ← `LR_WindowsUnLit3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge22` — `merge`
- inputs: 0 ← `merge21`; 1 ← `(__dot14)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateBuildings_metadata4` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `merge22`; 1 ← `foreach_CreateBuildings_metadata4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN7` — `null`
- inputs: 0 ← `attribwrangle9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle10` — `attribwrangle`
- inputs: 0 ← `IN7`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/switch_UE_Attributes3` — `switch`
- inputs: 0 ← `IN7`; 1 ← `attribwrangle10`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OUT3` — `null`
- inputs: 0 ← `switch_UE_Attributes3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `OUT3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT3", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end10` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateMediumBuildings · `templatepath` = ../foreach_CreateMediumBuildings

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/MediumBuildigsOut` — `null`
- inputs: 0 ← `foreach_end10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete43` — `delete`
- inputs: 0 ← `merge20`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp6` — `attribwrangle`
- inputs: 0 ← `IN6`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuidlingTrimLineOut3` — `null`
- inputs: 0 ← `CreateNUp6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateBuildings_metadata5` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end13

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_05` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToSmall

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_CreateSmallBuildings` — `block_begin`
- inputs: 0 ← `BuildingPlanesIN_05`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end13

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN8` — `null`
- inputs: 0 ← `foreach_CreateSmallBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp8` — `attribwrangle`
- inputs: 0 ← `IN8`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample15` — `resample`
- inputs: 0 ← `IN8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateSmallBuildings", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sphere5` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `sphere5`; 1 ← `(__dot20)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CornerPts4` — `groupcreate`
- inputs: 0 ← `resample15`; 1 ← `copytopoints5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color10` — `color`
- inputs: 0 ← `CornerPts4`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/color9` — `color`
- inputs: 0 ← `color10`
- parms: `group` = CornerPts* · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/carve5` — `carve`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribpromote5` — `attribpromote`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor4` — `attribwrangle`
- inputs: 0 ← `attribpromote5`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete55` — `delete`
- inputs: 0 ← `GroupByColor4`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/fuse6` — `fuse::2.0`
- inputs: 0 ← `delete55`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/polydoctor5` — `polydoctor`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/connectivity5` — `connectivity`
- inputs: 0 ← `polydoctor5`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin9` — `block_begin`
- inputs: 0 ← `connectivity5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end15

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/convert5` — `convert`
- inputs: 0 ← `foreach_begin9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/join5` — `join`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample13` — `resample`
- inputs: 0 ← `join5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/resample14` — `resample`
- inputs: 0 ← `resample13`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 6 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end15` — `block_end`
- inputs: 0 ← `resample14`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity5/attribname")` · `blockpath` = ../foreach_begin9 · `templatepath` = ../foreach_begin9

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribdelete5` — `attribdelete`
- inputs: 0 ← `foreach_end15`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Walls4` — `groupcreate`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete54` — `delete`
- inputs: 0 ← `(__dot17)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/Corners4` — `groupcreate`
- inputs: 0 ← `delete54`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge23` — `merge`
- inputs: 0 ← `Walls4`; 1 ← `Corners4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateNUp9` — `attribwrangle`
- inputs: 0 ← `merge23`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BLD_FOOTPRINT_IN4` — `null`
- inputs: 0 ← `CreateNUp9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GF_MAIN_OUT4` — `null`
- inputs: 0 ← `CreateGroundFloor4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/MF_MAIN_OUT4` — `null`
- inputs: 0 ← `CreateMidFloors4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TF_MAIN_OUT4` — `null`
- inputs: 0 ← `CreateTopFloor4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/TP_MAIN_OUT4` — `null`
- inputs: 0 ← `CreateTop4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge27` — `merge`
- inputs: 0 ← `GF_MAIN_OUT4`; 1 ← `MF_MAIN_OUT4`; 2 ← `TF_MAIN_OUT4`; 3 ← `TP_MAIN_OUT4`; 4 ← `CreateRoof4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete56` — `delete`
- inputs: 0 ← `merge27`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete60` — `delete`
- inputs: 0 ← `delete56`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap11` — `uvunwrap`
- inputs: 0 ← `delete60`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete59` — `delete`
- inputs: 0 ← `delete56`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete53` — `delete`
- inputs: 0 ← `(__dot19)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_begin10` — `block_begin`
- inputs: 0 ← `delete53`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end14

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/uvunwrap10` — `uvunwrap`
- inputs: 0 ← `foreach_begin10`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end14` — `block_end`
- inputs: 0 ← `uvunwrap10`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin10 · `templatepath` = ../foreach_begin10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge24` — `merge`
- inputs: 0 ← `uvunwrap11`; 1 ← `delete59`; 2 ← `foreach_end14`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete58` — `delete`
- inputs: 0 ← `merge24`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/sort5` — `sort`
- inputs: 0 ← `delete58`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/WindowsLit4` — `grouprange`
- inputs: 0 ← `sort5`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete52` — `delete`
- inputs: 0 ← `WindowsLit4`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsLit4` — `attribcreate::2.0`
- inputs: 0 ← `delete52`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete57` — `delete`
- inputs: 0 ← `WindowsLit4`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/LR_WindowsUnLit4` — `attribcreate::2.0`
- inputs: 0 ← `delete57`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge25` — `merge`
- inputs: 0 ← `LR_WindowsLit4`; 1 ← `LR_WindowsUnLit4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/merge26` — `merge`
- inputs: 0 ← `merge25`; 1 ← `(__dot18)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle12` — `attribwrangle`
- inputs: 0 ← `merge26`; 1 ← `foreach_CreateBuildings_metadata5`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/IN9` — `null`
- inputs: 0 ← `attribwrangle12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `IN9`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/switch_UE_Attributes4` — `switch`
- inputs: 0 ← `IN9`; 1 ← `attribwrangle11`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OUT4` — `null`
- inputs: 0 ← `switch_UE_Attributes4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `OUT4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT4", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/foreach_end13` — `block_end`
- inputs: 0 ← `attribcreate5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateSmallBuildings · `templatepath` = ../foreach_CreateSmallBuildings

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/delete51` — `delete`
- inputs: 0 ← `merge24`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuidlingTrimLineOut4` — `null`
- inputs: 0 ← `CreateNUp8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/SmallBuildigsOut` — `null`
- inputs: 0 ← `foreach_end13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/OutToAttributes` — `null` [display, render]
- inputs: 0 ← `delete_HighResLots`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings` (22 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/groupdelete6` — `groupdelete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1061)]: `group1` = Cd_1_000_1_000_0_000

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `groupdelete6`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/GroupByColor1` — `attribwrangle`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/delete5` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_0_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/delete6` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/delete7` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/delete8` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/delete9` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/HR_Buildings_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/HR_Buildings_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/groupdelete61` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/HR_Buildings_03` — `groupcreate`
- inputs: 0 ← `groupdelete61`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/HR_Buildings_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/HR_Buildings_05` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/merge1` — `merge` [display, render]
- inputs: 0 ← `HR_Buildings_01`; 1 ← `HR_Buildings_02`; 2 ← `HR_Buildings_03`; 3 ← `HR_Buildings_04`; 4 ← `HR_Buildings_05`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor` (55 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color1` — `color`
- inputs: 0 ← `HR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/groupdelete6` — `groupdelete`
- inputs: 0 ← `HR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/polyext_WindowInsetMaster` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`prim("../../foreach_CreateLargeBuildings", 0,"WindowInset", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInsetMaster`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color3` — `color`
- inputs: 0 ← `HR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color8` — `color`
- inputs: 0 ← `HR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color2` — `color`
- inputs: 0 ← `HR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color4` — `color`
- inputs: 0 ← `HR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color5` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/HR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/color6` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors` (27 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/HR_MF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/polyext_WindowDepth` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/HR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/color3` — `color`
- inputs: 0 ← `HR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/HR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/color8` — `color`
- inputs: 0 ← `HR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/merge1` — `merge`
- inputs: 0 ← `HR_MF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateLargeBuildings", 0, "NumberOfFloors", 0)` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor` (24 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/color1` — `color`
- inputs: 0 ← `TopFloorCorners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/HR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/color3` — `color`
- inputs: 0 ← `HR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/HR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/color8` — `color`
- inputs: 0 ← `HR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeBuildings", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/HR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/HR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/merge1` — `merge`
- inputs: 0 ← `HR_CornersTop`; 1 ← `HR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof` (42 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = ParapetTop

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-prim("../../foreach_CreateLargeBuildings", 0, "RoofDepth", 0)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/HR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/delete6` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/HR_Parapet` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/merge3` — `merge`
- inputs: 0 ← `HR_Roof`; 1 ← `HR_Parapet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = ParapetTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/sweep2` — `sweep::2.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.02 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/ends1` — `ends`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/carve2` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/foreach_begin1` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/foreach_end1` — `block_end`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/foreach_begin2` — `block_begin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/foreach_end2` — `block_end`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/merge1` — `merge`
- inputs: 0 ← `sweep2`; 1 ← `foreach_end2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/HR_GuardRail` — `attribcreate::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/merge2` — `merge`
- inputs: 0 ← `merge3`; 1 ← `HR_GuardRail`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1` (55 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color1` — `color`
- inputs: 0 ← `HR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/groupdelete6` — `groupdelete`
- inputs: 0 ← `HR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/polyext_WindowInsetMaster` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0,"WindowInset", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInsetMaster`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color3` — `color`
- inputs: 0 ← `HR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color8` — `color`
- inputs: 0 ← `HR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color2` — `color`
- inputs: 0 ← `HR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color4` — `color`
- inputs: 0 ← `HR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color5` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/HR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/color6` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1` (27 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/HR_MF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor1/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/polyext_WindowDepth` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor1/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/HR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/color3` — `color`
- inputs: 0 ← `HR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/HR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/color8` — `color`
- inputs: 0 ← `HR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/merge1` — `merge`
- inputs: 0 ← `HR_MF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "NumberOfFloors", 0)` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT1", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors1/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1` (24 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/color1` — `color`
- inputs: 0 ← `TopFloorCorners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor1/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor1/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/HR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/color3` — `color`
- inputs: 0 ← `HR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/HR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/color8` — `color`
- inputs: 0 ← `HR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT1", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor1/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateLargeExrtaBuildings", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT1", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/HR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/HR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/merge1` — `merge`
- inputs: 0 ← `HR_CornersTop`; 1 ← `HR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1` (42 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = ParapetTop

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-prim("../../foreach_CreateLargeExrtaBuildings", 0, "RoofDepth", 0)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/HR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/delete6` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/HR_Parapet` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/merge3` — `merge`
- inputs: 0 ← `HR_Roof`; 1 ← `HR_Parapet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = ParapetTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/sweep2` — `sweep::2.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.02 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/ends1` — `ends`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/carve2` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/foreach_begin1` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/foreach_end1` — `block_end`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/foreach_begin2` — `block_begin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/foreach_end2` — `block_end`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/merge1` — `merge`
- inputs: 0 ← `sweep2`; 1 ← `foreach_end2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/HR_GuardRail` — `attribcreate::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/merge2` — `merge`
- inputs: 0 ← `merge3`; 1 ← `HR_GuardRail`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2` (24 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/color1` — `color`
- inputs: 0 ← `TopFloorCorners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor2/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor2/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/HR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/color3` — `color`
- inputs: 0 ← `HR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/HR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/color8` — `color`
- inputs: 0 ← `HR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT2", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor2/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2` (55 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color1` — `color`
- inputs: 0 ← `HR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/groupdelete6` — `groupdelete`
- inputs: 0 ← `HR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/polyext_WindowInsetMaster` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`prim("../../foreach_CreateSkyscrapers_01", 0,"WindowInset", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInsetMaster`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color3` — `color`
- inputs: 0 ← `HR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color8` — `color`
- inputs: 0 ← `HR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color2` — `color`
- inputs: 0 ← `HR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color4` — `color`
- inputs: 0 ← `HR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color5` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/HR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/color6` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2` (27 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/HR_MF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor2/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor2/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/HR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/color3` — `color`
- inputs: 0 ← `HR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/HR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/color8` — `color`
- inputs: 0 ← `HR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/merge1` — `merge`
- inputs: 0 ← `HR_MF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "NumberOfFloors", 0)` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT2", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors2/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSkyscrapers_01", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT2", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/HR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/HR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/merge1` — `merge`
- inputs: 0 ← `HR_CornersTop`; 1 ← `HR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2` (42 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = ParapetTop

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-prim("../../foreach_CreateSkyscrapers_01", 0, "RoofDepth", 0)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/HR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/delete6` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/HR_Parapet` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/merge3` — `merge`
- inputs: 0 ← `HR_Roof`; 1 ← `HR_Parapet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = ParapetTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/sweep2` — `sweep::2.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.02 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/ends1` — `ends`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/carve2` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/foreach_begin1` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/foreach_end1` — `block_end`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/foreach_begin2` — `block_begin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/foreach_end2` — `block_end`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/merge1` — `merge`
- inputs: 0 ← `sweep2`; 1 ← `foreach_end2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/HR_GuardRail` — `attribcreate::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/merge2` — `merge`
- inputs: 0 ← `merge3`; 1 ← `HR_GuardRail`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3` (55 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color1` — `color`
- inputs: 0 ← `HR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/groupdelete6` — `groupdelete`
- inputs: 0 ← `HR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/polyext_WindowInsetMaster` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`prim("../../foreach_CreateMediumBuildings", 0,"WindowInset", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInsetMaster`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color3` — `color`
- inputs: 0 ← `HR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color8` — `color`
- inputs: 0 ← `HR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color2` — `color`
- inputs: 0 ← `HR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color4` — `color`
- inputs: 0 ← `HR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color5` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/HR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/color6` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3` (27 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/HR_MF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor3/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor3/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/HR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/color3` — `color`
- inputs: 0 ← `HR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/HR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/color8` — `color`
- inputs: 0 ← `HR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/merge1` — `merge`
- inputs: 0 ← `HR_MF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateMediumBuildings", 0, "NumberOfFloors", 0)` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT3", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors3/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3` (24 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/color1` — `color`
- inputs: 0 ← `TopFloorCorners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor3/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor3/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/HR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/color3` — `color`
- inputs: 0 ← `HR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/HR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/color8` — `color`
- inputs: 0 ← `HR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT3", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor3/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateMediumBuildings", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT3", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/HR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/HR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/merge1` — `merge`
- inputs: 0 ← `HR_CornersTop`; 1 ← `HR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3` (42 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = ParapetTop

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-prim("../../foreach_CreateMediumBuildings", 0, "RoofDepth", 0)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/HR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/delete6` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/HR_Parapet` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/merge3` — `merge`
- inputs: 0 ← `HR_Roof`; 1 ← `HR_Parapet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = ParapetTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/sweep2` — `sweep::2.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.02 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/ends1` — `ends`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/carve2` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/foreach_begin1` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/foreach_end1` — `block_end`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/foreach_begin2` — `block_begin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/foreach_end2` — `block_end`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/merge1` — `merge`
- inputs: 0 ← `sweep2`; 1 ← `foreach_end2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/HR_GuardRail` — `attribcreate::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/merge2` — `merge`
- inputs: 0 ← `merge3`; 1 ← `HR_GuardRail`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4` (55 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color1` — `color`
- inputs: 0 ← `HR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/groupdelete6` — `groupdelete`
- inputs: 0 ← `HR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/polyext_WindowInsetMaster` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`prim("../../foreach_CreateSmallBuildings", 0,"WindowInset", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInsetMaster`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color3` — `color`
- inputs: 0 ← `HR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color8` — `color`
- inputs: 0 ← `HR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color2` — `color`
- inputs: 0 ← `HR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color4` — `color`
- inputs: 0 ← `HR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color5` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/HR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/color6` — `color`
- inputs: 0 ← `HR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4` (27 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/HR_MF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor4/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor4/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/HR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/color3` — `color`
- inputs: 0 ← `HR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/HR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/color8` — `color`
- inputs: 0 ← `HR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/merge1` — `merge`
- inputs: 0 ← `HR_MF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateSmallBuildings", 0, "NumberOfFloors", 0)` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT4", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateMidFloors4/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4` (24 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/color1` — `color`
- inputs: 0 ← `TopFloorCorners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/polyext_WindowInset` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor4/polyext_WindowInsetMaster/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/polyext_WindowDepth` — `polyextrude::2.0`
- inputs: 0 ← `polyext_WindowInset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../CreateGroundFloor4/polyext_WindowDepth/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/delete8` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/HR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/color3` — `color`
- inputs: 0 ← `HR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/delete9` — `delete`
- inputs: 0 ← `polyext_WindowDepth`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/HR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/color8` — `color`
- inputs: 0 ← `HR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT4", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTopFloor4/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateSmallBuildings", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT4", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/HR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/HR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/merge1` — `merge`
- inputs: 0 ← `HR_CornersTop`; 1 ← `HR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4` (42 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = ParapetTop

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-prim("../../foreach_CreateSmallBuildings", 0, "RoofDepth", 0)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/HR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/delete6` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/HR_Parapet` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/merge3` — `merge`
- inputs: 0 ← `HR_Roof`; 1 ← `HR_Parapet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = ParapetTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/sweep2` — `sweep::2.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.02 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/ends1` — `ends`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/carve2` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/foreach_begin1` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/foreach_end1` — `block_end`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/foreach_begin2` — `block_begin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/foreach_end2` — `block_end`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/merge1` — `merge`
- inputs: 0 ← `sweep2`; 1 ← `foreach_end2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/HR_GuardRail` — `attribcreate::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/merge2` — `merge`
- inputs: 0 ← `merge3`; 1 ← `HR_GuardRail`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR` (5 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingPlanesOut

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/delete6` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = @name=LowResLots · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings` — `subnet`
- inputs: 0 ← `delete6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/normal1` — `normal`
- inputs: 0 ← `CreateBuildings`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings` (79 nodes, context Sop)

- dots: __dot1 ← IN 0 1; __dot2 ← GroupByColor 0 1; __dot3 ← delete5 0 1; __dot4 ← merge2 0 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/fuse1` — `fuse::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_CreateBuildings` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/IN` — `null`
- inputs: 0 ← `foreach_CreateBuildings`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/resample1` — `resample`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateBuildings", 0, "CornerSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CornerPts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/color1` — `color`
- inputs: 0 ← `CornerPts`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CornerPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/carve1` — `carve`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribpromote1` — `attribpromote`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupByColor` — `attribwrangle`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/polydoctor1` — `polydoctor`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "on" · `deletesmallmanifolds` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/connectivity1` — `connectivity`
- inputs: 0 ← `polydoctor1`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/convert1` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/join1` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/resample2` — `resample`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/resample3` — `resample`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`prim("../foreach_CreateBuildings", 0, "MainModSize", 0)` · `dosegs` = "off" · `segs` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_end2` — `block_end`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "valid_pt modified_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/Walls` — `groupcreate`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete2` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/Corners` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/merge1` — `merge`
- inputs: 0 ← `Walls`; 1 ← `Corners`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateNUp` — `attribwrangle`
- inputs: 0 ← `merge1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/BLD_FOOTPRINT_IN` — `null`
- inputs: 0 ← `CreateNUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateGroundFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/MF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateMidFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/TF_MAIN_OUT` — `null`
- inputs: 0 ← `CreateTopFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop` — `subnet`
- inputs: 0 ← `BLD_FOOTPRINT_IN`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/TP_MAIN_OUT` — `null`
- inputs: 0 ← `CreateTop`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof` — `subnet`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/merge2` — `merge`
- inputs: 0 ← `GF_MAIN_OUT`; 1 ← `MF_MAIN_OUT`; 2 ← `TF_MAIN_OUT`; 3 ← `TP_MAIN_OUT`; 4 ← `CreateRoof`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete10` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete12` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete11` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete9` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_end3` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/merge6` — `merge`
- inputs: 0 ← `uvunwrap3`; 1 ← `uvunwrap2`; 2 ← `foreach_end3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete6` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/sort1` — `sort`
- inputs: 0 ← `delete6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/WindowsLit` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete7` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/LR_WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete8` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/LR_WindowsUnLit` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/merge4` — `merge`
- inputs: 0 ← `LR_WindowsLit`; 1 ← `LR_WindowsUnLit`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/merge5` — `merge`
- inputs: 0 ← `merge4`; 1 ← `(__dot3)`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_CreateBuildings_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge5`; 1 ← `foreach_CreateBuildings_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/IN1` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/OUT` — `null`
- inputs: 0 ← `switch_UE_Attributes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `OUT`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TotalBuildingHeight · `type1` = "float" · `value1v` = ƒ`bbox("../OUT", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateBuildings · `templatepath` = ../foreach_CreateBuildings

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/ColorCoded_LR` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/Skyscrapers` — `groupexpression`
- inputs: 0 ← `ColorCoded_LR`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@TotalBuildingHeight > 50" · `mergeop1` = "replace"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete3` — `delete`
- inputs: 0 ← `Skyscrapers`
- parms [defaults: consensus(n=3347)]: `group` = Skyscrapers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings` — `subnet`
- inputs: 0 ← `delete3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete4` — `delete`
- inputs: 0 ← `Skyscrapers`
- parms [defaults: consensus(n=3347)]: `group` = Skyscrapers · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers` — `subnet`
- inputs: 0 ← `delete4`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/merge3` — `merge`
- inputs: 0 ← `GroupBuildings`; 1 ← `GroupSkyscrapers`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/ColorCodedByBuilding_LR` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/output0` — `output` [display, render]
- inputs: 0 ← `ColorCodedByBuilding_LR`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `IN`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/BuidlingTrimLineOut` — `null`
- inputs: 0 ← `CreateNUp1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/delete5` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor` (54 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "GroundFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete1` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/knife1` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/sort1` — `sort`
- inputs: 0 ← `knife1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 22 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/DoorGroup` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete2` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_DoorWalls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color1` — `color`
- inputs: 0 ← `LR_GF_DoorWalls`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete3` — `delete`
- inputs: 0 ← `DoorGroup`
- parms [defaults: consensus(n=3347)]: `group` = DoorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/knife6` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_WindowBase` — `attribcreate::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/groupdelete6` — `groupdelete`
- inputs: 0 ← `LR_GF_WindowBase`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color7` — `color`
- inputs: 0 ← `groupdelete6`
- parms: `color` = 0.30000001192092896 0.07500000298023224 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/knife7` — `clip::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "GroundFloorWindowHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/grouprange1` — `grouprange`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`prim("../../foreach_CreateBuildings", 0, "WindowInset", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color3` — `color`
- inputs: 0 ← `LR_GF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete9` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color8` — `color`
- inputs: 0 ← `LR_GF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_SolidWalls` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color2` — `color`
- inputs: 0 ← `LR_GF_SolidWalls`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color7`; 2 ← `groupdelete2`; 3 ← `color2`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete6` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color4` — `color`
- inputs: 0 ← `LR_GF_Corners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/delete7` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/knife2` — `clip::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "DoorHeight", 0)` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/knife3` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/attribdelete5` — `attribdelete`
- inputs: 0 ← `knife3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_AboveDoors_01` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color5` — `color`
- inputs: 0 ← `LR_GF_AboveDoors_01`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/knife4` — `clip::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "doorHeight", 0)+3` 0 · `dir` = 0 1 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/attribdelete6` — `attribdelete`
- inputs: 0 ← `knife4`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/LR_GF_AboveDoors_02` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/color6` — `color`
- inputs: 0 ← `LR_GF_AboveDoors_02`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/merge1` — `merge` [display, render]
- inputs: 0 ← `merge2`; 1 ← `color4`; 2 ← `color5`; 3 ← `color6`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors` (25 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/Ext_MidFloorCorners` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/groupdelete1` — `groupdelete`
- inputs: 0 ← `Ext_MidFloorCorners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/color2` — `color`
- inputs: 0 ← `MidFloorCorners`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/LR_MF_WindowCorners` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/Ext_MidFloors` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "MidFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/groupdelete2` — `groupdelete`
- inputs: 0 ← `Ext_MidFloors`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/MidFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `MidFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor/polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/LR_MF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/color3` — `color`
- inputs: 0 ← `LR_MF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/delete9` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/LR_MF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/color8` — `color`
- inputs: 0 ← `LR_MF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/merge1` — `merge`
- inputs: 0 ← `LR_MF_WindowCorners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`prim("../../foreach_CreateBuildings", 0, "NumberOfFloors", 0)+1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "MidFloorHeight", 0)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../GF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse2`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateMidFloors/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor` (25 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/polyext_TopFloor` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/color1` — `color`
- inputs: 0 ← `TopFloorCorners`
- parms: `deleteallcolorattribs` = "on" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/LR_TF_Corners` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/polyext_TopFloor1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "TopFloorHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyext_TopFloor1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/TopFloors` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `TopFloors`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../../CreateGroundFloor/polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/LR_TF_WindowWalls` — `attribcreate::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/color3` — `color`
- inputs: 0 ← `LR_TF_WindowWalls`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/delete9` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/LR_TF_WindowPlanes` — `attribcreate::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/color8` — `color`
- inputs: 0 ← `LR_TF_WindowPlanes`
- parms: `color` = 0 1 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color8`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/merge1` — `merge`
- inputs: 0 ← `LR_TF_Corners`; 1 ← `merge3`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/transform7` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/transform2` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/reverse3` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse3`
- parms: `ptdel` = "* ^P ^Cd" · `primdel` = "* ^name"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTopFloor/color2` — `color`
- parms: `deleteallcolorattribs` = "on" · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/polyext_TopHieght` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`prim("../../foreach_CreateBuildings", 0, "TopHeight", 0)` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/TopHeight` — `groupcreate`
- inputs: 0 ← `polyext_TopHieght`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/transform8` — `xform`
- inputs: 0 ← `TopHeight`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/transform3` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../TF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/reverse4` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/GroupByColor` — `attribwrangle`
- inputs: 0 ← `reverse4`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/delete2` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/LR_CornersTop` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/delete3` — `delete`
- inputs: 0 ← `GroupByColor`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "* ^P" · `primdel` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/LR_WallsTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/merge1` — `merge`
- inputs: 0 ← `LR_CornersTop`; 1 ← `LR_WallsTop`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/normal1` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof` (8 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TP_MAIN_OUT

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/RoofPlane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/delete3` — `delete`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/LR_Roof` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/output0` — `output` [display, render]
- inputs: 0 ← `LR_Roof`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/GroupByColor1` — `attribwrangle`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/delete5` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_0_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/delete6` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/delete7` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/delete8` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/delete9` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/LR_Buildings_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/LR_Buildings_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/LR_Buildings_03` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/LR_Buildings_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/LR_Buildings_05` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/merge1` — `merge` [display, render]
- inputs: 0 ← `LR_Buildings_01`; 1 ← `LR_Buildings_02`; 2 ← `LR_Buildings_03`; 3 ← `LR_Buildings_04`; 4 ← `LR_Buildings_05`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers` (20 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/GroupByColor1` — `attribwrangle`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/delete5` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_0_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/delete6` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/delete7` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/delete8` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/delete9` — `delete`
- inputs: 0 ← `GroupByColor1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/LR_Skyscrapers_01` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/LR_Skyscrapers_02` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/LR_Skyscrapers_03` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/LR_Skyscrapers_04` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/LR_Skyscrapers_05` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/merge1` — `merge`
- inputs: 0 ← `LR_Skyscrapers_01`; 1 ← `LR_Skyscrapers_02`; 2 ← `LR_Skyscrapers_03`; 3 ← `LR_Skyscrapers_04`; 4 ← `LR_Skyscrapers_05`

#### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/Process_LR` (3 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/Process_LR/BuildingBaseIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_LR_Out

#### `/ProcessBuildings/CreateBuildings/Process_LR/attribdelete1` — `attribdelete` [display, render]
- inputs: 0 ← `BuildingBaseIn3`
- parms: `ptdel` = "BlockNumber buildingHeight orient tangentu up" · `primdel` = "* ^name ^unreal*"

#### `/ProcessBuildings/CreateBuildings/Process_LR/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/Process_MR` (4 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/Process_MR/BuildingBaseIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_MR_Out

#### `/ProcessBuildings/CreateBuildings/Process_MR/attribdelete1` — `attribdelete`
- inputs: 0 ← `BuildingBaseIn1`
- parms: `ptdel` = "BlockNumber buildingHeight orient tangentu up" · `primdel` = "* ^name ^unreal*"

#### `/ProcessBuildings/CreateBuildings/Process_MR/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/Process_MR/delete1` — `delete` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/ProcessBuildings/CreateBuildings/Process_HR` (5 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/Process_HR/BuildingBaseIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_HR_Out

#### `/ProcessBuildings/CreateBuildings/Process_HR/attribdelete1` — `attribdelete`
- inputs: 0 ← `BuildingBaseIn2`
- parms: `ptdel` = "BlockNumber buildingHeight orient tangentu up" · `primdel` = "* ^name ^unreal*"

#### `/ProcessBuildings/CreateBuildings/Process_HR/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/ProcessBuildings/CreateBuildings/Process_HR/delete1` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=HR_GF_WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/Process_HR/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `delete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0 0 0 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 1 1 1 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

### Network `/ProcessBuildings/CreateBuildings/ApplyFinalColors` (17 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete6` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Windows* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete2` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowsLit* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0.6150000095367432 0.23000001907348633 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 1 1 0.7139999866485596 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete3` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowsLit* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.5 0.5 0.5 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/merge4` — `merge`
- inputs: 0 ← `attribwrangle1`; 1 ← `attribwrangle2`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete12` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Windows* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete10` — `delete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete10`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete11` — `delete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete11`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.5 0.5 0.5 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/merge2` — `merge`
- inputs: 0 ← `attribwrangle4`; 1 ← `attribwrangle3`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/merge3` — `merge`
- inputs: 0 ← `merge4`; 1 ← `merge2`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/normal1` — `normal`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/delete9` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = @name=*WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/CreateBuildings/subnet2` (2 nodes, context Sop)


#### `/ProcessBuildings/CreateBuildings/subnet2/delete1` — `delete` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/CreateBuildings/subnet2/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/ProcessBuildingPlanes` (16 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingPlanes/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../PreProcessBlocksOut

#### `/ProcessBuildings/ProcessBuildingPlanes/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../prep_bld_planes/BLD_PLANES_OUT

#### `/ProcessBuildings/ProcessBuildingPlanes/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../prep_split_planes/BLACK_TO_BLD_OUT

#### `/ProcessBuildings/ProcessBuildingPlanes/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../prep_split_planes/GREEN_TO_BLD_OUT

#### `/ProcessBuildings/ProcessBuildingPlanes/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`

#### `/ProcessBuildings/ProcessBuildingPlanes/fuse2` — `fuse::2.0` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessBuildings/ProcessBuildingPlanes/connectivity2` — `connectivity`
- inputs: 0 ← `fuse2`

#### `/ProcessBuildings/ProcessBuildingPlanes/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessBuildings/ProcessBuildingPlanes/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `boundtype` = "rectangle" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/ProcessBuildings/ProcessBuildingPlanes/foreach_end1` — `block_end`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessBuildings/ProcessBuildingPlanes/output0` — `output`
- inputs: 0 ← `fuse2`
- parms: `outputidx` = 0

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace` — `subnet`
- inputs: 0 ← `object_merge7`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes` — `subnet`
- inputs: 0 ← `createVaryingSpace`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_bld_planes` — `subnet`
- inputs: 0 ← `createVaryingSpace`

#### `/ProcessBuildings/ProcessBuildingPlanes/BLD_PLANES_OUT` — `null`
- inputs: 0 ← `prep_bld_planes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingPlanes/SPLIT_PLANES_OUT` — `null`
- inputs: 0 ← `prep_split_planes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace` (7 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = bldAdjust · `class1` = "point" · `type1` = "float" · `string1` = ""

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/foreach_end3` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`point("../attribcreate1", 0, "bldAdjust", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/foreach_end2` — `block_end`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessBuildings/ProcessBuildingPlanes/createVaryingSpace/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end2`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes` (16 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/attribdelete1` — `attribdelete`
- inputs: 0 ← `(0)`
- parms: `ptdel` = bldAdjust

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete5` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = "black green" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = black · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = green · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/sort1` — `sort`
- inputs: 0 ← `delete6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = blackDeleteRange · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete8` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = blackDeleteRange · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/sort2` — `sort`
- inputs: 0 ← `delete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/grouprange2` — `grouprange`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=378)]: `groupname1` = GreenDeleteRange · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete9` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = GreenDeleteRange · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete10` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = GreenDeleteRange · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/GREEN_OUT` — `null`
- inputs: 0 ← `delete10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/delete11` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = blackDeleteRange · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/BLACK_OUT` — `null` [display, render]
- inputs: 0 ← `delete11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/BLACK_TO_BLD_OUT` — `null`
- inputs: 0 ← `delete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_split_planes/GREEN_TO_BLD_OUT` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessBuildings/ProcessBuildingPlanes/prep_bld_planes` (4 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingPlanes/prep_bld_planes/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "black green" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_bld_planes/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete1`
- parms: `ptdel` = bldAdjust

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_bld_planes/BLD_PLANES_OUT` — `null` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingPlanes/prep_bld_planes/output0` — `output`
- inputs: 0 ← `BLD_PLANES_OUT`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/ProcessBuildingHeights` (37 nodes, context Sop)

- dots: __dot1 ← PlanesToSkyscrapers 0 1

#### `/ProcessBuildings/ProcessBuildingHeights/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RampBasedHeightOut

#### `/ProcessBuildings/ProcessBuildingHeights/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RadialBasedHeightOut

#### `/ProcessBuildings/ProcessBuildingHeights/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PointBasedHeightOut

#### `/ProcessBuildings/ProcessBuildingHeights/switch_BVLD_HEIGHT_ADJ` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge4`; 2 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../HeightStyle")`

#### `/ProcessBuildings/ProcessBuildingHeights/OUT_HEIGHT` — `null`
- inputs: 0 ← `switch_BVLD_HEIGHT_ADJ`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ProcessBuildingPlanesOut

#### `/ProcessBuildings/ProcessBuildingHeights/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `object_merge8`
- parms: `class` = "primitive" · `name` = NumberOfFloors · `dimensions` = 1 · `min` = 5 0 0 0 · `max` = 100 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 8253 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2` — `attribvop`
- inputs: 0 ← `OUT_HEIGHT`; 1 ← `attribrandomize1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight` — `subnet`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight` — `subnet`

#### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight` — `subnet`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeightOut` — `null`
- inputs: 0 ← `PointBasedHeight`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeightOut` — `null`
- inputs: 0 ← `RampBasedHeight`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeightOut` — `null`
- inputs: 0 ← `RadialBasedHeight`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = LotsSmall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/SmallLots` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=179)]: `inname` = NumberOfFloors · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/ProcessBuildings/ProcessBuildingHeights/LotsSmall` — `groupexpression`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@area < 1000" · `mergeop1` = "replace"

#### `/ProcessBuildings/ProcessBuildingHeights/delete1` — `delete`
- inputs: 0 ← `LotsSmall`
- parms [defaults: consensus(n=3347)]: `group` = LotsSmall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/delete2` — `delete`
- inputs: 0 ← `LotsSmall`
- parms [defaults: consensus(n=3347)]: `group` = LotsSmall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = NumberOfFloors · `type1` = "int" · `value1v` = 1 0 0 0 · `string1` = ""

#### `/ProcessBuildings/ProcessBuildingHeights/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `attribcreate1`

#### `/ProcessBuildings/ProcessBuildingHeights/PlanesToSkyscrapers` — `groupexpression`
- inputs: 0 ← `merge1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@NumberOfFloors > 10" · `mergeop1` = "replace"

#### `/ProcessBuildings/ProcessBuildingHeights/delete3` — `delete`
- inputs: 0 ← `PlanesToSkyscrapers`
- parms [defaults: consensus(n=3347)]: `group` = LotsSmall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/LotsMedium` — `groupexpression`
- inputs: 0 ← `delete3`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@area < 6000" · `mergeop1` = "replace"

#### `/ProcessBuildings/ProcessBuildingHeights/delete5` — `delete`
- inputs: 0 ← `LotsMedium`
- parms [defaults: consensus(n=3347)]: `group` = LotsMedium · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/MediumLots` — `null`
- inputs: 0 ← `delete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/delete6` — `delete`
- inputs: 0 ← `LotsMedium`
- parms [defaults: consensus(n=3347)]: `group` = LotsMedium · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/LotsLarge` — `groupexpression`
- inputs: 0 ← `delete6`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@area < 12000" · `mergeop1` = "replace"

#### `/ProcessBuildings/ProcessBuildingHeights/delete7` — `delete`
- inputs: 0 ← `LotsLarge`
- parms [defaults: consensus(n=3347)]: `group` = LotsLarge · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/LargeLots` — `null`
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/delete8` — `delete`
- inputs: 0 ← `LotsLarge`
- parms [defaults: consensus(n=3347)]: `group` = LotsLarge · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/LotsXtraLarge` — `groupcreate`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessBuildings/ProcessBuildingHeights/XtraLargeLots` — `null`
- inputs: 0 ← `LotsXtraLarge`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/merge2` — `merge`
- inputs: 0 ← `SmallLots`; 1 ← `MediumLots`; 2 ← `LargeLots`; 3 ← `XtraLargeLots`

#### `/ProcessBuildings/ProcessBuildingHeights/attribdelete6` — `attribdelete` [display, render]
- inputs: 0 ← `merge2`
- parms: `ptdel` = "BlockNumber Cd tangentu"

#### `/ProcessBuildings/ProcessBuildingHeights/output0` — `output`
- inputs: 0 ← `attribdelete6`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/ProcessBuildingHeights/attribvop2` (10 nodes, context Vop)


#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/importprim1` — `importprim`
- parms: `signature` = default · `opinput` = opinput:1 · `attribute` = NumberOfFloors

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/colormix1` — `colormix`
- inputs: 2 ← `vectofloat1`
- parms [defaults: consensus(n=42)]: `primary` = 1 1 1 · `secondary` = 0 0 0

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/vectofloat2` — `vectofloat`
- inputs: 0 ← `colormix1`

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/multiply1` — `multiply`
- inputs: 0 ← `importprim1`; 1 ← `vectofloat2`

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/floattoint1` — `floattoint`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=3)]: `fval` = 0

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 1 · `intdef` = 1 · `constname` = Value · `constlabel` = Constant

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/add1` — `add`
- inputs: 0 ← `floattoint1`; 1 ← `const1`

#### `/ProcessBuildings/ProcessBuildingHeights/attribvop2/bind2` — `bind`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=51)]: `parmname` = NumberOfFloors · `parmtype` = "int" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight` (18 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/PREP_IN1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ProcessBuildingPlanesOut

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/PREP_IN2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ProcessBuildingPlanesOut

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/scatter2` — `scatter::2.0`
- inputs: 0 ← `PREP_IN2`
- parms [defaults: consensus(n=36)]: `npts` = 3 · `usedensityattrib` = "off" · `seed` = 2.33 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/delete1` — `delete`
- inputs: 0 ← `scatter2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/transform3` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/delete2` — `delete`
- inputs: 0 ← `scatter2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/transform4` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/delete5` — `delete`
- inputs: 0 ← `scatter2`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/transform5` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/merge3` — `merge`
- inputs: 0 ← `merge2`; 1 ← `transform5`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/switch3` — `switch`
- inputs: 0 ← `transform3`; 1 ← `merge2`; 2 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `switch3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/HEIGHT_PT_OUT` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/get_max_distance_per_pt` — `attribwrangle`
- inputs: 0 ← `PREP_IN1`; 1 ← `HEIGHT_PT_OUT`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/attribpromote2` — `attribpromote`
- inputs: 0 ← `get_max_distance_per_pt`
- parms [defaults: consensus(n=179)]: `inname` = maxdist · `inclass` = "point" · `outclass` = "detail" · `method` = "max"

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/get_radiant` — `attribwrangle` [display, render]
- inputs: 0 ← `attribpromote2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Frequency` = 10 · `max_dist` = 55 · `radiant_radius` = 1 · `Saturation` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `Frequency`, `vex_precision`, `min_dist`, `max_dist`, `radiant_radius`, `Saturation`, `vex_strictvariables`

#### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/OUT` — `null`
- inputs: 0 ← `get_radiant`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight` (5 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/PREP_IN3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ProcessBuildingPlanesOut

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribdelete1` — `attribdelete`
- inputs: 0 ← `PREP_IN3`
- parms: `primdel` = "Cd rand_color"

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/uvtexture1` — `texture`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1` — `attribvop` [display, render]
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp1` = ƒ`ch("../../../../MainHeightRamp")` · `ramp1_1pos` = ƒ`ch("../../../../MainHeightRamp1pos")` · `ramp1_1c` = ƒ`ch("../../../../MainHeightRamp1cr")` ƒ`ch("../../../../MainHeightRamp1cg")` ƒ`ch("../../../../MainHeightRamp1cb")` · `ramp1_1interp` = ƒ`ch("../../../../MainHeightRamp1interp")` · `ramp1_2pos` = ƒ`ch("../../../../MainHeightRamp2pos")` · `ramp1_2c` = ƒ`ch("../../../../MainHeightRamp2cr")` ƒ`ch("../../../../MainHeightRamp2cg")` ƒ`ch("../../../../MainHeightRamp2cb")` · `ramp1_2interp` = ƒ`ch("../../../../MainHeightRamp2interp")` · `rampmult` = ƒ`ch("../../../../HeightRampMult")` · `rampmult1pos` = ƒ`ch("../../../../HeightRampMult1pos")` · `rampmult1c` = ƒ`ch("../../../../HeightRampMult1cr")` ƒ`ch("../../../../HeightRampMult1cg")` ƒ`ch("../../../../HeightRampMult1cb")` · `rampmult1interp` = ƒ`ch("../../../../HeightRampMult1interp")` · `rampmult2pos` = ƒ`ch("../../../../HeightRampMult2pos")` · `rampmult2c` = ƒ`ch("../../../../HeightRampMult2cr")` ƒ`ch("../../../../HeightRampMult2cg")` ƒ`ch("../../../../HeightRampMult2cb")` · `rampmult2interp` = ƒ`ch("../../../../HeightRampMult2interp")` · `rampmult3pos` = ƒ`ch("../../../../HeightRampMult3pos")` · `rampmult3c` = ƒ`ch("../../../../HeightRampMult3cr")` ƒ`ch("../../../../HeightRampMult3cg")` ƒ`ch("../../../../HeightRampMult3cb")` · `rampmult3interp` = ƒ`ch("../../../../HeightRampMult3interp")` · `rampmult4pos` = ƒ`ch("../../../../HeightRampMult4pos")` · `rampmult4c` = ƒ`ch("../../../../HeightRampMult4cr")` ƒ`ch("../../../../HeightRampMult4cg")` ƒ`ch("../../../../HeightRampMult4cb")` · `rampmult4interp` = ƒ`ch("../../../../HeightRampMult4interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp1`, `switcher`, `rampmult`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/output0` — `output`
- inputs: 0 ← `attribvop1`
- parms: `outputidx` = 0

### Network `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1` (11 nodes, context Vop)


#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = rampmult · `parmlabel` = "Ramp Mult" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp1 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `ramp1`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/add1` — `add`
- inputs: 0 ← `ramp2`; 1 ← `vectofloat1`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `floattovec1`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `vectofloat1`; 1 ← `ramp2`

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = switcher · `parmlabel` = "Switcher Index" · `parmtype` = "int" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/attribvop1/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `vectofloat1`; 2 ← `multiply1`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

### Network `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight` (4 nodes, context Sop)


#### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight/PREP_IN4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ProcessBuildingPlanesOut

#### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight/basic_falloff` — `attribwrangle`
- inputs: 0 ← `PREP_IN4`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `min_dist` = 0.7 · `max_dist` = 1024
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `min_dist`, `max_dist`, `vex_precision`, `rad_center_x`, `rad_center_y`, `rad_center_z`, `vex_strictvariables`

#### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight/output0` — `output` [display, render]
- inputs: 0 ← `basic_falloff`
- parms: `outputidx` = 0

#### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight/switch1` — `switch`
- parms [defaults: consensus(n=1222)]: `input` = 1

### Network `/process_intake` (7 nodes, context Sop)


#### `/process_intake/IN` — `null`
- inputs: 0 ← `(0)` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_intake/delete2` — `delete`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3347)]: `group` = " @name=BuildingLots" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_intake/delete4` — `delete`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3347)]: `group` = "BL_sidewalk @name=LargeRoad" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_intake/switch1` — `switch`
- inputs: 0 ← `delete2`; 1 ← `IN`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/process_intake/BUILDING_PLANE_IN` — `null` [display, render]
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_intake/SIDEWALKS_IN` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_intake/BLOCKS_IN` — `null`
- inputs: 0 ← `IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/PreProcessBlocks` (18 nodes, context Sop)


#### `/PreProcessBlocks/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../PROCESS_BLOCK

#### `/PreProcessBlocks/partition1` — `partition`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/PreProcessBlocks/delete17` — `delete` [display, render]
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/PreProcessBlocks/delete18` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/PreProcessBlocks/delete19` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/PreProcessBlocks/delete20` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/PreProcessBlocks/delete21` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/PreProcessBlocks/delete22` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/PreProcessBlocks/black` — `groupcreate`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/PreProcessBlocks/blue` — `groupcreate`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/PreProcessBlocks/green` — `groupcreate`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/PreProcessBlocks/cyan` — `groupcreate`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/PreProcessBlocks/red` — `groupcreate`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/PreProcessBlocks/yellow` — `groupcreate`
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/PreProcessBlocks/merge2` — `merge`
- inputs: 0 ← `black`; 1 ← `blue`; 2 ← `green`; 3 ← `cyan`; 4 ← `red`; 5 ← `yellow`

#### `/PreProcessBlocks/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = color*

#### `/PreProcessBlocks/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `primdel` = "cluster rand_color"

#### `/PreProcessBlocks/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/process_building_planes` (10 nodes, context Sop)


#### `/process_building_planes/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../process_intake/BUILDING_PLANE_IN

#### `/process_building_planes/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_building_planes/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/process_building_planes/foreach_begin7` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/process_building_planes/bound1` — `bound`
- inputs: 0 ← `foreach_begin7`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/process_building_planes/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_building_planes/foreach_end7` — `block_end`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/process_building_planes/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end7`
- parms: `ptdel` = Cd

#### `/process_building_planes/OUT_BBOX` — `null`
- inputs: 0 ← `attribdelete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_building_planes/output0` — `output` [display, render]
- inputs: 0 ← `OUT_BBOX`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/ProcessBuildings/CreateBuildings/AR_CornerSize` · `noiseexpression` (attribadjustinteger)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/ProcessBuildings/CreateBuildings/CreateProxies/attribwrangle8` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@BuildingID = id;
```

### `/ProcessBuildings/CreateBuildings/CreateProxies/attribwrangle1` · `snippet` (attribwrangle)
```c
float r = rand(@BuildingID*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateProxies/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@BuildingID*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/attribwrangle4` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateGroundFloor/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateTop/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupBuildings/GroupByColor1` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/GroupSkyscrapers/GroupByColor1` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle4` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_SC` · `noiseexpression` (attribadjustinteger)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_SM` · `noiseexpression` (attribadjustinteger)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_MD` · `noiseexpression` (attribadjustinteger)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_LG` · `noiseexpression` (attribadjustinteger)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/AR_CornerSize_XL` · `noiseexpression` (attribadjustinteger)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor1` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle5` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor2` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle7` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle8` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor3` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle9` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle10` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupByColor4` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle12` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/attribwrangle11` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/GroupBuildings/GroupByColor1` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor1/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop1/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor2/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop2/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor3/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop3/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateGroundFloor4/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateTop4/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/attribwrangle4` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateGroundFloor/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateTop/GroupByColor` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupBuildings/GroupByColor1` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/GroupSkyscrapers/GroupByColor1` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/ProcessBuildings/CreateBuildings/Process_HR/attribwrangle1` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle1` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/CreateBuildings/ApplyFinalColors/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/get_max_distance_per_pt` · `snippet` (attribwrangle)
```c
int totalpts = npoints(1);
float dists[];
float maxd = 0;

for(int i=0; i < totalpts; i++){
    vector npos = point(1, "P", i);
    float dist = distance(v@P, npos);
    push(dists, dist);
    
    if(dist > maxd)
        maxd = dist;
}

f[]@dists = dists;
f@maxdist = maxd;
```

### `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/get_radiant` · `snippet` (attribwrangle)
```c
@Cd = set(0,0,0);

float min_dist = ch("min_dist");
float max_dist = ch("max_dist");
float range = max_dist - min_dist;

float freq = chf("Frequency");
float dists[] = f[]@dists;
float maxd = detail(0, "maxdist") * chf("radiant_radius");

float amp = 0;

foreach(float dist; dists)
{
    float strength = fit(dist, 0, maxd, 0, 1);
    // amp += sin(dist * freq) * strength * chf("Displacement");
    amp += ((clamp(dist*freq, min_dist, max_dist) - min_dist) / range) * strength * chf("Saturation");
}
@Cd += set(amp, 0, 0);
```

### `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight/basic_falloff` · `snippet` (attribwrangle)
```c
float min_dist = ch("min_dist");
float max_dist = ch("max_dist");
float rad_ctr_x = ch("rad_center_x");
float rad_ctr_y = ch("rad_center_y");
float rad_ctr_z = ch("rad_center_z");

vector lookup_pt = (rad_ctr_x ,rad_ctr_y, rad_ctr_z);
vector lookup_vec = lookup_pt - @P;
float distance = length(lookup_vec);
vector lookup_dir = normalize(lookup_vec);


float range = max_dist - min_dist;
float norm_dist = (clamp(distance, min_dist, max_dist) - min_dist) / range;


//Now we can do complement and falloff powers

@Cd.r = norm_dist;
@Cd.g = 0;
@Cd.b = 0;
```
