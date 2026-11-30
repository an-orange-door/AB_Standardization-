# SkyscraperGenerator 2.1 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.SkyscraperGenerator.2.1.hda`
- extracted: `C:/abtmp/mx/SkyscraperGenerator_2.1/AB_8_8Sop_1SkyscraperGenerator_8_82.1`
- operator: `AB::SkyscraperGenerator::2.1` label "AB Skyscraper"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1962
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `FT_BuildingStyle` "Building Style" ordinal · default `0` · menu: 0 `0` Style 01, 1 `1` Style 02, 2 `2` Style 03, 3 `3` Style 04
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `UVStyleMenu` "UV Style" ordinal · default `1` · menu: 0 ` 0` Normal, 1 `1` Unreal, 2 `2` Unity
- `ToolModeOn` "Tool Mode" toggle · default `0`
- `LightmapsOn` "Lightmaps On" toggle · default `0`
- `UVLayoutOn` "UV Layout On" toggle · default `0`
- `VisUV` "Vis UV" toggle · default `0`
- `AddBuildingBase` "Add Base" toggle · default `0`
- `BuildingOptions` "Building Options" label · default `Building Options`
- `BuildingWidth` "Building Width" float · default `100` · range `1 400`
- `BuildingDepth` "Building Depth" float · default `100` · range `1 400`
- `BldCornerSize` "Corner Size" float · default `100` · range `1 400`
- `BuildingHeight` "Building Height" integer · default `300` · range `1 400`
- `GF_Height` "Ground Flr. Height" integer · default `20` · range `1 100`
- `TF_Height` "Top Flr Height" integer · default `10` · range `1 100`
- `TP_Height` "Top Height" integer · default `10` · range `1 100`
- `MainModuleHeight` "Module Height" integer · default `6` · range `1 10`
- `MainModuleWidth` "Module Width" float · default `10` · range `0! 5`
- `sepparm3` "Separator" separator · default ``
- `labelparm2` "Roof Options" label · default ``
- `RoofStyle` "Roof Style" ordinal · default `0` · menu: 0 `0` Flat, 1 `1` Multi-Extrude, 2 `2` Barrel Vault
- `AddGuardRail` "Add Guard Rail" toggle · default `1` · hidewhen `{ RoofStyle == 2 }`
- `inset` "Inset 1" float · default `2` · range `0! 4` · hidewhen `{ RoofStyle != 1 }`
- `dist2` "Extrude 1" float · default `20` · range `0 60` · hidewhen `{ RoofStyle != 1 }`
- `inset2` "Inset 2" float · default `2` · range `0 10` · hidewhen `{ RoofStyle != 1 }`
- `dist3` "Distance 2" float · default `20` · range `0! 60` · hidewhen `{ RoofStyle != 1 }`
- `GuardRailHeight` "Guard Rail Height" float · default `1` · range `0 10` · hidewhen `{ AddGuardRail != 1 }`
- `SupportSeperation` "Support Seperation" float · default `2` · range `0! 5` · hidewhen `{ AddGuardRail != 1 }`
- `RailRadius` "Rail Radius" float · default `0.05` · range `0.001 1` · hidewhen `{ AddGuardRail != 1 }`
- `div2` "Guard Rail Div" integer · default `8` · range `3! 10` · hidewhen `{ AddGuardRail != 1 }`
- `div3` "Support Div" integer · default `4` · range `3! 10` · hidewhen `{ AddGuardRail != 1 }`
- `RF_BarrelVaultHeightAdj` "Barrel Vault Height" float · default `40` · range `5 60` · hidewhen `{ RoofStyle != 2 }`
- `divu` "Barrel Vault Res" integer · default `40` · range `1! 60` · hidewhen `{ RoofStyle != 2 }`
- `sepparm5` "Separator" separator · default ``
- `labelparm5` "Window Options" label · default ``
- `newparameter7` "Random Values" toggle · default `1`
- `newparameter4` "Select" integer · default `1` · range `1! 10` · joinnext
- `newparameter5` "of" integer · default `2` · range `1! 10`
- `selectoffset1` "Offset" integer · default `0` · range `0 10`
- `sepparm2` "Separator" separator · default ``
- `twist` "Twist" angle · default `0` · range `-180 180`
- `tapermode` "Taper Mode" ordinal · default `smooth` · range `0 10` · menu: 0 `linear` Linear, 1 `smooth` Smooth
- `taper` "Taper" float · default `1` · range `0 2`
- `sepparm` "Separator" separator · default ``
- `labelparm` "Side Support Options" label · default ``
- `AddSideSupports` "Add Side Supports" toggle · default `0`
- `scale` "Main Support Radius" float · default `1` · range `0.01! 1` · hidewhen `{ AddSideSupports != 1 }`
- `divs` "Support Divisions" integer · default `12` · range `1! 50` · hidewhen `{ AddSideSupports != 1 }`
- `dist` "Support Interior Lenth" float · default `8` · range `1 10` · hidewhen `{ AddSideSupports != 1 }`
- `segs` "Number of Int Supports" integer · default `10` · range `1! 50` · hidewhen `{ AddSideSupports != 1 }`
- `radius1` "Interior Support Radius" float · default `0.3` · range `0 10` · hidewhen `{ AddSideSupports != 1 }`
- `div` "Int Support Divisions" integer · default `8` · range `3! 10` · hidewhen `{ AddSideSupports != 1 }`
- `newparameter2` "Bottom Curve Scalar" float · default `0.165` · range `0.1 2` · hidewhen `{ AddSideSupports != 1 }`
- `newparameter3` "Mid Curve Scalar" float · default `1` · range `0.1 2` · hidewhen `{ AddSideSupports != 1 }`
- `newparameter` "Top Curve Scalar" float · default `0.165` · range `0.1 2` · hidewhen `{ AddSideSupports != 1 }`
- `sepparm4` "Separator" separator · default ``
- `labelparm4` "Color Options" label · default ``
- `color6` "Concrete" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `color_GuardRail` "Guard Rail" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `color4` "Walls" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `color5` "Roof" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `color3` "Window Frames" color size 3 · default `0.075 0.3 0.3` · range `0 1`
- `color2` "Window Glass Lit" color size 3 · default `1 1 0` · range `0 1`
- `color` "Windows Glass Unlit" color size 3 · default `0 1 1` · range `0 1`
- **[group] Style Two Options** (`BuildingStyleOneOptions_1`)
  - `SideTowerRadius` "Side Tower Radius" float · default `8` · range `4 10`
  - `twist2` "Twist" angle · default `0` · range `-180 180`
  - `tapermode2` "Mode" ordinal · default `smooth` · range `0 10` · menu: 0 `linear` Linear, 1 `smooth` Smooth
  - `taper2` "Taper" float · default `1` · range `0 2`
- **[group] Style Three Options** (`BuildingStyleOneOptions_1_1`)
  - `newparameter6` "Corner Size" float · default `20` · range `1 40`
  - `AdjustWidthCurves` "Adjust Width Curve" float · default `20` · range `-20 20`
  - `inset3` "Window Frame Thickness" float · default `0.4` · range `0.001! 0.5`
  - `twist3` "Twist" angle · default `0` · range `-180 180`
  - `tapermode3` "Mode" ordinal · default `smooth` · range `0 10` · menu: 0 `linear` Linear, 1 `smooth` Smooth
  - `taper3` "Taper" float · default `1` · range `0 2`
- **[group] Tool Options** (`BuildingStyleOneOptions_1_2`)
  - `BuildingStyleSwitch` "Building Style Switch" integer · default `0` · range `0 10`

## Node type census

`delete` 212, `null` 127, `xform` 117, `merge` 110, `color` 95, `subnet` 89, `output` 84, `groupcreate` 83, `polyextrude::2.0` 76, `normal` 69, `switch` 66, `fuse::2.0` 61, `block_begin` 59, `reverse` 57, `object_merge` 57, `attribcreate::2.0` 52, `block_end` 49, `convert` 40, `attribdelete` 36, `uvunwrap` 32, `resample` 31, `skin` 28, `groupdelete` 27, `grouprange` 26, `line` 23, `add` 21, `knife` 20, `texture` 17, `copytopoints::2.0` 15, `circle` 15, `xformbyattrib` 12, `sort` 11, `polywire` 11, `attribwrangle` 10, `polyfill` 10, `carve` 8, `attribpromote` 7, `partition` 7, `uvlayout::3.0` 7, `grid` 6, `sweep::2.0` 6, `bend` 4, `name` 4, `boolean::2.0` 4, `attribcopy` 4, `tube` 4, `copyxform` 4, `curve` 3, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `uvcoords::2.0` 3, `bind` 3, `multiply` 3, `parameter` 3, `rampparm` 3, `polyframe` 3, `uvquickshade` 3, `AB::WindowsCreateCopies::2.0` 3, `sphere` 2, `AB::DoorsCreateCopies::1.1` 2, `edit` 2, `bound` 1, `pack` 1, `AB::BuildingFootprintGenerator::1.0` 1, `ends` 1, `join` 1, `AB::GroupWalls::2.0` 1

## Nested HDA types used

- `AB::WindowsCreateCopies::2.0` ×3
- `AB::DoorsCreateCopies::1.1` ×2
- `AB::BuildingFootprintGenerator::1.0` ×1
- `AB::GroupWalls::2.0` ×1

## Networks

### Network `/ (asset root)` (12 nodes, context Sop)


#### `/Skyscraper_01` — `subnet`

#### `/Skyscraper_03` — `subnet`

#### `/Skyscraper_04` — `subnet`

#### `/Skyscraper_02` — `subnet`

#### `/switch_BuildingStyles` — `switch`
- inputs: 0 ← `Skyscraper_01`; 1 ← `Skyscraper_02`; 2 ← `Skyscraper_03`; 3 ← `Skyscraper_04`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../FT_BuildingStyle")`

#### `/switch_BuildingStyles1` — `switch`
- inputs: 0 ← `Skyscraper_01`; 1 ← `Skyscraper_02`; 2 ← `Skyscraper_03`; 3 ← `Skyscraper_04`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BuildingStyleSwitch")`

#### `/switch_ToolModeOn` — `switch`
- inputs: 0 ← `switch_BuildingStyles`; 1 ← `switch_BuildingStyles1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ToolModeOn")`

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `switch_ToolModeOn`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/switch1` — `switch`
- inputs: 0 ← `switch_ToolModeOn`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/RN_bld_001` — `null`
- inputs: 0 ← `RN_bld_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RN_BLD_001` — `null`
- inputs: 0 ← `RN_bld_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_01` (10 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_LR` — `subnet`

#### `/Skyscraper_01/Building_LR_OUT` — `null`
- inputs: 0 ← `CreateBuilding_LR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_MR` — `subnet`

#### `/Skyscraper_01/Building_LR_OUT1` — `null`
- inputs: 0 ← `CreateBuilding_MR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/switch1` — `switch`
- inputs: 0 ← `Building_LR_OUT`; 1 ← `Building_LR_OUT1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_01/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/Skyscraper_01/ProcessBuilding` — `subnet` [display, render]

#### `/Skyscraper_01/CreateFootprint` — `subnet`

#### `/Skyscraper_01/FOOTPRINT_OUT` — `null`
- inputs: 0 ← `CreateFootprint`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/BUILDING_OUT` — `null`
- inputs: 0 ← `ProcessBuilding`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_01/CreateBuilding_LR` (43 nodes, context Sop)

- dots: __dot1 ← switch_LightmapsOn 0 1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports` — `subnet`

#### `/Skyscraper_01/CreateBuilding_LR/BuildingInjest` — `subnet`

#### `/Skyscraper_01/CreateBuilding_LR/merge1` — `merge`
- inputs: 0 ← `BuildingInjest`; 1 ← `CreateSideSupports`

#### `/Skyscraper_01/CreateBuilding_LR/switch1` — `switch`
- inputs: 0 ← `BuildingInjest`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddSideSupports")`

#### `/Skyscraper_01/CreateBuilding_LR/switch2` — `switch`
- inputs: 0 ← `BuildingInjest`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Skyscraper_01/CreateBuilding_LR/switch3` — `switch`
- inputs: 0 ← `switch1`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../ToolModeOn")`

#### `/Skyscraper_01/CreateBuilding_LR/UE_UVS` — `subnet`
- inputs: 0 ← `switch3`

#### `/Skyscraper_01/CreateBuilding_LR/UN_UVS` — `subnet`
- inputs: 0 ← `switch3`

#### `/Skyscraper_01/CreateBuilding_LR/switch_UV_Style` — `switch`
- inputs: 0 ← `switch3`; 1 ← `UE_UVS`; 2 ← `UN_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVStyleMenu")`

#### `/Skyscraper_01/CreateBuilding_LR/switch_LightmapsOn` — `switch`
- inputs: 0 ← `switch3`; 1 ← `switch_UV_Style`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../LightmapsOn")`

#### `/Skyscraper_01/CreateBuilding_LR/delete11` — `delete`
- inputs: 0 ← `switch_LightmapsOn`
- parms [defaults: consensus(n=3347)]: `group` = "BD_GuardRail BuildingCorners RF_GuardRailSupports RoofPlane TP_Base" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/delete5` — `delete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = "@name=BD_GuardRail @name=RF_GuardRailSupports" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/CreateBuilding_LR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_01/CreateBuilding_LR/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_01/CreateBuilding_LR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = BuildingWalls

#### `/Skyscraper_01/CreateBuilding_LR/delete6` — `delete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_01/CreateBuilding_LR/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_01/CreateBuilding_LR/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = BuildingRoof

#### `/Skyscraper_01/CreateBuilding_LR/delete10` — `delete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3347)]: `group` = "@name=BD_GuardRail @name=RF_GuardRailSupports" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_01/CreateBuilding_LR/groupdelete6` — `groupdelete`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_01/CreateBuilding_LR/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GuardRail

#### `/Skyscraper_01/CreateBuilding_LR/merge3` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate6`

#### `/Skyscraper_01/CreateBuilding_LR/delete13` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "BD_GuardRail BuildingCorners RF_GuardRailSupports RoofPlane TP_Base" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/CreateBuilding_LR/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_01/CreateBuilding_LR/foreach_end1` — `block_end`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/CreateBuilding_LR/name1` — `name`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = GF_Planes · `name1` = GF_Planes

#### `/Skyscraper_01/CreateBuilding_LR/merge2` — `merge`
- inputs: 0 ← `merge3`; 1 ← `name1`

#### `/Skyscraper_01/CreateBuilding_LR/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = Instanceid

#### `/Skyscraper_01/CreateBuilding_LR/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = @name=BuildingRoof · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Roof/Roof-ORM-001.Roof-ORM-001'

#### `/Skyscraper_01/CreateBuilding_LR/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=BuildingWalls · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Concretes/Concrete_ORM-001.Concrete_ORM-001'

#### `/Skyscraper_01/CreateBuilding_LR/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = @name=GuardRail · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/Skyscraper_01/CreateBuilding_LR/unreal_material6` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material2`
- parms [defaults: consensus(n=1005)]: `group` = @name=WindowWall · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/City/Materials/Masters/BuildingsRGBA_MASTER_Inst.BuildingsRGBA_MASTER_Inst'

#### `/Skyscraper_01/CreateBuilding_LR/switch4` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `unreal_material6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/Skyscraper_01/CreateBuilding_LR/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch4`
- parms: `g0` = 0

#### `/Skyscraper_01/CreateBuilding_LR/switch_VisUVs` — `switch`
- inputs: 0 ← `switch4`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../VisUV")`

#### `/Skyscraper_01/CreateBuilding_LR/groupdelete3` — `groupdelete`
- inputs: 0 ← `switch_VisUVs`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_01/CreateBuilding_LR/normal1` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Skyscraper_01/CreateBuilding_LR/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports` (57 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/BaseCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BASE_CURVE_IN

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribdelete2` — `attribdelete`
- inputs: 0 ← `BaseCurveIn1`
- parms: `ptdel` = N

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/resample3` — `resample`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 65

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/CircleIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin1`; 1 ← `CircleIn2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `endcapsgroup` = SideSupportCaps · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/reverse1` — `reverse`
- inputs: 0 ← `sweep2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/convert5` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/foreach_end1` — `block_end`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../scale")` · `order` = 4 · `divs` = ƒ`ch("../../../../divs")` · `arc` = "closed" · `angle` = 0 360

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SupportInteriorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SUPPORT_INTERIOR

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SupportInteriorIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE2

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/merge3` — `merge`
- inputs: 0 ← `SupportInteriorIn`; 1 ← `SupportInteriorIn1`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "Cd uv tangentu" · `primdel` = Cd

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/color3` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = 0.22274798154830933 0.4659999907016754 0.4659999907016754 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/normal1` — `normal` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/FT_CornerSupports` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/output0` — `output`
- inputs: 0 ← `FT_CornerSupports`
- parms: `outputidx` = 0

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../../../dist")` · `points` = 2 · `order` = 2

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/EndPtsLine` — `groupcreate`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BASE_CURVE_IN

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1` — `attribvop`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1value` = ƒ`ch("../../../../newparameter2")` · `ramp1interp` = "catmull-rom" · `ramp2pos` = 0.5 · `ramp2value` = ƒ`ch("../../../../newparameter3")` · `ramp2interp` = "catmull-rom" · `ramp3pos` = 1 · `ramp3value` = ƒ`ch("../../../../newparameter")` · `ramp3interp` = "catmull-rom"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `input2`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/resample1` — `resample`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../segs")`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/color1` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = EndPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `EndPtsLine`; 1 ← `color2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/convert1` — `convert`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/delete4` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `ptdel` = Cd

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/polywire1` — `polywire`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../radius1")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribdelete3` — `attribdelete`
- inputs: 0 ← `copytopoints1`
- parms: `ptdel` = Cd

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/delete3` — `delete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=3347)]: `group` = EndPtsLine · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/add1` — `add`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/convert2` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/resample2` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../resample3/segs")`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/polyframe1` — `polyframe`
- inputs: 0 ← `resample2`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/CircleIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/sweep1` — `sweep::2.0`
- inputs: 0 ← `polyframe1`; 1 ← `CircleIn1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/uvtexture2` — `texture`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/convert4` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/merge2` — `merge`
- inputs: 0 ← `polywire1`; 1 ← `convert4`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/foreach_end2` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BUILDING_OUT

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = CornerSupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/resample4` — `resample`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 60

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/convert3` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/uvtexture1` — `texture`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/BASE_CURVE_IN` — `null`
- inputs: 0 ← `uvtexture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SWEEP_SHAPE` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SUPPORT_INTERIOR` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SWEEP_SHAPE2` — `null`
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/uvtexture3` — `texture`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

