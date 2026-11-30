# DowntownBuilding 3.6 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.DowntownBuilding.3.6.hda`
- extracted: `C:/abtmp/mx/DowntownBuilding_3.6/AB_8_8Sop_1DowntownBuilding_8_83.6`
- operator: `AB::DowntownBuilding::3.6` label "AB Downtown Buildings"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1425
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ABDowntownBuildings` "AB Downtown Buildings" label · default `AB Downtown Buildings`
- `AB_Downtown_Buildings` "AB Downtown Buildings" label · default `A tool for making typical downtown syle buildings.`
- `GeneralOptions` "General Options" label · default `General Options`
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal
- `ToolModeOn` "Tool Mode" toggle · default `0`
- `UVLayoutOn` "UV Layout" toggle · default `0`
- `LightmapsOn` "Lightmaps On" toggle · default `0`
- `UdimOn` "UDIM On" toggle · default `1` · hidewhen `{ UVLayoutOn != 1 }`
- `VisUV` "Vis UV" toggle · default `0`
- `UseColor` "Use Color" toggle · default `1`
- `Pack` "Pack" toggle · default `0`
- `GeneralBuildingOptions2` "General Building Options" label · default `General Building Options`
- `sepparm6` "Spacer" separator · default ``
- `GeneralBuildingOptions` "General Building Options" label · default `General Building Options` · invisible `yes`
- `BuildingStyle` "Building Style" ordinal · default `0` · menu: 0 `0` Classical, 1 `1` Modernsit
- `BuildingShape` "Building Shape" ordinal · default `0` · menu: 0 `0` Square, 1 `1` L, 2 `2` Arced Corner, 3 `3` U, 4 `4` Circular
- `BuildingWidth` "Building Width" integer · default `54` · range `1! 100` · hidewhen `{ BuildingShape == 4 }` · help: {
- `BuildingDepth` "Building Depth" integer · default `64` · range `1! 100` · hidewhen `{ BuildingShape == 4 }`
- `BuildingDiameter` "Building Diameter" integer · default `60` · range `1! 100` · hidewhen `{ BuildingShape != 4 }`
- `BldCornerSize` "Building Corner Size" float · default `3` · range `1 10`
- `BldCornerDepth` "Building Corner Depth" float · default `0.8` · range `0.0001! 1`
- `BaseModSize` "Base Module Size" integer · default `5` · range `1! 20`
- `GF_FloorHeight` "Ground Floor Height" integer · default `20` · range `1 10`
- `GF_LowerWallHeight` "GF Lower  Height" float · default `6` · range `0 10`
- `MidFloorHeight` "Mid Floor Height" integer · default `5` · range `1 10`
- `TopFloorHeight` "Top FLoor Height" integer · default `8` · range `1! 10`
- `TopHeight` "Top Height" integer · default `5` · range `0 10`
- `NumOfFloor` "Numner of Mid Floors" integer · default `6` · range `1 100`
- `sepparm7` "Spacer" separator · default ``
- `SolidBaysOn` "Solid Bays On" toggle · default `0` · help: This will create windows on every other module.
- `sepparm8` "Spacer" separator · default ``
- `GroundFloorOptions2` "Ground Floor Door Options" label · default `Ground Floor Door Options`
- `sepparm14` "Spacer" separator · default ``
- `DoorWallSide_GF` "Door Wall Sides" float · default `0.5` · range `0.0001! 4`
- `DoorHeight_GF` "Door Height" float · default `3` · range `0.0001 2`
- `InsetDoorDepth2` "Inset Door Depth" float · default `0.5` · range `0.01 2`
- `WinWallBaseHeight2` "Below Win Height" float · default `0.75` · range `0.0001 2`
- `handle_side` "Handle Position" ordinal · default `0` · menu: 0 `0` Right, 1 `1` Left
- `RS_HandleStyle` "Handle Style" ordinal · default `0` · menu: 0 `0` Knob, 1 `1` Lever, 2 `2` Knob Fancy, 3 `` Lever Antique
- `RS_DoorStyle` "Door Style" ordinal · default `0` · menu: 0 `0` Single Light, 1 `1` Multi Light, 2 `3` Paneled
- `InsetDoorDepth` "Inset Door Depth" float · default `0.1` · range `0.01 2`
- `sepparm15` "Spacer" separator · default ``
- `GroundFloorOptions` "Ground Floor Window Options" label · default `Ground Floor Window Options`
- `sepparm9` "Spacer" separator · default ``
- `WinWallBaseHeight` "Below Win Height" float · default `1` · range `0.0001 2`
- `AboveWindowHeight` "Above Win Height" float · default `1` · range `0.0001 2`
- `WinWallSides` "Win Wall Sides" float · default `1` · range `0.0001! 4`
- `CasingDepth` "Wall Opening Depth" float · default `0.3` · range `0.01 1`
- `RectangularWindowType` "Window Type" ordinal · default `3` · menu: 0 `0` Single, 1 `1` Split Vert, 2 `2` Split Horiz, 3 `3` 1 left 2 right, 4 `4` 2 Left 1 Right
- `AddExtWindowTrim2` "Add Exterior Trim" toggle · default `on`
- `CasingWidth` "Casing Width" float · default `0.02` · range `0.01! 0.05`
- `WinFrameWidthRect` "Frame Width" float · default `0.08` · range `0.0001 0.2`
- `SK_WinFrameDepthRect` "Frame Depth" float · default `0.1` · range `0.0001! 0.2`
- `sepparm10` "Spacer" separator · default ``
- `MEzFloorWindowOptions` "Mezz. Window Options" label · default `Mezz Window Options`
- `sepparm16` "Spacer" separator · default ``
- `RectangularWindowType4` "Window Type" ordinal · default `3` · menu: 0 `0` Single, 1 `1` Split Vert, 2 `2` Split Horiz, 3 `3` 1 left 2 right, 4 `4` 2 Left 1 Right
- `sepparm` "Spacer" separator · default ``
- `MidFloorWindowOptions` "Mid-Floor Window Options" label · default `Mid-Floor Window Options`
- `sepparm13` "Spacer" separator · default ``
- `RectangularWindowType2` "Window Type" ordinal · default `2` · menu: 0 `0` Single, 1 `1` Split Vert, 2 `2` Split Horiz, 3 `3` 1 left 2 right, 4 `4` 2 Left 1 Right
- `AddExtWindowTrim` "Add Exterior Trim" toggle · default `on`
- `win_wall_open_z` "Window Depth" float · default `0.5` · range `0.01 10`
- `WinWallBaseHeight3` "Below Win Height" float · default `1` · range `0.0001 2`
- `AboveWindowHeight2` "Above Win Height" float · default `1` · range `0.0001 2`
- `CasingDepth2` "Wall Opening Depth" float · default `0.3` · range `0.01 1`
- `CasingWidth2` "Casing Width" float · default `0.02` · range `0.01! 0.05`
- `WinFrameWidthRect2` "Frame Width" float · default `0.08` · range `0.0001 0.2`
- `SK_WinFrameDepthRect2` "Frame Depth" float · default `0.1` · range `0.0001! 0.2`
- `sepparm2` "Spacer" separator · default ``
- `TopFloorWindowOptions` "Top-Floor Window Options" label · default `Top-Floor Window Options`
- `sepparm12` "Spacer" separator · default ``
- `RectangularWindowType3` "Window Type" ordinal · default `2` · menu: 0 `0` Single, 1 `1` Split Vert, 2 `2` Split Horiz, 3 `3` 1 left 2 right, 4 `4` 2 Left 1 Right
- `AddExtWindowTrim3` "Add Exterior Trim" toggle · default `on`
- `win_wall_open_z2` "Window Depth" float · default `0.2` · range `0.01 10`
- `WinWallBaseHeight4` "Below Win Height" float · default `0.88` · range `0.0001 2`
- `AboveWindowHeight3` "Above Win Height" float · default `0.47` · range `0.0001 2`
- `CasingDepth3` "Wall Opening Depth" float · default `0.3` · range `0.01 1`
- `CasingWidth3` "Casing Width" float · default `0.02` · range `0.01! 0.05`
- `WinFrameWidthRect3` "Frame Width" float · default `0.08` · range `0.0001 0.2`
- `SK_WinFrameDepthRect3` "Frame Depth" float · default `0.1` · range `0.0001! 0.2`
- `sepparm3` "Spacer" separator · default ``
- `CornerDetailOptions` "Corner Detail Options" label · default `Corner Detail Options` · hidewhen `{ BuildingStyle != 0 }`
- `sepparm11` "Spacer" separator · default ``
- `CornerDivStyle` "Detail Style" ordinal · default `0` · hidewhen `{ BuildingStyle != 0 }` · menu: 0 `0` Horizontal, 1 `1` Vertical
- `rows` "Rows" integer · default `50` · range `1! 50` · hidewhen `{ CornerDivStyle != 0 }`
- `cols` "Columns" integer · default `10` · range `1! 50` · hidewhen `{ CornerDivStyle != 1 }`
- `sepparm4` "Spacer" separator · default ``
- `ColorOptions` "Color Options" label · default `Color Options`
- `sepparm5` "Spacer" separator · default ``
- `bld_mod_size` "Building Mod Size" integer · default `10` · range `1! 100` · invisible `yes`
- `WallColor` "Wall Color" color size 3 · default `0.2568 0.2784 0.3` · range `0 1`
- `RoofColor` "Roof Color" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `CasementColor` "Casement" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `FrameColor` "Frame" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `GlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1`
- `WindowTrimColor` "Window Trim" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `UnrealMaterialPaths` "Unreal Material Paths" label · default `Unreal Material Paths` · hidewhen `{ MaterialStyle!= == 1 }`
- `UE_MAT_Corners` "Corners" string · default `relative/path/to/shader/inside/Unreal/project`
- `UE_MAT_Emits` "Emits" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ MaterialStyle!= == 1 }`
- `UE_MAT_WindowGlass` "Window Glass" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ MaterialStyle!= == 1 }`
- `UE_MAT_DoorGlass` "Door Glass" string · default `relative/path/to/shader/inside/Unreal/project`
- `UE_MAT_Metal` "Metal" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ MaterialStyle!= == 1 }`
- `UE_MAT_Roof` "Roof" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ MaterialStyle!= == 1 }`
- `UE_MAT_Trim` "Trim" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ MaterialStyle!= == 1 }`
- `UE_MAT_Walls` "Walls" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ MaterialStyle!= == 1 }`

## Node type census

`delete` 132, `null` 93, `object_merge` 90, `color` 81, `merge` 78, `xform` 75, `groupcreate` 74, `output` 73, `subnet` 65, `switch` 63, `attribdelete` 59, `groupdelete` 46, `add` 40, `fuse::2.0` 37, `attribwrangle` 37, `block_begin` 35, `normal` 32, `attribcreate::2.0` 31, `block_end` 30, `polyextrude::2.0` 24, `resample` 22, `knife` 20, `attribpromote` 16, `copytopoints::2.0` 13, `reverse` 13, `uvunwrap` 12, `convert` 11, `AB::WindowsCreateCopies::2.0` 8, `clip::2.0` 8, `line` 8, `grid` 7, `uvlayout::3.0` 6, `connectivity` 6, `grouprange` 5, `partition` 5, `divide` 4, `blast` 4, `AB::GroupWalls::2.0` 4, `grouprename` 4, `AB::WindowGenerator::3.1` 4, `copyxform` 4, `join` 4, `sweep::2.0` 3, `AB::FancyCurves::2.0` 3, `polyfill` 2, `xformbyattrib` 2, `clean` 2, `facet` 2, `uvflatten::3.0` 2, `uvtransform::2.0` 2, `ends` 2, `sphere` 2, `circle` 2, `mirror` 2, `subdivide` 1, `measure::2.0` 1, `grouppromote` 1, `groupexpression` 1, `bound` 1, `AB::DoorsCreateCopies::1.2` 1, `primitive` 1, `AB::BuildingLightGenerator::2.1` 1, `sort` 1, `texture` 1, `attribcopy` 1, `uvquickshade` 1, `material` 1, `polybevel::3.0` 1, `pack` 1

## Nested HDA types used

- `AB::WindowsCreateCopies::2.0` ×8
- `AB::GroupWalls::2.0` ×4
- `AB::WindowGenerator::3.1` ×4
- `AB::FancyCurves::2.0` ×3
- `AB::DoorsCreateCopies::1.2` ×1
- `AB::BuildingLightGenerator::2.1` ×1

## Networks

### Network `/ (asset root)` (28 nodes, context Sop)

- network boxes: `__netbox1`

#### `/Classical` — `subnet`

#### `/SimpleModern` — `subnet`

#### `/uwitch1` — `switch`
- inputs: 0 ← `Classical`; 1 ← `SimpleModern`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/switch3` — `switch`
- inputs: 0 ← `Classical`; 1 ← `SimpleModern`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BuildingStyle")`

#### `/switch_TOOL_MODE` — `switch`
- inputs: 0 ← `switch3`; 1 ← `uwitch1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ToolModeOn")`

#### `/BlastRemoveWindows` — `blast`
- inputs: 0 ← `switch_TOOL_MODE`
- parms [defaults: consensus(n=1024)]: `group` = @name=WindowGlass · `negate` = "off" · `removegrp` = "off"

#### `/pack1` — `pack`
- inputs: 0 ← `BlastRemoveWindows`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/WindowPaneProto` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/ReverseProtoPane` — `reverse`
- inputs: 0 ← `WindowPaneProto`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProtoPaneAttribs` — `attribwrangle`
- inputs: 0 ← `ReverseProtoPane`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProtoPaneName` — `attribwrangle`
- inputs: 0 ← `ProtoPaneAttribs`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/BlastKeepWindows` — `blast`
- inputs: 0 ← `switch_TOOL_MODE`
- parms [defaults: consensus(n=1024)]: `group` = @name=WindowGlass · `negate` = "on" · `removegrp` = "off"

#### `/CreateWindowPoints` — `attribwrangle`
- inputs: 0 ← `BlastKeepWindows`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CopyWindowInstances` — `copytopoints::2.0`
- inputs: 0 ← `ProtoPaneName`; 1 ← `CreateWindowPoints`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name · `pack` = "on" · `applymethod2` = "copy" · `applyattribs2` = "" · `applymethod3` = "copy" · `applyattribs3` = ""

#### `/PromoteInstanceAttribs` — `attribwrangle` [display, render]
- inputs: 0 ← `CopyWindowInstances`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/MergePacked` — `merge`
- inputs: 0 ← `pack1`; 1 ← `PromoteInstanceAttribs`

#### `/switch_Pack` — `switch`
- inputs: 0 ← `switch_TOOL_MODE`; 1 ← `MergePacked`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../Pack")`

#### `/output0` — `output`
- inputs: 0 ← `switch_Pack`
- parms: `outputidx` = 0

#### `/switch5` — `switch`
- inputs: 0 ← `Classical` (out 1); 1 ← `SimpleModern`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BuildingStyle")`

#### `/uwitch2` — `switch`
- inputs: 0 ← `Classical`; 1 ← `SimpleModern`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/switch_TOOL_MODE1` — `switch`
- inputs: 0 ← `switch5`; 1 ← `uwitch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ToolModeOn")`

#### `/output1` — `output`
- inputs: 0 ← `switch_TOOL_MODE1`
- parms: `outputidx` = 1

#### `/CreateBldBase` — `subnet`

#### `/BaseFromCurve` — `subnet`
- inputs: 0 ← `(0)`

#### `/INPUT_1` — `null`
- inputs: 0 ← `BaseFromCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/INPUT_2` — `null`
- inputs: 0 ← `CreateBldBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch4` — `switch`
- inputs: 0 ← `INPUT_1`; 1 ← `INPUT_2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1") == 0`

#### `/BuildingBaseOut` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical` (28 nodes, context Sop)

- dots: __dot1 ← material1 0 1

#### `/Classical/ProcessRoofs` — `subnet`

#### `/Classical/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallsOut

#### `/Classical/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofOut

#### `/Classical/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/Classical/attdel_USE_COLOR` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `vtxdel` = Cd

#### `/Classical/switch_ColorOff` — `switch`
- inputs: 0 ← `attdel_USE_COLOR`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UseColor")`

#### `/Classical/UE_MAT_Metal` — `attribcreate::2.0`
- inputs: 0 ← `switch_ColorOff`
- parms [defaults: consensus(n=1005)]: `group` = "@name=Backplate @name=LightBase @name=LightMetal @name=PullBar" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_Metal")`

#### `/Classical/UE_MAT_Walls` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Metal`
- parms [defaults: consensus(n=1005)]: `group` = @name=Walls · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_Walls")`

#### `/Classical/UE_MAT_Trim` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Walls`
- parms [defaults: consensus(n=1005)]: `group` = "@name=BuildingTrim @name=TF_Cornice @name=WindowTrim @name=WindowFrame @name=WinCasement" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_Trim")`

#### `/Classical/UE_MAT_WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Trim`
- parms [defaults: consensus(n=1005)]: `group` = @name=WindowGlass · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_WindowGlass")`

#### `/Classical/UE_MAT_DoorGlass` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_WindowGlass`
- parms [defaults: consensus(n=1005)]: `group` = @name=DoorGlass · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_DoorGlass")`

#### `/Classical/UE_MAT_Emits` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_DoorGlass`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_Emits")`

#### `/Classical/UE_MAT_Roof` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Emits`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoofParapet @name=RoofPlane" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_Roof")`

#### `/Classical/UE_MAT_Corners` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Roof`
- parms [defaults: consensus(n=1005)]: `group` = @name=Corners · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../UE_MAT_Corners")`

#### `/Classical/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `UE_MAT_Corners`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/PackWindowData` — `attribwrangle`
- inputs: 0 ← `attribwrangle6`
- comment: Packs M_Window per-window state into PerInstanceCustomData[0]
- parms: `group` = @name=WindowGlass · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `lit_fraction`

#### `/Classical/PackAbandonedWindow` — `attribwrangle`
- inputs: 0 ← `attribwrangle6`
- comment: Simple per-instance pack for M_Windows_Abandoned.
- parms: `group` = @name=WindowGlass · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `dusty_fraction`, `boarded_fraction`, `bricked_fraction`, `lit_fraction`

#### `/Classical/switch_UE_MaterialTarget` — `switch`
- inputs: 0 ← `PackWindowData`; 1 ← `PackAbandonedWindow`
- comment: 0 = M_Window_01_MAT   (PackWindowData, single packed float)
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/CreateWallUV2` — `attribwrangle` [display, render]
- inputs: 0 ← `switch_UE_MaterialTarget`
- comment: UV1 (uv2) block-grid coords for M_Bldg_Block
- parms: `group` = @name=Walls · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `block_width`, `block_height`

#### `/Classical/switch_UE_AttributesMaster` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `CreateWallUV2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/Classical/OUT1` — `output`
- inputs: 0 ← `switch_UE_AttributesMaster`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls` — `subnet`