### Network `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1` (7 nodes, context Vop)


#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Pscale Mult" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "on" · `tags` = ""

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `ramp2`; 1 ← `input2`

#### `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/attribvop1/bind1` — `bind`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/Skyscraper_01/CreateBuilding_LR/BuildingInjest` (3 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_LR/BuildingInjest/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BUILDING_OUT

#### `/Skyscraper_01/CreateBuilding_LR/BuildingInjest/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = CornerSupportCurves · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_LR/BuildingInjest/output0` — `output` [display, render]
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_LR/UE_UVS` (5 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_LR/UE_UVS/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/Skyscraper_01/CreateBuilding_LR/UE_UVS/uvtexture1` — `texture`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_01/CreateBuilding_LR/UE_UVS/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Skyscraper_01/CreateBuilding_LR/UE_UVS/switch_UVLayoutOnUE` — `switch` [display, render]
- inputs: 0 ← `uvtexture1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../UVLayoutOn")`

#### `/Skyscraper_01/CreateBuilding_LR/UE_UVS/output0` — `output`
- inputs: 0 ← `switch_UVLayoutOnUE`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_LR/UN_UVS` (5 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_LR/UN_UVS/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv2 · `spacing` = 2

#### `/Skyscraper_01/CreateBuilding_LR/UN_UVS/uvtexture2` — `texture`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_01/CreateBuilding_LR/UN_UVS/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv2 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Skyscraper_01/CreateBuilding_LR/UN_UVS/switch_UVLayouOnUN` — `switch` [display, render]
- inputs: 0 ← `uvtexture2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../UVLayoutOn")`

#### `/Skyscraper_01/CreateBuilding_LR/UN_UVS/output0` — `output`
- inputs: 0 ← `switch_UVLayouOnUN`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_MR` (9 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_MR/Building_LR_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_LR_OUT

#### `/Skyscraper_01/CreateBuilding_MR/delete2` — `delete`
- inputs: 0 ← `Building_LR_IN`
- parms [defaults: consensus(n=3347)]: `group` = "@name=BuildingRoof @name=BuildingWalls @name=GuardRail" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/delete1` — `delete`
- inputs: 0 ← `Building_LR_IN`
- parms [defaults: consensus(n=3347)]: `group` = "@name=BuildingRoof @name=BuildingWalls @name=GuardRail" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF` — `subnet`
- inputs: 0 ← `delete1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF` — `subnet`
- inputs: 0 ← `delete1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF` — `subnet`
- inputs: 0 ← `delete1`

#### `/Skyscraper_01/CreateBuilding_MR/merge1` — `merge`
- inputs: 0 ← `Process_GF`; 1 ← `Process_MF`; 2 ← `Process_TF`

#### `/Skyscraper_01/CreateBuilding_MR/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `merge1`

#### `/Skyscraper_01/CreateBuilding_MR/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_MR/Process_GF` (15 nodes, context Sop)

- dots: __dot1 ← RandomDoors 0 1

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=GF_Planes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/FrontWall` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/delete1` — `delete`
- inputs: 0 ← `FrontWall`
- parms [defaults: consensus(n=3347)]: `group` = FrontWall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/IN` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/FrontDoorPlanes` — `groupcreate`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../../../../MainModuleWidth")* 1.75` 100 100 · `t` = ƒ`centroid("../IN", D_X)` ƒ`centroid("../IN", D_Y)` ƒ`centroid("../IN", D_Z)` · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/DoorsCreateCopies3` — `AB::DoorsCreateCopies::1.1`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `FrontDoorPlanes`
- parms: `WinWallSides` = 2 · `DoorHeight` = 6

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/delete4` — `delete`
- inputs: 0 ← `FrontWall`
- parms [defaults: consensus(n=3347)]: `group` = FrontWall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/sort1` — `sort`
- inputs: 0 ← `delete4`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/RandomDoors` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/delete6` — `delete`
- inputs: 0 ← `RandomDoors`
- parms [defaults: consensus(n=3347)]: `group` = RandomDoors · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/DoorsCreateCopies1` — `AB::DoorsCreateCopies::1.1`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete6`
- parms: `WinWallSides` = 2 · `DoorHeight` = 6

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = RandomDoors · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete5`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/merge1` — `merge`
- inputs: 0 ← `DoorsCreateCopies3`; 1 ← `DoorsCreateCopies1`; 2 ← `WindowsCreateCopies1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_GF/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_MR/Process_MF` (17 nodes, context Sop)

- network boxes: `__netbox1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=MF_Planes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete4`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/ProcessWalls` — `subnet`
- inputs: 0 ← `WindowsCreateCopies1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/delete1` — `delete`
- inputs: 0 ← `WindowsCreateCopies1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/sort1` — `sort`
- inputs: 0 ← `delete1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/WindowsLitBase` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 6

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/delete6` — `delete`
- inputs: 0 ← `WindowsLitBase`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLitBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/delete7` — `delete`
- inputs: 0 ← `WindowsLitBase`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLitBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/WindowsUnlit` — `attribcreate::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/merge2` — `merge`
- inputs: 0 ← `WindowsLit`; 1 ← `WindowsUnlit`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/foreach_begin1` — `block_begin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/foreach_end1` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/WindowsOut` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/merge3` — `merge` [display, render]
- inputs: 0 ← `ProcessWalls`; 1 ← `WindowsOut`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_MR/Process_MF/ProcessWalls` (2 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/ProcessWalls/delete5` — `delete` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_MF/ProcessWalls/output0` — `output`
- inputs: 0 ← `delete5`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_MR/Process_TF` (17 nodes, context Sop)

- network boxes: `__netbox1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=TF_Planes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete5`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/ProcessWalls` — `subnet`
- inputs: 0 ← `WindowsCreateCopies1`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/delete1` — `delete`
- inputs: 0 ← `WindowsCreateCopies1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/sort1` — `sort`
- inputs: 0 ← `delete1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/WindowsLitBase` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 6

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/delete6` — `delete`
- inputs: 0 ← `WindowsLitBase`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLitBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/delete7` — `delete`
- inputs: 0 ← `WindowsLitBase`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLitBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/WindowsUnlit` — `attribcreate::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/merge2` — `merge`
- inputs: 0 ← `WindowsLit`; 1 ← `WindowsUnlit`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/foreach_begin1` — `block_begin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/foreach_end1` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/WindowsOut` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/merge3` — `merge`
- inputs: 0 ← `ProcessWalls`; 1 ← `WindowsOut`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/output0` — `output` [display, render]
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateBuilding_MR/Process_TF/ProcessWalls` (2 nodes, context Sop)


#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/ProcessWalls/delete5` — `delete` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/CreateBuilding_MR/Process_TF/ProcessWalls/output0` — `output`
- inputs: 0 ← `delete5`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding` (12 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/PROCESSED_BUILDING` — `null`
- inputs: 0 ← `ProcessFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/CORNER_CURVES` — `null`
- inputs: 0 ← `CreatCornerCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/merge4` — `merge`
- inputs: 0 ← `PROCESSED_BUILDING`; 1 ← `CORNER_CURVES`

#### `/Skyscraper_01/ProcessBuilding/uvtexture1` — `texture`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_01/ProcessBuilding/twist1` — `bend`
- inputs: 0 ← `uvtexture1`
- parms: `maskmode` = "maskoff" · `enablebend` = "off" · `bendfolder` = 0 · `bendmode` = "angle" · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `enabletwist` = "on" · `twistfolder` = 0 · `twist` = ƒ`ch("../../../twist")` · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `enabletaper` = "on" · `taperfolder` = 0 · `tapermode` = ƒ`ch("../../../tapermode")` · `taper` = ƒ`ch("../../../taper")` · `taperscalemode` = "none" · `squishscalemode` = "none" · `dir` = 0 1 0 · `length` = ƒ`bbox("../PRE_TWIST", D_YSIZE)` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FOOTPRINT_OUT

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass` — `subnet` [display, render]
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/PRE_TWIST` — `null`
- inputs: 0 ← `ProcessBuildingMass`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/BUILDING_OUT` — `null`
- inputs: 0 ← `twist1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/output0` — `output`
- inputs: 0 ← `BUILDING_OUT`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors` (9 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../PRE_TWIST

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TP` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/merge2` — `merge` [display, render]
- inputs: 0 ← `Process_GF`; 1 ← `Process_MF`; 2 ← `Process_TF`; 3 ← `Process_TP`; 4 ← `Process_Roof`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF` (68 nodes, context Sop)

- dots: __dot1 ← delete2 0 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete1` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/x1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete4` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/reverse1` — `reverse`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/XIN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/normal1` — `normal`
- inputs: 0 ← `XIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete5` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/reverse3` — `reverse`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_begin2` — `block_begin`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/ZIN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/normal2` — `normal`
- inputs: 0 ← `ZIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete6` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/reverse2` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_begin3` — `block_begin`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/XIN1` — `null`
- inputs: 0 ← `foreach_begin3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/normal3` — `normal`
- inputs: 0 ← `XIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN1", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_end4` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete7` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_begin4` — `block_begin`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/ZIN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/normal4` — `normal`
- inputs: 0 ← `ZIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform4` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN1", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end4`; 2 ← `foreach_end2`; 3 ← `foreach_end5`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "WindowWidth", 0)` ƒ`point("../foreach_CreateWindows", 0, "WindowHeight", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrames

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/foreach_end3` — `block_end` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete8` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowFrames · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/color1` — `color`
- inputs: 0 ← `delete8`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color3r")` ƒ`ch("../../../../../color3g")` ƒ`ch("../../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/delete9` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/sort1` — `sort`
- inputs: 0 ← `delete9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/switch_RandomWindowGroups` — `switch`
- inputs: 0 ← `delete9`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../newparameter7")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/grouprange1` — `grouprange`
- inputs: 0 ← `switch_RandomWindowGroups`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../../../../newparameter4")` · `selecttotal1` = ƒ`ch("../../../../../newparameter5")` · `selectoffset1` = ƒ`ch("../../../../../selectoffset1")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/color_WindowGlass` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = ƒ`ch("../../../../../colorr")` ƒ`ch("../../../../../colorg")` ƒ`ch("../../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/color_WindowGlassLit` — `color`
- inputs: 0 ← `color_WindowGlass`
- parms: `group` = MF_WindowGlassLit · `color` = ƒ`ch("../../../../../color2r")` ƒ`ch("../../../../../color2g")` ƒ`ch("../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/merge3` — `merge`
- inputs: 0 ← `color1`; 1 ← `color_WindowGlassLit`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/switch2` — `switch`
- inputs: 0 ← `foreach_end3`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/MF_Planes` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/color_MF_Corners` — `color`
- inputs: 0 ← `delete3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/merge2` — `merge`
- inputs: 0 ← `MF_Planes`; 1 ← `color_MF_Corners`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF` (68 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = TF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "WindowWidth", 0)` ƒ`point("../foreach_CreateWindows", 0, "WindowHeight", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrames

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete1` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/x1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete4` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/reverse1` — `reverse`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/XIN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/normal1` — `normal`
- inputs: 0 ← `XIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete6` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/reverse2` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_begin3` — `block_begin`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/XIN1` — `null`
- inputs: 0 ← `foreach_begin3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/normal3` — `normal`
- inputs: 0 ← `XIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN1", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_end4` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete5` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/reverse3` — `reverse`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_begin2` — `block_begin`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/ZIN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/normal2` — `normal`
- inputs: 0 ← `ZIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete7` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_begin4` — `block_begin`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/ZIN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/normal4` — `normal`
- inputs: 0 ← `ZIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform4` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN1", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end4`; 2 ← `foreach_end2`; 3 ← `foreach_end5`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete8` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowFrames · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/color1` — `color`
- inputs: 0 ← `delete8`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color3r")` ƒ`ch("../../../../../color3g")` ƒ`ch("../../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete10` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/color_TF_Corners` — `color`
- inputs: 0 ← `delete10`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/delete9` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/sort1` — `sort`
- inputs: 0 ← `delete9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/switch_RandomWindowGroups` — `switch`
- inputs: 0 ← `delete9`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../newparameter7")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/grouprange1` — `grouprange`
- inputs: 0 ← `switch_RandomWindowGroups`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../../../../newparameter4")` · `selecttotal1` = ƒ`ch("../../../../../newparameter5")` · `selectoffset1` = ƒ`ch("../../../../../selectoffset1")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/color_WindowGlass` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = ƒ`ch("../../../../../colorr")` ƒ`ch("../../../../../colorg")` ƒ`ch("../../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/color_WindowGlassLit` — `color`
- inputs: 0 ← `color_WindowGlass`
- parms: `group` = MF_WindowGlassLit · `color` = ƒ`ch("../../../../../color2r")` ƒ`ch("../../../../../color2g")` ƒ`ch("../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/merge3` — `merge`
- inputs: 0 ← `color1`; 1 ← `color_WindowGlassLit`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/switch2` — `switch`
- inputs: 0 ← `foreach_end3`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/TF_Planes` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/merge2` — `merge`
- inputs: 0 ← `TF_Planes`; 1 ← `color_TF_Corners`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/output0` — `output` [display, render]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TP` (4 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TP/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = TP_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TP/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `primdel` = Cd

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TP/color_TP_Walls` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TP/normal1` — `normal` [display, render]
- inputs: 0 ← `color_TP_Walls`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase` (13 nodes, context Sop)

- dots: __dot1 ← delete2 0 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -40 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/BD_ConcreteBase` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `BD_ConcreteBase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color6r")` ƒ`ch("../../../../../color6g")` ƒ`ch("../../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color2` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal2` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `normal2`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/ProcessBuildingBase/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF` (68 nodes, context Sop)

- dots: __dot1 ← delete2 0 1; __dot2 ← foreach_end3 0 1; __dot3 ← delete2 0 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = GF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "WindowWidth", 0)` ƒ`point("../foreach_CreateWindows", 0, "WindowHeight", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrames

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/switch11` — `switch`
- inputs: 0 ← `grid1`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete1` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/x1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete4` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/reverse1` — `reverse`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/XIN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/normal1` — `normal`
- inputs: 0 ← `XIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete6` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/reverse2` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_begin3` — `block_begin`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/XIN1` — `null`
- inputs: 0 ← `foreach_begin3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/normal3` — `normal`
- inputs: 0 ← `XIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN1", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_end4` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete5` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/reverse3` — `reverse`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_begin2` — `block_begin`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/ZIN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/normal2` — `normal`
- inputs: 0 ← `ZIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete7` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_begin4` — `block_begin`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/ZIN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/normal4` — `normal`
- inputs: 0 ← `ZIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform4` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN1", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end4`; 2 ← `foreach_end2`; 3 ← `foreach_end5`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch11`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete8` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowFrames · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/color1` — `color`
- inputs: 0 ← `delete8`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color3r")` ƒ`ch("../../../../../color3g")` ƒ`ch("../../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/color_MF_Corners` — `color`
- inputs: 0 ← `delete3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/delete9` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/sort1` — `sort`
- inputs: 0 ← `delete9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/switch_RandomWindowGroups` — `switch`
- inputs: 0 ← `delete9`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../newparameter7")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/grouprange1` — `grouprange`
- inputs: 0 ← `switch_RandomWindowGroups`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../../../../newparameter4")` · `selecttotal1` = ƒ`ch("../../../../../newparameter5")` · `selectoffset1` = ƒ`ch("../../../../../selectoffset1")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/color_WindowGlass` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = ƒ`ch("../../../../../colorr")` ƒ`ch("../../../../../colorg")` ƒ`ch("../../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/color_WindowGlassLit` — `color`
- inputs: 0 ← `color_WindowGlass`
- parms: `group` = MF_WindowGlassLit · `color` = ƒ`ch("../../../../../color2r")` ƒ`ch("../../../../../color2g")` ƒ`ch("../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/merge3` — `merge`
- inputs: 0 ← `color1`; 1 ← `color_WindowGlassLit`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/switch1` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch11/input")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/GF_Planes` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/merge2` — `merge`
- inputs: 0 ← `GF_Planes`; 1 ← `color_MF_Corners`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/output0` — `output` [display, render]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof` (19 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/FINAL_ROOF_OUT` — `null`
- inputs: 0 ← `ProcessRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/GUARD_RAIL_OUT` — `null`
- inputs: 0 ← `CreateGuardRail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/merge3` — `merge`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `GUARD_RAIL_OUT`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/switch_AddGuardRail` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../AddGuardRail")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/switch_AddGuardRail1` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/switch_AddGuardRail2` — `switch`
- inputs: 0 ← `switch_AddGuardRail`; 1 ← `switch_AddGuardRail1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../ToolModeOn")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/output1` — `output` [display, render]
- inputs: 0 ← `switch_AddGuardRail2`
- parms: `outputidx` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/EXTRUDED_ROOF_OUT` — `null`
- inputs: 0 ← `CreateRoofExtrudes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/EXTRUDED_ROOF_OUT1` — `null`
- inputs: 0 ← `CreateFlatRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault` — `subnet`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/BARREL_VAULT_ROOF_OUT` — `null`
- inputs: 0 ← `CreateBarrelVault`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/switch_RoofStyle` — `switch`
- inputs: 0 ← `EXTRUDED_ROOF_OUT1`; 1 ← `EXTRUDED_ROOF_OUT`; 2 ← `BARREL_VAULT_ROOF_OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../RoofStyle")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ROOF_OUT` — `null`
- inputs: 0 ← `switch_RoofStyle`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ROOF_IN` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail` (32 nodes, context Sop)

- dots: __dot1 ← ROOF_PLANE 0 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../../../../GuardRailHeight")` · `points` = 2 · `order` = 4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/polywire2` — `polywire`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire1/radius")*0.9` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div3")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/RF_GuardRailSupports` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../../GuardRailHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/bound1` — `bound`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/delete6` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/ROOF_PLANE` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/resample1` — `resample`
- inputs: 0 ← `ROOF_PLANE`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../../../../SupportSeperation")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `ROOF_PLANE`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/CornerPts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/delete7` — `delete`
- inputs: 0 ← `CornerPts`
- parms [defaults: consensus(n=3347)]: `group` = CornerPts · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/add1` — `add`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "@N = {0.0,  1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `RF_GuardRailSupports`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/polywire1` — `polywire`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../../../RailRadius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div2")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/BD_GuardRail` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `BD_GuardRail`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/color_GuardRail` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color_GuardRailr")` ƒ`ch("../../../../../../color_GuardRailg")` ƒ`ch("../../../../../../color_GuardRailb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/name1` — `name`
- inputs: 0 ← `color_GuardRail`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = BD_GuardRail · `name1` = BD_GuardRail

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/normal1` — `normal`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/pack1` — `pack`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "off" · `packedfragments` = "on" · `transfer_attributes` = "" · `transfer_groups` = ""

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof` (4 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof/color_Roof` — `color` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color5r")` ƒ`ch("../../../../../../color5g")` ƒ`ch("../../../../../../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof/attribdelete1` — `attribdelete`
- inputs: 0 ← `color_Roof`
- parms: `primdel` = Cd

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes` (13 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/polyext_Inset1` — `polyextrude::2.0`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/polyext_Height1` — `polyextrude::2.0`
- inputs: 0 ← `polyext_Inset1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../../../dist2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyext_Height1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/polyext_Inset2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset2")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyext_Inset2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../../../../../dist3")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoofTopPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1061)]: `group1` = extrude*

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `groupdelete1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/output0` — `output` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof` (6 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `transform1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/ROOF_PLANE_IN` — `null` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/null1` — `null` [template]
- inputs: 0 ← `ROOF_PLANE_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault` (60 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/lineX` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/lineZ` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 ƒ`-bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `dir` = 0 0 1 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform2` — `xform`
- inputs: 0 ← `lineX`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../../../../../../RF_BarrelVaultHeightAdj")` 0 · `r` = 0 0 0 · `s` = 2.9 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform3` — `xform`
- inputs: 0 ← `lineZ`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../transform2/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`ch("../transform2/sx")` · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 0 · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/switch2` — `switch`
- inputs: 0 ← `circle2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/null2` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform4` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/merge1` — `merge`
- inputs: 0 ← `null2`; 1 ← `transform4`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/null1` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/merge2` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform5`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/skin2` — `skin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/lineX1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 3 · `order` = 3

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform6` — `xform`
- inputs: 0 ← `lineX1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 60 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform7` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/merge3` — `merge`
- inputs: 0 ← `transform7`; 1 ← `merge2`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/knife2` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/skin3` — `skin`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/knife3` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/skin4` — `skin`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/reverse3` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/merge4` — `merge`
- inputs: 0 ← `skin3`; 1 ← `reverse3`; 2 ← `skin1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../divu")` · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform8` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/merge5` — `merge`
- inputs: 0 ← `transform8`; 1 ← `reverse1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/knife4` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/skin5` — `skin`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/knife5` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/skin6` — `skin`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/reverse2` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/merge6` — `merge`
- inputs: 0 ← `skin5`; 1 ← `reverse2`; 2 ← `skin2`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/convert2` — `convert`
- inputs: 0 ← `merge6`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert1/group")` · `fromtype` = ƒ`ch("../convert1/fromtype")` · `totype` = ƒ`ch("../convert1/totype")` · `surftype` = ƒ`ch("../convert1/surftype")` · `lodu` = ƒ`ch("../convert1/lodu")` · `lodv` = ƒ`ch("../convert1/lodv")` · `lodtrim` = ƒ`ch("../convert1/lodtrim")` · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `divtrim` = ƒ`ch("../convert1/divtrim")` · `orderu` = ƒ`ch("../convert1/orderu")` · `orderv` = ƒ`ch("../convert1/orderv")` · `pastecoord` = ƒ`ch("../convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../convert1/pasteattrib")` · `new` = ƒ`ch("../convert1/new")` · `interphull` = ƒ`ch("../convert1/interphull")` · `offset` = ƒ`ch("../convert1/offset")`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/polyfill2` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `fuse2`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/group1` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROOF_PLANE_IN

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/attribcopy1` — `attribcopy`
- inputs: 0 ← `delete2`; 1 ← `object_merge2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = xform · `usenewname` = "off" · `newname` = ""

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transformbyatutrib1` — `xformbyattrib`
- inputs: 0 ← `attribcopy1`

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/fuse5` — `fuse::2.0`
- inputs: 0 ← `transformbyatutrib1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/normal1` — `normal`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 80 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/output0` — `output` [display, render, template]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/convert3` — `convert`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 3 · `orderu` = 2

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/carve1` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.25 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "prim" · `orient` = "z" · `cap` = "off" · `vertexnormals` = "on" · `t` = 0 0 0 · `rad` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` ƒ`ch("rad1")` · `radscale` = 1 · `height` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `cols` = 12

### Network `/Skyscraper_01/ProcessBuilding/CreatCornerCurves` (16 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`bbox("../../PRE_TWIST", D_YSIZE)` · `points` = 100 · `order` = 4

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/transform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/transform5` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/transform6` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/merge3` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform6`; 2 ← `transform3`; 3 ← `transform5`

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/SupportCurves` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/convert2` — `convert`
- inputs: 0 ← `SupportCurves`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/delete3` — `delete`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3347)]: `group` = SupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/skin1` — `skin`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/normal3` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/carve2` — `carve`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 5 · `allubreakpoints` = "off"

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/delete5` — `delete` [display, render]
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/CornerSupportCurves` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/output0` — `output`
- inputs: 0 ← `CornerSupportCurves`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass` (27 nodes, context Sop)


#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color1` — `color`
- inputs: 0 ← `(0)`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CornerPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../GF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = BuildingBase · `outputsidegrp` = "on" · `sidegrp` = GF_Base

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))` · `inset` = 0 · `divs` = ƒ`(ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))) / ch("../../../../MainModuleHeight")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_Base

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../TF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_Base

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/polyextrude4` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../TP_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TP_Base

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/attribpromote1` — `attribpromote`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `group` = GF_Base · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = MF_Base · `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = TF_Base · `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = TP_Base · `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/delete1` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/RoofPlane` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/BuildingBase` — `groupcreate`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/delete4` — `delete`
- inputs: 0 ← `BuildingBase`
- parms [defaults: consensus(n=3347)]: `group` = "BuildingBase RoofPlane" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_0_0 CornerPts"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color7` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/delete3` — `delete`
- inputs: 0 ← `BuildingBase`
- parms [defaults: consensus(n=3347)]: `group` = "BuildingBase RoofPlane" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color8` — `color`
- inputs: 0 ← `delete3`
- parms: `group` = BuildingBase · `class` = 1 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = RoofPlane · `class` = 1 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/groupdelete1` — `groupdelete`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=1061)]: `group1` = color_0_0_0

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/BuildingCorners` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/merge2` — `merge`
- inputs: 0 ← `color9`; 1 ← `BuildingCorners`; 2 ← `groupdelete1`

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/groupdelete3` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_0_0 extrudeFront1 CornerPts"

#### `/Skyscraper_01/ProcessBuilding/ProcessBuildingMass/output0` — `output`
- inputs: 0 ← `groupdelete3`
- parms: `outputidx` = 0

### Network `/Skyscraper_01/CreateFootprint` (8 nodes, context Sop)


#### `/Skyscraper_01/CreateFootprint/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-1,8.74228e-08,1 -1,4.37114e-08,0 0,0,0 1.91069e-15,4.37114e-08,1 " · `close` = "on" · `order` = 2

#### `/Skyscraper_01/CreateFootprint/transform1` — `xform`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`ch("../../../BuildingWidth")` 1 ƒ`ch("../../../BuildingDepth")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Skyscraper_01/CreateFootprint/resample1` — `resample`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_01/CreateFootprint/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Skyscraper_01/CreateFootprint/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `transform1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_01/CreateFootprint/CornerPts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_01/CreateFootprint/output0` — `output`
- inputs: 0 ← `CornerPts`
- parms: `outputidx` = 0

#### `/Skyscraper_01/CreateFootprint/buildingfootprintgenerator` — `AB::BuildingFootprintGenerator::1.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `BuildingDepth` = 91.7 · `BldCornerSize` = 10

### Network `/Skyscraper_03` (17 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding` — `subnet`

#### `/Skyscraper_03/CreateFootprint` — `subnet`

#### `/Skyscraper_03/FOOTPRINT_OUT` — `null`
- inputs: 0 ← `CreateFootprint`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/BUILDING_OUT` — `null`
- inputs: 0 ← `ProcessBuilding`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/CreateSideSupports` — `subnet`

#### `/Skyscraper_03/BuildingInjest` — `subnet`

#### `/Skyscraper_03/merge1` — `merge`
- inputs: 0 ← `BuildingInjest`; 1 ← `CreateSideSupports`

#### `/Skyscraper_03/switch1` — `switch`
- inputs: 0 ← `BuildingInjest`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Skyscraper_03/switch2` — `switch`
- inputs: 0 ← `BuildingInjest`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_03/switch3` — `switch`
- inputs: 0 ← `switch1`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/Skyscraper_03/UE_UVS` — `subnet`
- inputs: 0 ← `switch3`

#### `/Skyscraper_03/UN_UVS` — `subnet`
- inputs: 0 ← `switch3`

#### `/Skyscraper_03/switch_UV_Style` — `switch`
- inputs: 0 ← `switch3`; 1 ← `UE_UVS`; 2 ← `UN_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVStyleMenu")`

#### `/Skyscraper_03/switch_LightmapsOn` — `switch`
- inputs: 0 ← `switch3`; 1 ← `switch_UV_Style`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../LightmapsOn")`

#### `/Skyscraper_03/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch_LightmapsOn`
- parms: `g0` = 0

#### `/Skyscraper_03/switch_VisUVs` — `switch`
- inputs: 0 ← `switch_LightmapsOn`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../VisUV")`

#### `/Skyscraper_03/output0` — `output` [display, render]
- inputs: 0 ← `switch_VisUVs`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding` (11 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/PROCESSED_BUILDING` — `null`
- inputs: 0 ← `ProcessFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/CORNER_CURVES` — `null`
- inputs: 0 ← `CreatCornerCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/merge4` — `merge`
- inputs: 0 ← `PROCESSED_BUILDING`; 1 ← `CORNER_CURVES`

#### `/Skyscraper_03/ProcessBuilding/twist1` — `bend`
- inputs: 0 ← `merge4`
- parms: `maskmode` = "maskoff" · `enablebend` = "off" · `bendfolder` = 0 · `bendmode` = "angle" · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `enabletwist` = "on" · `twistfolder` = 0 · `twist` = ƒ`ch("../../../twist3")` · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `enabletaper` = "on" · `taperfolder` = 0 · `tapermode` = ƒ`ch("../../../tapermode3")` · `taper` = ƒ`ch("../../../taper3")` · `taperscalemode` = "none" · `squishscalemode` = "none" · `dir` = 0 1 0 · `length` = ƒ`bbox("../PRE_TWIST", D_YSIZE)` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FOOTPRINT_OUT

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/PRE_TWIST` — `null`
- inputs: 0 ← `ProcessBuildingMass`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/BUILDING_OUT` — `null`
- inputs: 0 ← `twist1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/output0` — `output` [display, render]
- inputs: 0 ← `BUILDING_OUT`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors` (19 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../PRE_TWIST

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessCorners` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/merge2` — `merge`
- inputs: 0 ← `ProcessBuildingBase`; 1 ← `ProcessGF`; 2 ← `ProcessMF`; 3 ← `ProcessTF`; 4 ← `ProcessTP`; 5 ← `ProcessRoof`; 6 ← `ProcessCorners`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/color1` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = *WindowFrame · `class` = 3 · `color` = ƒ`ch("../../../../color3r")` ƒ`ch("../../../../color3g")` ƒ`ch("../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = *WindowGlass · `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/delete2` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = *WindowGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/delete1` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = *WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/sort1` — `sort`
- inputs: 0 ← `delete1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 5

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/color3` — `color`
- inputs: 0 ← `grouprange1`
- parms: `group` = MF_WindowGlassLit · `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `color3`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/color4` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = BuildingCorners · `class` = 3 · `color` = ƒ`ch("../../../../color4r")` ƒ`ch("../../../../color4g")` ƒ`ch("../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/output0` — `output` [display, render]
- inputs: 0 ← `color4`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF` (8 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = MF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrame

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end6` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/normal5` — `normal` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessMF/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF` (8 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = TF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = TF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_WindowFrame

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end6` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTF/output0` — `output` [display, render]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP` (6 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = TP_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete10`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP/normal5` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP/color_TP_Walls` — `color`
- inputs: 0 ← `normal5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessTP/output0` — `output` [display, render]
- inputs: 0 ← `color_TP_Walls`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase` (14 nodes, context Sop)

- dots: __dot1 ← delete2 0 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/BD_ConcreteBase` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `BD_ConcreteBase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color6r")` ƒ`ch("../../../../../color6g")` ƒ`ch("../../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color2` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal2` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `normal2`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessBuildingBase/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF` (8 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/delete10` — `delete` [display, render]
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = GF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = GF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_WindowFrame

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end6` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessGF/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof` (19 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/FINAL_ROOF_OUT` — `null`
- inputs: 0 ← `ProcessRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/GUARD_RAIL_OUT` — `null`
- inputs: 0 ← `CreateGuardRail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/merge3` — `merge`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `GUARD_RAIL_OUT`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail1` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail2` — `switch`
- inputs: 0 ← `switch_AddGuardRail`; 1 ← `switch_AddGuardRail1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/output1` — `output` [display, render]
- inputs: 0 ← `switch_AddGuardRail2`
- parms: `outputidx` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/EXTRUDED_ROOF_OUT` — `null`
- inputs: 0 ← `CreateRoofExtrudes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/EXTRUDED_ROOF_OUT1` — `null`
- inputs: 0 ← `CreateFlatRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault` — `subnet`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/BARREL_VAULT_ROOF_OUT` — `null`
- inputs: 0 ← `CreateBarrelVault`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/switch_RoofStyle` — `switch`
- inputs: 0 ← `EXTRUDED_ROOF_OUT1`; 1 ← `EXTRUDED_ROOF_OUT`; 2 ← `BARREL_VAULT_ROOF_OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../RoofStyle")`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ROOF_IN` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ROOF_OUT` — `null`
- inputs: 0 ← `ROOF_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail` (26 nodes, context Sop)

- dots: __dot1 ← ROOF_PLANE 0 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../../../../GuardRailHeight")` · `points` = 2 · `order` = 4

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polywire2` — `polywire`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire1/radius")*0.9` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div3")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/RF_GuardRailSupports` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/transform1` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../../GuardRailHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/ROOF_PLANE` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/resample1` — `resample`
- inputs: 0 ← `ROOF_PLANE`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../../../../SupportSeperation")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/add1` — `add`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "@N = {0.0,  1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `RF_GuardRailSupports`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polywire1` — `polywire`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../../../RailRadius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div2")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/BD_GuardRail` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `BD_GuardRail`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/color_GuardRail` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color_GuardRailr")` ƒ`ch("../../../../../../color_GuardRailg")` ƒ`ch("../../../../../../color_GuardRailb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/name1` — `name`
- inputs: 0 ← `color_GuardRail`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = BD_GuardRail · `name1` = BD_GuardRail

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/normal1` — `normal`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof` (3 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/color_Roof` — `color` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color5r")` ƒ`ch("../../../../../../color5g")` ƒ`ch("../../../../../../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/output0` — `output`
- inputs: 0 ← `color_Roof`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes` (13 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Inset1` — `polyextrude::2.0`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Height1` — `polyextrude::2.0`
- inputs: 0 ← `polyext_Inset1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../../../dist2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyext_Height1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Inset2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset2")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyext_Inset2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../../../../../dist3")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoofTopPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1061)]: `group1` = extrude*

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `groupdelete1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/output0` — `output` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` (6 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `transform1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/ROOF_PLANE_IN` — `null` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/null1` — `null` [template]
- inputs: 0 ← `ROOF_PLANE_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault` (60 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineX` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineZ` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 ƒ`-bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `dir` = 0 0 1 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` — `xform`
- inputs: 0 ← `lineX`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../../../../../../RF_BarrelVaultHeightAdj")` 0 · `r` = 0 0 0 · `s` = 2.9 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform3` — `xform`
- inputs: 0 ← `lineZ`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../transform2/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`ch("../transform2/sx")` · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 0 · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/switch2` — `switch`
- inputs: 0 ← `circle2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/null2` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform4` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge1` — `merge`
- inputs: 0 ← `null2`; 1 ← `transform4`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/null1` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge2` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform5`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin2` — `skin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineX1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 3 · `order` = 3

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` — `xform`
- inputs: 0 ← `lineX1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 60 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform7` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge3` — `merge`
- inputs: 0 ← `transform7`; 1 ← `merge2`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife2` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin3` — `skin`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife3` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin4` — `skin`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse3` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge4` — `merge`
- inputs: 0 ← `skin3`; 1 ← `reverse3`; 2 ← `skin1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../divu")` · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform8` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge5` — `merge`
- inputs: 0 ← `transform8`; 1 ← `reverse1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife4` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin5` — `skin`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife5` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin6` — `skin`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse2` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge6` — `merge`
- inputs: 0 ← `skin5`; 1 ← `reverse2`; 2 ← `skin2`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert2` — `convert`
- inputs: 0 ← `merge6`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert1/group")` · `fromtype` = ƒ`ch("../convert1/fromtype")` · `totype` = ƒ`ch("../convert1/totype")` · `surftype` = ƒ`ch("../convert1/surftype")` · `lodu` = ƒ`ch("../convert1/lodu")` · `lodv` = ƒ`ch("../convert1/lodv")` · `lodtrim` = ƒ`ch("../convert1/lodtrim")` · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `divtrim` = ƒ`ch("../convert1/divtrim")` · `orderu` = ƒ`ch("../convert1/orderu")` · `orderv` = ƒ`ch("../convert1/orderv")` · `pastecoord` = ƒ`ch("../convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../convert1/pasteattrib")` · `new` = ƒ`ch("../convert1/new")` · `interphull` = ƒ`ch("../convert1/interphull")` · `offset` = ƒ`ch("../convert1/offset")`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill2` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `fuse2`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/group1` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROOF_PLANE_IN

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/attribcopy1` — `attribcopy`
- inputs: 0 ← `delete2`; 1 ← `object_merge2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = xform · `usenewname` = "off" · `newname` = ""

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transformbyatutrib1` — `xformbyattrib`
- inputs: 0 ← `attribcopy1`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse5` — `fuse::2.0`
- inputs: 0 ← `transformbyatutrib1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/normal1` — `normal`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 80 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/output0` — `output` [display, render, template]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert3` — `convert`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 3 · `orderu` = 2

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/carve1` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.25 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "prim" · `orient` = "z" · `cap` = "off" · `vertexnormals` = "on" · `t` = 0 0 0 · `rad` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` ƒ`ch("rad1")` · `radscale` = 1 · `height` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `cols` = 12

### Network `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessCorners` (3 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessCorners/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessCorners/delete1` — `delete` [display, render]
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessCorners/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/CreatCornerCurves` (16 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`bbox("../../PRE_TWIST", D_YSIZE)` · `points` = 100 · `order` = 4

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/transform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/transform5` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/transform6` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/merge3` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform6`; 2 ← `transform3`; 3 ← `transform5`

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/SupportCurves` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/convert2` — `convert`
- inputs: 0 ← `SupportCurves`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/delete3` — `delete`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3347)]: `group` = SupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/skin1` — `skin`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/normal3` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/carve2` — `carve`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 5 · `allubreakpoints` = "off"

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/delete5` — `delete` [display, render]
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/CornerSupportCurves` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/output0` — `output`
- inputs: 0 ← `CornerSupportCurves`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass` (26 nodes, context Sop)


#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../GF_Height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = BuildingBase · `outputsidegrp` = "on" · `sidegrp` = GF_Base

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))` · `inset` = 0 · `divs` = ƒ`(ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))) / ch("../../../../MainModuleHeight")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_Base

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../TF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_Base

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../TP_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TP_Base

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/reverse1` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/y1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete7` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete5` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/color1` — `color`
- inputs: 0 ← `delete5`
- parms: `group` = y1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/color10` — `color`
- inputs: 0 ← `color1`
- parms: `group` = y2 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `color10`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/attribpromote1` — `attribpromote`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/RoofPlane` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete8` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/BuildingBase` — `groupcreate`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete9` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/delete10` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/BuildingCorners` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/BuildingMainWalls` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/merge2` — `merge`
- inputs: 0 ← `RoofPlane`; 1 ← `BuildingBase`; 2 ← `BuildingCorners`; 3 ← `BuildingMainWalls`

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/groupdelete3` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "color* extrudeFront1 x* z* y*"

#### `/Skyscraper_03/ProcessBuilding/ProcessBuildingMass/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete3`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/CreateFootprint` (41 nodes, context Sop)

- dots: __dot2 ← merge1 0 1

#### `/Skyscraper_03/CreateFootprint/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../newparameter6")` 0 0 · `pt2` = 0 0 ƒ`-ch("../../../newparameter6")`

#### `/Skyscraper_03/CreateFootprint/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../BuildingDepth")` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/transform2` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 ƒ`-ch("../../../BuildingDepth")` · `r` = 0 -180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/transform3` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 0 · `r` = 0 -270 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/merge1` — `merge`
- inputs: 0 ← `add1`; 1 ← `transform1`; 2 ← `transform2`; 3 ← `transform3`

#### `/Skyscraper_03/CreateFootprint/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "2 3" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/add2` — `add`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_03/CreateFootprint/resample1` — `resample`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_03/CreateFootprint/transform4` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`-ch("../transform7/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/convert2` — `convert`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_03/CreateFootprint/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/CreateFootprint/delete6` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "5 6" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/add3` — `add`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_03/CreateFootprint/resample2` — `resample`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_03/CreateFootprint/transform5` — `xform`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 0 ƒ`-ch("../transform7/tx")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/convert3` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_03/CreateFootprint/reverse4` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/CreateFootprint/delete7` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "8 9 " · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/add4` — `add`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_03/CreateFootprint/resample4` — `resample`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_03/CreateFootprint/transform7` — `xform`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`ch("../../../AdjustWidthCurves")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/convert5` — `convert`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_03/CreateFootprint/reverse3` — `reverse`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/CreateFootprint/delete8` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "11 0" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/add5` — `add`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_03/CreateFootprint/resample3` — `resample`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_03/CreateFootprint/transform6` — `xform`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 0 ƒ`ch("../transform7/tx")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_03/CreateFootprint/convert4` — `convert`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_03/CreateFootprint/merge2` — `merge`
- inputs: 0 ← `reverse2`; 1 ← `reverse4`; 2 ← `reverse3`; 3 ← `convert4`

#### `/Skyscraper_03/CreateFootprint/resample6` — `resample`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_03/CreateFootprint/color2` — `color`
- inputs: 0 ← `resample6`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/CreateFootprint/color3` — `color`
- inputs: 0 ← `(__dot2)`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/CreateFootprint/merge4` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/Skyscraper_03/CreateFootprint/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 100 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Skyscraper_03/CreateFootprint/delete10` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_03/CreateFootprint/polyfill2` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Skyscraper_03/CreateFootprint/delete9` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/delete11` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateFootprint/transform8` — `xform`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Skyscraper_03/CreateFootprint/output0` — `output` [display, render]
- inputs: 0 ← `transform8`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/CreateSideSupports` (57 nodes, context Sop)


#### `/Skyscraper_03/CreateSideSupports/BaseCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BASE_CURVE_IN

#### `/Skyscraper_03/CreateSideSupports/attribdelete2` — `attribdelete`
- inputs: 0 ← `BaseCurveIn1`
- parms: `ptdel` = N

#### `/Skyscraper_03/CreateSideSupports/resample3` — `resample`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 65

#### `/Skyscraper_03/CreateSideSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_03/CreateSideSupports/CircleIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE

#### `/Skyscraper_03/CreateSideSupports/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin1`; 1 ← `CircleIn2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `endcapsgroup` = SideSupportCaps · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Skyscraper_03/CreateSideSupports/reverse1` — `reverse`
- inputs: 0 ← `sweep2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_03/CreateSideSupports/convert5` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_03/CreateSideSupports/foreach_end1` — `block_end`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_03/CreateSideSupports/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../scale")` · `order` = 4 · `divs` = ƒ`ch("../../../divs")` · `arc` = "closed" · `angle` = 0 360

#### `/Skyscraper_03/CreateSideSupports/SupportInteriorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SUPPORT_INTERIOR

#### `/Skyscraper_03/CreateSideSupports/SupportInteriorIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE2

#### `/Skyscraper_03/CreateSideSupports/merge3` — `merge`
- inputs: 0 ← `SupportInteriorIn`; 1 ← `SupportInteriorIn1`

#### `/Skyscraper_03/CreateSideSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "Cd uv tangentu" · `primdel` = Cd

#### `/Skyscraper_03/CreateSideSupports/color3` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 1 · `color` = 0.22274798154830933 0.4659999907016754 0.4659999907016754 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/CreateSideSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_03/CreateSideSupports/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_03/CreateSideSupports/FT_CornerSupports` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/CreateSideSupports/output0` — `output` [display, render]
- inputs: 0 ← `FT_CornerSupports`
- parms: `outputidx` = 0

#### `/Skyscraper_03/CreateSideSupports/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../../dist")` · `points` = 2 · `order` = 2

#### `/Skyscraper_03/CreateSideSupports/EndPtsLine` — `groupcreate`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_03/CreateSideSupports/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BASE_CURVE_IN

#### `/Skyscraper_03/CreateSideSupports/attribvop1` — `attribvop`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1value` = ƒ`ch("../../../newparameter2")` · `ramp1interp` = "catmull-rom" · `ramp2pos` = 0.5 · `ramp2value` = ƒ`ch("../../../newparameter3")` · `ramp2interp` = "catmull-rom" · `ramp3pos` = 1 · `ramp3value` = ƒ`ch("../../../newparameter")` · `ramp3interp` = "catmull-rom"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `input2`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/Skyscraper_03/CreateSideSupports/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_03/CreateSideSupports/resample1` — `resample`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../segs")`

#### `/Skyscraper_03/CreateSideSupports/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_03/CreateSideSupports/color1` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/CreateSideSupports/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = EndPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_03/CreateSideSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `EndPtsLine`; 1 ← `color2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_03/CreateSideSupports/convert1` — `convert`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_03/CreateSideSupports/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/Skyscraper_03/CreateSideSupports/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_03/CreateSideSupports/delete4` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateSideSupports/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `ptdel` = Cd

#### `/Skyscraper_03/CreateSideSupports/polywire1` — `polywire`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../radius1")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_03/CreateSideSupports/attribdelete3` — `attribdelete`
- inputs: 0 ← `copytopoints1`
- parms: `ptdel` = Cd

#### `/Skyscraper_03/CreateSideSupports/delete3` — `delete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=3347)]: `group` = EndPtsLine · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateSideSupports/add1` — `add`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_03/CreateSideSupports/convert2` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_03/CreateSideSupports/resample2` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../resample3/segs")`

#### `/Skyscraper_03/CreateSideSupports/polyframe1` — `polyframe`
- inputs: 0 ← `resample2`

#### `/Skyscraper_03/CreateSideSupports/CircleIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE

#### `/Skyscraper_03/CreateSideSupports/sweep1` — `sweep::2.0`
- inputs: 0 ← `polyframe1`; 1 ← `CircleIn1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Skyscraper_03/CreateSideSupports/uvtexture2` — `texture`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_03/CreateSideSupports/convert4` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_03/CreateSideSupports/merge2` — `merge`
- inputs: 0 ← `polywire1`; 1 ← `convert4`

#### `/Skyscraper_03/CreateSideSupports/foreach_end2` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_03/CreateSideSupports/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BUILDING_OUT

#### `/Skyscraper_03/CreateSideSupports/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = CornerSupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/CreateSideSupports/resample4` — `resample`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 60

#### `/Skyscraper_03/CreateSideSupports/convert3` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_03/CreateSideSupports/uvtexture1` — `texture`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/Skyscraper_03/CreateSideSupports/BASE_CURVE_IN` — `null`
- inputs: 0 ← `uvtexture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/CreateSideSupports/SWEEP_SHAPE` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/CreateSideSupports/SUPPORT_INTERIOR` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/CreateSideSupports/SWEEP_SHAPE2` — `null`
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_03/CreateSideSupports/uvtexture3` — `texture`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

### Network `/Skyscraper_03/CreateSideSupports/attribvop1` (7 nodes, context Vop)


#### `/Skyscraper_03/CreateSideSupports/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Skyscraper_03/CreateSideSupports/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/Skyscraper_03/CreateSideSupports/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/Skyscraper_03/CreateSideSupports/attribvop1/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/Skyscraper_03/CreateSideSupports/attribvop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Pscale Mult" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "on" · `tags` = ""

#### `/Skyscraper_03/CreateSideSupports/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `ramp2`; 1 ← `input2`

#### `/Skyscraper_03/CreateSideSupports/attribvop1/bind1` — `bind`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/Skyscraper_03/BuildingInjest` (3 nodes, context Sop)


#### `/Skyscraper_03/BuildingInjest/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BUILDING_OUT

#### `/Skyscraper_03/BuildingInjest/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = CornerSupportCurves · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_03/BuildingInjest/output0` — `output` [display, render]
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/UE_UVS` (5 nodes, context Sop)


#### `/Skyscraper_03/UE_UVS/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/Skyscraper_03/UE_UVS/uvtexture1` — `texture`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_03/UE_UVS/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Skyscraper_03/UE_UVS/switch_UVLayoutOnUE` — `switch` [display, render]
- inputs: 0 ← `uvtexture1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Skyscraper_03/UE_UVS/output0` — `output`
- inputs: 0 ← `switch_UVLayoutOnUE`
- parms: `outputidx` = 0

### Network `/Skyscraper_03/UN_UVS` (5 nodes, context Sop)


#### `/Skyscraper_03/UN_UVS/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv2 · `spacing` = 2

#### `/Skyscraper_03/UN_UVS/uvtexture2` — `texture`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_03/UN_UVS/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv2 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Skyscraper_03/UN_UVS/switch_UVLayouOnUN` — `switch` [display, render]
- inputs: 0 ← `uvtexture2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Skyscraper_03/UN_UVS/output0` — `output`
- inputs: 0 ← `switch_UVLayouOnUN`
- parms: `outputidx` = 0

### Network `/Skyscraper_04` (17 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding` — `subnet`

#### `/Skyscraper_04/CreateFootprint` — `subnet`

#### `/Skyscraper_04/FOOTPRINT_OUT` — `null`
- inputs: 0 ← `CreateFootprint`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/BUILDING_OUT` — `null`
- inputs: 0 ← `ProcessBuilding`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/CreateSideSupports` — `subnet`

#### `/Skyscraper_04/BuildingInjest` — `subnet`

#### `/Skyscraper_04/merge1` — `merge`
- inputs: 0 ← `BuildingInjest`; 1 ← `CreateSideSupports`

#### `/Skyscraper_04/switch1` — `switch`
- inputs: 0 ← `BuildingInjest`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Skyscraper_04/switch2` — `switch`
- inputs: 0 ← `BuildingInjest`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_04/switch3` — `switch`
- inputs: 0 ← `switch1`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/Skyscraper_04/UE_UVS` — `subnet`
- inputs: 0 ← `switch3`

#### `/Skyscraper_04/UN_UVS` — `subnet`
- inputs: 0 ← `switch3`

#### `/Skyscraper_04/switch_UV_Style` — `switch`
- inputs: 0 ← `switch3`; 1 ← `UE_UVS`; 2 ← `UN_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVStyleMenu")`

#### `/Skyscraper_04/switch_LightmapsOn` — `switch`
- inputs: 0 ← `switch3`; 1 ← `switch_UV_Style`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../LightmapsOn")`

#### `/Skyscraper_04/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch_LightmapsOn`
- parms: `g0` = 0

#### `/Skyscraper_04/switch_VisUVs` — `switch`
- inputs: 0 ← `switch_LightmapsOn`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../VisUV")`

#### `/Skyscraper_04/output0` — `output` [display, render]
- inputs: 0 ← `switch_VisUVs`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding` (11 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/PROCESSED_BUILDING` — `null`
- inputs: 0 ← `ProcessFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/CORNER_CURVES` — `null`
- inputs: 0 ← `CreatCornerCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/merge4` — `merge`
- inputs: 0 ← `PROCESSED_BUILDING`; 1 ← `CORNER_CURVES`

#### `/Skyscraper_04/ProcessBuilding/twist1` — `bend`
- inputs: 0 ← `merge4`
- parms: `maskmode` = "maskoff" · `enablebend` = "off" · `bendfolder` = 0 · `bendmode` = "angle" · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `enabletwist` = "on" · `twistfolder` = 0 · `twist` = ƒ`ch("../../../twist3")` · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `enabletaper` = "on" · `taperfolder` = 0 · `tapermode` = ƒ`ch("../../../tapermode3")` · `taper` = ƒ`ch("../../../taper3")` · `taperscalemode` = "none" · `squishscalemode` = "none" · `dir` = 0 1 0 · `length` = ƒ`bbox("../PRE_TWIST", D_YSIZE)` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FOOTPRINT_OUT

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/PRE_TWIST` — `null`
- inputs: 0 ← `ProcessBuildingMass`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/BUILDING_OUT` — `null`
- inputs: 0 ← `PRE_TWIST`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/output0` — `output` [display, render]
- inputs: 0 ← `BUILDING_OUT`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors` (19 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../PRE_TWIST

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF` — `subnet` [display, render]
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessCorners` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/merge2` — `merge`
- inputs: 0 ← `ProcessBuildingBase`; 1 ← `ProcessGF`; 2 ← `ProcessMF`; 3 ← `ProcessTF`; 4 ← `ProcessTP`; 5 ← `ProcessRoof`; 6 ← `ProcessCorners`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/color1` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = *WindowFrame · `class` = 3 · `color` = ƒ`ch("../../../../color3r")` ƒ`ch("../../../../color3g")` ƒ`ch("../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = *WindowGlass · `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/delete2` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = *WindowGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/delete1` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = *WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/sort1` — `sort`
- inputs: 0 ← `delete1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 5

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/color3` — `color`
- inputs: 0 ← `grouprange1`
- parms: `group` = MF_WindowGlassLit · `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `color3`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/color4` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = BuildingCorners · `class` = 3 · `color` = ƒ`ch("../../../../color4r")` ƒ`ch("../../../../color4g")` ƒ`ch("../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/output0` — `output`
- inputs: 0 ← `color4`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF` (8 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = MF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrame

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end6` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/normal5` — `normal` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessMF/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF` (8 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = TF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = TF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_WindowFrame

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end6` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTF/output0` — `output` [display, render]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP` (6 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = TP_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete10`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP/normal5` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP/color_TP_Walls` — `color`
- inputs: 0 ← `normal5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessTP/output0` — `output` [display, render]
- inputs: 0 ← `color_TP_Walls`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase` (14 nodes, context Sop)

- dots: __dot1 ← delete2 0 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/BD_ConcreteBase` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `BD_ConcreteBase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color6r")` ƒ`ch("../../../../../color6g")` ƒ`ch("../../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color2` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal2` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `normal2`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessBuildingBase/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF` (8 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingMainWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/delete10` — `delete` [display, render]
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = GF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = GF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_WindowFrame

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end6` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "WindowHeight WindowWidth" · `primdel` = "Cd id"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/normal5` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessGF/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof` (19 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/FINAL_ROOF_OUT` — `null`
- inputs: 0 ← `ProcessRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/GUARD_RAIL_OUT` — `null`
- inputs: 0 ← `CreateGuardRail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/merge3` — `merge`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `GUARD_RAIL_OUT`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail1` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail2` — `switch`
- inputs: 0 ← `switch_AddGuardRail`; 1 ← `switch_AddGuardRail1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/output1` — `output` [display, render]
- inputs: 0 ← `switch_AddGuardRail2`
- parms: `outputidx` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/EXTRUDED_ROOF_OUT` — `null`
- inputs: 0 ← `CreateRoofExtrudes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/EXTRUDED_ROOF_OUT1` — `null`
- inputs: 0 ← `CreateFlatRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault` — `subnet`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/BARREL_VAULT_ROOF_OUT` — `null`
- inputs: 0 ← `CreateBarrelVault`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/switch_RoofStyle` — `switch`
- inputs: 0 ← `EXTRUDED_ROOF_OUT1`; 1 ← `EXTRUDED_ROOF_OUT`; 2 ← `BARREL_VAULT_ROOF_OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../RoofStyle")`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ROOF_IN` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ROOF_OUT` — `null`
- inputs: 0 ← `ROOF_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail` (26 nodes, context Sop)

- dots: __dot1 ← ROOF_PLANE 0 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../../../../GuardRailHeight")` · `points` = 2 · `order` = 4

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polywire2` — `polywire`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire1/radius")*0.9` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div3")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/RF_GuardRailSupports` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/transform1` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../../GuardRailHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/ROOF_PLANE` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/resample1` — `resample`
- inputs: 0 ← `ROOF_PLANE`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../../../../SupportSeperation")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/add1` — `add`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "@N = {0.0,  1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `RF_GuardRailSupports`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polywire1` — `polywire`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../../../RailRadius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div2")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/BD_GuardRail` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `BD_GuardRail`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/color_GuardRail` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color_GuardRailr")` ƒ`ch("../../../../../../color_GuardRailg")` ƒ`ch("../../../../../../color_GuardRailb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/name1` — `name`
- inputs: 0 ← `color_GuardRail`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = BD_GuardRail · `name1` = BD_GuardRail

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/normal1` — `normal`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof` (3 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/color_Roof` — `color` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color5r")` ƒ`ch("../../../../../../color5g")` ƒ`ch("../../../../../../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/output0` — `output`
- inputs: 0 ← `color_Roof`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes` (13 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Inset1` — `polyextrude::2.0`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Height1` — `polyextrude::2.0`
- inputs: 0 ← `polyext_Inset1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../../../dist2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyext_Height1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Inset2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset2")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyext_Inset2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../../../../../dist3")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoofTopPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1061)]: `group1` = extrude*

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `groupdelete1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/output0` — `output` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` (6 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `transform1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/ROOF_PLANE_IN` — `null` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/null1` — `null` [template]
- inputs: 0 ← `ROOF_PLANE_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault` (60 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineX` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineZ` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 ƒ`-bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `dir` = 0 0 1 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` — `xform`
- inputs: 0 ← `lineX`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../../../../../../RF_BarrelVaultHeightAdj")` 0 · `r` = 0 0 0 · `s` = 2.9 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform3` — `xform`
- inputs: 0 ← `lineZ`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../transform2/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`ch("../transform2/sx")` · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 0 · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/switch2` — `switch`
- inputs: 0 ← `circle2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/null2` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform4` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge1` — `merge`
- inputs: 0 ← `null2`; 1 ← `transform4`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/null1` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge2` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform5`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin2` — `skin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineX1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 3 · `order` = 3

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` — `xform`
- inputs: 0 ← `lineX1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 60 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform7` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge3` — `merge`
- inputs: 0 ← `transform7`; 1 ← `merge2`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife2` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin3` — `skin`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife3` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin4` — `skin`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse3` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge4` — `merge`
- inputs: 0 ← `skin3`; 1 ← `reverse3`; 2 ← `skin1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../divu")` · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform8` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge5` — `merge`
- inputs: 0 ← `transform8`; 1 ← `reverse1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife4` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin5` — `skin`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife5` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin6` — `skin`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse2` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge6` — `merge`
- inputs: 0 ← `skin5`; 1 ← `reverse2`; 2 ← `skin2`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert2` — `convert`
- inputs: 0 ← `merge6`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert1/group")` · `fromtype` = ƒ`ch("../convert1/fromtype")` · `totype` = ƒ`ch("../convert1/totype")` · `surftype` = ƒ`ch("../convert1/surftype")` · `lodu` = ƒ`ch("../convert1/lodu")` · `lodv` = ƒ`ch("../convert1/lodv")` · `lodtrim` = ƒ`ch("../convert1/lodtrim")` · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `divtrim` = ƒ`ch("../convert1/divtrim")` · `orderu` = ƒ`ch("../convert1/orderu")` · `orderv` = ƒ`ch("../convert1/orderv")` · `pastecoord` = ƒ`ch("../convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../convert1/pasteattrib")` · `new` = ƒ`ch("../convert1/new")` · `interphull` = ƒ`ch("../convert1/interphull")` · `offset` = ƒ`ch("../convert1/offset")`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill2` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `fuse2`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/group1` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROOF_PLANE_IN

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/attribcopy1` — `attribcopy`
- inputs: 0 ← `delete2`; 1 ← `object_merge2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = xform · `usenewname` = "off" · `newname` = ""

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transformbyatutrib1` — `xformbyattrib`
- inputs: 0 ← `attribcopy1`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse5` — `fuse::2.0`
- inputs: 0 ← `transformbyatutrib1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/normal1` — `normal`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 80 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/output0` — `output` [display, render, template]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert3` — `convert`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 3 · `orderu` = 2

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/carve1` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.25 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "prim" · `orient` = "z" · `cap` = "off" · `vertexnormals` = "on" · `t` = 0 0 0 · `rad` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` ƒ`ch("rad1")` · `radscale` = 1 · `height` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `cols` = 12

### Network `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessCorners` (3 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessCorners/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessCorners/delete1` — `delete` [display, render]
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessCorners/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/CreatCornerCurves` (16 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`bbox("../../PRE_TWIST", D_YSIZE)` · `points` = 100 · `order` = 4

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/transform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/transform5` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/transform6` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/merge3` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform6`; 2 ← `transform3`; 3 ← `transform5`

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/SupportCurves` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/convert2` — `convert`
- inputs: 0 ← `SupportCurves`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/delete3` — `delete`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3347)]: `group` = SupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/skin1` — `skin`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/normal3` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/carve2` — `carve`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 5 · `allubreakpoints` = "off"

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/delete5` — `delete` [display, render]
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/CornerSupportCurves` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/output0` — `output`
- inputs: 0 ← `CornerSupportCurves`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass` (26 nodes, context Sop)


#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../GF_Height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = BuildingBase · `outputsidegrp` = "on" · `sidegrp` = GF_Base

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))` · `inset` = 0 · `divs` = ƒ`(ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))) / ch("../../../../MainModuleHeight")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_Base

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../TF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_Base

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../TP_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TP_Base

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/reverse1` — `reverse` [display, render]
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/y1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete7` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete5` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/color1` — `color`
- inputs: 0 ← `delete5`
- parms: `group` = y1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/color10` — `color`
- inputs: 0 ← `color1`
- parms: `group` = y2 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `color10`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/attribpromote1` — `attribpromote`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/RoofPlane` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete8` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/BuildingBase` — `groupcreate`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete9` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/delete10` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/BuildingCorners` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/BuildingMainWalls` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/merge2` — `merge`
- inputs: 0 ← `RoofPlane`; 1 ← `BuildingBase`; 2 ← `BuildingCorners`; 3 ← `BuildingMainWalls`

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/groupdelete3` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "color* extrudeFront1 x* z* y*"

#### `/Skyscraper_04/ProcessBuilding/ProcessBuildingMass/output0` — `output`
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/CreateFootprint` (42 nodes, context Sop)

- dots: __dot2 ← merge1 0 1

#### `/Skyscraper_04/CreateFootprint/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../newparameter6")` 0 0 · `pt2` = 0 0 ƒ`-ch("../../../newparameter6")`

#### `/Skyscraper_04/CreateFootprint/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../BuildingDepth")` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/transform2` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 ƒ`-ch("../../../BuildingDepth")` · `r` = 0 -180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/transform3` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 0 · `r` = 0 -270 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/merge1` — `merge`
- inputs: 0 ← `add1`; 1 ← `transform1`; 2 ← `transform2`; 3 ← `transform3`

#### `/Skyscraper_04/CreateFootprint/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "2 3" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/add2` — `add`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_04/CreateFootprint/resample1` — `resample`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_04/CreateFootprint/transform4` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`-ch("../transform7/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/convert2` — `convert`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_04/CreateFootprint/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/CreateFootprint/delete6` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "5 6" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/add3` — `add`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_04/CreateFootprint/resample2` — `resample`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_04/CreateFootprint/transform5` — `xform`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 0 ƒ`-ch("../transform7/tx")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/convert3` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_04/CreateFootprint/reverse4` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/CreateFootprint/delete7` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "8 9 " · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/add4` — `add`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_04/CreateFootprint/resample4` — `resample`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_04/CreateFootprint/transform7` — `xform`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`ch("../../../AdjustWidthCurves")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/convert5` — `convert`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_04/CreateFootprint/reverse3` — `reverse`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/CreateFootprint/delete8` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "11 0" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/add5` — `add`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_04/CreateFootprint/resample3` — `resample`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/Skyscraper_04/CreateFootprint/transform6` — `xform`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 0 ƒ`ch("../transform7/tx")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_04/CreateFootprint/convert4` — `convert`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_04/CreateFootprint/merge2` — `merge`
- inputs: 0 ← `reverse2`; 1 ← `reverse4`; 2 ← `reverse3`; 3 ← `convert4`

#### `/Skyscraper_04/CreateFootprint/resample6` — `resample`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_04/CreateFootprint/color2` — `color`
- inputs: 0 ← `resample6`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/CreateFootprint/color3` — `color`
- inputs: 0 ← `(__dot2)`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/CreateFootprint/merge4` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/Skyscraper_04/CreateFootprint/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 100 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Skyscraper_04/CreateFootprint/delete10` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_04/CreateFootprint/polyfill2` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Skyscraper_04/CreateFootprint/delete9` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/delete11` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateFootprint/circle1` — `circle` [display, render]
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = ƒ`ch("../../../BuildingWidth")` ƒ`ch("../../../BuildingDepth")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Skyscraper_04/CreateFootprint/transform8` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Skyscraper_04/CreateFootprint/output0` — `output`
- inputs: 0 ← `transform8`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/CreateSideSupports` (57 nodes, context Sop)


#### `/Skyscraper_04/CreateSideSupports/BaseCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BASE_CURVE_IN

#### `/Skyscraper_04/CreateSideSupports/attribdelete2` — `attribdelete`
- inputs: 0 ← `BaseCurveIn1`
- parms: `ptdel` = N

#### `/Skyscraper_04/CreateSideSupports/resample3` — `resample`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 65

#### `/Skyscraper_04/CreateSideSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_04/CreateSideSupports/CircleIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE

#### `/Skyscraper_04/CreateSideSupports/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin1`; 1 ← `CircleIn2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `endcapsgroup` = SideSupportCaps · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Skyscraper_04/CreateSideSupports/reverse1` — `reverse`
- inputs: 0 ← `sweep2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_04/CreateSideSupports/convert5` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_04/CreateSideSupports/foreach_end1` — `block_end`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_04/CreateSideSupports/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../scale")` · `order` = 4 · `divs` = ƒ`ch("../../../divs")` · `arc` = "closed" · `angle` = 0 360

#### `/Skyscraper_04/CreateSideSupports/SupportInteriorIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SUPPORT_INTERIOR

#### `/Skyscraper_04/CreateSideSupports/SupportInteriorIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE2

#### `/Skyscraper_04/CreateSideSupports/merge3` — `merge`
- inputs: 0 ← `SupportInteriorIn`; 1 ← `SupportInteriorIn1`

#### `/Skyscraper_04/CreateSideSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "Cd uv tangentu" · `primdel` = Cd

#### `/Skyscraper_04/CreateSideSupports/color3` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 1 · `color` = 0.22274798154830933 0.4659999907016754 0.4659999907016754 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/CreateSideSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_04/CreateSideSupports/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_04/CreateSideSupports/FT_CornerSupports` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/CreateSideSupports/output0` — `output` [display, render]
- inputs: 0 ← `FT_CornerSupports`
- parms: `outputidx` = 0

#### `/Skyscraper_04/CreateSideSupports/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../../dist")` · `points` = 2 · `order` = 2

#### `/Skyscraper_04/CreateSideSupports/EndPtsLine` — `groupcreate`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_04/CreateSideSupports/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BASE_CURVE_IN

#### `/Skyscraper_04/CreateSideSupports/attribvop1` — `attribvop`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1value` = ƒ`ch("../../../newparameter2")` · `ramp1interp` = "catmull-rom" · `ramp2pos` = 0.5 · `ramp2value` = ƒ`ch("../../../newparameter3")` · `ramp2interp` = "catmull-rom" · `ramp3pos` = 1 · `ramp3value` = ƒ`ch("../../../newparameter")` · `ramp3interp` = "catmull-rom"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `input2`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/Skyscraper_04/CreateSideSupports/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_04/CreateSideSupports/resample1` — `resample`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../segs")`

#### `/Skyscraper_04/CreateSideSupports/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_04/CreateSideSupports/color1` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/CreateSideSupports/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = EndPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_04/CreateSideSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `EndPtsLine`; 1 ← `color2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_04/CreateSideSupports/convert1` — `convert`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_04/CreateSideSupports/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/Skyscraper_04/CreateSideSupports/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_04/CreateSideSupports/delete4` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateSideSupports/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `ptdel` = Cd

#### `/Skyscraper_04/CreateSideSupports/polywire1` — `polywire`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../radius1")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_04/CreateSideSupports/attribdelete3` — `attribdelete`
- inputs: 0 ← `copytopoints1`
- parms: `ptdel` = Cd

#### `/Skyscraper_04/CreateSideSupports/delete3` — `delete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=3347)]: `group` = EndPtsLine · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateSideSupports/add1` — `add`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_04/CreateSideSupports/convert2` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Skyscraper_04/CreateSideSupports/resample2` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../resample3/segs")`

#### `/Skyscraper_04/CreateSideSupports/polyframe1` — `polyframe`
- inputs: 0 ← `resample2`

#### `/Skyscraper_04/CreateSideSupports/CircleIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWEEP_SHAPE

#### `/Skyscraper_04/CreateSideSupports/sweep1` — `sweep::2.0`
- inputs: 0 ← `polyframe1`; 1 ← `CircleIn1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Skyscraper_04/CreateSideSupports/uvtexture2` — `texture`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_04/CreateSideSupports/convert4` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_04/CreateSideSupports/merge2` — `merge`
- inputs: 0 ← `polywire1`; 1 ← `convert4`

#### `/Skyscraper_04/CreateSideSupports/foreach_end2` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_04/CreateSideSupports/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BUILDING_OUT

#### `/Skyscraper_04/CreateSideSupports/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = CornerSupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/CreateSideSupports/resample4` — `resample`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 60

#### `/Skyscraper_04/CreateSideSupports/convert3` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_04/CreateSideSupports/uvtexture1` — `texture`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/Skyscraper_04/CreateSideSupports/BASE_CURVE_IN` — `null`
- inputs: 0 ← `uvtexture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/CreateSideSupports/SWEEP_SHAPE` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/CreateSideSupports/SUPPORT_INTERIOR` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/CreateSideSupports/SWEEP_SHAPE2` — `null`
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_04/CreateSideSupports/uvtexture3` — `texture`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

### Network `/Skyscraper_04/CreateSideSupports/attribvop1` (7 nodes, context Vop)


#### `/Skyscraper_04/CreateSideSupports/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Skyscraper_04/CreateSideSupports/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/Skyscraper_04/CreateSideSupports/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/Skyscraper_04/CreateSideSupports/attribvop1/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/Skyscraper_04/CreateSideSupports/attribvop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Pscale Mult" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "on" · `tags` = ""

#### `/Skyscraper_04/CreateSideSupports/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `ramp2`; 1 ← `input2`

#### `/Skyscraper_04/CreateSideSupports/attribvop1/bind1` — `bind`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/Skyscraper_04/BuildingInjest` (3 nodes, context Sop)


#### `/Skyscraper_04/BuildingInjest/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BUILDING_OUT

#### `/Skyscraper_04/BuildingInjest/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = CornerSupportCurves · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_04/BuildingInjest/output0` — `output` [display, render]
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/UE_UVS` (5 nodes, context Sop)


#### `/Skyscraper_04/UE_UVS/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/Skyscraper_04/UE_UVS/uvtexture1` — `texture`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_04/UE_UVS/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Skyscraper_04/UE_UVS/switch_UVLayoutOnUE` — `switch` [display, render]
- inputs: 0 ← `uvtexture1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Skyscraper_04/UE_UVS/output0` — `output`
- inputs: 0 ← `switch_UVLayoutOnUE`
- parms: `outputidx` = 0

### Network `/Skyscraper_04/UN_UVS` (5 nodes, context Sop)


#### `/Skyscraper_04/UN_UVS/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv2 · `spacing` = 2

#### `/Skyscraper_04/UN_UVS/uvtexture2` — `texture`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_04/UN_UVS/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv2 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Skyscraper_04/UN_UVS/switch_UVLayouOnUN` — `switch` [display, render]
- inputs: 0 ← `uvtexture2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Skyscraper_04/UN_UVS/output0` — `output`
- inputs: 0 ← `switch_UVLayouOnUN`
- parms: `outputidx` = 0

### Network `/Skyscraper_02` (4 nodes, context Sop)


#### `/Skyscraper_02/CreateFootprint` — `subnet`

#### `/Skyscraper_02/FOOTPRINT_OUT` — `null`
- inputs: 0 ← `CreateFootprint`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding` — `subnet` [display, render]

#### `/Skyscraper_02/BUILDING_OUT` — `null`
- inputs: 0 ← `ProcessBuilding`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_02/CreateFootprint` (71 nodes, context Sop)

- dots: __dot1 ← color12 0 1; __dot2 ← reverse3 0 1; __dot3 ← color13 0 1; __dot4 ← color15 0 1; __dot5 ← reverse4 0 1; __dot6 ← reverse5 0 1

#### `/Skyscraper_02/CreateFootprint/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../SideTowerRadius")` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 270

#### `/Skyscraper_02/CreateFootprint/transform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 ƒ`-$ZMAX` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/grouprange1` — `grouprange`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/reverse1` — `reverse`
- inputs: 0 ← `grouprange1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/CreateFootprint/color2` — `color`
- inputs: 0 ← `reverse1`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/grouprange7` — `grouprange`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color11` — `color`
- inputs: 0 ← `grouprange7`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/grouprange2` — `grouprange`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/delete2` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/delete4` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/merge2` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`

#### `/Skyscraper_02/CreateFootprint/add1` — `add`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_02/CreateFootprint/color1` — `color`
- inputs: 0 ← `add1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/resample2` — `resample`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_02/CreateFootprint/grouprange5` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color9` — `color`
- inputs: 0 ← `grouprange5`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/reverse2` — `reverse`
- inputs: 0 ← `color9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/CreateFootprint/merge4` — `merge`
- inputs: 0 ← `color11`; 1 ← `reverse2`; 2 ← `(__dot1)`; 3 ← `(__dot2)`; 4 ← `(__dot3)`; 5 ← `(__dot5)`; 6 ← `(__dot4)`; 7 ← `(__dot6)`

#### `/Skyscraper_02/CreateFootprint/join1` — `join`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Skyscraper_02/CreateFootprint/ends1` — `ends`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Skyscraper_02/CreateFootprint/convert1` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 1 · `orderu` = 4

#### `/Skyscraper_02/CreateFootprint/output0` — `output` [display, render]
- inputs: 0 ← `convert1`
- parms: `outputidx` = 0

#### `/Skyscraper_02/CreateFootprint/transform7` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMIN` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/transform6` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/transform9` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/transform8` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/CreateFootprint/delete5` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/grouprange3` — `grouprange`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/delete6` — `delete`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/delete7` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/merge5` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete7`

#### `/Skyscraper_02/CreateFootprint/add2` — `add`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_02/CreateFootprint/grouprange4` — `grouprange`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/delete8` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/delete9` — `delete`
- inputs: 0 ← `grouprange4`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/delete10` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/merge6` — `merge`
- inputs: 0 ← `delete8`; 1 ← `delete10`

#### `/Skyscraper_02/CreateFootprint/add3` — `add`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_02/CreateFootprint/color3` — `color`
- inputs: 0 ← `add2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/color4` — `color`
- inputs: 0 ← `grouprange2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/color5` — `color`
- inputs: 0 ← `grouprange3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/color6` — `color`
- inputs: 0 ← `grouprange4`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/color7` — `color`
- inputs: 0 ← `add3`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/delete11` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/delete12` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/CreateFootprint/merge7` — `merge`
- inputs: 0 ← `delete11`; 1 ← `delete12`

#### `/Skyscraper_02/CreateFootprint/add4` — `add`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_02/CreateFootprint/color8` — `color`
- inputs: 0 ← `add4`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/resample3` — `resample`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_02/CreateFootprint/resample4` — `resample`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_02/CreateFootprint/resample5` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../MainModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_02/CreateFootprint/grouprange6` — `grouprange`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color10` — `color`
- inputs: 0 ← `grouprange6`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/grouprange8` — `grouprange`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color12` — `color`
- inputs: 0 ← `grouprange8`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/grouprange9` — `grouprange`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color13` — `color`
- inputs: 0 ← `grouprange9`
- parms: `group` = EndPts · `color` = 1 1 -0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/grouprange10` — `grouprange`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color14` — `color`
- inputs: 0 ← `grouprange10`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/grouprange11` — `grouprange`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color15` — `color`
- inputs: 0 ← `grouprange11`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/grouprange12` — `grouprange`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Skyscraper_02/CreateFootprint/color16` — `color`
- inputs: 0 ← `grouprange12`
- parms: `group` = EndPts · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/CreateFootprint/reverse3` — `reverse`
- inputs: 0 ← `color14`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/CreateFootprint/reverse4` — `reverse`
- inputs: 0 ← `color16`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/CreateFootprint/reverse5` — `reverse`
- inputs: 0 ← `color10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/Skyscraper_02/ProcessBuilding` (12 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/PROCESSED_BUILDING` — `null`
- inputs: 0 ← `ProcessFloors`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/uvtexture1` — `texture`
- inputs: 0 ← `PROCESSED_BUILDING`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Skyscraper_02/ProcessBuilding/twist1` — `bend`
- inputs: 0 ← `uvtexture1`
- parms: `maskmode` = "maskoff" · `enablebend` = "off" · `bendfolder` = 0 · `bendmode` = "angle" · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `enabletwist` = "on" · `twistfolder` = 0 · `twist` = ƒ`ch("../../../twist2")` · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `enabletaper` = "on" · `taperfolder` = 0 · `tapermode` = ƒ`ch("../../../tapermode2")` · `taper` = ƒ`ch("../../../taper2")` · `taperscalemode` = "none" · `squishscalemode` = "none" · `dir` = 0 1 0 · `length` = ƒ`bbox("../PRE_TWIST", D_YSIZE)` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FOOTPRINT_OUT

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/PRE_TWIST` — `null`
- inputs: 0 ← `ProcessBuildingMass`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/CORNER_CURVES` — `null` [display, render]
- inputs: 0 ← `CreatCornerCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/merge4` — `merge`
- inputs: 0 ← `PROCESSED_BUILDING`; 1 ← `CORNER_CURVES`

#### `/Skyscraper_02/ProcessBuilding/BUILDING_OUT` — `null`
- inputs: 0 ← `twist1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/output0` — `output`
- inputs: 0 ← `BUILDING_OUT`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors` (9 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../PRE_TWIST

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/merge2` — `merge`
- inputs: 0 ← `ProcessGF`; 1 ← `ProcessMF`; 2 ← `ProcessTF`; 3 ← `ProcessTP`; 4 ← `ProcessRoof`; 5 ← `ProcessBuildingBase`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF` (73 nodes, context Sop)

- dots: __dot1 ← delete2 0 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete1` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/x1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete4` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/reverse1` — `reverse`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/XIN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/normal1` — `normal`
- inputs: 0 ← `XIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete5` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/reverse3` — `reverse`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_begin2` — `block_begin`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/ZIN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/normal2` — `normal`
- inputs: 0 ← `ZIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete6` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/reverse2` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_begin3` — `block_begin`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/XIN1` — `null`
- inputs: 0 ← `foreach_begin3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/normal3` — `normal`
- inputs: 0 ← `XIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN1", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end4` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete7` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_begin4` — `block_begin`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/ZIN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/normal4` — `normal`
- inputs: 0 ← `ZIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform4` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN1", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end4`; 2 ← `foreach_end2`; 3 ← `foreach_end5`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "WindowWidth", 0)` ƒ`point("../foreach_CreateWindows", 0, "WindowHeight", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrames

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `polyextrude1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete8` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowFrames · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete9` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/color1` — `color`
- inputs: 0 ← `delete8`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color3r")` ƒ`ch("../../../../../color3g")` ƒ`ch("../../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/color_MF_Corners` — `color`
- inputs: 0 ← `delete3`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/sort1` — `sort`
- inputs: 0 ← `delete9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/switch_RandomWindowGroups` — `switch`
- inputs: 0 ← `delete9`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../newparameter7")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/grouprange1` — `grouprange`
- inputs: 0 ← `switch_RandomWindowGroups`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../../../../newparameter4")` · `selecttotal1` = ƒ`ch("../../../../../newparameter5")` · `selectoffset1` = ƒ`ch("../../../../../selectoffset1")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/color_WindowGlass` — `color`
- inputs: 0 ← `grouprange1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../colorr")` ƒ`ch("../../../../../colorg")` ƒ`ch("../../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/color_WindowGlassLit` — `color`
- inputs: 0 ← `color_WindowGlass`
- parms: `group` = MF_WindowGlassLit · `class` = 3 · `color` = ƒ`ch("../../../../../color2r")` ƒ`ch("../../../../../color2g")` ƒ`ch("../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/MF_WinodwFrame` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete10` — `delete`
- inputs: 0 ← `color_WindowGlassLit`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlassLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/MF_WindowsUnlit` — `attribcreate::2.0`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/delete11` — `delete`
- inputs: 0 ← `color_WindowGlassLit`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlassLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/MF_WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/merge5` — `merge`
- inputs: 0 ← `MF_WinodwFrame`; 1 ← `MF_WindowsUnlit`; 2 ← `MF_WindowsLit`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge5`
- parms: `ptdel` = "WindowHeight WindowWidth Instanceid" · `primdel` = "Cd id"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/groupdelete3` — `groupdelete`
- inputs: 0 ← `color_MF_Corners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/GF_BuildingCorners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/merge4` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `GF_BuildingCorners`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/normal6` — `normal` [display, render]
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/output0` — `output`
- inputs: 0 ← `normal6`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF` (73 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = TF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "WindowWidth", 0)` ƒ`point("../foreach_CreateWindows", 0, "WindowHeight", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrames

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete1` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/x1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete4` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/reverse1` — `reverse`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/XIN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/normal1` — `normal`
- inputs: 0 ← `XIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete6` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/reverse2` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_begin3` — `block_begin`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/XIN1` — `null`
- inputs: 0 ← `foreach_begin3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/normal3` — `normal`
- inputs: 0 ← `XIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN1", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end4` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete5` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/reverse3` — `reverse`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_begin2` — `block_begin`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/ZIN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/normal2` — `normal`
- inputs: 0 ← `ZIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete7` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_begin4` — `block_begin`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/ZIN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/normal4` — `normal`
- inputs: 0 ← `ZIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform4` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN1", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end4`; 2 ← `foreach_end2`; 3 ← `foreach_end5`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `polyextrude1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete8` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowFrames · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/color1` — `color`
- inputs: 0 ← `delete8`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color3r")` ƒ`ch("../../../../../color3g")` ƒ`ch("../../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete10` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/color_TF_Corners` — `color`
- inputs: 0 ← `delete10`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete9` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/sort1` — `sort`
- inputs: 0 ← `delete9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/switch_RandomWindowGroups` — `switch`
- inputs: 0 ← `delete9`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../newparameter7")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/grouprange1` — `grouprange`
- inputs: 0 ← `switch_RandomWindowGroups`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../../../../newparameter4")` · `selecttotal1` = ƒ`ch("../../../../../newparameter5")` · `selectoffset1` = ƒ`ch("../../../../../selectoffset1")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/color_WindowGlass` — `color`
- inputs: 0 ← `grouprange1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../colorr")` ƒ`ch("../../../../../colorg")` ƒ`ch("../../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/color_WindowGlassLit` — `color`
- inputs: 0 ← `color_WindowGlass`
- parms: `group` = MF_WindowGlassLit · `class` = 3 · `color` = ƒ`ch("../../../../../color2r")` ƒ`ch("../../../../../color2g")` ƒ`ch("../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/TF_WinodwFrame` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete11` — `delete`
- inputs: 0 ← `color_WindowGlassLit`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlassLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/GF_WindowsUnlit` — `attribcreate::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/delete12` — `delete`
- inputs: 0 ← `color_WindowGlassLit`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlassLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/GF_WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/merge3` — `merge`
- inputs: 0 ← `TF_WinodwFrame`; 1 ← `GF_WindowsUnlit`; 2 ← `GF_WindowsLit`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "WindowHeight WindowWidth Instanceid" · `primdel` = "Cd id"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/groupdelete3` — `groupdelete`
- inputs: 0 ← `color_TF_Corners`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/TF_BuildingCorners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/merge2` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `TF_BuildingCorners`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/normal5` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/output0` — `output` [display, render, template]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP` (12 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = TP_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `primdel` = Cd

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/color_TP_Walls` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/delete1` — `delete`
- inputs: 0 ← `color_TP_Walls`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/delete5` — `delete`
- inputs: 0 ← `color_TP_Walls`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/TP_Walls` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/GF_BuildingCorners` — `attribcreate::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/merge3` — `merge`
- inputs: 0 ← `TP_Walls`; 1 ← `GF_BuildingCorners`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "WindowHeight WindowWidth Instanceid" · `primdel` = "Cd id"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/normal5` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTP/output0` — `output` [display, render]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase` (13 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/BD_ConcreteBase` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `BD_ConcreteBase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../color6r")` ƒ`ch("../../../../../color6g")` ƒ`ch("../../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/BuildingBase` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `BuildingBase`
- parms: `primdel` = Cd

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/normal5` — `normal` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessBuildingBase/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF` (71 nodes, context Sop)

- dots: __dot1 ← delete2 0 1; __dot2 ← foreach_CreateWindows_metadata1 0 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = GF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "WindowWidth", 0)` ƒ`point("../foreach_CreateWindows", 0, "WindowHeight", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrames

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete1` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete4` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/reverse1` — `reverse`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/XIN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/normal1` — `normal`
- inputs: 0 ← `XIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete6` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/reverse2` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_begin3` — `block_begin`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/XIN1` — `null`
- inputs: 0 ← `foreach_begin3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/normal3` — `normal`
- inputs: 0 ← `XIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../XIN1", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../XIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end4` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete5` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/reverse3` — `reverse`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_begin2` — `block_begin`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/ZIN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/normal2` — `normal`
- inputs: 0 ← `ZIN`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete7` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_begin4` — `block_begin`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/ZIN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/normal4` — `normal`
- inputs: 0 ← `ZIN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform4` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../ZIN1", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = WindowHeight · `value2v` = ƒ`bbox("../ZIN1", D_YSIZE)` 0 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end4`; 2 ← `foreach_end2`; 3 ← `foreach_end5`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `polyextrude1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `(__dot2)`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete8` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowFrames · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/color1` — `color`
- inputs: 0 ← `delete8`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color3r")` ƒ`ch("../../../../../color3g")` ƒ`ch("../../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/color_MF_Corners` — `color`
- inputs: 0 ← `delete3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../color4r")` ƒ`ch("../../../../../color4g")` ƒ`ch("../../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete9` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/sort1` — `sort`
- inputs: 0 ← `delete9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/switch_RandomWindowGroups` — `switch`
- inputs: 0 ← `delete9`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../newparameter7")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/grouprange1` — `grouprange`
- inputs: 0 ← `switch_RandomWindowGroups`
- parms [defaults: consensus(n=378)]: `groupname1` = MF_WindowGlassLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../../../../newparameter4")` · `selecttotal1` = ƒ`ch("../../../../../newparameter5")` · `selectoffset1` = ƒ`ch("../../../../../selectoffset1")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/color_WindowGlass` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = ƒ`ch("../../../../../colorr")` ƒ`ch("../../../../../colorg")` ƒ`ch("../../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/color_WindowGlassLit` — `color`
- inputs: 0 ← `color_WindowGlass`
- parms: `group` = MF_WindowGlassLit · `class` = 3 · `color` = ƒ`ch("../../../../../color2r")` ƒ`ch("../../../../../color2g")` ƒ`ch("../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/GF_WinodwFrame` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete10` — `delete`
- inputs: 0 ← `color_WindowGlassLit`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlassLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/GF_WindowsUnlit` — `attribcreate::2.0`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/delete11` — `delete`
- inputs: 0 ← `color_WindowGlassLit`
- parms [defaults: consensus(n=3347)]: `group` = MF_WindowGlassLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/GF_WindowsLit` — `attribcreate::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/merge3` — `merge`
- inputs: 0 ← `GF_WinodwFrame`; 1 ← `GF_WindowsUnlit`; 2 ← `GF_WindowsLit`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "WindowHeight WindowWidth Instanceid" · `primdel` = "Cd id"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribdelete2` — `attribdelete`
- inputs: 0 ← `color_MF_Corners`
- parms: `ptdel` = "WindowHeight WindowWidth Instanceid" · `primdel` = "Cd id"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/GF_BuildingCorners` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/merge2` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `GF_BuildingCorners`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/normal5` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/output0` — `output` [display, render]
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof` (19 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/FINAL_ROOF_OUT` — `null`
- inputs: 0 ← `ProcessRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/GUARD_RAIL_OUT` — `null`
- inputs: 0 ← `CreateGuardRail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/merge3` — `merge`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `GUARD_RAIL_OUT`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail1` — `switch`
- inputs: 0 ← `FINAL_ROOF_OUT`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/switch_AddGuardRail2` — `switch`
- inputs: 0 ← `switch_AddGuardRail`; 1 ← `switch_AddGuardRail1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/output1` — `output` [display, render]
- inputs: 0 ← `switch_AddGuardRail2`
- parms: `outputidx` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/EXTRUDED_ROOF_OUT` — `null`
- inputs: 0 ← `CreateRoofExtrudes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/EXTRUDED_ROOF_OUT1` — `null`
- inputs: 0 ← `CreateFlatRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault` — `subnet`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/BARREL_VAULT_ROOF_OUT` — `null`
- inputs: 0 ← `CreateBarrelVault`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/switch_RoofStyle` — `switch`
- inputs: 0 ← `EXTRUDED_ROOF_OUT1`; 1 ← `EXTRUDED_ROOF_OUT`; 2 ← `BARREL_VAULT_ROOF_OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../RoofStyle")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ROOF_IN` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ROOF_OUT` — `null`
- inputs: 0 ← `ROOF_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail` (27 nodes, context Sop)

- dots: __dot1 ← ROOF_PLANE 0 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../../../../GuardRailHeight")` · `points` = 2 · `order` = 4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polywire2` — `polywire`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire1/radius")*0.9` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div3")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/RF_GuardRailSupports` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/transform1` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../../GuardRailHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/ROOF_PLANE` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/resample1` — `resample`
- inputs: 0 ← `ROOF_PLANE`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../../../../SupportSeperation")` · `dosegs` = "off" · `segs` = 10

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/add1` — `add`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "@N = {0.0,  1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `RF_GuardRailSupports`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/polywire1` — `polywire`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../../../RailRadius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../../../div2")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/BD_GuardRail` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `BD_GuardRail`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/color_GuardRail` — `color`
- inputs: 0 ← `merge1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../../color_GuardRailr")` ƒ`ch("../../../../../../color_GuardRailg")` ƒ`ch("../../../../../../color_GuardRailb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/groupdelete2` — `groupdelete`
- inputs: 0 ← `color_GuardRail`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/GuardRail` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/normal5` — `normal` [display, render]
- inputs: 0 ← `GuardRail`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof` (7 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_OUT

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/color_Roof` — `color`
- inputs: 0 ← `object_merge1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../../color5r")` ƒ`ch("../../../../../../color5g")` ƒ`ch("../../../../../../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/groupdelete2` — `groupdelete`
- inputs: 0 ← `color_Roof`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/RoofPlane` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `RoofPlane`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/normal5` — `normal` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/output0` — `output`
- inputs: 0 ← `normal5`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes` (13 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Inset1` — `polyextrude::2.0`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Height1` — `polyextrude::2.0`
- inputs: 0 ← `polyext_Inset1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../../../dist2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyext_Height1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyext_Inset2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0 · `inset` = ƒ`ch("../../../../../../inset2")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyext_Inset2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../../../../../dist3")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoofTopPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1061)]: `group1` = extrude*

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `groupdelete1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/output0` — `output` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` (6 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `transform1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/ROOF_PLANE_IN` — `null` [display, render]
- inputs: 0 ← `transformbyattrib1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/null1` — `null` [template]
- inputs: 0 ← `ROOF_PLANE_IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault` (60 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROOF_IN

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/ROOF_PLANE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineX` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineZ` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 ƒ`-bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `dir` = 0 0 1 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `points` = 4 · `order` = 4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` — `xform`
- inputs: 0 ← `lineX`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../../../../../../RF_BarrelVaultHeightAdj")` 0 · `r` = 0 0 0 · `s` = 2.9 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform3` — `xform`
- inputs: 0 ← `lineZ`
- parms [defaults: consensus(n=3618)]: `group` = "1 2" · `grouptype` = "points" · `t` = 0 ƒ`ch("../transform2/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`ch("../transform2/sx")` · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XMIN)` 0 0 · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/switch2` — `switch`
- inputs: 0 ← `circle2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/null2` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform4` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge1` — `merge`
- inputs: 0 ← `null2`; 1 ← `transform4`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `r` = 0 0 0 · `scale` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/null1` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge2` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform5`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin2` — `skin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/lineX1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`-bbox("../ROOF_PLANE_IN", D_XSIZE)*.5` 0 ƒ`bbox("../ROOF_PLANE_IN", D_ZMIN)` · `dir` = 1 0 0 · `dist` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)` · `points` = 3 · `order` = 3

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` — `xform`
- inputs: 0 ← `lineX1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 60 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform7` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge3` — `merge`
- inputs: 0 ← `transform7`; 1 ← `merge2`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife2` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin3` — `skin`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife3` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin4` — `skin`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse3` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge4` — `merge`
- inputs: 0 ← `skin3`; 1 ← `reverse3`; 2 ← `skin1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../divu")` · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform8` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge5` — `merge`
- inputs: 0 ← `transform8`; 1 ← `reverse1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife4` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin5` — `skin`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/knife5` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/skin6` — `skin`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/reverse2` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/merge6` — `merge`
- inputs: 0 ← `skin5`; 1 ← `reverse2`; 2 ← `skin2`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert2` — `convert`
- inputs: 0 ← `merge6`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert1/group")` · `fromtype` = ƒ`ch("../convert1/fromtype")` · `totype` = ƒ`ch("../convert1/totype")` · `surftype` = ƒ`ch("../convert1/surftype")` · `lodu` = ƒ`ch("../convert1/lodu")` · `lodv` = ƒ`ch("../convert1/lodv")` · `lodtrim` = ƒ`ch("../convert1/lodtrim")` · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `divtrim` = ƒ`ch("../convert1/divtrim")` · `orderu` = ƒ`ch("../convert1/orderu")` · `orderv` = ƒ`ch("../convert1/orderv")` · `pastecoord` = ƒ`ch("../convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../convert1/pasteattrib")` · `new` = ƒ`ch("../convert1/new")` · `interphull` = ƒ`ch("../convert1/interphull")` · `offset` = ƒ`ch("../convert1/offset")`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill2` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `fuse2`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/group1` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROOF_PLANE_IN

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/attribcopy1` — `attribcopy`
- inputs: 0 ← `delete2`; 1 ← `object_merge2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = xform · `usenewname` = "off" · `newname` = ""

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transformbyatutrib1` — `xformbyattrib`
- inputs: 0 ← `attribcopy1`

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/fuse5` — `fuse::2.0`
- inputs: 0 ← `transformbyatutrib1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/normal1` — `normal`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 80 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/output0` — `output` [display, render, template]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/convert3` — `convert`
- inputs: 0 ← `ROOF_PLANE_IN`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 3 · `orderu` = 2

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/carve1` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.25 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "prim" · `orient` = "z" · `cap` = "off" · `vertexnormals` = "on" · `t` = 0 0 0 · `rad` = ƒ`bbox("../ROOF_PLANE_IN", D_XSIZE)*0.5` ƒ`ch("rad1")` · `radscale` = 1 · `height` = ƒ`bbox("../ROOF_PLANE_IN", D_ZSIZE)` · `cols` = 12

### Network `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass` (35 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../GF_Height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = BuildingBase · `outputsidegrp` = "on" · `sidegrp` = GF_Base

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))` · `inset` = 0 · `divs` = ƒ`(ch("../../../../BuildingHeight") - (ch("../../../../GF_Height") + ch("../../../../TF_Height") + ch("../../../../TP_Height"))) / ch("../../../../MainModuleHeight")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_Base

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../TF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_Base

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../../TP_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TP_Base

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/reverse1` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/y1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete7` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete5` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/color1` — `color`
- inputs: 0 ← `delete5`
- parms: `group` = y1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/color10` — `color`
- inputs: 0 ← `color1`
- parms: `group` = y2 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `color10`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/attribpromote1` — `attribpromote`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/RoofPlane` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete8` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/BuildingBase` — `groupcreate`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete9` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete10` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/x1` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -2 · `angle` = 0

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete3` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x* z*" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/merge4` — `merge`
- inputs: 0 ← `delete9`; 1 ← `delete3`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/BuildingCorners` — `groupcreate`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/BuildingMainWalls` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/delete1` — `delete`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=3347)]: `group` = "x* z*" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/BuildingMainWallsEnds` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/merge3` — `merge`
- inputs: 0 ← `BuildingMainWalls`; 1 ← `BuildingMainWallsEnds`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/merge2` — `merge`
- inputs: 0 ← `RoofPlane`; 1 ← `BuildingBase`; 2 ← `BuildingCorners`; 3 ← `merge3`

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/groupdelete3` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "color* extrudeFront1 x* z* y*"

#### `/Skyscraper_02/ProcessBuilding/ProcessBuildingMass/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete3`
- parms: `outputidx` = 0

### Network `/Skyscraper_02/ProcessBuilding/CreatCornerCurves` (16 nodes, context Sop)


#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`bbox("../../PRE_TWIST", D_YSIZE)` · `points` = 100 · `order` = 4

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/transform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/transform5` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../BuildingWidth")*0.5` 0 ƒ`ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/transform6` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../BuildingWidth")*0.5` 0 ƒ`-ch("../../../../BuildingDepth")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/merge3` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform6`; 2 ← `transform3`; 3 ← `transform5`

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/SupportCurves` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/convert2` — `convert`
- inputs: 0 ← `SupportCurves`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/delete3` — `delete`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3347)]: `group` = SupportCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/skin1` — `skin`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/normal3` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/carve2` — `carve`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 5 · `allubreakpoints` = "off"

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/delete5` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/CornerSupportCurves` — `groupcreate` [display, render]
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/output0` — `output`
- inputs: 0 ← `CornerSupportCurves`
- parms: `outputidx` = 0

### Network `/RN_bld_001` (23 nodes, context Sop)


#### `/RN_bld_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = 100 ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 60 · `arc` = "closed" · `angle` = 0 360

#### `/RN_bld_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/RN_bld_001/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RN_bld_001/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 15 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0

#### `/RN_bld_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 15 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_bld_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/RN_bld_001/transform4` — `xform`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3618)]: `t` = 0 5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RN_bld_001/copy1` — `copyxform`
- inputs: 0 ← `transform4`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../../num_mid_floors")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 5 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/RN_bld_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "85,0,0 85,15,0 95,15,0 95,14,0 92.5,13,0 90,13,0 88.5,11.5,0 88,11.5,0 88,5,0 87,4,0 87,0,0 " · `close` = "on"

#### `/RN_bld_001/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 2-4 · `grouptype` = "points" · `t` = 4.981346130371094 0 0 · `s` = 1 1 1 · `p` = 93.75 14 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/RN_bld_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/RN_bld_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`-ch("inset")` · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_bld_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_bld_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_bld_001/transform3` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RN_bld_001/knife1` — `knife`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 100.5 7.5 -1 · `dir` = 0 0 1

#### `/RN_bld_001/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 100.5 7.5 1 · `dir` = 0 0 1

#### `/RN_bld_001/copy2` — `copyxform`
- inputs: 0 ← `knife2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 10 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 36 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/RN_bld_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 15 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_bld_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../transform1/ty")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/RN_bld_001/merge1` — `merge`
- inputs: 0 ← `polyextrude7`; 1 ← `copy1`

#### `/RN_bld_001/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `copy2`

#### `/RN_bld_001/OUT` — `null` [display, render]
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/RN_BLD_001` (23 nodes, context Sop)


#### `/RN_BLD_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = 100 ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 60 · `arc` = "closed" · `angle` = 0 360

#### `/RN_BLD_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/RN_BLD_001/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RN_BLD_001/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 15 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0

#### `/RN_BLD_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 15 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_BLD_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/RN_BLD_001/transform4` — `xform`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3618)]: `t` = 0 5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RN_BLD_001/copy1` — `copyxform`
- inputs: 0 ← `transform4`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../../num_mid_floors")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 5 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/RN_BLD_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "85,0,0 85,15,0 95,15,0 95,14,0 92.5,13,0 90,13,0 88.5,11.5,0 88,11.5,0 88,5,0 87,4,0 87,0,0 " · `close` = "on"

#### `/RN_BLD_001/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 2-4 · `grouptype` = "points" · `t` = 4.981346130371094 0 0 · `s` = 1 1 1 · `p` = 93.75 14 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/RN_BLD_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/RN_BLD_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`-ch("inset")` · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_BLD_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_BLD_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_BLD_001/transform3` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RN_BLD_001/knife1` — `knife`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 100.5 7.5 -1 · `dir` = 0 0 1

#### `/RN_BLD_001/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 100.5 7.5 1 · `dir` = 0 0 1

#### `/RN_BLD_001/copy2` — `copyxform`
- inputs: 0 ← `knife2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 10 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 36 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/RN_BLD_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 15 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RN_BLD_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../transform1/ty")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/RN_BLD_001/merge1` — `merge`
- inputs: 0 ← `polyextrude7`; 1 ← `copy1`

#### `/RN_BLD_001/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `copy2`

#### `/RN_BLD_001/OUT` — `null` [display, render]
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full

### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "Instanceid", pts[i], id, "set");

}
```

### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "Instanceid", pts[i], id, "set");

}
```

### `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "Instanceid", pts[i], id, "set");

}
```

### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "Instanceid", pts[i], id, "set");

}
```

### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "Instanceid", pts[i], id, "set");

}
```

### `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "Instanceid", pts[i], id, "set");

}
```