#### `/Classical/RoofOut` — `null`
- inputs: 0 ← `ProcessRoofs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/WallsOut` — `null`
- inputs: 0 ← `ProcessWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/RoofPtsOut` — `null`
- inputs: 0 ← `ProcessRoofs` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofPtsOut

#### `/Classical/OUT2` — `output`
- inputs: 0 ← `object_merge3`
- parms: `outputidx` = 1

#### `/Classical/material1` — `material`
- inputs: 0 ← `switch_ColorOff`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

### Network `/Classical/ProcessRoofs` (96 nodes, context Sop)

- dots: __dot1 ← groupdelete1 0 1; __dot4 ← object_merge1 0 1
- network boxes: `__netbox1`

#### `/Classical/ProcessRoofs/RoofIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofOut

#### `/Classical/ProcessRoofs/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `RoofIn2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classical/ProcessRoofs/attribpromote2` — `attribpromote`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/Classical/ProcessRoofs/groupdelete8` — `groupdelete`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessRoofs/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofPlane

#### `/Classical/ProcessRoofs/color2` — `color`
- inputs: 0 ← `attribcreate5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../RoofColorr")` ƒ`ch("../../../RoofColorg")` ƒ`ch("../../../RoofColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessRoofs/RoofParapit` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofParapetOut

#### `/Classical/ProcessRoofs/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `RoofParapit`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classical/ProcessRoofs/attribpromote3` — `attribpromote`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/Classical/ProcessRoofs/groupdelete9` — `groupdelete`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessRoofs/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofParapet

#### `/Classical/ProcessRoofs/color3` — `color`
- inputs: 0 ← `attribcreate6`
- parms: `class` = 3 · `color` = ƒ`ch("../../../RoofColorr")` ƒ`ch("../../../RoofColorg")` ƒ`ch("../../../RoofColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessRoofs/merge2` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/Classical/ProcessRoofs/attribdelete5` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "* ^P" · `vtxdel` = uv1 · `primdel` = "shop_materialpath path" · `dtldel` = "coverage numnonpacked"

#### `/Classical/ProcessRoofs/normal3` — `normal`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessRoofs/output0` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

#### `/Classical/ProcessRoofs/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/Classical/ProcessRoofs/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessRoofs/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/Classical/ProcessRoofs/delete3` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/group1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Classical/ProcessRoofs/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/delete19` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = RF_roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/switch_MASTER_INPUT` — `switch`
- inputs: 0 ← `delete19`; 1 ← `delete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../switch4/input")`

#### `/Classical/ProcessRoofs/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch_MASTER_INPUT`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = RF_PararpetTop

#### `/Classical/ProcessRoofs/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = RF_ParapetSide

#### `/Classical/ProcessRoofs/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_0_0 color_255_255_0 extrudeFront1"

#### `/Classical/ProcessRoofs/delete8` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = "RF_ParapetSide RF_PararpetTop" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/delete9` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "RF_ParapetSide RF_PararpetTop" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = RF_roof

#### `/Classical/ProcessRoofs/RF_Roof` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessRoofs/RoofIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofOut

#### `/Classical/ProcessRoofs/transform1` — `xform`
- inputs: 0 ← `RoofIn1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Classical/ProcessRoofs/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessRoofs/divide1` — `divide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 3 5 ƒ`ch("sizex")` · `removesh` = "off"

#### `/Classical/ProcessRoofs/clean1` — `clean`
- inputs: 0 ← `divide1`
- parms: `fusepts` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/Classical/ProcessRoofs/group9` — `groupcreate`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=2338)]: `groupname` = border · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `unshared` = "on"

#### `/Classical/ProcessRoofs/grouppromote3` — `grouppromote`
- inputs: 0 ← `group9`
- parms [defaults: consensus(n=4)]: `promotions` = 1 · `enable1` = "on" · `fromtype1` = "auto" · `totype1` = "prims" · `group1` = border · `newname1` = "" · `preserve1` = "off" · `onlyboundary1` = "off" · `includeunshared1` = "on" · `includecurveunshared1` = "on" · `useconnectivityattrib1` = "off" · `connectivityattrib1` = uv · `tol1` = 0 · `primsbyattribbndpts1` = "off" · `onlyfull1` = "off" · `onlyprimsedge1` = "off" · `removedegen1` = "off" · `toattrib1` = "off"

#### `/Classical/ProcessRoofs/blast48` — `blast`
- inputs: 0 ← `grouppromote3`
- parms [defaults: consensus(n=1024)]: `group` = border · `grouptype` = "guess" · `negate` = "off"

#### `/Classical/ProcessRoofs/divide2` — `divide`
- inputs: 0 ← `blast48`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `fixsharededges` = "off" · `removesh` = "on"

#### `/Classical/ProcessRoofs/facet2` — `facet`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/Classical/ProcessRoofs/divide_DefineLargeSize` — `divide`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/Classical/ProcessRoofs/Ngons` — `groupexpression`
- inputs: 0 ← `divide_DefineLargeSize`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = @numvtx>4 · `mergeop1` = "replace"

#### `/Classical/ProcessRoofs/delete20` — `delete`
- inputs: 0 ← `Ngons`
- parms [defaults: consensus(n=3347)]: `group` = Ngons · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessRoofs/foreach_begin1` — `block_begin`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessRoofs/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.1 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/Classical/ProcessRoofs/foreach_end1` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessRoofs/RoofForProcessingIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofForProcessingOut

#### `/Classical/ProcessRoofs/delete4` — `delete`
- inputs: 0 ← `RoofForProcessingIn`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `delete4`

#### `/Classical/ProcessRoofs/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = SubDiv · `type1` = "int" · `value1v` = ƒ`int(rand($PT)*3)` 0 0 0 · `string1` = ""

#### `/Classical/ProcessRoofs/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Classical/ProcessRoofs/subdivide1` — `subdivide`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = ƒ`prim("../foreach_begin3", 0, "SubDiv", 0)` · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/Classical/ProcessRoofs/foreach_end4` — `block_end`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Classical/ProcessRoofs/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessRoofs/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_begin2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/Classical/ProcessRoofs/foreach_end2` — `block_end`
- inputs: 0 ← `magic1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Classical/ProcessRoofs/attribpromote1` — `attribpromote`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/Classical/ProcessRoofs/normal1` — `normal`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Classical/ProcessRoofs/RoofOut` — `null` [display, render]
- inputs: 0 ← `RF_Roof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessRoofs/RoofParapetOut` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessRoofs/foreach_begin4` — `block_begin`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Classical/ProcessRoofs/IN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessRoofs/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Width · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN1", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/Classical/ProcessRoofs/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Depth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN1", D_ZSIZE)` 0 0 0 · `string1` = ""

#### `/Classical/ProcessRoofs/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Classical/ProcessRoofs/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Classical/ProcessRoofs/measure1` — `measure::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/Classical/ProcessRoofs/foreach_end6` — `block_end`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Classical/ProcessRoofs/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end6`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `small_min` = 1 · `small_max` = 9 · `med_min` = 9 · `med_max` = 39 · `large_min` = 40
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `small_min`, `small_max`, `med_min`, `med_max`, `large_min`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/Classical/ProcessRoofs/blast49` — `blast`
- inputs: 0 ← `grouppromote3`
- parms [defaults: consensus(n=1024)]: `group` = border · `grouptype` = "guess" · `negate` = "on"

#### `/Classical/ProcessRoofs/delete23` — `delete`
- inputs: 0 ← `Ngons`
- parms [defaults: consensus(n=3347)]: `group` = Ngons · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/delete5` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/merge4` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete23`; 2 ← `blast49`

#### `/Classical/ProcessRoofs/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `deleteallcolorattribs` = "on" · `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessRoofs/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `color1`

#### `/Classical/ProcessRoofs/RoofForProcessingOut` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessRoofs/RoofRemainsOut` — `null`
- inputs: 0 ← `transformbyattrib2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessRoofs/delete26` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=large · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/foreach_begin8` — `block_begin`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end12

#### `/Classical/ProcessRoofs/transform9` — `xform`
- inputs: 0 ← `foreach_begin8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Classical/ProcessRoofs/fuse8` — `fuse::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Classical/ProcessRoofs/foreach_end12` — `block_end`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin8 · `templatepath` = ../foreach_begin8

#### `/Classical/ProcessRoofs/delete24` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=small · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/delete25` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=medium · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessRoofs/foreach_begin9` — `block_begin`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end13

#### `/Classical/ProcessRoofs/transform10` — `xform`
- inputs: 0 ← `foreach_begin9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Classical/ProcessRoofs/fuse9` — `fuse::2.0`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Classical/ProcessRoofs/foreach_end13` — `block_end`
- inputs: 0 ← `fuse9`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin9 · `templatepath` = ../foreach_begin9

#### `/Classical/ProcessRoofs/foreach_begin10` — `block_begin`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end14

#### `/Classical/ProcessRoofs/transform11` — `xform`
- inputs: 0 ← `foreach_begin10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Classical/ProcessRoofs/fuse10` — `fuse::2.0`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Classical/ProcessRoofs/foreach_end14` — `block_end`
- inputs: 0 ← `fuse10`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin10 · `templatepath` = ../foreach_begin10

#### `/Classical/ProcessRoofs/merge5` — `merge`
- inputs: 0 ← `foreach_end14`; 1 ← `foreach_end13`; 2 ← `foreach_end12`

#### `/Classical/ProcessRoofs/output1` — `output`
- inputs: 0 ← `merge5`
- parms: `outputidx` = 1

### Network `/Classical/ProcessWalls` (14 nodes, context Sop)

- dots: __dot1 ← attribcopy1 0 1

#### `/Classical/ProcessWalls/ProcessCorners` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls` — `subnet`

#### `/Classical/ProcessWalls/merge3` — `merge`
- inputs: 0 ← `ProcessCorners`; 1 ← `ProcessWalls`

#### `/Classical/ProcessWalls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Classical/ProcessWalls/switch_UV_Layout` — `switch`
- inputs: 0 ← `merge3`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Classical/ProcessWalls/switch_LightmapUVs` — `switch`
- inputs: 0 ← `switch_UV_Layout`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../LightmapsOn")`

#### `/Classical/ProcessWalls/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch_LightmapUVs`
- parms: `g0` = 0

#### `/Classical/ProcessWalls/switch_VisualizeUVs` — `switch`
- inputs: 0 ← `switch_LightmapUVs`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../VisUV")`

#### `/Classical/ProcessWalls/uvtexture1` — `texture`
- inputs: 0 ← `switch_VisualizeUVs`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Classical/ProcessWalls/switch_HeightBasedUVs` — `switch`
- inputs: 0 ← `switch_VisualizeUVs`; 1 ← `uvtexture1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Classical/ProcessWalls/output0` — `output` [display, render]
- inputs: 0 ← `switch_HeightBasedUVs`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/Classical/ProcessWalls/BuildingBaseIn` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

### Network `/Classical/ProcessWalls/ProcessCorners` (104 nodes, context Sop)

- dots: __dot1 ← switch1 0 1; __dot2 ← group1 0 1

#### `/Classical/ProcessWalls/ProcessCorners/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseIn

#### `/Classical/ProcessWalls/ProcessCorners/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = BldCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CornerFacesOut

#### `/Classical/ProcessWalls/ProcessCorners/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ExtrudedCornerSidesOut

#### `/Classical/ProcessWalls/ProcessCorners/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `object_merge3`

#### `/Classical/ProcessWalls/ProcessCorners/delete12` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/merge3` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `delete12`

#### `/Classical/ProcessWalls/ProcessCorners/fuse13` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/connectivity5` — `connectivity`
- inputs: 0 ← `fuse13`

#### `/Classical/ProcessWalls/ProcessCorners/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/Classical/ProcessWalls/ProcessCorners/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/Classical/ProcessWalls/ProcessCorners/foreach_end5` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity5/attribname")` · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete7` — `attribdelete`
- inputs: 0 ← `foreach_end5`
- parms: `primdel` = class

#### `/Classical/ProcessWalls/ProcessCorners/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN1", D_ZSIZE)` ƒ`bbox("../IN1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = ƒ`ch("../../../../rows")` · `cols` = 2

#### `/Classical/ProcessWalls/ProcessCorners/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN1", D_ZSIZE)` ƒ`bbox("../IN1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = ƒ`ch("../../../../cols")`

#### `/Classical/ProcessWalls/ProcessCorners/switch4` — `switch`
- inputs: 0 ← `grid1`; 1 ← `grid3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../CornerDivStyle")`

#### `/Classical/ProcessWalls/ProcessCorners/CornerDetails1` — `grouprange`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/Classical/ProcessWalls/ProcessCorners/CornerFacesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CornerFacesOut

#### `/Classical/ProcessWalls/ProcessCorners/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `CornerFacesIn`

#### `/Classical/ProcessWalls/ProcessCorners/delete2` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/fuse5` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/fuse7` — `fuse::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/connectivity1` — `connectivity`
- inputs: 0 ← `fuse7`

#### `/Classical/ProcessWalls/ProcessCorners/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessCorners/IN1` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/normal1` — `normal`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/fuse8` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete3` — `attribdelete`
- inputs: 0 ← `fuse8`
- parms: `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessCorners/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessCorners/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `CornerDetails1`; 1 ← `groupdelete3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Classical/ProcessWalls/ProcessCorners/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessWalls/ProcessCorners/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN2", D_XSIZE)` ƒ`bbox("../IN2", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = ƒ`ch("../grid1/rows")` · `cols` = 2

#### `/Classical/ProcessWalls/ProcessCorners/grid4` — `grid`
- comment: Referenced from grid3
- parms [defaults: consensus(n=220)]: `type` = ƒ`ch("../grid3/type")` · `surftype` = ƒ`ch("../grid3/surftype")` · `orient` = ƒ`ch("../grid3/orient")` · `size` = ƒ`ch("../grid3/sizex")` ƒ`ch("../grid3/sizey")` · `t` = ƒ`ch("../grid3/tx")` ƒ`ch("../grid3/ty")` ƒ`ch("../grid3/tz")` · `r` = ƒ`ch("../grid3/rx")` ƒ`ch("../grid3/ry")` ƒ`ch("../grid3/rz")` · `rows` = ƒ`ch("../grid3/rows")` · `cols` = ƒ`ch("../grid3/cols")` · `orderu` = ƒ`ch("../grid3/orderu")` · `orderv` = ƒ`ch("../grid3/orderv")` · `interpu` = ƒ`ch("../grid3/interpu")` · `interpv` = ƒ`ch("../grid3/interpv")`

#### `/Classical/ProcessWalls/ProcessCorners/switch5` — `switch`
- inputs: 0 ← `grid2`; 1 ← `grid4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch4/input")`

#### `/Classical/ProcessWalls/ProcessCorners/CornerDetails2` — `grouprange`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/Classical/ProcessWalls/ProcessCorners/delete3` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/fuse6` — `fuse::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/connectivity2` — `connectivity`
- inputs: 0 ← `fuse6`

#### `/Classical/ProcessWalls/ProcessCorners/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessCorners/IN2` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/normal2` — `normal`
- inputs: 0 ← `IN2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/fuse9` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete4` — `attribdelete`
- inputs: 0 ← `fuse9`
- parms: `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessCorners/groupdelete6` — `groupdelete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessCorners/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `CornerDetails2`; 1 ← `groupdelete6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Classical/ProcessWalls/ProcessCorners/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Classical/ProcessWalls/ProcessCorners/merge2` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end2`

#### `/Classical/ProcessWalls/ProcessCorners/delete9` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = "CornerDetails1 CornerDetails2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/fuse12` — `fuse::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/connectivity4` — `connectivity`
- inputs: 0 ← `fuse12`

#### `/Classical/ProcessWalls/ProcessCorners/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/Classical/ProcessWalls/ProcessCorners/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.06 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0.14 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Classical/ProcessWalls/ProcessCorners/foreach_end4` — `block_end`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Classical/ProcessWalls/ProcessCorners/delete8` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = "CornerDetails1 CornerDetails2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/fuse11` — `fuse::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/connectivity3` — `connectivity`
- inputs: 0 ← `fuse11`

#### `/Classical/ProcessWalls/ProcessCorners/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Classical/ProcessWalls/ProcessCorners/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.06 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0.14 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Classical/ProcessWalls/ProcessCorners/foreach_end3` — `block_end`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Classical/ProcessWalls/ProcessCorners/merge5` — `merge`
- inputs: 0 ← `foreach_end4`; 1 ← `foreach_end3`

#### `/Classical/ProcessWalls/ProcessCorners/normal3` — `normal`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete6` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `primdel` = class · `dtldel` = "coverage numnonpacked"

#### `/Classical/ProcessWalls/ProcessCorners/ExtrudedCornerSidesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ExtrudedCornerSidesOut

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete5` — `attribdelete`
- inputs: 0 ← `ExtrudedCornerSidesIn`
- parms: `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessCorners/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classical/ProcessWalls/ProcessCorners/merge6` — `merge`
- inputs: 0 ← `attribdelete6`; 1 ← `uvunwrap2`

#### `/Classical/ProcessWalls/ProcessCorners/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Classical/ProcessWalls/ProcessCorners/switch_MASTER_INPUT` — `switch`
- inputs: 0 ← `attribdelete7`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../switch4/input")`

#### `/Classical/ProcessWalls/ProcessCorners/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch_MASTER_INPUT`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `primdel` = Cd · `dtldel` = "coverage numnonpacked"

#### `/Classical/ProcessWalls/ProcessCorners/color1` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../WallColorr")` ƒ`ch("../../../../WallColorg")` ƒ`ch("../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessCorners/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Corners

#### `/Classical/ProcessWalls/ProcessCorners/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessCorners/group2` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Classical/ProcessWalls/ProcessCorners/delete4` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/group1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Classical/ProcessWalls/ProcessCorners/knife1` — `knife`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../GF_LowerWallHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessCorners/knife7` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0.64 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessCorners/knife6` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0.64 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessCorners/fuse1` — `fuse::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/fuse3` — `fuse::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/groupdelete5` — `groupdelete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessCorners/GF_Base` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessCorners/knife5` — `knife`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../GF_LowerWallHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessCorners/knife4` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/knife1/originy")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessCorners/merge1` — `merge`
- inputs: 0 ← `knife7`; 1 ← `GF_Base`; 2 ← `knife4`

#### `/Classical/ProcessWalls/ProcessCorners/fuse4` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/clean1` — `clean`
- inputs: 0 ← `fuse4`
- parms: `fusepts` = "on" · `make_manifold` = "on"

#### `/Classical/ProcessWalls/ProcessCorners/attribdelete8` — `attribdelete`
- inputs: 0 ← `clean1`
- parms: `ptdel` = "orient up"

#### `/Classical/ProcessWalls/ProcessCorners/OUT_CORNERS` — `null`
- inputs: 0 ← `attribdelete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `OUT_CORNERS`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../BldCornerDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/switch1` — `switch`
- inputs: 0 ← `OUT_CORNERS`; 1 ← `polyextrude2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessCorners/delete10` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/switch3` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `delete10`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessCorners/delete11` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessCorners/ExtrudedCornerSidesOut` — `null`
- inputs: 0 ← `delete11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessCorners/CornerFacesOut` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls` (34 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseIn

#### `/Classical/ProcessWalls/ProcessWalls/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "BldBase BldCorners RF_roof" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/merge3` — `merge`
- inputs: 0 ← `GF_walls`; 1 ← `MF_walls`; 2 ← `TF_top`

#### `/Classical/ProcessWalls/ProcessWalls/delete1` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WindowWalls @name=GF_SolidWallTop @name=GF_SolidWallMid @name=GF_SolidWallBase @name=BuildingTop @name=MZ_Walls" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/delete5` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=GF_Cornice @name=MF_Trim" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/BuildingTrim` — `attribcreate::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=GF_Cornice @name=MF_Trim" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/delete9` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame @name=WindowSill @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01 @name=DoorFrame @name=DoorFrameMetal @name=Backplate @name=DoorGlass @name=LightBase @name=LightEmit @name=LightMetal @name=PullBar @name=TF_Cornice" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete9`
- parms: `group` = @name=WindowGlass · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/delete7` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame @name=WindowSill @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01 @name=DoorFrame @name=DoorFrameMetal @name=Backplate @name=DoorGlass @name=LightBase @name=LightEmit @name=LightMetal @name=PullBar @name=TF_Cornice" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/delete6` — `delete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3347)]: `group` = @name=DoorGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete6`
- parms: `group` = @name=WindowGlass · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/delete10` — `delete` [display, render]
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3347)]: `group` = @name=DoorGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/merge2` — `merge`
- inputs: 0 ← `BuildingTrim`; 1 ← `attribwrangle1`; 2 ← `attribwrangle2`; 3 ← `delete10`

#### `/Classical/ProcessWalls/ProcessWalls/delete3` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WindowWalls @name=GF_SolidWallTop @name=GF_SolidWallMid @name=GF_SolidWallBase @name=BuildingTop @name=MZ_Walls" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `layout` = "strip" · `spacing` = 0.01

#### `/Classical/ProcessWalls/ProcessWalls/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/Classical/ProcessWalls/ProcessWalls/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv2 · `spacing` = 0

#### `/Classical/ProcessWalls/ProcessWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvunwrap2`
- parms: `primdel` = class

#### `/Classical/ProcessWalls/ProcessWalls/Walls` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `Walls`

#### `/Classical/ProcessWalls/ProcessWalls/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/facet2` — `facet`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/grouprange1` — `grouprange`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/Classical/ProcessWalls/ProcessWalls/switch_SolidBaysOn` — `switch`
- inputs: 0 ← `facet2`; 1 ← `grouprange1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/normal1` — `normal`
- inputs: 0 ← `switch_SolidBaysOn`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/WallsOut` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/WindowTrim` — `attribcreate::2.0`
- parms [defaults: consensus(n=1005)]: `group` = "@name=WinCasement @name=WindowFrame @name=WindowSill @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/switch_UV_Style` — `switch`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls` (20 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = GF_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/merge1` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/merge3` — `merge`
- inputs: 0 ← `merge1`; 1 ← `SolidBays`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/switch_SolidBays` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/null1` — `null`
- inputs: 0 ← `switch_SolidBays`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/transform1` — `xform`
- inputs: 0 ← `CreateCornice`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(bbox("../CreateCornice", D_YSIZE)* 0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/merge4` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/switch_AddCornice` — `switch`
- inputs: 0 ← `null1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/output0` — `output` [display, render]
- inputs: 0 ← `switch_AddCornice`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/color4` — `color`
- inputs: 0 ← `delete1`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWallsOut` — `null`
- inputs: 0 ← `LowerWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWallsOut` — `null`
- inputs: 0 ← `UpperWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/IN` — `null`
- inputs: 0 ← `color4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays` (10 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LowerWalls/SolidBayOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UpperWalls/SolidBayOut2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/merge4` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/color5` — `color`
- inputs: 0 ← `merge4`
- parms: `class` = 1 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/GF_SolidBays` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/attribdelete1` — `attribdelete`
- inputs: 0 ← `GF_SolidBays`
- parms: `ptdel` = N

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `color` = ƒ`ch("../../../../../../WallColorr")` ƒ`ch("../../../../../../WallColorg")` ƒ`ch("../../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GF_SolidBays

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice` (26 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../../CreateBldBase/BuildingTrimLineOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge2`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform1` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../UpperWallsOut", D_YMIN)` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../../BaseFromCurve/BuildingTrimLineOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge3`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform4` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../UpperWallsOut", D_YMIN)` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/switch1` — `switch`
- inputs: 0 ← `fuse2`; 1 ← `fuse1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../switch4/input")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/FancyCurves2` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `CurveStyle` = "3" · `planeSet` = "2" · `sepparm` =  · `sepparm2` =  · `LowerFaceDepth` = ƒ`ch("../../../../../../BldCornerDepth")+.1` · `LowerFaceHeight` = 0.1 · `MiddleFaceDepth` = 0.1 · `MiddleFaceHeight` = 0.1 · `LargeUnderside` = 0.2 · `LargeUndersideReturn` = 0.1 · `MainCurveHeight` = 0.6 · `MainCurveDepth` = 0.2 · `MainCurveAjust1` = 0.1 · `TopEdgeDepth` = 0.1 · `TopEdgeHeight` = 0.1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform5` — `xform`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 -1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform3` — `xform`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/switch2` — `switch`
- inputs: 0 ← `transform5`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform6` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.4

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/sweep1` — `sweep::2.0`
- inputs: 0 ← `switch1`; 1 ← `transform6`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/CorniceIn` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform2` — `xform`
- inputs: 0 ← `CorniceIn`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/GF_Cornice` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/reverse1` — `reverse`
- inputs: 0 ← `GF_Cornice`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/convert1` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/normal1` — `normal`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = 0.2 0.2 0.2 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GF_Cornice

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls` (26 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls` — `subnet` [display, render]

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/merge2` — `merge`
- inputs: 0 ← `CreateWindowWalls`; 1 ← `CreateDoorWalls`; 2 ← `CreateSolidWall`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBays` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBayOut` — `null`
- inputs: 0 ← `SolidBays`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorWallAttachPts

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/merge3` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/WindowWallsOut` — `null`
- inputs: 0 ← `ProcessWindowWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/DoorWallsOut` — `null`
- inputs: 0 ← `ProcessDoorWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessSolidWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidWallsOut` — `null`
- inputs: 0 ← `ProcessSolidWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWallsOut` — `null`
- inputs: 0 ← `GroupedWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/DoorWallAttachPts` — `null`
- inputs: 0 ← `ProcessDoorWallAttachPts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/LowerWallsOut` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SeparateWalls` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/LowerWallPlanesIn` — `null`
- inputs: 0 ← `SeparateWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls` (31 nodes, context Sop)

- dots: __dot1 ← switchUVLayotOn 0 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/color1` — `color`
- inputs: 0 ← `object_merge1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/color2` — `color`
- inputs: 0 ← `delete1`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../../../../WallColorr")` ƒ`ch("../../../../../../../WallColorg")` ƒ`ch("../../../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/knife1` — `clip::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = 0 ƒ`ch("../../CreateDoorWalls/DoorsCreateCopies1/DoorHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribdelete4` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "height width SeqID id"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_Windows", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_Windows", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../../../../../../../CasingDepth")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../../../../CasingWidth")` · `WinFrameWidthRect` = ƒ`ch("../../../../../../../WinFrameWidthRect")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../../../../SK_WinFrameDepthRect")` · `sepparm3` =  · `AddExtWindowTrim` = "off" · `sepparm2` =  · `RectangularWindowType` = ƒ`ch("../../../../../../../RectangularWindowType")` · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../../../../CasementColorr")` ƒ`ch("../../../../../../../CasementColorg")` ƒ`ch("../../../../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../../../../FrameColorr")` ƒ`ch("../../../../../../../FrameColorg")` ƒ`ch("../../../../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../../../../GlassColorr")` ƒ`ch("../../../../../../../GlassColorg")` ƒ`ch("../../../../../../../GlassColorb")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/transform2` — `xform`
- inputs: 0 ← `WindowGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `color1`
- parms: `WinWallSides` = ƒ`ch("../../../../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../../../../AboveWindowHeight")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `WindowsCreateCopies1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/switchUVLayotOn` — `switch`
- inputs: 0 ← `WindowsCreateCopies1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../../UVLayoutOn")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints` — `subnet`
- inputs: 0 ← `switchUVLayotOn`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/WindowPointsIn` — `null`
- inputs: 0 ← `PrepWindowPoints`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/foreach_Windows` — `block_begin`
- inputs: 0 ← `WindowPointsIn`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_Windows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/foreach_Windows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_Windows_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_Windows · `templatepath` = ../foreach_Windows

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/delete2` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/delete3` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 10 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/merge2` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle4`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/switch1` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribdelete3` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `ptdel` = "height width SeqID id"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/merge1` — `merge` [display, render]
- inputs: 0 ← `attribdelete4`; 1 ← `attribpromote1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle3` — `attribwrangle`
- parms: `group` = "@name=WinCasement @name=WindowFrame" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 4 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints` (7 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/normal1` — `normal`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/CreateRandomID` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/CreateSequentialID` — `attribwrangle`
- inputs: 0 ← `CreateRandomID`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/output0` — `output` [display, render]
- inputs: 0 ← `CreateSequentialID`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls` (19 nodes, context Sop)

- dots: __dot1 ← delete4 0 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DoorWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/delete3` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/DoorsCreateCopies1` — `AB::DoorsCreateCopies::1.2` [display, render]
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete3`
- parms: `InsetDoorDepth` = ƒ`ch("../../../../../../../InsetDoorDepth2")` · `WinWallSides` = ƒ`ch("../../../../../../../DoorWallSide_GF")` · `DoorHeight` = ƒ`ch("../../../../../../../DoorHeight_GF")` · `handle_side` = "1" · `CM_doorStileWidth` = 0.25 · `CM_DoorBottomRail` = 0.5 · `CM_DoorTopRail` = 0.25

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `DoorsCreateCopies1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/switch1` — `switch`
- inputs: 0 ← `DoorsCreateCopies1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../../UVLayoutOn")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `uvtransform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../../UdimOn")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/delete1` — `delete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/knife_Referenced` — `clip::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = 0 ƒ`ch("../../CreateWindowWalls/WindowsCreateCopies1/WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/WallsIn` — `null`
- inputs: 0 ← `knife_Referenced`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/knife1` — `clip::2.0`
- inputs: 0 ← `WallsIn`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = 0 ƒ`bbox("../WallsIn", D_YMAX)-ch("../../CreateWindowWalls/WindowsCreateCopies1/AboveWindowHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/merge1` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `knife1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/attribdelete3` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = "N height width" · `dtldel` = "coverage numnonpacked"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/normal3` — `normal`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/output0` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/delete4` — `delete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `DoorsCreateCopies1` (out 1)
- parms: `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = "DoorWallSideL DoorWallSideR WinWallTop"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/DoorAttachPts` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall` (37 nodes, context Sop)

- dots: __dot1 ← GF_SolidWallTop 0 1; __dot2 ← GF_SolidWallMid 0 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SolidWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/delete6` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/color3` — `color`
- inputs: 0 ← `delete6`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/groupdelete5` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `groupdelete5`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/delete4` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/foreach_end1` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/WallsIn` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/knife_Referenced` — `clip::2.0`
- inputs: 0 ← `WallsIn`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`ch("../../CreateWindowWalls/WindowsCreateCopies1/WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/GF_SolidWallBase` — `attribcreate::2.0`
- inputs: 0 ← `knife_Referenced`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/knife2` — `clip::2.0`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = 0 ƒ`ch("../../../../../../../DoorHeight_GF")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/merge1` — `merge`
- inputs: 0 ← `GF_SolidWallBase`; 1 ← `knife2`; 2 ← `(__dot1)`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/SolidWallsIn` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/normal3` — `normal`
- inputs: 0 ← `SolidWallsIn`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/color1` — `color`
- inputs: 0 ← `normal3`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../../../WallColorr")` ƒ`ch("../../../../../../../WallColorg")` ƒ`ch("../../../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/attribdelete3` — `attribdelete`
- inputs: 0 ← `color1`
- parms: `ptdel` = "height width" · `dtldel` = "coverage numnonpacked"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/knife_Referenced1` — `clip::2.0`
- inputs: 0 ← `WallsIn`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`ch("../../CreateWindowWalls/WindowsCreateCopies1/WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/knife3` — `clip::2.0`
- inputs: 0 ← `knife_Referenced1`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`bbox("../WallsIn", D_YMAX)-ch("../../CreateWindowWalls/WindowsCreateCopies1/AboveWindowHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/GF_SolidWallTop` — `attribcreate::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/knife1` — `clip::2.0`
- inputs: 0 ← `knife_Referenced1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`bbox("../WallsIn", D_YMAX)-ch("../../CreateWindowWalls/WindowsCreateCopies1/AboveWindowHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/GF_SolidWallMid` — `attribcreate::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/foreach_begin3` — `block_begin`
- inputs: 0 ← `GF_SolidWallMid`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/attribpromote1` — `attribpromote`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/normal1` — `normal`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/foreach_end3` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end3`
- parms: `vtxdel` = uv · `primdel` = "Cd name"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/SolidWallAttachPts` — `null` [display, render]
- inputs: 0 ← `groupdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SolidWallAttachPts

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/output1` — `output`
- inputs: 0 ← `object_merge2`
- parms: `outputidx` = 1

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBays` (3 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBays/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LowerWallPlanesIn

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBays/delete8` — `delete` [display, render]
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBays/output0` — `output`
- inputs: 0 ← `delete8`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls` (7 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ProcessFrontWallPlanes/FrontWallWindows

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GroupRanges/GroupRange1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/delete5` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/merge6` — `merge`
- inputs: 0 ← `object_merge4`; 1 ← `delete5`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GroupedWalls/ArcOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/merge1` — `merge`
- inputs: 0 ← `merge6`; 1 ← `object_merge1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls` (4 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ProcessFrontWallPlanes/FrontWallDoors

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GroupRanges/GroupRange2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls/merge7` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls/output0` — `output` [display, render]
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessSolidWalls` (2 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessSolidWalls/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GroupRanges/GroupRange2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessSolidWalls/output0` — `output` [display, render]
- inputs: 0 ← `object_merge6`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls` (8 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LowerWallPlanesIn

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/delete7` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/switch_SolidBays` — `switch`
- inputs: 0 ← `object_merge4`; 1 ← `delete7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `switch_SolidBays`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/delete2` — `delete` [display, render]
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 y1 y2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/output0` — `output`
- inputs: 0 ← `delete2`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 y1 y2 z1 z2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/ArcOut` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts` (8 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/BuildingLightGenerator1` — `AB::BuildingLightGenerator::2.1`
- nested HDA instance, locked (matches definition)
- parms: `MaterialStyle` = ƒ`ch("../../../../../../../MaterialStyle")` · `sepparm` =  · `sepparm2` =  · `sepparm3` =  · `sepparm4` = 

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/foreach_begin1` — `block_begin`
- inputs: 0 ← `AttachPointsSwitches`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `BuildingLightGenerator1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = "height width"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches` (8 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../CreateDoorWalls/DoorAttachPts

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/delete12` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = DoorAboveAtatchPt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/delete14` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = DoorLeftAtatchPt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/delete15` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = DoorRightAtatchPt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/merge3` — `merge`
- inputs: 0 ← `delete14`; 1 ← `delete15`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/merge8` — `merge`
- inputs: 0 ← `delete12`; 1 ← `merge3`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/switch_AttatchPointOptions` — `switch`
- inputs: 0 ← `delete12`; 1 ← `delete14`; 2 ← `delete15`; 3 ← `merge3`; 4 ← `merge8`
- parms [defaults: consensus(n=1222)]: `input` = 3

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/output0` — `output` [display, render]
- inputs: 0 ← `switch_AttatchPointOptions`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges` (10 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/GroupedWallsIn1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GroupedWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/delete3` — `delete`
- inputs: 0 ← `GroupedWallsIn1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/sort1` — `sort`
- inputs: 0 ← `groupdelete3`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/grouprange1` — `null`
- inputs: 0 ← `grouprange1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/GroupRange1` — `null`
- inputs: 0 ← `grouprange1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/delete2` — `delete`
- inputs: 0 ← `GroupRange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/grouprange2` — `null`
- inputs: 0 ← `grouprange2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/GroupRange2` — `null`
- inputs: 0 ← `grouprange2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/output0` — `output`
- inputs: 0 ← `GroupRange2`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes` (9 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/GroupedWallsIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GroupedWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/delete4` — `delete`
- inputs: 0 ← `GroupedWallsIn2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/DoorWallsFront` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../../../../../../../BaseModSize")*2` 100 10000 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/delete11` — `delete`
- inputs: 0 ← `DoorWallsFront`
- parms [defaults: consensus(n=3347)]: `group` = DoorWallsFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/FrontWindows` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/FrontWallWindows` — `null` [display, render]
- inputs: 0 ← `FrontWindows`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/delete13` — `delete`
- inputs: 0 ← `DoorWallsFront`
- parms [defaults: consensus(n=3347)]: `group` = DoorWallsFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/FrontWallDoors` — `null`
- inputs: 0 ← `delete13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SeparateWalls` (3 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SeparateWalls/object_merge3` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../IN

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SeparateWalls/knife1` — `knife`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../../../../GF_LowerWallHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SeparateWalls/output0` — `output`
- inputs: 0 ← `knife1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls` (36 nodes, context Sop)

- dots: __dot1 ← AboveWallsDetails 0 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../IN

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/knife3` — `knife`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../../../GF_LowerWallHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/delete9` — `delete`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/switch_SolidBays2` — `switch`
- inputs: 0 ← `knife3`; 1 ← `delete9`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/delete10` — `delete`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/color6` — `color`
- inputs: 0 ← `delete10`
- parms: `class` = 1 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/SolidBayOut2` — `null`
- inputs: 0 ← `color6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails` — `subnet`
- inputs: 0 ← `switch_SolidBays2`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/color8` — `color`
- inputs: 0 ← `delete5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../WallColorr")` ƒ`ch("../../../../../../WallColorg")` ƒ`ch("../../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasingDepth` = 1 · `sepparm` =  · `sepparm3` =  · `AddExtWindowTrim` = ƒ`ch("../../../../../../AddExtWindowTrim2")` · `sepparm2` =  · `RectangularWindowType` = ƒ`ch("../../../../../../RectangularWindowType4")` · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` = 

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/transform2` — `xform`
- inputs: 0 ← `WindowGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/delete4` — `delete`
- inputs: 0 ← `AboveWallsDetails`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/normal1` — `normal`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribdelete5` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/delete2` — `delete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 3 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/delete3` — `delete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 8 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/merge2` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle4`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/switch1` — `switch`
- inputs: 0 ← `attribdelete5`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribdelete4` — `attribdelete` [display, render]
- inputs: 0 ← `switch1`
- parms: `ptdel` = "height width SeqID id"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/merge1` — `merge`
- inputs: 0 ← `color8`; 1 ← `attribpromote1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails` (24 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/grouprename1` — `grouprename`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = GF_walls · `newname1` = GF_WallsUpper · `conflict1` = "warn"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/IN` — `null`
- inputs: 0 ← `grouprename1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/knife1` — `knife`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 5.3089994659423825 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/AboveWallsFront` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/knife2` — `knife`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 5.3089994659423825 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `knife2`
- parms: `WinWallSides` = ƒ`ch("../../../../../../../WinWallSides")`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/groupdelete1` — `groupdelete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MZ_Walls

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 0.2568 0.2784 0.3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/normal1` — `normal`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/merge2` — `merge`
- inputs: 0 ← `WindowsCreateCopies1`; 1 ← `uvunwrap1`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/delete1` — `delete`
- inputs: 0 ← `AboveWallsFront`
- parms [defaults: consensus(n=3347)]: `group` = AboveWallsFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/bound1` — `bound`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/transform1` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.95 0.1 10 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/AwningPlane` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/delete3` — `delete`
- inputs: 0 ← `AwningPlane`
- parms [defaults: consensus(n=3347)]: `group` = AwningPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/transform2` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN`

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/reverse1` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/color6` — `color`
- inputs: 0 ← `reverse1`
- parms: `class` = 3 · `color` = 0.2568 0.2784 0.3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color6`

### Network `/Classical/ProcessWalls/ProcessWalls/MF_walls` (77 nodes, context Sop)

- dots: __dot1 ← attribdelete1 0 1; __dot3 ← delete3 0 1; __dot4 ← delete3 0 1
- network boxes: `__netbox1`, `__netbox2`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete3` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = MF_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/MiddleFloorIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MiddleFloorOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/MiddleTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MiddleTrimOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/merge2` — `merge`
- inputs: 0 ← `MiddleFloorIn1`; 1 ← `MiddleTrimIn`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch_AddTrim` — `switch`
- inputs: 0 ← `MiddleFloorIn1`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch_AddTrim`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete7` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/output0` — `output`
- inputs: 0 ← `attribdelete7`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete1` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch1` — `switch`
- inputs: 0 ← `(__dot3)`; 1 ← `delete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete17` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBayOut1` — `null`
- inputs: 0 ← `delete17`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowBaseIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowBaseOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete1` — `attribdelete`
- inputs: 0 ← `WindowBaseIn2`
- parms: `ptdel` = N

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/color2` — `color`
- inputs: 0 ← `delete4`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../../WallColorr")` ƒ`ch("../../../../../WallColorg")` ƒ`ch("../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete5` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/color7` — `color`
- inputs: 0 ← `delete5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../GlassColorr")` ƒ`ch("../../../../../GlassColorg")` ƒ`ch("../../../../../GlassColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete3` — `attribdelete`
- inputs: 0 ← `color7`
- parms: `primdel` = name

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowsMiddleFloors

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/merge3` — `merge`
- inputs: 0 ← `color2`; 1 ← `attribcreate2`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/normal3` — `normal`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../CreateBldBase/BuildingTrimLineOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../BaseFromCurve/BuildingTrimLineOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete8` — `attribdelete`
- inputs: 0 ← `object_merge4`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform6` — `xform`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../GF_FloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform3` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../GF_FloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch5` — `switch`
- inputs: 0 ← `fuse2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../switch4/input")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/FancyCurves2` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `CurveStyle` = "5" · `planeSet` = "2" · `sepparm` =  · `sepparm2` = 

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform7` — `xform`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 -1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform5` — `xform`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch2` — `switch`
- inputs: 0 ← `transform7`; 1 ← `transform5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch5/input")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/sweep1` — `sweep::2.0`
- inputs: 0 ← `switch5`; 1 ← `switch2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform2` — `xform`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../FancyCurves2/TrimHeight")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/copy1` — `copyxform`
- inputs: 0 ← `transform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../../../NumOfFloor")+1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../../../../../MidFloorHeight")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MF_Trim

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/normal4` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/color3` — `color`
- inputs: 0 ← `normal4`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/MiddleTrimOut` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete4` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `ptdel` = id

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete7` — `delete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete6` — `attribdelete`
- inputs: 0 ← `delete7`
- parms: `ptdel` = "height width"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../../../../../CasingDepth2")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../../CasingWidth2")` · `WinFrameWidthRect` = ƒ`ch("../../../../../WinFrameWidthRect2")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../../SK_WinFrameDepthRect2")` · `sepparm3` =  · `AddExtWindowTrim` = ƒ`ch("../../../../../AddExtWindowTrim")` · `sepparm2` =  · `RectangularWindowType` = ƒ`ch("../../../../../RectangularWindowType2")` · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../../CasementColorr")` ƒ`ch("../../../../../CasementColorg")` ƒ`ch("../../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../../FrameColorr")` ƒ`ch("../../../../../FrameColorg")` ƒ`ch("../../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../../GlassColorr")` ƒ`ch("../../../../../GlassColorg")` ƒ`ch("../../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../../WindowTrimColorr")` ƒ`ch("../../../../../WindowTrimColorg")` ƒ`ch("../../../../../WindowTrimColorb")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform4` — `xform`
- inputs: 0 ← `WindowGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../WindowsCreateCopies1/win_wall_open_z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowBaseIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowBaseOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete6` — `delete`
- inputs: 0 ← `WindowBaseIn1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/normal1` — `normal`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete9` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `primdel` = name

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribdelete9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform4`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete11` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete2` — `delete`
- inputs: 0 ← `attribdelete11`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 3 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/delete8` — `delete`
- inputs: 0 ← `attribdelete11`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 7 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/merge5` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle4`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch6` — `switch`
- inputs: 0 ← `attribdelete11`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribdelete10` — `attribdelete`
- inputs: 0 ← `switch6`
- parms: `ptdel` = "height width SeqID id"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete10`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/merge1` — `merge`
- inputs: 0 ← `attribdelete6`; 1 ← `attribpromote1`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch4` — `switch`
- inputs: 0 ← `attribdelete4`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/merge4` — `merge`
- inputs: 0 ← `switch4`; 1 ← `SolidBays`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/switch_SolidBays` — `switch`
- inputs: 0 ← `switch4`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/MiddleFloorOut` — `null`
- inputs: 0 ← `switch_SolidBays`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- inputs: 0 ← `switch1`
- parms: `win_wall_open_z` = ƒ`ch("../../../../../win_wall_open_z")` · `WinWallSides` = ƒ`ch("../../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../../WinWallBaseHeight3")` · `AboveWindowHeight` = ƒ`ch("../../../../../AboveWindowHeight2")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowBaseOut` — `null`
- inputs: 0 ← `WindowsCreateCopies1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays` (7 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SolidBayOut1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/GF_SolidBays` — `groupcreate`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/attribdelete1` — `attribdelete`
- inputs: 0 ← `GF_SolidBays`
- parms: `ptdel` = N

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../../WallColorr")` ƒ`ch("../../../../../../WallColorg")` ƒ`ch("../../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GF_SolidBays

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1` (55 nodes, context Sop)

- dots: __dot1 ← foreach_end7 0 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_end3` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowPlanesOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowWallsOut

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/merge2` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/output1` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/transform1` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs` — `subnet`
- inputs: 0 ← `transform1`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/transform6` — `xform`
- inputs: 0 ← `CreateWindowWallDivs`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/OUT_COMBINED` — `null`
- inputs: 0 ← `foreach_end3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/fuse1` — `fuse::2.0`
- inputs: 0 ← `OUT_COMBINED`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_begin4` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/normal6` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/transform4` — `xform`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_end6` — `block_end`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_WindowPlaneCreate` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `foreach_WindowPlaneCreate`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_end7` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate · `templatepath` = ../foreach_WindowPlaneCreate

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/delete8` — `delete`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=3347)]: `group` = WinPlaneGeo · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/WinPlanes` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WinWalls

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = N · `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateNameAttr1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowWalls

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/normal5` — `normal`
- inputs: 0 ← `CreateNameAttr1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WinPlanes

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_CreateWindowsAttrs` — `block_begin`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_CreateWindowsAttrs`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_end8` — `block_end`
- inputs: 0 ← `magic1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindowsAttrs · `templatepath` = ../foreach_CreateWindowsAttrs

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end8`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribpromote3` — `attribpromote`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/normal7` — `normal`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/transform7` — `xform`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/fuse5` — `fuse::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_end9` — `block_end`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "width", 0)` ƒ`point("../foreach_CreateWindows", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribdelete4` — `attribdelete`
- inputs: 0 ← `foreach_end9`
- parms: `ptdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `grid1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end10

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `uvunwrap1`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/foreach_end10` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/delete9` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/WinWalls` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribdelete5` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `ptdel` = "Cd height width"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end10`
- parms: `ptdel` = "bld_id  colorid" · `primdel` = id

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowPlanes

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/WindowPlanesOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/WindowWallsOut` — `null`
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs` (32 nodes, context Sop)

- dots: __dot1 ← knife1 0 1; __dot2 ← (__dot3) 0 1; __dot3 ← merge1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/WinPlane` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife6` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife4/originx")` 0 0 · `dir` = 1 0 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/groupdelete` — `groupdelete`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/WinWallSideL` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/color1` — `color`
- inputs: 0 ← `WinWallSideL`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife4` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../WinPlane", D_XMAX)-ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../WinPlane", D_XMIN)+ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/groupdelete2` — `groupdelete`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/WinPlaneGeo` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/color3` — `color`
- inputs: 0 ← `WinPlaneGeo`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife7` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../knife5/originx")` 0 0 · `dir` = 1 0 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/groupdelete3` — `groupdelete`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/WinWallSideR` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/color2` — `color`
- inputs: 0 ← `WinWallSideR`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color3`; 2 ← `color2`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife3` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife9` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/groupdelete4` — `groupdelete`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1061)]: `group1` = WinPlaneGeo

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/WinWallBase` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/color4` — `color`
- inputs: 0 ← `WinWallBase`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/merge3` — `merge`
- inputs: 0 ← `knife3`; 1 ← `color4`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/switch2` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife10` — `knife`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/groupdelete5` — `groupdelete`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1061)]: `group1` = WinPlaneGeo

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/WinWallTop` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/color5` — `color`
- inputs: 0 ← `WinWallTop`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `color5`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/transform4` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2149)]: `group` = WinPlaneGeo · `dist` = ƒ`-ch("../../win_wall_open_z")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = WinInsetSides

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/switch1` — `switch`
- inputs: 0 ← `transform4`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddInsetWindows")`

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/knife1` — `knife` [display, render]
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../WinPlane", D_YMAX)-ch("../../AboveWindowHeight")` 0 · `dir` = 0 1 0

#### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/CreateWindowWallDivs/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/TF_top` (57 nodes, context Sop)

- dots: __dot1 ← attribdelete2 0 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete3` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = "TF_top TF_walls" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete6` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = " @name=WindowPlanes" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/color2` — `color`
- inputs: 0 ← `delete6`
- parms: `group` = "@name=WindowWalls @name=BuildingTop" · `class` = 3 · `color` = ƒ`ch("../../../../../WallColorr")` ƒ`ch("../../../../../WallColorg")` ƒ`ch("../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete1` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/switch_SolidBaysOn` — `switch`
- inputs: 0 ← `delete3`; 1 ← `delete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete15` — `delete`
- inputs: 0 ← `switch_SolidBaysOn`
- parms [defaults: consensus(n=3347)]: `group` = "TF_top " · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete15`
- parms: `win_wall_open_z` = ƒ`ch("../../../../../win_wall_open_z2")` · `WinWallSides` = ƒ`ch("../../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../../WinWallBaseHeight4")` · `AboveWindowHeight` = ƒ`ch("../../../../../AboveWindowHeight3")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete21` — `delete`
- inputs: 0 ← `switch_SolidBaysOn`
- parms [defaults: consensus(n=3347)]: `group` = "TF_top " · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=1061)]: `group1` = TF_top

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/WindowsCreateCopies2` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `groupdelete1`
- parms: `AddInsetWindows` = "off" · `win_wall_open_z` = 0 · `WinWallSides` = ƒ`ch("../../../../../WinWallSides")` · `WinWallBaseHeight` = 0 · `AboveWindowHeight` = 0

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/BuildingTop` — `attribcreate::2.0`
- inputs: 0 ← `WindowsCreateCopies2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/merge1` — `merge`
- inputs: 0 ← `WindowsCreateCopies1`; 1 ← `BuildingTop`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/TF_Mod_001` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribdelete2` — `attribdelete`
- inputs: 0 ← `TF_Mod_001`
- parms: `ptdel` = N · `primdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete5` — `delete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/color3` — `color`
- inputs: 0 ← `delete5`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/merge3` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = N

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/normal3` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/OUT` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/merge4` — `merge`
- inputs: 0 ← `OUT`; 1 ← `CreateCornice`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/switch_AddCorniceU` — `switch`
- inputs: 0 ← `OUT`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete7` — `delete`
- inputs: 0 ← `switch_AddCorniceU`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete7`
- parms: `ptdel` = "height width"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../../../../../CasingDepth3")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../../CasingWidth3")` · `WinFrameWidthRect` = ƒ`ch("../../../../../WinFrameWidthRect3")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../../SK_WinFrameDepthRect3")` · `sepparm3` =  · `AddExtWindowTrim` = ƒ`ch("../../../../../AddExtWindowTrim3")` · `sepparm2` =  · `RectangularWindowType` = ƒ`ch("../../../../../RectangularWindowType3")` · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../../CasementColorr")` ƒ`ch("../../../../../CasementColorg")` ƒ`ch("../../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../../FrameColorr")` ƒ`ch("../../../../../FrameColorg")` ƒ`ch("../../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../../GlassColorr")` ƒ`ch("../../../../../GlassColorg")` ƒ`ch("../../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../../WindowTrimColorr")` ƒ`ch("../../../../../WindowTrimColorg")` ƒ`ch("../../../../../WindowTrimColorb")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts` — `subnet`
- inputs: 0 ← `switch_AddCorniceU`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/foreach_begin2` — `block_begin`
- inputs: 0 ← `PrepPts`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `WindowGenerator1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete2` — `delete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 4 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete8` — `delete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 6 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/merge2` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle4`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/switch3` — `switch`
- inputs: 0 ← `attribdelete6`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribdelete5` — `attribdelete`
- inputs: 0 ← `switch3`
- parms: `ptdel` = "height width SeqID id"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/merge5` — `merge`
- inputs: 0 ← `attribdelete4`; 1 ← `attribpromote1`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/switch1` — `switch`
- inputs: 0 ← `switch_AddCorniceU`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3` — `subnet`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/merge6` — `merge`
- inputs: 0 ← `switch1`; 1 ← `SolidBays3`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/switch_SolidBays` — `switch` [display, render]
- inputs: 0 ← `switch1`; 1 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/groupdelete2` — `groupdelete`
- inputs: 0 ← `switch_SolidBays`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/output0` — `output`
- inputs: 0 ← `groupdelete2`
- parms: `outputidx` = 0

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete16` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "TF_top " · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete18` — `delete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/switch2` — `switch`
- inputs: 0 ← `delete16`; 1 ← `delete18`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../SolidBaysOn")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/ModSizeIn1` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete19` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays` — `null`
- inputs: 0 ← `delete19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/delete20` — `delete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays2` — `null`
- inputs: 0 ← `delete20`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice` (22 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../../BaseFromCurve/BuildingTrimLineOut

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge5`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/fuse2` — `fuse::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform1` — `xform`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../../CreateBldBase/BuildingTrimLineOut

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/attribdelete3` — `attribdelete`
- inputs: 0 ← `object_merge4`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform2` — `xform`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/switch3` — `switch`
- inputs: 0 ← `transform1`; 1 ← `fuse3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../switch4/input")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/FancyCurves3` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `CurveStyle` = "3" · `planeSet` = "2" · `sepparm` =  · `sepparm2` =  · `LowerFaceDepth` = ƒ`ch("../../../../../../BldCornerDepth")+ 1`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform10` — `xform`
- inputs: 0 ← `FancyCurves3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 -1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform8` — `xform`
- inputs: 0 ← `FancyCurves3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/switch4` — `switch`
- inputs: 0 ← `transform10`; 1 ← `transform8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch3/input")`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform3` — `xform`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/sweep2` — `sweep::2.0`
- inputs: 0 ← `switch3`; 1 ← `transform3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/CorniceIn` — `null`
- inputs: 0 ← `sweep2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/groupdelete1` — `groupdelete`
- inputs: 0 ← `CorniceIn`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/TF_Cornice` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/normal1` — `normal`
- inputs: 0 ← `TF_Cornice`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = 0.2 0.2 0.2 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/reverse1` — `reverse`
- inputs: 0 ← `color1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/output0` — `output` [display, render]
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts` (7 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/normal1` — `normal`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/output0` — `output`
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3` (7 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SolidBays

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/GF_SolidBays` — `groupcreate`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/attribdelete1` — `attribdelete`
- inputs: 0 ← `GF_SolidBays`
- parms: `ptdel` = N

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../../WallColorr")` ƒ`ch("../../../../../../WallColorg")` ƒ`ch("../../../../../../WallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GF_SolidBays

#### `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs` (7 nodes, context Sop)


#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/delete6` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "@name=WinCasement @name=WindowFrame @name=WindowSill @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/delete8` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = "@name=DoorGlass @name=WindowGlass" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/delete9` — `delete` [display, render]
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = "@name=DoorGlass @name=WindowGlass" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/merge3` — `merge`
- inputs: 0 ← `delete8`; 1 ← `uvlayout1`

#### `/Classical/ProcessWalls/ProcessWalls/CreateBuildingWideUVs/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/SimpleModern` (22 nodes, context Sop)

- dots: __dot1 ← BuildingOut 0 1

#### `/SimpleModern/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CornersOut

#### `/SimpleModern/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallsOut

#### `/SimpleModern/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FloorSlabsOut

#### `/SimpleModern/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofsOut

#### `/SimpleModern/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseOut

#### `/SimpleModern/merge1` — `merge` [display, render]
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`; 3 ← `object_merge4`; 4 ← `object_merge5`

#### `/SimpleModern/BuildingOut` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/attdel_USE_COLOR` — `attribdelete`
- inputs: 0 ← `BuildingOut`
- parms: `vtxdel` = Cd

#### `/SimpleModern/switch1` — `switch`
- inputs: 0 ← `attdel_USE_COLOR`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UseColor")`

#### `/SimpleModern/OUT` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/SimpleModern/ProcessCorners` — `subnet`

#### `/SimpleModern/ProcessWalls` — `subnet`

#### `/SimpleModern/ProcessFloorSlabs` — `subnet`

#### `/SimpleModern/CreateBldBase` — `subnet`

#### `/SimpleModern/BuildingBaseOut` — `null`
- inputs: 0 ← `CreateBldBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/ProcessRoof` — `subnet`

#### `/SimpleModern/ProcessBase` — `subnet`

#### `/SimpleModern/CornersOut` — `null`
- inputs: 0 ← `ProcessCorners`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/WallsOut` — `null`
- inputs: 0 ← `ProcessWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/FloorSlabsOut` — `null`
- inputs: 0 ← `ProcessFloorSlabs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/RoofsOut` — `null`
- inputs: 0 ← `ProcessRoof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/BaseOut` — `null`
- inputs: 0 ← `ProcessBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SimpleModern/ProcessCorners` (3 nodes, context Sop)


#### `/SimpleModern/ProcessCorners/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/SimpleModern/ProcessCorners/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = *Corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessCorners/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessWalls` (7 nodes, context Sop)


#### `/SimpleModern/ProcessWalls/GF_walls` — `subnet`

#### `/SimpleModern/ProcessWalls/MZ_walls` — `subnet`

#### `/SimpleModern/ProcessWalls/MF_walls` — `subnet`

#### `/SimpleModern/ProcessWalls/TF_walls` — `subnet`

#### `/SimpleModern/ProcessWalls/TP_walls` — `subnet`

#### `/SimpleModern/ProcessWalls/merge3` — `merge` [display, render]
- inputs: 0 ← `GF_walls`; 1 ← `MZ_walls`; 2 ← `MF_walls`; 3 ← `TF_walls`; 4 ← `TP_walls`

#### `/SimpleModern/ProcessWalls/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessWalls/GF_walls` (3 nodes, context Sop)


#### `/SimpleModern/ProcessWalls/GF_walls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/SimpleModern/ProcessWalls/GF_walls/delete1` — `delete` [display, render]
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = GF_Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessWalls/GF_walls/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessWalls/MZ_walls` (4 nodes, context Sop)


#### `/SimpleModern/ProcessWalls/MZ_walls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/SimpleModern/ProcessWalls/MZ_walls/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = MZ_Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessWalls/MZ_walls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/SimpleModern/ProcessWalls/MZ_walls/output0` — `output` [display, render]
- inputs: 0 ← `WindowsCreateCopies1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessWalls/MF_walls` (4 nodes, context Sop)


#### `/SimpleModern/ProcessWalls/MF_walls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/SimpleModern/ProcessWalls/MF_walls/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = MF_Walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessWalls/MF_walls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/SimpleModern/ProcessWalls/MF_walls/output0` — `output`
- inputs: 0 ← `WindowsCreateCopies1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessWalls/TF_walls` (4 nodes, context Sop)


#### `/SimpleModern/ProcessWalls/TF_walls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/SimpleModern/ProcessWalls/TF_walls/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = TF_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessWalls/TF_walls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/SimpleModern/ProcessWalls/TF_walls/output0` — `output`
- inputs: 0 ← `WindowsCreateCopies1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessWalls/TP_walls` (3 nodes, context Sop)


#### `/SimpleModern/ProcessWalls/TP_walls/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/SimpleModern/ProcessWalls/TP_walls/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = TF_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessWalls/TP_walls/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessFloorSlabs` (16 nodes, context Sop)


#### `/SimpleModern/ProcessFloorSlabs/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/SimpleModern/ProcessFloorSlabs/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = MF_FloorSlabs · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessFloorSlabs/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SimpleModern/ProcessFloorSlabs/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/SimpleModern/ProcessFloorSlabs/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/SimpleModern/ProcessFloorSlabs/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SimpleModern/ProcessFloorSlabs/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/SimpleModern/ProcessFloorSlabs/foreach_end1` — `block_end`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/SimpleModern/ProcessFloorSlabs/edgeBev` — `groupcreate`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/SimpleModern/ProcessFloorSlabs/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edgeBev`
- parms [defaults: consensus(n=385)]: `group` = edgeBev · `grouptype` = 4 · `offset` = 0.1 · `filletshape` = "round" · `divisions` = 1

#### `/SimpleModern/ProcessFloorSlabs/switch_AddBevels` — `switch`
- inputs: 0 ← `foreach_end1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SimpleModern/ProcessFloorSlabs/divide1` — `divide`
- inputs: 0 ← `switch_AddBevels`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/SimpleModern/ProcessFloorSlabs/attribdelete1` — `attribdelete`
- inputs: 0 ← `divide1`
- parms: `primdel` = class · `dtldel` = *

#### `/SimpleModern/ProcessFloorSlabs/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = edgeBev

#### `/SimpleModern/ProcessFloorSlabs/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SimpleModern/ProcessFloorSlabs/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/SimpleModern/CreateBldBase` (8 nodes, context Sop)


#### `/SimpleModern/CreateBldBase/GF_Walls` — `subnet`

#### `/SimpleModern/CreateBldBase/GF_MAIN_OUT` — `null`
- inputs: 0 ← `GF_Walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/CreateBldBase/MF_Walls` — `subnet` [display, render]

#### `/SimpleModern/CreateBldBase/MF_MAIN_OUT` — `null`
- inputs: 0 ← `MF_Walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/CreateBldBase/TF_ModBase` — `subnet`

#### `/SimpleModern/CreateBldBase/TF_MAIN_OUT` — `null`
- inputs: 0 ← `TF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/CreateBldBase/merge7` — `merge`
- inputs: 0 ← `GF_MAIN_OUT`; 1 ← `MF_MAIN_OUT`; 2 ← `TF_MAIN_OUT`

#### `/SimpleModern/CreateBldBase/output0` — `output`
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/SimpleModern/CreateBldBase/GF_Walls` (23 nodes, context Sop)


#### `/SimpleModern/CreateBldBase/GF_Walls/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../CreateBldBase/BLD_FOOTPRINT_IN

#### `/SimpleModern/CreateBldBase/GF_Walls/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../GF_FloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "on" · `backgrp` = BuildingBase · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/SimpleModern/CreateBldBase/GF_Walls/attribpromote1` — `attribpromote`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/SimpleModern/CreateBldBase/GF_Walls/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/SimpleModern/CreateBldBase/GF_Walls/delete1` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/GF_Walls/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/GF_Walls/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = N · `primdel` = Cd

#### `/SimpleModern/CreateBldBase/GF_Walls/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/GF_Walls/GF_Corners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SimpleModern/CreateBldBase/GF_Walls/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/GF_Walls/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/GF_Walls/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `ptdel` = N · `primdel` = Cd

#### `/SimpleModern/CreateBldBase/GF_Walls/BuildingBase` — `groupcreate`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SimpleModern/CreateBldBase/GF_Walls/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/GF_Walls/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/GF_Walls/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `ptdel` = N · `primdel` = Cd

#### `/SimpleModern/CreateBldBase/GF_Walls/GF_Walls` — `groupcreate`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SimpleModern/CreateBldBase/GF_Walls/merge1` — `merge`
- inputs: 0 ← `GF_Corners`; 1 ← `BuildingBase`; 2 ← `GF_Walls`

#### `/SimpleModern/CreateBldBase/GF_Walls/knife1` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../GF_LowerWallHeight")` 0 · `dir` = 0 1 0

#### `/SimpleModern/CreateBldBase/GF_Walls/knife2` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../GF_LowerWallHeight")` 0 · `dir` = 0 1 0

#### `/SimpleModern/CreateBldBase/GF_Walls/grouprename1` — `grouprename`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = GF* · `newname1` = MZ* · `conflict1` = "warn"

#### `/SimpleModern/CreateBldBase/GF_Walls/merge2` — `merge` [display, render]
- inputs: 0 ← `knife1`; 1 ← `grouprename1`

#### `/SimpleModern/CreateBldBase/GF_Walls/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/SimpleModern/CreateBldBase/MF_Walls` (33 nodes, context Sop)


#### `/SimpleModern/CreateBldBase/MF_Walls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../CreateBldBase/BLD_FOOTPRINT_IN

#### `/SimpleModern/CreateBldBase/MF_Walls/FloorPlaneIn` — `null`
- inputs: 0 ← `object_merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SimpleModern/CreateBldBase/MF_Walls/polyext_MidFloor` — `polyextrude::2.0`
- inputs: 0 ← `FloorPlaneIn`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../MidFloorHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = extrudeBack1 · `outputsidegrp` = "off" · `sidegrp` = extrudeSide1

#### `/SimpleModern/CreateBldBase/MF_Walls/delete2` — `delete`
- inputs: 0 ← `polyext_MidFloor`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/MF_Walls/extrudePlane` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/SimpleModern/CreateBldBase/MF_Walls/delete1` — `delete`
- inputs: 0 ← `extrudePlane`
- parms [defaults: consensus(n=3347)]: `group` = extrudePlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/MF_Walls/knife1` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../polyextrude1/dist")` 0 · `dir` = 0 1 0

#### `/SimpleModern/CreateBldBase/MF_Walls/attribpromote1` — `attribpromote`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/SimpleModern/CreateBldBase/MF_Walls/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/SimpleModern/CreateBldBase/MF_Walls/delete7` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/MF_Walls/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/MF_Walls/MF_Corners` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/SimpleModern/CreateBldBase/MF_Walls/delete3` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/MF_Walls/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/MF_Walls/MF_Walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/SimpleModern/CreateBldBase/MF_Walls/merge6` — `merge`
- inputs: 0 ← `MF_Corners`; 1 ← `MF_Walls`

#### `/SimpleModern/CreateBldBase/MF_Walls/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge6`
- parms: `ptdel` = N · `primdel` = Cd

#### `/SimpleModern/CreateBldBase/MF_Walls/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../CreateBldBase/BuildingTrimLineOut

#### `/SimpleModern/CreateBldBase/MF_Walls/convert1` — `convert`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SimpleModern/CreateBldBase/MF_Walls/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert1`
- parms: `ptdel` = Cd

#### `/SimpleModern/CreateBldBase/MF_Walls/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputbackgrp` = "on" · `outputsidegrp` = "on"

#### `/SimpleModern/CreateBldBase/MF_Walls/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.1 · `deldegenpoints` = "on"

#### `/SimpleModern/CreateBldBase/MF_Walls/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/SimpleModern/CreateBldBase/MF_Walls/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.1 · `deldegenpoints` = "on"

#### `/SimpleModern/CreateBldBase/MF_Walls/polyfill1` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/SimpleModern/CreateBldBase/MF_Walls/groupdelete3` — `groupdelete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/MF_Walls/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `ptdel` = N

#### `/SimpleModern/CreateBldBase/MF_Walls/MF_FloorSlabs` — `groupcreate`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/SimpleModern/CreateBldBase/MF_Walls/merge1` — `merge`
- inputs: 0 ← `attribdelete2`; 1 ← `MF_FloorSlabs`

#### `/SimpleModern/CreateBldBase/MF_Walls/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SimpleModern/CreateBldBase/MF_Walls/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../../NumOfFloor")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../polyext_MidFloor/translatey")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/SimpleModern/CreateBldBase/MF_Walls/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../GF_FloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SimpleModern/CreateBldBase/MF_Walls/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/SimpleModern/CreateBldBase/TF_ModBase` (18 nodes, context Sop)

- dots: __dot1 ← partition1 0 1

#### `/SimpleModern/CreateBldBase/TF_ModBase/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../CreateBldBase/BLD_FOOTPRINT_IN

#### `/SimpleModern/CreateBldBase/TF_ModBase/transform4` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SimpleModern/CreateBldBase/TF_ModBase/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SimpleModern/CreateBldBase/TF_ModBase/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../TopFloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_walls

#### `/SimpleModern/CreateBldBase/TF_ModBase/partition1` — `partition`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/SimpleModern/CreateBldBase/TF_ModBase/delete3` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = TF_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/TF_ModBase/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/TF_ModBase/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SimpleModern/CreateBldBase/TF_ModBase/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `ptdel` = N · `primdel` = Cd

#### `/SimpleModern/CreateBldBase/TF_ModBase/TF_Corners` — `groupcreate`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SimpleModern/CreateBldBase/TF_ModBase/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/TF_ModBase/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = color_255_255_0

#### `/SimpleModern/CreateBldBase/TF_ModBase/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `ptdel` = N · `primdel` = Cd

#### `/SimpleModern/CreateBldBase/TF_ModBase/merge1` — `merge`
- inputs: 0 ← `TF_Corners`; 1 ← `attribdelete3`

#### `/SimpleModern/CreateBldBase/TF_ModBase/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/SimpleModern/CreateBldBase/TF_ModBase/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = RF_roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/CreateBldBase/TF_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_0_0 extrudeFront1"

#### `/SimpleModern/CreateBldBase/TF_ModBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = N · `primdel` = Cd

### Network `/SimpleModern/ProcessRoof` (4 nodes, context Sop)


#### `/SimpleModern/ProcessRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/SimpleModern/ProcessRoof/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = RF_roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessRoof/normal1` — `normal` [display, render]
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SimpleModern/ProcessRoof/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/SimpleModern/ProcessBase` (4 nodes, context Sop)


#### `/SimpleModern/ProcessBase/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/SimpleModern/ProcessBase/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = BuildingBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SimpleModern/ProcessBase/normal1` — `normal` [display, render]
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SimpleModern/ProcessBase/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateBldBase` (37 nodes, context Sop)


#### `/CreateBldBase/FootprintSquare` — `subnet`

#### `/CreateBldBase/GF_ModBase` — `subnet`

#### `/CreateBldBase/GF_MAIN_OUT` — `null`
- inputs: 0 ← `GF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/MF_ModBase` — `subnet`

#### `/CreateBldBase/MF_MAIN_OUT` — `null`
- inputs: 0 ← `MF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/TF_ModBase` — `subnet`

#### `/CreateBldBase/TF_MAIN_OUT` — `null`
- inputs: 0 ← `TF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/merge7` — `merge`
- inputs: 0 ← `GF_MAIN_OUT`; 1 ← `MF_MAIN_OUT`; 2 ← `TF_MAIN_OUT`

#### `/CreateBldBase/CreateModGroupings` — `subnet`
- inputs: 0 ← `merge7`

#### `/CreateBldBase/output0` — `output`
- inputs: 0 ← `CreateModGroupings`
- parms: `outputidx` = 0

#### `/CreateBldBase/SquareFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareFootprintOut

#### `/CreateBldBase/LFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LFootprintOut

#### `/CreateBldBase/RoundedFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundedFootprintOut

#### `/CreateBldBase/switch1` — `switch`
- inputs: 0 ← `SquareFootprintIn`; 1 ← `LFootprintIn`; 2 ← `RoundedFootprintIn`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BuildingShape")`

#### `/CreateBldBase/switch3` — `switch`
- inputs: 0 ← `SquareFootprintIn`; 1 ← `LFootprintIn`; 2 ← `RoundedFootprintIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/switch_ToolModeOn` — `switch`
- inputs: 0 ← `switch1`; 1 ← `switch3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/CreateBldBase/CreateNUp` — `attribwrangle`
- inputs: 0 ← `switch_ToolModeOn`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/BLD_FOOTPRINT_IN` — `null`
- inputs: 0 ← `CreateNUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/FootprinL` — `subnet` [display, render]

#### `/CreateBldBase/FootprintU` — `subnet`

#### `/CreateBldBase/FootprintRoundCorner` — `subnet`

#### `/CreateBldBase/FootprintRound` — `subnet`

#### `/CreateBldBase/FootprintSquare1` — `subnet`

#### `/CreateBldBase/SquareTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareTrimOut

#### `/CreateBldBase/LTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LTrimOut1

#### `/CreateBldBase/RoundedTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundedTrimOut

#### `/CreateBldBase/switch4` — `switch`
- inputs: 0 ← `SquareTrimIn`; 1 ← `LTrimIn`; 2 ← `RoundedTrimIn`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BuildingShape")`

#### `/CreateBldBase/switch5` — `switch`
- inputs: 0 ← `SquareTrimIn`; 1 ← `LTrimIn`; 2 ← `RoundedTrimIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/switch_ToolModeOn1` — `switch`
- inputs: 0 ← `switch4`; 1 ← `switch5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/CreateBldBase/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `switch_ToolModeOn1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/BuildingTrimLineOut` — `null`
- inputs: 0 ← `CreateNUp1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareFootprintOut` — `null`
- inputs: 0 ← `FootprintSquare`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareTrimOut` — `null`
- inputs: 0 ← `FootprintSquare` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/LFootprintOut` — `null`
- inputs: 0 ← `FootprinL`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/LTrimOut1` — `null`
- inputs: 0 ← `FootprinL` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/RoundedFootprintOut` — `null`
- inputs: 0 ← `FootprintRoundCorner`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/RoundedTrimOut` — `null`
- inputs: 0 ← `FootprintRoundCorner` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBldBase/FootprintSquare` (35 nodes, context Sop)


#### `/CreateBldBase/FootprintSquare/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../BldCornerSize")` 0 0 · `pt2` = 0 0 ƒ`ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare/color2` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/Corner_01` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`ch("../../../BuildingDepth")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare/color8` — `color`
- inputs: 0 ← `add2`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare/WallLeft` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` ƒ`ch("../add2/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")++ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")++ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprintSquare/color9` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/Corner_02` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BuildingWidth")-(ch("../../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/CreateBldBase/FootprintSquare/color10` — `color`
- inputs: 0 ← `add4`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/resample2` — `resample`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare/WallFront` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add4/pt1x")` ƒ`ch("../add4/pt1y")` ƒ`ch("../add4/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare/color11` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/Corner_03` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`(ch("pt0z")-ch("../../../BuildingDepth"))+(ch("../../../BldCornerSize")*2)`

#### `/CreateBldBase/FootprintSquare/color12` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/resample3` — `resample`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare/WallRight` — `groupcreate`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")-ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprintSquare/color13` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/Corner_04` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt2x")` ƒ`ch("../add7/pt2y")` ƒ`ch("../add7/pt2z")` · `pt1` = ƒ`ch("../add1/pt0x")` ƒ`ch("../add1/pt0y")` ƒ`ch("../add1/pt0z")`

#### `/CreateBldBase/FootprintSquare/color14` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/resample4` — `resample`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare/WallBack` — `groupcreate`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/merge4` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `WallFront`; 4 ← `Corner_03`; 5 ← `WallRight`; 6 ← `Corner_04`; 7 ← `WallBack`

#### `/CreateBldBase/FootprintSquare/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintSquare/output0` — `output`
- inputs: 0 ← `transform8`
- parms: `outputidx` = 0

#### `/CreateBldBase/FootprintSquare/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../../../BuildingWidth")` 0 0 · `pt2` = ƒ`ch("../../../BuildingWidth")` 0 ƒ`ch("../../../BuildingDepth")` · `pt3` = 0 0 ƒ`ch("../../../BuildingDepth")`

#### `/CreateBldBase/FootprintSquare/convert1` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateBldBase/FootprintSquare/transform9` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintSquare/output1` — `output` [display, render]
- inputs: 0 ← `transform9`
- parms: `outputidx` = 1

### Network `/CreateBldBase/GF_ModBase` (3 nodes, context Sop)


#### `/CreateBldBase/GF_ModBase/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/GF_ModBase/polyextrude2` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../GF_FloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/CreateBldBase/GF_ModBase/output0` — `output`
- inputs: 0 ← `polyextrude2`
- parms: `outputidx` = 0

### Network `/CreateBldBase/MF_ModBase` (12 nodes, context Sop)


#### `/CreateBldBase/MF_ModBase/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/MF_ModBase/polyext_MidFloor` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../MidFloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/CreateBldBase/MF_ModBase/extrudePlane` — `groupcreate`
- inputs: 0 ← `polyext_MidFloor`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBldBase/MF_ModBase/delete1` — `delete`
- inputs: 0 ← `extrudePlane`
- parms [defaults: consensus(n=3347)]: `group` = extrudePlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MF_ModBase/MF_walls` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBldBase/MF_ModBase/delete6` — `delete`
- inputs: 0 ← `extrudePlane`
- parms [defaults: consensus(n=3347)]: `group` = extrudePlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MF_ModBase/merge6` — `merge`
- inputs: 0 ← `MF_walls`; 1 ← `delete6`

#### `/CreateBldBase/MF_ModBase/delete4` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = "extrudePlane MF_transition" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MF_ModBase/transform6` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/MF_ModBase/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../NumOfFloor")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../../../MidFloorHeight")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateBldBase/MF_ModBase/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../GF_FloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/MF_ModBase/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/TF_ModBase` (6 nodes, context Sop)


#### `/CreateBldBase/TF_ModBase/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/TF_ModBase/transform4` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/TF_ModBase/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/TF_ModBase/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../TopFloorHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_walls

#### `/CreateBldBase/TF_ModBase/polyextrude9` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../TopHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RF_roof · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_top

#### `/CreateBldBase/TF_ModBase/output0` — `output`
- inputs: 0 ← `polyextrude9`
- parms: `outputidx` = 0

### Network `/CreateBldBase/CreateModGroupings` (18 nodes, context Sop)

- dots: __dot2 ← BldBase 0 1

#### `/CreateBldBase/CreateModGroupings/groupdelete1` — `groupdelete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront1 extrudeSide1 cornerPTS extrudeBack"

#### `/CreateBldBase/CreateModGroupings/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateBldBase/CreateModGroupings/BldBase` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateBldBase/CreateModGroupings/delete9` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = BldBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/CreateModGroupings/delete12` — `delete`
- inputs: 0 ← `BldBase`
- parms [defaults: consensus(n=3347)]: `group` = BldBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/CreateModGroupings/partition1` — `partition`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateBldBase/CreateModGroupings/delete10` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/CreateModGroupings/delete11` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/CreateModGroupings/color3` — `color`
- inputs: 0 ← `delete9`
- parms: `class` = 1 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/CreateModGroupings/color1` — `color`
- inputs: 0 ← `delete10`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/CreateModGroupings/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_128_0 color_255_255_0"

#### `/CreateBldBase/CreateModGroupings/grouprename1` — `grouprename`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=17)]: `renames` = 4 · `enable1` = "on" · `grouptype1` = "any" · `group1` = GF_walls · `newname1` = GF_Corner · `conflict1` = "warn" · `enable2` = "on" · `grouptype2` = "any" · `group2` = MF_walls · `newname2` = MF_Corner · `conflict2` = "warn" · `enable3` = "on" · `grouptype3` = "any" · `group3` = TF_top · `newname3` = MF_Top · `conflict3` = "warn" · `enable4` = "on" · `grouptype4` = "any" · `group4` = TF_walls · `newname4` = TF_Corner · `conflict4` = "warn"

#### `/CreateBldBase/CreateModGroupings/BldCorners` — `groupcreate`
- inputs: 0 ← `grouprename1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateBldBase/CreateModGroupings/groupdelete3` — `groupdelete`
- inputs: 0 ← `BldCorners`
- parms [defaults: consensus(n=1061)]: `group1` = color_255_0_0

#### `/CreateBldBase/CreateModGroupings/merge1` — `merge`
- inputs: 0 ← `color3`; 1 ← `groupdelete2`; 2 ← `groupdelete3`

#### `/CreateBldBase/CreateModGroupings/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateBldBase/CreateModGroupings/normal2` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateBldBase/CreateModGroupings/output0` — `output` [display, render]
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

### Network `/CreateBldBase/FootprinL` (50 nodes, context Sop)


#### `/CreateBldBase/FootprinL/add11` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../../BuildingDepth")` · `pt2` = ƒ`ch("../../../BuildingWidth")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt2z")*0.5` · `pt4` = ƒ`ch("pt3x")*0.5` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("pt4x")` 0 0

#### `/CreateBldBase/FootprinL/transform7` — `xform`
- inputs: 0 ← `add11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprinL/null1` — `null` [display, render, template]
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/FootprinL/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../BldCornerSize")+ch("../../../BldCornerDepth")` 0 0 · `pt2` = 0 0 ƒ`ch("../../../BldCornerSize")+ch("../../../BldCornerDepth")`

#### `/CreateBldBase/FootprinL/color5` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/Corner_01` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`(ch("../../../BuildingDepth")*0.5)-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprinL/resample4` — `resample`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/color1` — `color`
- inputs: 0 ← `resample4`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/WallRight_01` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 0 ƒ`ch("../add2/pt1z")` · `pt1` = 0 0 ƒ`ch("../add2/pt1z")+ch("../../../BldCornerSize")` · `pt2` = ƒ`-ch("../../../BldCornerSize")` 0 ƒ`ch("../add2/pt1z")+ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprinL/color6` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/Corner_02` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`-(ch("../add3/pt2x") + (ch("../../../BuildingWidth")* 0.5))` 0 ƒ`ch("pt0z")`

#### `/CreateBldBase/FootprinL/resample5` — `resample`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/color7` — `color`
- inputs: 0 ← `resample5`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/WallFront_01` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add4/pt1x")` ƒ`ch("../add4/pt1y")` ƒ`ch("../add4/pt1z")` · `pt1` = ƒ`ch("pt0x")-ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprinL/color8` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/Corner_03` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")-ch("../../../BuildingDepth")+(ch("../../../BldCornerSize")*2)`

#### `/CreateBldBase/FootprinL/color9` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/resample6` — `resample`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/WallLeft` — `groupcreate`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")+ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprinL/color10` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/Corner_04` — `groupcreate`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt2x")` ƒ`ch("../add7/pt2y")` ƒ`ch("../add7/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BuildingWidth")-(ch("../../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/CreateBldBase/FootprinL/color11` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/resample7` — `resample`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/WallBack` — `groupcreate`
- inputs: 0 ← `resample7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add8/pt1x")` ƒ`ch("../add8/pt1y")` ƒ`ch("../add8/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")+ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprinL/color12` — `color`
- inputs: 0 ← `add9`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/Corner_05` — `groupcreate`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add10` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add9/pt2x")` ƒ`ch("../add9/pt2y")` ƒ`ch("../add9/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")+(ch("../../../BuildingDepth")*0.5)-(ch("../../../BldCornerSize")*2)`

#### `/CreateBldBase/FootprinL/color14` — `color`
- inputs: 0 ← `add10`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/resample8` — `resample`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/WallRight_02` — `groupcreate`
- inputs: 0 ← `resample8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add12` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add10/pt1x")` ƒ`ch("../add10/pt1y")` ƒ`ch("../add10/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")+ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")-ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprinL/color13` — `color`
- inputs: 0 ← `add12`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/Corner_06` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/add13` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add12/pt2x")` ƒ`ch("../add12/pt2y")` ƒ`ch("../add12/pt2z")` · `pt1` = ƒ`ch("../add1/pt0x")` ƒ`ch("../add1/pt0y")` ƒ`ch("../add1/pt0z")`

#### `/CreateBldBase/FootprinL/color15` — `color`
- inputs: 0 ← `add13`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprinL/resample9` — `resample`
- inputs: 0 ← `color15`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/WallFront_02` — `groupcreate`
- inputs: 0 ← `resample9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprinL/merge1` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallRight_01`; 2 ← `Corner_02`; 3 ← `WallFront_01`; 4 ← `Corner_03`; 5 ← `WallLeft`; 6 ← `Corner_04`; 7 ← `WallBack`; 8 ← `Corner_05`; 9 ← `WallRight_02`; 10 ← `Corner_06`; 11 ← `WallFront_02`

#### `/CreateBldBase/FootprinL/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBldBase/FootprinL/output0` — `output`
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

#### `/CreateBldBase/FootprinL/output1` — `output`
- inputs: 0 ← `null1`
- parms: `outputidx` = 1

#### `/CreateBldBase/FootprinL/transform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BldCornerDepth")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/CreateBldBase/FootprintU` (24 nodes, context Sop)


#### `/CreateBldBase/FootprintU/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../BldCornerSize")` · `points` = 2 · `order` = 4

#### `/CreateBldBase/FootprintU/color1` — `color`
- inputs: 0 ← `line3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintU/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../BuildingDepth")-(ch("../../../BldCornerSize")*2.0)` · `points` = ƒ`rint(ch("../../../BuildingDepth")/ch("../../../BaseModSize"))+1` · `order` = 4

#### `/CreateBldBase/FootprintU/transform4` — `xform`
- inputs: 0 ← `line4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../line3/dist")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintU/color5` — `color`
- inputs: 0 ← `transform4`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintU/transform5` — `xform`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../BuildingDepth")+ch("../../../BldCornerSize")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintU/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color5`; 2 ← `transform5`

#### `/CreateBldBase/FootprintU/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../BldCornerSize")` · `points` = 2 · `order` = 4

#### `/CreateBldBase/FootprintU/color6` — `color`
- inputs: 0 ← `line1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintU/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../BuildingWidth")-(ch("../../../BldCornerSize")*2.0)` · `points` = ƒ`rint(ch("../../../BuildingWidth")/ch("../../../BaseModSize"))+1` · `order` = 4

#### `/CreateBldBase/FootprintU/transform3` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BldCornerSize")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintU/color7` — `color`
- inputs: 0 ← `transform3`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintU/transform1` — `xform`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")-ch("../../../BldCornerSize")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintU/merge1` — `merge`
- inputs: 0 ← `color6`; 1 ← `color7`; 2 ← `transform1`

#### `/CreateBldBase/FootprintU/transform7` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintU/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../BuildingDepth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintU/merge3` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge1`; 2 ← `transform7`; 3 ← `transform6`

#### `/CreateBldBase/FootprintU/transform8` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintU/attribpromote1` — `attribpromote`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateBldBase/FootprintU/convert1` — `convert`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateBldBase/FootprintU/join2` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateBldBase/FootprintU/ends2` — `ends`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateBldBase/FootprintU/convert2` — `convert`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBldBase/FootprintU/output0` — `output` [display, render]
- inputs: 0 ← `convert2`
- parms: `outputidx` = 0

### Network `/CreateBldBase/FootprintRoundCorner` (78 nodes, context Sop)


#### `/CreateBldBase/FootprintRoundCorner/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FootprintSquare

#### `/CreateBldBase/FootprintRoundCorner/IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/FootprintRoundCorner/sphere2` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = 0.2 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateBldBase/FootprintRoundCorner/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`bbox("../IN", D_XSIZE)*0.4` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 90

#### `/CreateBldBase/FootprintRoundCorner/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintRoundCorner/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintRoundCorner/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 5 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../ARC_IN", D_XMIN)` 0 ƒ`bbox("../IN", D_ZMAX)` · `pt1` = ƒ`bbox("../IN", D_XMIN)` 0 ƒ`bbox("../IN", D_ZMAX)` · `pt2` = ƒ`bbox("../IN", D_XMIN)` 0 ƒ`bbox("../IN", D_ZMIN)` · `pt3` = ƒ`bbox("../IN", D_XMAX)` 0 ƒ`bbox("../IN", D_ZMIN)` · `pt4` = ƒ`bbox("../IN", D_XMAX)` 0 ƒ`bbox("../ARC_IN", D_ZMIN)`

#### `/CreateBldBase/FootprintRoundCorner/arc` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/resample8` — `resample`
- inputs: 0 ← `arc`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 45 · `dosegs` = "on" · `segs` = 44

#### `/CreateBldBase/FootprintRoundCorner/transform4` — `xform`
- inputs: 0 ← `resample8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintRoundCorner/ARC_IN` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/FootprintRoundCorner/resample2` — `resample`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintRoundCorner/convert3` — `convert`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateBldBase/FootprintRoundCorner/merge2` — `merge`
- inputs: 0 ← `convert3`; 1 ← `ARC_IN`

#### `/CreateBldBase/FootprintRoundCorner/convert2` — `convert`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBldBase/FootprintRoundCorner/join1` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateBldBase/FootprintRoundCorner/color1` — `color`
- inputs: 0 ← `join1`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `sphere2`; 1 ← `add4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBldBase/FootprintRoundCorner/cornerPts` — `groupcreate`
- inputs: 0 ← `color1`; 1 ← `copytopoints4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "vertex" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/color2` — `color`
- inputs: 0 ← `cornerPts`
- parms: `group` = cornerPts · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../BldCornerSize")` 0 0 · `pt2` = 0 0 ƒ`ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintRoundCorner/color3` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/Corner_01` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`ch("../../../BuildingDepth")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintRoundCorner/color8` — `color`
- inputs: 0 ← `add2`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintRoundCorner/WallLeft` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` ƒ`ch("../add2/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")++ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")++ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprintRoundCorner/color9` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/Corner_02` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BuildingWidth")-(ch("../../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/CreateBldBase/FootprintRoundCorner/color10` — `color`
- inputs: 0 ← `add9`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/resample5` — `resample`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintRoundCorner/WallFront` — `groupcreate`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add9/pt1x")` ƒ`ch("../add9/pt1y")` ƒ`ch("../add9/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintRoundCorner/color11` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/Corner_03` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`((ch("pt0z")-ch("../../../BuildingDepth"))+(ch("../../../BldCornerSize")*2)) + ch("../circle1/radx")`

#### `/CreateBldBase/FootprintRoundCorner/color12` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/resample6` — `resample`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintRoundCorner/WallRight` — `groupcreate`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintRoundCorner/color13` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/Corner_04` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/resample3` — `resample`
- inputs: 0 ← `arc`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintRoundCorner/delete1` — `delete`
- inputs: 0 ← `Corner_04`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/FootprintRoundCorner/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `resample3`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateBldBase/FootprintRoundCorner/color16` — `color`
- inputs: 0 ← `copytopoints1`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/LastPnt1` — `grouprange`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/FootprintRoundCorner/delete2` — `delete`
- inputs: 0 ← `LastPnt1`
- parms [defaults: consensus(n=3347)]: `group` = LastPnt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/FootprintRoundCorner/transform9` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../BldCornerSize")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintRoundCorner/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `transform9`

#### `/CreateBldBase/FootprintRoundCorner/add8` — `add`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateBldBase/FootprintRoundCorner/color14` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/Corner_05` — `groupcreate`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/LastPnt2` — `grouprange`
- inputs: 0 ← `Corner_05`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/FootprintRoundCorner/delete4` — `delete`
- inputs: 0 ← `LastPnt2`
- parms [defaults: consensus(n=3347)]: `group` = LastPnt2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/FootprintRoundCorner/Corner_01_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Corner_01

#### `/CreateBldBase/FootprintRoundCorner/delete3` — `delete`
- inputs: 0 ← `Corner_01_IN`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/FootprintRoundCorner/merge5` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete3`

#### `/CreateBldBase/FootprintRoundCorner/add10` — `add`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateBldBase/FootprintRoundCorner/color15` — `color`
- inputs: 0 ← `add10`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/resample7` — `resample`
- inputs: 0 ← `color15`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintRoundCorner/WallRight1` — `groupcreate`
- inputs: 0 ← `resample7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRoundCorner/merge4` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `WallFront`; 4 ← `Corner_03`; 5 ← `WallRight`; 6 ← `Corner_04`; 7 ← `color16`; 8 ← `Corner_05`; 9 ← `WallRight1`

#### `/CreateBldBase/FootprintRoundCorner/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintRoundCorner/transform10` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintRoundCorner/mirror1` — `mirror`
- inputs: 0 ← `transform10`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateBldBase/FootprintRoundCorner/switch1` — `switch`
- inputs: 0 ← `mirror1`; 1 ← `transform10`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/FootprintRoundCorner/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CreateBldBase/FootprintRoundCorner/fuse1` — `fuse::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateBldBase/FootprintRoundCorner/attribwrangle1` — `attribwrangle`
- parms: `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/FootprintRoundCorner/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ""

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation` — `subnet`
- inputs: 0 ← `transform8`

#### `/CreateBldBase/FootprintRoundCorner/transform11` — `xform`
- inputs: 0 ← `CurvePreperation`
- comment: Referenced from transform10
- parms [defaults: consensus(n=3618)]: `group` = ƒ`chs("../transform10/group")` · `grouptype` = ƒ`ch("../transform10/grouptype")` · `xOrd` = ƒ`ch("../transform10/xOrd")` · `rOrd` = ƒ`ch("../transform10/rOrd")` · `t` = ƒ`ch("../transform10/tx")` ƒ`ch("../transform10/ty")` ƒ`ch("../transform10/tz")` · `r` = ƒ`ch("../transform10/rx")` ƒ`ch("../transform10/ry")` ƒ`ch("../transform10/rz")` · `s` = ƒ`ch("../transform10/sx")` ƒ`ch("../transform10/sy")` ƒ`ch("../transform10/sz")` · `shear` = ƒ`ch("../transform10/shear1")` ƒ`ch("../transform10/shear2")` ƒ`ch("../transform10/shear3")` · `scale` = ƒ`ch("../transform10/scale")` · `p` = ƒ`ch("../transform10/px")` ƒ`ch("../transform10/py")` ƒ`ch("../transform10/pz")` · `pr` = ƒ`ch("../transform10/prx")` ƒ`ch("../transform10/pry")` ƒ`ch("../transform10/prz")` · `prexform_xOrd` = ƒ`ch("../transform10/prexform_xOrd")` · `prexform_rOrd` = ƒ`ch("../transform10/prexform_rOrd")` · `prexform_t` = ƒ`ch("../transform10/prexform_tx")` ƒ`ch("../transform10/prexform_ty")` ƒ`ch("../transform10/prexform_tz")` · `prexform_r` = ƒ`ch("../transform10/prexform_rx")` ƒ`ch("../transform10/prexform_ry")` ƒ`ch("../transform10/prexform_rz")` · `prexform_s` = ƒ`ch("../transform10/prexform_sx")` ƒ`ch("../transform10/prexform_sy")` ƒ`ch("../transform10/prexform_sz")` · `prexform_shear` = ƒ`ch("../transform10/prexform_shear1")` ƒ`ch("../transform10/prexform_shear2")` ƒ`ch("../transform10/prexform_shear3")` · `movecentroid` = ƒ`ch("../transform10/movecentroid")` · `attribs` = ƒ`chs("../transform10/attribs")` · `updatenmls` = ƒ`ch("../transform10/updatenmls")` · `updateaffectednmls` = ƒ`ch("../transform10/updateaffectednmls")` · `vlength` = ƒ`ch("../transform10/vlength")` · `invertxform` = ƒ`ch("../transform10/invertxform")` · `addattrib` = ƒ`ch("../transform10/addattrib")` · `outputattrib` = ƒ`chs("../transform10/outputattrib")` · `outputmerge` = ƒ`ch("../transform10/outputmerge")`

#### `/CreateBldBase/FootprintRoundCorner/mirror2` — `mirror`
- inputs: 0 ← `transform11`
- comment: Referenced from mirror1
- parms: `group` = ƒ`chs("../mirror1/group")` · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = ƒ`ch("../mirror1/originx")` ƒ`ch("../mirror1/originy")` ƒ`ch("../mirror1/originz")` · `dir` = ƒ`ch("../mirror1/dirx")` ƒ`ch("../mirror1/diry")` ƒ`ch("../mirror1/dirz")` · `dist` = ƒ`ch("../mirror1/dist")` · `reversenml` = ƒ`ch("../mirror1/reversenml")` · `keepOriginal` = ƒ`ch("../mirror1/keepOriginal")` · `consolidatepts` = ƒ`ch("../mirror1/consolidatepts")` · `consolidatetol` = ƒ`ch("../mirror1/consolidatetol")` · `consolidateunshared` = "on" · `createoutputgroup` = ƒ`ch("../mirror1/createoutputgroup")` · `outputgroup` = ƒ`chs("../mirror1/outputgroup")`

#### `/CreateBldBase/FootprintRoundCorner/switch2` — `switch`
- inputs: 0 ← `mirror2`; 1 ← `transform11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/CreateBldBase/FootprintRoundCorner/output1` — `output` [display, render]
- inputs: 0 ← `switch2`
- parms: `outputidx` = 1

### Network `/CreateBldBase/FootprintRoundCorner/CurvePreperation` (14 nodes, context Sop)

- dots: __dot1 ← convert1 0 1

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/add11` — `add`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/convert1` — `convert`
- inputs: 0 ← `add11`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/join2` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/reverse1` — `reverse`
- inputs: 0 ← `join2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/ends1` — `ends`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/output0` — `output` [display, render]
- inputs: 0 ← `ends1`
- parms: `outputidx` = 0

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/delete2` — `delete`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3347)]: `group` = arc · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/convert3` — `convert`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/convert2` — `convert`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/resample1` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 44

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = arc · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/convert4` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/join3` — `join`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateBldBase/FootprintRoundCorner/CurvePreperation/merge1` — `merge`
- inputs: 0 ← `join3`; 1 ← `convert4`

### Network `/CreateBldBase/FootprintRound` (8 nodes, context Sop)


#### `/CreateBldBase/FootprintRound/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../BuildingDiameter")*0.5` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateBldBase/FootprintRound/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBldBase/FootprintRound/resample1` — `resample`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 5 · `dosegs` = "on" · `segs` = 20

#### `/CreateBldBase/FootprintRound/group1` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../circle1/scale")*10` 1 0.1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRound/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.01 1 ƒ`ch("../circle1/scale")*10` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintRound/color8` — `color`
- inputs: 0 ← `group2`
- parms: `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRound/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = "group2 group1" · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRound/output0` — `output` [display, render]
- inputs: 0 ← `color9`
- parms: `outputidx` = 0

### Network `/CreateBldBase/FootprintSquare1` (41 nodes, context Sop)


#### `/CreateBldBase/FootprintSquare1/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../BldCornerSize")` 0 0 · `pt2` = 0 0 ƒ`ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare1/color2` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/Corner_01` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`ch("../../../BuildingDepth")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare1/color8` — `color`
- inputs: 0 ← `add2`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare1/WallLeft` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` ƒ`ch("../add2/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")+ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")+ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")+ch("../../../BldCornerSize")` ƒ`ch("pt2y")` ƒ`ch("pt2z")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare1/color9` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/Corner_02` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt3x")` ƒ`ch("../add3/pt3y")` ƒ`ch("../add3/pt3z")` · `pt1` = ƒ`ch("../add6/pt3x")` ƒ`ch("../add6/pt3y")` ƒ`ch("../add6/pt3z")`

#### `/CreateBldBase/FootprintSquare1/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add5/pt1y")` ƒ`ch("../add5/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")+ch("../../../BldCornerSize")` · `pt3` = ƒ`ch("pt2x")-ch("../../../BldCornerSize")` ƒ`ch("pt2y")` ƒ`ch("pt2z")+ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare1/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt0x")+ch("../../../BldCornerSize")` ƒ`ch("../add1/pt0y")` ƒ`ch("../add1/pt0z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BuildingWidth")-ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/CreateBldBase/FootprintSquare1/merge4` — `merge` [display, render]
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `add7`; 4 ← `add6`; 5 ← `add5`

#### `/CreateBldBase/FootprintSquare1/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintSquare1/output0` — `output`
- inputs: 0 ← `transform8`
- parms: `outputidx` = 0

#### `/CreateBldBase/FootprintSquare1/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../BldCornerSize")` · `points` = 2 · `order` = 4

#### `/CreateBldBase/FootprintSquare1/color6` — `color`
- inputs: 0 ← `line1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/transform1` — `xform`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")-ch("../../../BldCornerSize")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../BuildingWidth")-(ch("../../../BldCornerSize")*2.0)` · `points` = ƒ`rint(ch("../../../BuildingWidth")/ch("../../../BaseModSize"))+1` · `order` = 4

#### `/CreateBldBase/FootprintSquare1/transform3` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BldCornerSize")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/color7` — `color`
- inputs: 0 ← `transform3`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/merge1` — `merge`
- inputs: 0 ← `color6`; 1 ← `color7`; 2 ← `transform1`

#### `/CreateBldBase/FootprintSquare1/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../BldCornerSize")` · `points` = 2 · `order` = 4

#### `/CreateBldBase/FootprintSquare1/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../../../BuildingDepth")-(ch("../../../BldCornerSize")*2.0)` · `points` = ƒ`rint(ch("../../../BuildingDepth")/ch("../../../BaseModSize"))+1` · `order` = 4

#### `/CreateBldBase/FootprintSquare1/transform4` — `xform`
- inputs: 0 ← `line4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../line3/dist")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/color1` — `color`
- inputs: 0 ← `line3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/transform5` — `xform`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../BuildingDepth")+ch("../../../BldCornerSize")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/color5` — `color`
- inputs: 0 ← `transform4`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/reverse1` — `reverse`
- inputs: 0 ← `color5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBldBase/FootprintSquare1/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `reverse1`; 2 ← `transform5`

#### `/CreateBldBase/FootprintSquare1/transform7` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBldBase/FootprintSquare1/transform6` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../BuildingDepth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/reverse3` — `reverse`
- inputs: 0 ← `transform6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBldBase/FootprintSquare1/merge3` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge1`; 2 ← `reverse2`; 3 ← `reverse3`

#### `/CreateBldBase/FootprintSquare1/transform9` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../BuildingWidth")` 0 0 · `r` = ƒ`ch("../../../BuildingDepth")` 0 0 · `s` = ƒ`ch("../../../BldCornerSize")` 1 1 · `scale` = 1

#### `/CreateBldBase/FootprintSquare1/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt3x")` ƒ`ch("../add3/pt3y")` ƒ`ch("../add3/pt3z")` · `pt1` = ƒ`ch("../add3/pt3x")` ƒ`ch("../add3/pt3y")` ƒ`ch("../add3/pt3z")`

#### `/CreateBldBase/FootprintSquare1/color10` — `color`
- inputs: 0 ← `add4`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/resample2` — `resample`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare1/WallFront` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/BaseFromCurve` (20 nodes, context Sop)

- dots: __dot1 ← IN 0 1

#### `/BaseFromCurve/IN` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseFromCurve/GF_ModBase` — `subnet`

#### `/BaseFromCurve/GF_MAIN_OUT` — `null`
- inputs: 0 ← `GF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseFromCurve/MF_ModBase` — `subnet`

#### `/BaseFromCurve/MF_MAIN_OUT` — `null`
- inputs: 0 ← `MF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseFromCurve/TF_ModBase` — `subnet` [display, render]

#### `/BaseFromCurve/TF_MAIN_OUT` — `null`
- inputs: 0 ← `TF_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseFromCurve/merge7` — `merge`
- inputs: 0 ← `GF_MAIN_OUT`; 1 ← `MF_MAIN_OUT`; 2 ← `TF_MAIN_OUT`

#### `/BaseFromCurve/CreateModGroupings` — `subnet`
- inputs: 0 ← `merge7`

#### `/BaseFromCurve/output0` — `output`
- inputs: 0 ← `CreateModGroupings`
- parms: `outputidx` = 0

#### `/BaseFromCurve/resample1` — `resample`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../BaseModSize")` · `dosegs` = "off" · `segs` = 10

#### `/BaseFromCurve/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.1 · `orient` = "y" · `freq` = 2 · `rows` = 12 · `cols` = 12 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/BaseFromCurve/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/BaseFromCurve/CornerPts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/BaseFromCurve/color1` — `color`
- inputs: 0 ← `CornerPts`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/BaseFromCurve/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CornerPts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/BaseFromCurve/CreateNUp` — `attribwrangle`
- inputs: 0 ← `color2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/BaseFromCurve/BLD_FOOTPRINT_IN` — `null`
- inputs: 0 ← `CreateNUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseFromCurve/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `IN`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/BaseFromCurve/BuildingTrimLineOut` — `null`
- inputs: 0 ← `CreateNUp1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/BaseFromCurve/GF_ModBase` (5 nodes, context Sop)


#### `/BaseFromCurve/GF_ModBase/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/BaseFromCurve/GF_ModBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../GF_FloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/BaseFromCurve/GF_ModBase/attribpromote1` — `attribpromote` [display, render]
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/BaseFromCurve/GF_ModBase/reverse1` — `reverse`
- inputs: 0 ← `attribpromote1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BaseFromCurve/GF_ModBase/output0` — `output`
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

### Network `/BaseFromCurve/MF_ModBase` (14 nodes, context Sop)


#### `/BaseFromCurve/MF_ModBase/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/BaseFromCurve/MF_ModBase/polyext_MidFloor` — `polyextrude::2.0`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../MidFloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/BaseFromCurve/MF_ModBase/extrudePlane` — `groupcreate`
- inputs: 0 ← `polyext_MidFloor`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/BaseFromCurve/MF_ModBase/delete1` — `delete`
- inputs: 0 ← `extrudePlane`
- parms [defaults: consensus(n=3347)]: `group` = extrudePlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/MF_ModBase/MF_walls` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 1 0 · `angle` = 0

#### `/BaseFromCurve/MF_ModBase/delete6` — `delete`
- inputs: 0 ← `extrudePlane`
- parms [defaults: consensus(n=3347)]: `group` = extrudePlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/MF_ModBase/merge6` — `merge`
- inputs: 0 ← `MF_walls`; 1 ← `delete6`

#### `/BaseFromCurve/MF_ModBase/delete4` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = "extrudePlane MF_transition" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/MF_ModBase/transform6` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BaseFromCurve/MF_ModBase/copy1` — `copyxform`
- inputs: 0 ← `transform6`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../NumOfFloor")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../../../MidFloorHeight")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/BaseFromCurve/MF_ModBase/attribpromote1` — `attribpromote`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/BaseFromCurve/MF_ModBase/transform1` — `xform`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../GF_FloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BaseFromCurve/MF_ModBase/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BaseFromCurve/MF_ModBase/output0` — `output` [display, render]
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

### Network `/BaseFromCurve/TF_ModBase` (12 nodes, context Sop)


#### `/BaseFromCurve/TF_ModBase/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/BaseFromCurve/TF_ModBase/transform4` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BaseFromCurve/TF_ModBase/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_MAIN_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BaseFromCurve/TF_ModBase/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../TopFloorHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_walls

#### `/BaseFromCurve/TF_ModBase/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../TopHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RF_roof · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_top

#### `/BaseFromCurve/TF_ModBase/attribpromote1` — `attribpromote`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/BaseFromCurve/TF_ModBase/reverse1` — `reverse`
- inputs: 0 ← `attribpromote1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BaseFromCurve/TF_ModBase/delete2` — `delete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3347)]: `group` = RF_roof · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/TF_ModBase/delete1` — `delete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3347)]: `group` = RF_roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/TF_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = extrudeFront1

#### `/BaseFromCurve/TF_ModBase/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `groupdelete1`

#### `/BaseFromCurve/TF_ModBase/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/BaseFromCurve/CreateModGroupings` (18 nodes, context Sop)

- dots: __dot2 ← BldBase 0 1

#### `/BaseFromCurve/CreateModGroupings/groupdelete1` — `groupdelete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront1 extrudeSide1 cornerPTS extrudeBack"

#### `/BaseFromCurve/CreateModGroupings/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/BaseFromCurve/CreateModGroupings/BldBase` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/BaseFromCurve/CreateModGroupings/delete9` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = BldBase · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/CreateModGroupings/delete12` — `delete`
- inputs: 0 ← `BldBase`
- parms [defaults: consensus(n=3347)]: `group` = BldBase · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/CreateModGroupings/partition1` — `partition`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/BaseFromCurve/CreateModGroupings/delete10` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/CreateModGroupings/delete11` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/BaseFromCurve/CreateModGroupings/color3` — `color`
- inputs: 0 ← `delete9`
- parms: `class` = 1 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/BaseFromCurve/CreateModGroupings/color1` — `color`
- inputs: 0 ← `delete10`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/BaseFromCurve/CreateModGroupings/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_128_0 color_255_255_0"

#### `/BaseFromCurve/CreateModGroupings/grouprename1` — `grouprename`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=17)]: `renames` = 4 · `enable1` = "on" · `grouptype1` = "any" · `group1` = GF_walls · `newname1` = GF_Corner · `conflict1` = "warn" · `enable2` = "on" · `grouptype2` = "any" · `group2` = MF_walls · `newname2` = MF_Corner · `conflict2` = "warn" · `enable3` = "on" · `grouptype3` = "any" · `group3` = TF_top · `newname3` = MF_Top · `conflict3` = "warn" · `enable4` = "on" · `grouptype4` = "any" · `group4` = TF_walls · `newname4` = TF_Corner · `conflict4` = "warn"

#### `/BaseFromCurve/CreateModGroupings/BldCorners` — `groupcreate`
- inputs: 0 ← `grouprename1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 -1 0 · `angle` = 0

#### `/BaseFromCurve/CreateModGroupings/groupdelete3` — `groupdelete`
- inputs: 0 ← `BldCorners`
- parms [defaults: consensus(n=1061)]: `group1` = color_255_0_0

#### `/BaseFromCurve/CreateModGroupings/merge1` — `merge`
- inputs: 0 ← `color3`; 1 ← `groupdelete2`; 2 ← `groupdelete3`

#### `/BaseFromCurve/CreateModGroupings/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/BaseFromCurve/CreateModGroupings/normal2` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/BaseFromCurve/CreateModGroupings/output0` — `output` [display, render]
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/ProtoPaneAttribs` · `snippet` (attribwrangle)
```c
// unit quad centred on origin in XY -> 0..1 UV0
v@uv = set(@P.x + 0.5, @P.y + 0.5, 0);
```

### `/ProtoPaneName` · `snippet` (attribwrangle)
```c
s@name = "WindowGlass";
s@unreal_material = chs("../UE_MAT_WindowGlass");
```

### `/CreateWindowPoints` · `snippet` (attribwrangle)
```c
// ---- GUARD --------------------------------------------------------------
// VEX returns 0 for a missing attribute, so without this the node silently emits
// every window reading variant 0 - geometry that looks fine with data that is not.
// Most common cause: MaterialStyle is not set to Unreal, so
// switch_UE_AttributesMaster bypasses PackAbandonedWindow and no custom data is
// ever authored upstream.
if (nprimitives(0) > 0 && !hasprimattrib(0, "unreal_per_instance_custom_data0")) {
    error("Window panes carry no unreal_per_instance_custom_data attributes. Set this asset's MaterialStyle parameter to Unreal - the UE attribute branch is currently bypassed, so every window would export as variant 0.");
}


// Each WindowGlass prim is one flat quad. Turn every pane into a single
// instancing point carrying orient/scale plus the full per-window payload,
// then delete the original geometry. CopyToPoints "Pack and Instance" then
// references ONE prototype detail for all of them -- the only thing that
// makes HoudiniEngine emit an ISM instead of N unique meshes.
int np = nprimitives(0);
vector Ps[]; vector4 ORs[]; vector SCs[];
float c0[],c1[],c2[],c3[],c4[],c5[];
int vv[],ll[],ss[],cw[]; float ww[],hh[]; string mm[];

for (int i = 0; i < np; i++) {
    int pts[] = primpoints(0, i);
    if (len(pts) != 4) continue;
    vector p0=point(0,"P",pts[0]), p1=point(0,"P",pts[1]);
    vector p2=point(0,"P",pts[2]), p3=point(0,"P",pts[3]);
    vector c   = (p0+p1+p2+p3) * 0.25;
    vector n   = normalize(prim_normal(0, i, 0.5, 0.5));
    vector up  = {0,1,0};
    vector tan = cross(up, n);
    tan = (length(tan) < 1e-4) ? set(1,0,0) : normalize(tan);
    vector bit = normalize(cross(n, tan));
    matrix3 m = set(tan, bit, n);          // proto = unit quad in XY facing +Z

    float w = float(prim(0,"win_width",  i));
    float h = float(prim(0,"win_height", i));

    append(Ps,  c);
    append(ORs, quaternion(m));
    append(SCs, set(w, h, 1.0));
    append(c0, float(prim(0,"unreal_per_instance_custom_data0", i)));
    append(c1, float(prim(0,"unreal_per_instance_custom_data1", i)));
    append(c2, float(prim(0,"unreal_per_instance_custom_data2", i)));
    append(c3, float(prim(0,"unreal_per_instance_custom_data3", i)));
    append(c4, float(prim(0,"unreal_per_instance_custom_data4", i)));
    append(c5, float(prim(0,"unreal_per_instance_custom_data5", i)));
    append(vv, int(prim(0,"win_variant",  i)));
    append(ll, int(prim(0,"win_lit",      i)));
    append(ss, int(prim(0,"win_seed",     i)));
    append(cw, int(prim(0,"win_colorway", i)));
    append(ww, w);
    append(hh, h);
    string mat = prim(0, "unreal_material", i);   // typed temp: prim()'s string
    append(mm, mat);                              // overload needs assignment context
}

for (int i = np-1; i >= 0; i--) removeprim(0, i, 1);   // drop the original panes

for (int j = 0; j < len(Ps); j++) {
    int pt = addpoint(0, Ps[j]);
    setpointattrib(0, "orient", pt, ORs[j]);
    setpointattrib(0, "scale",  pt, SCs[j]);
    setpointattrib(0, "unreal_per_instance_custom_data0", pt, c0[j]);
    setpointattrib(0, "unreal_per_instance_custom_data1", pt, c1[j]);
    setpointattrib(0, "unreal_per_instance_custom_data2", pt, c2[j]);
    setpointattrib(0, "unreal_per_instance_custom_data3", pt, c3[j]);
    setpointattrib(0, "unreal_per_instance_custom_data4", pt, c4[j]);
    setpointattrib(0, "unreal_per_instance_custom_data5", pt, c5[j]);
    setpointattrib(0, "unreal_num_custom_floats", pt, 6);
    setpointattrib(0, "unreal_output_name", pt, "WindowGlass");
    setpointattrib(0, "unreal_material", pt, mm[j]);
    setpointattrib(0, "name", pt, "WindowGlass");
    setpointattrib(0, "win_variant",  pt, vv[j]);
    setpointattrib(0, "win_lit",      pt, ll[j]);
    setpointattrib(0, "win_seed",     pt, ss[j]);
    setpointattrib(0, "win_colorway", pt, cw[j]);
    setpointattrib(0, "win_width",    pt, ww[j]);
    setpointattrib(0, "win_height",   pt, hh[j]);
}
```

### `/PromoteInstanceAttribs` · `snippet` (attribwrangle)
```c

// HoudiniEngine v3.0.7+ pulls PerInstanceCustomData from PRIMITIVE attributes on
// the packed prims, not point attributes. CopyToPoints leaves the payload on the
// points, so mirror it up. Each packed prim owns exactly one point, so this is 1:1
// and lossless. Point copies are left in place as insurance for older plugins.
int pt = primpoint(0, @primnum, 0);

i@unreal_num_custom_floats = point(0, "unreal_num_custom_floats", pt);
f@unreal_per_instance_custom_data0 = point(0, "unreal_per_instance_custom_data0", pt);
f@unreal_per_instance_custom_data1 = point(0, "unreal_per_instance_custom_data1", pt);
f@unreal_per_instance_custom_data2 = point(0, "unreal_per_instance_custom_data2", pt);
f@unreal_per_instance_custom_data3 = point(0, "unreal_per_instance_custom_data3", pt);
f@unreal_per_instance_custom_data4 = point(0, "unreal_per_instance_custom_data4", pt);
f@unreal_per_instance_custom_data5 = point(0, "unreal_per_instance_custom_data5", pt);

string nm  = point(0, "name", pt);                s@name = nm;
string onm = point(0, "unreal_output_name", pt);  s@unreal_output_name = onm;
string mat = point(0, "unreal_material", pt);     s@unreal_material = mat;

i@win_variant  = point(0, "win_variant",  pt);
i@win_lit      = point(0, "win_lit",      pt);
i@win_seed     = point(0, "win_seed",     pt);
i@win_colorway = point(0, "win_colorway", pt);
f@win_width    = point(0, "win_width",    pt);
f@win_height   = point(0, "win_height",   pt);

// ---- strip the point copies -------------------------------------------------
// The mirror above exists because HoudiniEngine reads PerInstanceCustomData from
// PRIMITIVE attributes (v3.0.7+, shipped with Houdini 21.0.729). Older plugins read
// points, but nothing running Houdini 22 can be that old - so the point copies are
// dead weight, and every one of them also becomes a stray primvar on the USD instance.
if (@primnum == 0) {
    removepointattrib(0, "unreal_num_custom_floats");
    removepointattrib(0, "unreal_per_instance_custom_data0");
    removepointattrib(0, "unreal_per_instance_custom_data1");
    removepointattrib(0, "unreal_per_instance_custom_data2");
    removepointattrib(0, "unreal_per_instance_custom_data3");
    removepointattrib(0, "unreal_per_instance_custom_data4");
    removepointattrib(0, "unreal_per_instance_custom_data5");
    removepointattrib(0, "unreal_output_name");
    removepointattrib(0, "unreal_material");
    removepointattrib(0, "win_variant");
    removepointattrib(0, "win_lit");
    removepointattrib(0, "win_seed");
    removepointattrib(0, "win_colorway");
    removepointattrib(0, "win_width");
    removepointattrib(0, "win_height");
    removepointattrib(0, "name");
}
```

### `/Classical/attribwrangle6` · `snippet` (attribwrangle)
```c
// UE export attributes.
//
// NOTE: do NOT write s@unreal_instance here. unreal_instance is HoudiniEngine's
// ATTRIBUTE-INSTANCING hook and must hold a real Unreal asset reference
// (e.g. "/Game/Path/SM_Thing.SM_Thing"). Writing @name into it ("WindowGlass",
// "PullBar", ...) gives the plugin an unresolvable asset, and it appears to
// abandon the whole output-naming pass with it - every component came back as
// "main_geo" instead of split by name. Removed 2026-08-13.
//
// unreal_output_name IS the correct per-name output split.

s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/Classical/PackWindowData` · `snippet` (attribwrangle)
```c

// ---- M_Window per-instance packing -----------------------------------
// Packs the 9 per-window fields into ONE float for PerInstanceCustomData[0].
// Bit layout is fixed by /Game/Building/Material/Window/M_Window:
//   1-2 RoomType | 3-5 RoomDimension | 6-7 Subsections | 8-12 RoomOrder
//   13-15 RoomID | 16 LightOn | 17-18 LightTemp | 19-20 RoomScale
//   21-23 BlindSelection.  Never pack above bit 23: float32 holds integers
//   exactly only to 2^24, and nothing downstream may lerp this value.

int pts[] = primpoints(0, @primnum);
if (len(pts) != 4) return;
vector p0 = point(0,"P",pts[0]), p1 = point(0,"P",pts[1]);
vector p2 = point(0,"P",pts[2]), p3 = point(0,"P",pts[3]);

// longest distance from p0 is the diagonal; the other two are the edges
float l1 = distance(p0,p1), l2 = distance(p0,p2), l3 = distance(p0,p3);
vector v1 = abs(normalize(p0-p1)), v2 = abs(normalize(p0-p2)), v3 = abs(normalize(p0-p3));
vector up = {0,1,0};
float diag = max(l1, max(l2, l3));
float w, h;
if      (l1 == diag) { if (dot(up,v2) < dot(up,v3)) { w=l2; h=l3; } else { w=l3; h=l2; } }
else if (l2 == diag) { if (dot(up,v1) < dot(up,v3)) { w=l1; h=l3; } else { w=l3; h=l1; } }
else                 { if (dot(up,v1) < dot(up,v2)) { w=l1; h=l2; } else { w=l2; h=l1; } }
f@win_width = w;  f@win_height = h;

// stable seed from the pane centroid: survives recooks, unique per window,
// independent of loop iteration numbers or prim ordering
vector c = (p0+p1+p2+p3) * 0.25;
float  s = c.x*12.9898 + c.y*78.233 + c.z*37.719;

// height class -> Room Dimension.  Thresholds are midpoints of the four
// classes this HDA emits (2.30 / 2.80 / 3.45 / 3.80) and shift if the
// floor-height parms change.
int dim = h < 2.55 ? 0 : (h < 3.13 ? 1 : (h < 3.63 ? 2 : 3));

float lit   = chf("lit_fraction");
int type    = min(int(rand(s + 11.3) * 4), 3);
int subs    = 0;
int order   = min(int(rand(s + 23.7) * 32), 31);
int roomid  = min(int(rand(s + 31.1) * 8), 7);
int lighton = (rand(s + 47.9) < lit) ? 1 : 0;
int temp    = min(int(rand(s + 53.3) * 4), 3);
int scale   = 0;
int blinds  = min(int(rand(s + 67.7) * 8), 7);

// VEX has no << operator, so shift by multiplying by powers of two.
// Fields never overlap, so + is equivalent to |.
int packed = type*2 + dim*8 + subs*64 + order*256 + roomid*8192
           + lighton*65536 + temp*131072 + scale*524288 + blinds*2097152;

f@unreal_per_instance_custom_data0 = float(packed);
i@unreal_num_custom_floats = 1;
```

### `/Classical/PackAbandonedWindow` · `snippet` (attribwrangle)
```c
// ---- M_Windows_Abandoned per-instance attributes ----------------------
// MULTI-FLOAT transport: one value per PerInstanceCustomData slot.
// Unlike PackWindowData (whose single-float bit layout is dictated by the
// City Sample shader's internal unpack), this shader is authored alongside
// this node, so nothing forces packing here. One value per slot means
// fields can grow without a re-cut and the material needs no unpack math.
//
//   slot 0  Variant   0 = Regular, 1 = Dusty, 2 = Boarded, 3 = Bricked
//   slot 1  LightOn   only meaningful when Variant == 0
//   slot 2  Seed      0-255, free texture/atlas variation
//   slot 3  Width     pane width, Houdini units
//   slot 4  Height    pane height, Houdini units
//   slot 5  Colorway  0-7, brick/board colour selection
//
// Variant numbering is ADDITIVE over the previous 3-value layout: Regular,
// Dusty and Boarded keep their old indices so already-baked window data
// stays valid. Set dusty_fraction = 0 to retire Dusty without renumbering.
//
// Self-contained: computes its own pane dimensions rather than inheriting
// win_width/win_height from PackWindowData, so this node works whether it
// runs downstream of that node or as a parallel switch branch.

int pts[] = primpoints(0, @primnum);
if (len(pts) != 4) return;
vector p0 = point(0,"P",pts[0]), p1 = point(0,"P",pts[1]);
vector p2 = point(0,"P",pts[2]), p3 = point(0,"P",pts[3]);

// longest distance from p0 is the diagonal; the other two are the edges
float l1 = distance(p0,p1), l2 = distance(p0,p2), l3 = distance(p0,p3);
vector v1 = abs(normalize(p0-p1)), v2 = abs(normalize(p0-p2)), v3 = abs(normalize(p0-p3));
vector up = {0,1,0};
float diag = max(l1, max(l2, l3));
float w, h;
if      (l1 == diag) { if (dot(up,v2) < dot(up,v3)) { w=l2; h=l3; } else { w=l3; h=l2; } }
else if (l2 == diag) { if (dot(up,v1) < dot(up,v3)) { w=l1; h=l3; } else { w=l3; h=l1; } }
else                 { if (dot(up,v1) < dot(up,v2)) { w=l1; h=l2; } else { w=l2; h=l1; } }

// stable seed from the pane centroid: survives recooks, unique per window,
// independent of prim ordering or loop iteration numbers
vector c = (p0+p1+p2+p3) * 0.25;
float  s = c.x*12.9898 + c.y*78.233 + c.z*37.719;

float dusty   = chf("dusty_fraction");
float boarded = chf("boarded_fraction");
float bricked = chf("bricked_fraction");
float lit     = chf("lit_fraction");

// one draw decides the variant, so the fractions partition cleanly and
// never overlap even if they sum to more than 1
float r = rand(s + 3.7);
int variant = 0;
if      (r < dusty)                     variant = 1;
else if (r < dusty + boarded)           variant = 2;
else if (r < dusty + boarded + bricked) variant = 3;

// only Regular windows can be lit - dusty, boarded and bricked stay dark
int lighton = (variant == 0 && rand(s + 91.3) < lit) ? 1 : 0;

int seed     = min(int(rand(s + 17.1) * 256), 255);
int colorway = min(int(rand(s + 43.9) * 8), 7);

// one value per slot - no packing, no bit math
f@unreal_per_instance_custom_data0 = float(variant);
f@unreal_per_instance_custom_data1 = float(lighton);
f@unreal_per_instance_custom_data2 = float(seed);
f@unreal_per_instance_custom_data3 = w;
f@unreal_per_instance_custom_data4 = h;
f@unreal_per_instance_custom_data5 = float(colorway);
i@unreal_num_custom_floats = 6;

// readable semantic attributes - the source of truth. Handy in the
// geometry spreadsheet, ignored by Unreal.
i@win_variant  = variant;
i@win_lit      = lighton;
i@win_seed     = seed;
i@win_colorway = colorway;
f@win_width    = w;
f@win_height   = h;
```

### `/Classical/CreateWallUV2` · `snippet` (attribwrangle)
```c

// ---- UV1 for M_Bldg_Block (PackedB block pattern) --------------------
// HoudiniEngine maps uv -> UV0 and **uv2 -> UV1**.  NEVER create a "uv1"
// attribute: the plugin shifts the whole numbering if it finds one
// (HoudiniEngineUtils.cpp:8229) and uv2 would land on UV2 instead.
//
// M_Bldg_Block reads UV1 with tiling 1.0/1.0 and builds running bond from
// it -- Floor() gives the course index, then alternate rows shift by 0.5.
// So UV1 is a BLOCK-GRID coordinate, not a normalised unwrap: integer
// steps are block boundaries.  A uvunwrap/uvlayout here would give exactly
// one block per face.  World position is used (not a per-face origin) so
// courses stay continuous around corners.
// T_Block_PackedB is 2:1, so keep width:height at 2:1 or blocks stretch.

float bw = chf("block_width");
float bh = chf("block_height");

vector n   = normalize(prim_normal(0, @primnum, 0.5, 0.5));   // outward
vector up  = {0,1,0};
vector tan = cross(up, n);
tan = (length(tan) < 1e-4) ? set(1,0,0) : normalize(tan);      // guard flat faces

int vs[] = primvertices(0, @primnum);
foreach (int v; vs) {
    vector p = point(0, "P", vertexpoint(0, v));
    setvertexattrib(0, "uv2", v, -1,
                    set(dot(p, tan)/bw, dot(p, up)/bh, 0));
}
```

### `/Classical/ProcessRoofs/magic` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/Classical/ProcessRoofs/magic1` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/Classical/ProcessRoofs/attribwrangle2` · `snippet` (attribwrangle)
```c
// Threshold parameters
float small_min  = chf("small_min");   // e.g. 1
float small_max  = chf("small_max");   // e.g. 9
float med_min    = chf("med_min");     // e.g. 9
float med_max    = chf("med_max");     // e.g. 39
float large_min  = chf("large_min");   // e.g. 40

float a = f@area;

// Defaults
s@name = "unassigned";
v@Cd   = {0.5, 0.5, 0.5};   // neutral gray for anything unmatched

// Small
if (a >= small_min && a < small_max)
{
    s@name = "small";
    v@Cd = {1,0,0};     // red
}
// Medium
else if (a >= med_min && a < med_max)
{
    s@name = "medium";
    v@Cd = {0,1,0};     // green
}
// Large
else if (a >= large_min)
{
    s@name = "large";
    v@Cd = {0,0,1};     // blue
}
```

### `/Classical/ProcessWalls/ProcessWalls/attribwrangle1` · `snippet` (attribwrangle)
```c
  // Attribute Wrangle — Run Over: Primitives — Group: @name=WindowGlass
  int vs[] = primvertices(0, @primnum);
  float umin=1e18, umax=-1e18, vmin=1e18, vmax=-1e18;
  foreach (int v; vs) {
      vector t = vertex(0, "uv", v);
      umin = min(umin, t.x); umax = max(umax, t.x);
      vmin = min(vmin, t.y); vmax = max(vmax, t.y);
  }
  float du = max(umax - umin, 1e-6), dv = max(vmax - vmin, 1e-6);
  foreach (int v; vs) {
      vector t = vertex(0, "uv", v);
      setvertexattrib(0, "uv", v, -1, set((t.x - umin)/du, (t.y - vmin)/dv, 0));
  }
```

### `/Classical/ProcessWalls/ProcessWalls/attribwrangle2` · `snippet` (attribwrangle)
```c
  // Attribute Wrangle — Run Over: Primitives — Group: @name=WindowGlass
  int vs[] = primvertices(0, @primnum);
  float umin=1e18, umax=-1e18, vmin=1e18, vmax=-1e18;
  foreach (int v; vs) {
      vector t = vertex(0, "uv", v);
      umin = min(umin, t.x); umax = max(umax, t.x);
      vmin = min(vmin, t.y); vmax = max(vmax, t.y);
  }
  float du = max(umax - umin, 1e-6), dv = max(vmax - vmin, 1e-6);
  foreach (int v; vs) {
      vector t = vertex(0, "uv", v);
      setvertexattrib(0, "uv", v, -1, set((t.x - umin)/du, (t.y - vmin)/dv, 0));
  }
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/CreateRandomID` · `snippet` (attribwrangle)
```c
int seed = chi("seed");

// Create a stable 3D vector input
vector base = @P * 1000.0 + set(seed * 0.1337, seed * 0.31415, seed * 0.2718);

// Turn random() output into a large stable integer
float r = random(base);

// Scale up and cast to int for ID
i@id = int(r * 2147483647); // 2^31-1, max positive 32-bit int
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/PrepWindowPoints/CreateSequentialID` · `snippet` (attribwrangle)
```c
addpointattrib(0, "SeqID", 0);

int n = npoints(0);

for (int i = 0; i < n; i++)
{
    setpointattrib(0, "SeqID", i, i, "set");
}
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/magic` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/MF_walls/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/magic` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/magic1` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/asign_instance_id` · `snippet` (attribwrangle)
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

### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/Classical/ProcessWalls/ProcessWalls/TF_top/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
