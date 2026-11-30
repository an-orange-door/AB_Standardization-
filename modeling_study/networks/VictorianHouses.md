# VictorianHouses 1.1 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.VictorianHouses.1.1.hda`
- extracted: `C:/abtmp/mx/VictorianHouses_1.1/AB_8_8Sop_1VictorianHouses_8_81.1`
- operator: `AB::VictorianHouses::1.1` label "AB Victorian Houses"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1422
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ABVictorianHouses` "AB Victorian Houses" label · default `AB Victorian Houses`
- `labelparm` "Message" label · default `A tool for making brownstone style of Apartments.`
- `sepparm24` "Spacer" separator · default ``
- `tool_mode_on` "Tool Mode" toggle · default `0`
- `UVLayoutOn` "UV Layout" toggle · default `0`
- `LightmapsOn` "Lightmaps On" toggle · default `0`
- `UdimOn` "UDIM On" toggle · default `1` · hidewhen `{ UVLayoutOn != 1 }`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `sepparm12` "Spacer" separator · default ``
- `BaseBuildingOptions` "Base Building Options" label · default `Base Building Options`
- `sepparm7` "Spacer" separator · default ``
- `BuildingWidth` "Building Width" integer · default `20` · range `1! 100` · hidewhen `{ BuildingShape == 4 }` · help: {
- `BuildingDepth` "Building Depth" integer · default `45` · range `1! 100` · hidewhen `{ BuildingShape == 4 }`
- `base_mod_size` "Base Module Size" integer · default `4` · range `1! 20`
- `BayWallDepth` "Bay Wall Depth" float · default `3` · range `0 10`
- `sepparm14` "Spacer" separator · default ``
- `FloorOptions` "Floor Options" label · default `Floor Options`
- `sepparm16` "Spacer" separator · default ``
- `LowerFloorHeight` "Lower Floor Height" integer · default `2` · range `1 10`
- `EntryFloorHeight` "Entry Floor Height" integer · default `5` · range `1 10`
- `MidFloorHeight` "Mid Floor Height" integer · default `4` · range `1 10`
- `MidFloorNumber` "Mid Floor Number" integer · default `2` · range `1 10`
- `TopFloorHeight` "Top Floor Height" integer · default `5` · range `1! 10`
- `TopHeight` "Top Height" integer · default `2` · range `0 10`
- `CornerOptions` "Corner Options" label · default `Corner Options`
- `sepparm13` "Spacer" separator · default ``
- `BldCornerSize` "Building Corner Size" float · default `3` · range `1 10`
- `BldCornerDepth` "Building Corner Depth" float · default `0.8` · range `0.0001! 1`
- `rows` "Rows" integer · default `20` · range `1! 50`
- `sepparm15` "Spacer" separator · default ``
- `sepparm18` "Spacer" separator · default ``
- `DoorOptions` "Door Options" label · default `Door Options`
- `sepparm17` "Spacer" separator · default ``
- `RS_DoorStyle` "Door Style" ordinal · default `3` · menu: 0 `0` Single Light, 1 `1` Multi Light, 2 `3` Paneled
- `RS_HandleStyle` "Handle Style" ordinal · default `0` · menu: 0 `0` Knob, 1 `1` Lever, 2 `2` Knob Fancy, 3 `` Lever Antique
- `handle_side` "Handle Position" ordinal · default `0` · menu: 0 `0` Right, 1 `1` Left
- `InsetDoorDepth` "Inset Door Depth" float · default `0.5` · range `0.01 2`
- `WinWallSides2` "Door Wall Sides" float · default `1` · range `0.0001! 4`
- `sepparm6` "Spacer" separator · default ``
- `WindowSizingOptions` "Window Sizing Options" label · default `Window Sizing Options`
- `sepparm` "Spacer" separator · default ``
- `WinWallSides` "Window Wall Sides" float · default `1` · range `0.0001! 4` · help: This is the amount of space between the side edges of the module to the window. This is an even number on both sides. If your base module is 5 units and your Window Wall Side is 1 unit then your window width would be 3.
- `win_wall_open_z` "Window Depth" float · default `0.5` · range `0.01 10`
- `WinWallBaseHeight` "Below Win Height" float · default `1` · range `0.0001 2` · help: This defines the amount of space from the bottom of the module to the bottom of the window opening.
- `AboveWindowHeight` "Above Win Height" float · default `1` · range `0.0001 2` · help: This defines the amount of space from the top of the module to the top of the window opening.
- `sepparm2` "Spacer" separator · default ``
- `GroundFloorWindowOptions` "Ground Floor Window Options" label · default `Ground Floor Window Options`
- `sepparm3` "Spacer" separator · default ``
- `bld_mod_size` "Building Mod Size" integer · default `10` · range `1! 100` · invisible `yes`
- `CasingDepth3` "Wall Opening Depth" float · default `1` · range `0.01 1` · hidewhen `{ WindowShape == 2 }`
- `CasingWidth3` "Casing Width" float · default `0.05` · range `0.01! 0.05` · hidewhen `{ WindowShape != 0 }`
- `WinFrameWidthRect3` "Frame Width" float · default `0.15` · range `0.0001 0.2` · hidewhen `{ WindowShape != 0 }`
- `SK_WinFrameDepthRect3` "Frame Depth" float · default `0.1` · range `0.0001! 0.2` · hidewhen `{ WindowShape != 0 }`
- `sepparm8` "Spacer" separator · default ``
- `MidFloorWindowOptions` "Mid Floor Window Options" label · default `Mid Floor Window Options`
- `sepparm20` "Spacer" separator · default ``
- `WindowShape4` "Window Shape" ordinal · default `0` · menu: 0 `0` Rectangle, 1 `1` Round Top, 2 `2` Bay
- `CasingDepth2` "Wall Opening Depth" float · default `0.3` · range `0.01 1` · hidewhen `{ WindowShape == 2 }`
- `CasingWidth2` "Casing Width" float · default `0.02` · range `0.01! 0.05` · hidewhen `{ WindowShape != 0 }`
- `WinFrameWidthRect2` "Frame Width" float · default `0.08` · range `0.0001 0.2` · hidewhen `{ WindowShape != 0 }`
- `SK_WinFrameDepthRect2` "Frame Depth" float · default `0.1` · range `0.0001! 0.2` · hidewhen `{ WindowShape != 0 }`
- `sepparm10` "Spacer" separator · default ``
- `TopFloorWindowOptions` "Top Floor Window Options" label · default `Top Floor Window Options`
- `sepparm21` "Spacer" separator · default ``
- `WindowShape2` "Window Shape" ordinal · default `0` · menu: 0 `0` Rectangle, 1 `1` Round Top, 2 `2` Bay
- `CasingDepth4` "Wall Opening Depth" float · default `1` · range `0.01 1` · hidewhen `{ WindowShape == 2 }`
- `CasingWidth4` "Casing Width" float · default `0.05` · range `0.01! 0.05` · hidewhen `{ WindowShape != 0 }`
- `WinFrameWidthRect4` "Frame Width" float · default `0.15` · range `0.0001 0.2` · hidewhen `{ WindowShape != 0 }`
- `SK_WinFrameDepthRect4` "Frame Depth" float · default `0.1` · range `0.0001! 0.2` · hidewhen `{ WindowShape != 0 }`
- `sepparm11` "Spacer" separator · default ``
- `RoofOptions` "Roof Options" label · default `Roof Options`
- `sepparm22` "Spacer" separator · default ``
- `RoofStyle` "Roof Style" ordinal · default `1` · menu: 0 `0` Flat, 1 `1` Peaked
- `AddCornice` "Add Cornice" toggle · default `1`
- `AddCorniceFacade` "Facade Cornice Only" toggle · default `1`
- `PeakHeight` "Peak Height" float · default `6` · range `0 10` · hidewhen `{ RoofStyle != 1 }`
- `sepparm4` "Spacer" separator · default ``
- `ColorOptions` "Color Options" label · default `Color Options`
- `sepparm5` "Spacer" separator · default ``
- `RS_DoorFrameColor` "Door Frame" color size 3 · default `0.46 0.4 0.34` · range `0 1`
- `RS_DoorGlassColor` "Door Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1`
- `MainWallColor` "Main Walls" color size 3 · default `0.7 0.7 0.7` · range `0 1`
- `CorniceColor` "Cornice Color" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `FrontFenceColor` "Front Fence Color" color size 3 · default `0.025 0.025 0.025` · range `0 1`
- `TrimColor01` "Trim Color 01" color size 3 · default `0 0.25 0.5` · range `0 1`
- `CasementColor` "Casement" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `FrameColor` "Frame" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `GlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1`
- `WindowTrimColor` "Window Trim" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `CornerTrimColor` "Corner Trim Color" color size 3 · default `0.2568 0.2784 0.3` · range `0 1`
- `FrontStepColor` "Step Color" color size 3 · default `0.333 0.333 0.333` · range `0 1`

## Node type census

`delete` 195, `groupcreate` 106, `color` 92, `merge` 91, `null` 90, `object_merge` 71, `xform` 68, `groupdelete` 58, `attribdelete` 49, `output` 43, `add` 42, `fuse::2.0` 37, `normal` 36, `subnet` 35, `block_begin` 31, `polyextrude::2.0` 29, `switch` 29, `block_end` 29, `attribcreate::2.0` 27, `resample` 27, `grouprange` 24, `knife` 22, `copytopoints::2.0` 17, `AB::GroupWalls::2.0` 16, `convert` 14, `attribwrangle` 13, `sort` 12, `AB::WindowsCreateCopies::2.0` 11, `facet` 9, `uvunwrap` 8, `divide` 8, `grid` 7, `AB::WindowGenerator::3.1` 7, `clip::2.0` 7, `groupexpression` 6, `reverse` 5, `bound` 5, `connectivity` 4, `attribpromote` 4, `carve` 4, `copyxform` 4, `join` 3, `uvlayout::3.0` 2, `uvflatten::3.0` 2, `skin` 2, `sweep::2.0` 2, `AB::FancyCurves::2.0` 2, `primitive` 2, `mirror` 2, `uvtransform::2.0` 1, `AB::DoorsCreateCopies::1.0` 1, `AB::DoorGenerator::4.0` 1, `line` 1, `polywire` 1, `AB::BuildingLightGenerator::2.0` 1, `orientalongcurve` 1, `sphere` 1, `circle` 1, `ends` 1, `polyfill` 1, `pack` 1

## Nested HDA types used

- `AB::GroupWalls::2.0` ×16
- `AB::WindowsCreateCopies::2.0` ×11
- `AB::WindowGenerator::3.1` ×7
- `AB::FancyCurves::2.0` ×2
- `AB::DoorsCreateCopies::1.0` ×1
- `AB::DoorGenerator::4.0` ×1
- `AB::BuildingLightGenerator::2.0` ×1

## Networks

### Network `/ (asset root)` (16 nodes, context Sop)


#### `/ProcessWalls` — `subnet`

#### `/ProcessRoofs` — `subnet`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallsOut

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofOut

#### `/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/attdel_USE_COLOR` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `vtxdel` = Cd

#### `/switch_ColorOff` — `switch`
- inputs: 0 ← `attdel_USE_COLOR`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/null2` — `null`
- inputs: 0 ← `switch_ColorOff`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/pack1` — `pack`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/switch1` — `switch` [display, render]
- inputs: 0 ← `null2`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CreateBldBase` — `subnet`

#### `/BuildingBaseOut` — `null`
- inputs: 0 ← `CreateBldBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofOut` — `null`
- inputs: 0 ← `ProcessRoofs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallsOut` — `null`
- inputs: 0 ← `ProcessWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BuildingTrimLine` — `null`
- inputs: 0 ← `CreateBldBase` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls` (7 nodes, context Sop)


#### `/ProcessWalls/ProcessCorners` — `subnet`

#### `/ProcessWalls/ProcessWalls` — `subnet`

#### `/ProcessWalls/merge3` — `merge` [display, render]
- inputs: 0 ← `ProcessCorners`; 1 ← `ProcessWalls`

#### `/ProcessWalls/normal1` — `normal`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/ProcessWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/ProcessWalls/BuildingBaseIn` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessCorners` (89 nodes, context Sop)

- dots: __dot1 ← switch1 0 1; __dot2 ← group1 0 1
- network boxes: `__netbox1`

#### `/ProcessWalls/ProcessCorners/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseIn

#### `/ProcessWalls/ProcessCorners/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = *Corner* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN1", D_ZSIZE)` ƒ`bbox("../IN1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = ƒ`ch("../../../rows")` · `cols` = 2

#### `/ProcessWalls/ProcessCorners/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN1", D_ZSIZE)` ƒ`bbox("../IN1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 4

#### `/ProcessWalls/ProcessCorners/switch4` — `switch`
- inputs: 0 ← `grid1`; 1 ← `grid3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ProcessWalls/ProcessCorners/CornerDetails1` — `grouprange`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/ProcessWalls/ProcessCorners/CornerFacesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CornerFacesOut

#### `/ProcessWalls/ProcessCorners/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `CornerFacesIn`

#### `/ProcessWalls/ProcessCorners/delete2` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/fuse5` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/fuse7` — `fuse::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/connectivity1` — `connectivity`
- inputs: 0 ← `fuse7`

#### `/ProcessWalls/ProcessCorners/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessCorners/IN1` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessCorners/normal1` — `normal`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessCorners/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessCorners/fuse8` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessCorners/attribdelete3` — `attribdelete`
- inputs: 0 ← `fuse8`
- parms: `primdel` = Cd

#### `/ProcessWalls/ProcessCorners/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessCorners/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `CornerDetails1`; 1 ← `groupdelete3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessCorners/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessWalls/ProcessCorners/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN2", D_XSIZE)` ƒ`bbox("../IN2", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = ƒ`ch("../grid1/rows")` · `cols` = 2

#### `/ProcessWalls/ProcessCorners/grid4` — `grid`
- comment: Referenced from grid3
- parms [defaults: consensus(n=220)]: `type` = ƒ`ch("../grid3/type")` · `surftype` = ƒ`ch("../grid3/surftype")` · `orient` = ƒ`ch("../grid3/orient")` · `size` = ƒ`ch("../grid3/sizex")` ƒ`ch("../grid3/sizey")` · `t` = ƒ`ch("../grid3/tx")` ƒ`ch("../grid3/ty")` ƒ`ch("../grid3/tz")` · `r` = ƒ`ch("../grid3/rx")` ƒ`ch("../grid3/ry")` ƒ`ch("../grid3/rz")` · `rows` = ƒ`ch("../grid3/rows")` · `cols` = ƒ`ch("../grid3/cols")` · `orderu` = ƒ`ch("../grid3/orderu")` · `orderv` = ƒ`ch("../grid3/orderv")` · `interpu` = ƒ`ch("../grid3/interpu")` · `interpv` = ƒ`ch("../grid3/interpv")`

#### `/ProcessWalls/ProcessCorners/switch5` — `switch`
- inputs: 0 ← `grid2`; 1 ← `grid4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch4/input")`

#### `/ProcessWalls/ProcessCorners/CornerDetails2` — `grouprange`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/ProcessWalls/ProcessCorners/delete3` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/fuse6` — `fuse::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/connectivity2` — `connectivity`
- inputs: 0 ← `fuse6`

#### `/ProcessWalls/ProcessCorners/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessWalls/ProcessCorners/IN2` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessCorners/normal2` — `normal`
- inputs: 0 ← `IN2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessCorners/transform2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessCorners/fuse9` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessCorners/attribdelete4` — `attribdelete`
- inputs: 0 ← `fuse9`
- parms: `primdel` = Cd

#### `/ProcessWalls/ProcessCorners/groupdelete6` — `groupdelete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessCorners/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `CornerDetails2`; 1 ← `groupdelete6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessCorners/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessWalls/ProcessCorners/merge2` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end2`

#### `/ProcessWalls/ProcessCorners/delete9` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = "CornerDetails1 CornerDetails2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/fuse12` — `fuse::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/connectivity4` — `connectivity`
- inputs: 0 ← `fuse12`

#### `/ProcessWalls/ProcessCorners/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessWalls/ProcessCorners/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../BldCornerDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessCorners/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.1 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessCorners/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/ProcessWalls/ProcessCorners/foreach_end4` — `block_end`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessWalls/ProcessCorners/delete8` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = "CornerDetails1 CornerDetails2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/fuse11` — `fuse::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/connectivity3` — `connectivity`
- inputs: 0 ← `fuse11`

#### `/ProcessWalls/ProcessCorners/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessWalls/ProcessCorners/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude6/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessCorners/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../polyextrude5/dist")` · `inset` = ƒ`ch("../polyextrude5/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessCorners/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/ProcessWalls/ProcessCorners/foreach_end3` — `block_end`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessWalls/ProcessCorners/merge5` — `merge` [display, render]
- inputs: 0 ← `foreach_end4`; 1 ← `foreach_end3`

#### `/ProcessWalls/ProcessCorners/normal3` — `normal`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessCorners/attribdelete6` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `primdel` = class · `dtldel` = "coverage numnonpacked"

#### `/ProcessWalls/ProcessCorners/ExtrudedCornerSidesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ExtrudedCornerSidesOut

#### `/ProcessWalls/ProcessCorners/attribdelete5` — `attribdelete`
- inputs: 0 ← `ExtrudedCornerSidesIn`
- parms: `primdel` = Cd

#### `/ProcessWalls/ProcessCorners/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessWalls/ProcessCorners/merge6` — `merge`
- inputs: 0 ← `attribdelete6`; 1 ← `uvunwrap2`

#### `/ProcessWalls/ProcessCorners/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/ProcessWalls/ProcessCorners/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessCorners/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `primdel` = Cd · `dtldel` = "coverage numnonpacked"

#### `/ProcessWalls/ProcessCorners/color1` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../CornerTrimColorr")` ƒ`ch("../../../CornerTrimColorg")` ƒ`ch("../../../CornerTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessCorners/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Corners

#### `/ProcessWalls/ProcessCorners/normal4` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessCorners/output0` — `output`
- inputs: 0 ← `normal4`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessCorners/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/group1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/ProcessWalls/ProcessCorners/knife1` — `knife`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 4 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessCorners/knife7` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0.64 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessCorners/knife6` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0.64 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessCorners/fuse1` — `fuse::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/fuse3` — `fuse::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/groupdelete5` — `groupdelete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessCorners/GF_Base` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessCorners/knife5` — `knife`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 4 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessCorners/knife4` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../ProcessWalls/EntryLevelWalls/UpperWalls/AboveWallsDetails/knife1/originy")` 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessCorners/merge1` — `merge`
- inputs: 0 ← `knife7`; 1 ← `GF_Base`; 2 ← `knife4`

#### `/ProcessWalls/ProcessCorners/fuse4` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessCorners/OUT_CORNERS` — `null`
- inputs: 0 ← `fuse4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessCorners/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `OUT_CORNERS`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../BldCornerDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessCorners/switch1` — `switch`
- inputs: 0 ← `OUT_CORNERS`; 1 ← `polyextrude2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessCorners/delete10` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/switch3` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `delete10`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessCorners/delete11` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessCorners/ExtrudedCornerSidesOut` — `null`
- inputs: 0 ← `delete11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessCorners/CornerFacesOut` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessWalls` (10 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/LowerWalls` — `subnet`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls` — `subnet`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls` — `subnet`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls` — `subnet`

#### `/ProcessWalls/ProcessWalls/TopWalls` — `subnet` [display, render]

#### `/ProcessWalls/ProcessWalls/merue3` — `merge`
- inputs: 0 ← `LowerWalls`; 1 ← `EntryLevelWalls`; 2 ← `MidFloorWalls`; 3 ← `TopFloorWalls`; 4 ← `TopWalls`

#### `/ProcessWalls/ProcessWalls/CleanUp` — `subnet`
- inputs: 0 ← `merue3`

#### `/ProcessWalls/ProcessWalls/output0` — `output`
- inputs: 0 ← `CleanUp`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/CreateBaseWalls` — `subnet`

#### `/ProcessWalls/ProcessWalls/WallsOut` — `null`
- inputs: 0 ← `CreateBaseWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessWalls/LowerWalls` (10 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/LowerWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/ProcessWalls/ProcessWalls/LowerWalls/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "LowerFloorFront LowerFloorSides LowerFloorBack" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/LowerWalls/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/LowerWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/LowerWalls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Walls

#### `/ProcessWalls/ProcessWalls/LowerWalls/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/ProcessWalls/ProcessWalls/LowerWalls/knife1` — `clip::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/LowerWalls/normal1` — `normal` [display, render]
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/LowerWalls/LowerWallsOut` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/LowerWalls/output0` — `output`
- inputs: 0 ← `LowerWallsOut`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls` (103 nodes, context Sop)

- dots: __dot1 ← WindowsCreateCopies1 0 1; __dot2 ← object_merge1 0 1; __dot3 ← attribdelete10 0 1; __dot4 ← attribdelete7 0 1; __dot5 ← attribdelete11 0 1; __dot6 ← EntryLevelSidesBayIn1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete1` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelFrontIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelFrontOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelSidesOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelBack

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color10` — `color`
- inputs: 0 ← `EntryLevelSidesIn1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../BuildingTrimLine

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform3` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../EntryFloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/FancyCurves1` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `CurveStyle` = "5" · `planeSet` = "0" · `sepparm` =  · `sepparm2` =  · `TrimHeight` = 0.388

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform4` — `xform`
- inputs: 0 ← `FancyCurves1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../FancyCurves1/TrimHeight")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/sweep1` — `sweep::2.0`
- inputs: 0 ← `orientalongcurve1`; 1 ← `transform4`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color11` — `color`
- inputs: 0 ← `sweep1`
- parms: `class` = 3 · `color` = 0 0.4274509847164154 0.9843137264251709 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/Trim` — `attribcreate::2.0`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/UpperTrimOut` — `null`
- inputs: 0 ← `Trim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge7` — `merge`
- inputs: 0 ← `EntryLevelFrontIn`; 1 ← `EntryLevelSidesIn`; 2 ← `color10`; 3 ← `UpperTrimOut`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete4` — `attribdelete`
- inputs: 0 ← `merge7`
- parms: `ptdel` = "height width" · `primdel` = "Cd copynum"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/normal3` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/output0` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls` — `subnet`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color2` — `color`
- inputs: 0 ← `delete5`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../../../../CasingDepth3")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../CasingWidth3")` · `WinFrameWidthRect` = ƒ`ch("../../../../WinFrameWidthRect3")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../SK_WinFrameDepthRect3")` · `sepparm3` =  · `ExteriorTrimWidth` = 0.25 · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `NumberOfWindowSides` = 3 · `BayWallOpeningWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)+(ch("../../../../WinWallSides")*0.4)` · `BayWallOpeningHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform2` — `xform`
- inputs: 0 ← `WindowGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.1 ƒ`ch("../WindowsCreateCopies1/win_wall_open_z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowWallsOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color1` — `color`
- inputs: 0 ← `object_merge3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `color1`
- parms: `win_wall_open_z` = 0.5 · `WinWallSides` = 1 · `WinWallBaseHeight` = 1 · `AboveWindowHeight` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete6` — `delete`
- inputs: 0 ← `WindowsCreateCopies1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/normal2` — `normal`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform1` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge1` — `merge`
- inputs: 0 ← `color2`; 1 ← `attribdelete3`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `CreateDoorWalls`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 20 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelFrontWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete4` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = DoorWalls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowWallsOut` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete3` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = DoorWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/DoorWallsOut` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts` — `subnet`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/DoorWallAttatchPts` — `null`
- inputs: 0 ← `ProcessDoorWallAttatchPts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/LowerWallsOut1` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelFrontWalls` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowBaseIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelWindowWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete12` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color4` — `color`
- inputs: 0 ← `delete12`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete7` — `attribdelete`
- inputs: 0 ← `WindowBaseIn3`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete11` — `delete`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color8` — `color`
- inputs: 0 ← `delete11`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete8` — `attribdelete`
- inputs: 0 ← `color8`
- parms: `primdel` = name

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowsMiddleFloors

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge6` — `merge`
- inputs: 0 ← `color4`; 1 ← `attribcreate3`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/normal6` — `normal`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete11` — `attribdelete`
- inputs: 0 ← `normal6`
- parms: `ptdel` = id

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete9` — `delete`
- inputs: 0 ← `attribdelete11`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete9` — `attribdelete`
- inputs: 0 ← `delete9`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge5` — `merge`
- inputs: 0 ← `attribdelete9`; 1 ← `(__dot3)`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/switch5` — `switch`
- inputs: 0 ← `(__dot5)`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesBayOut1` — `null`
- inputs: 0 ← `switch5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowBaseIn4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelWindowWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete10` — `delete`
- inputs: 0 ← `WindowBaseIn4`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_begin3` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/normal5` — `normal`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform6` — `xform`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowGenerator2` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_begin4", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin4", 0, "height", 0)` · `sepparm` =  · `sepparm3` =  · `ExteriorTrimWidth` = 0.25 · `TopTrimDetailDepth` = 0.1 · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform5` — `xform`
- inputs: 0 ← `WindowGenerator2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../WindowsCreateCopies2/win_wall_open_z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_end4` — `block_end`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_begin4` — `block_begin`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform5`; 1 ← `foreach_begin4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribdelete10` — `attribdelete`
- inputs: 0 ← `foreach_end3`
- parms: `ptdel` = "height width id"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "GroundFloorSides EntryLevelSides" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete7` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelEndWalls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete13` — `delete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelEveryOtherBay · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/switch1` — `switch`
- inputs: 0 ← `delete2`; 1 ← `delete13`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowsCreateCopies2` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `switch1`
- parms: `win_wall_open_z` = 0.5 · `WinWallSides` = ƒ`ch("../../../../WinWallSides")` · `WinWallBaseHeight` = 1 · `AboveWindowHeight` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelWindowWalls` — `null`
- inputs: 0 ← `WindowsCreateCopies2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete14` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelEveryOtherBay · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowsCreateCopies3` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete14`
- parms: `AddInsetWindows` = "off" · `win_wall_open_z` = 0.5 · `WinWallSides` = ƒ`ch("../../../../WinWallSides")+.2` · `WinWallBaseHeight` = ƒ`ch("../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSolidWalls` — `null`
- inputs: 0 ← `WindowsCreateCopies3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelSolidWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesBayIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../EntryLevelSidesBayOut1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/color9` — `color`
- inputs: 0 ← `object_merge4`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/groupdelete2` — `groupdelete`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/Walls` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge3` — `merge`
- inputs: 0 ← `EntryLevelSidesBayIn1`; 1 ← `Walls`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/switch3` — `switch`
- inputs: 0 ← `(__dot6)`; 1 ← `merge3`
- comment: Referenced from switch1
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/merge4` — `merge`
- inputs: 0 ← `LowerWallsOut1`; 1 ← `DoorWallAttatchPts`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelFrontOut` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesOut` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/delete15` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = " EntryLevelBack" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Walls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelBack` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls` (12 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DoorWallsOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1` — `AB::DoorsCreateCopies::1.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- inputs: 0 ← `object_merge1`
- parms: `InsetDoorDepth` = ƒ`ch("../../../../../InsetDoorDepth")` · `WinWallSides` = ƒ`ch("../../../../../WinWallSides2")` · `WinWallBaseHeight` = 1.199 · `AboveWindowHeight` = ƒ`ch("../../MD_WindowsCreateCopies1/AboveWindowHeight")` · `color` = ƒ`ch("../../../../../MainWallColorr")` ƒ`ch("../../../../../MainWallColorg")` ƒ`ch("../../../../../MainWallColorb")` · `handle_side` = ƒ`ch("../../../../../handle_side")` · `RS_HandleStyle` = ƒ`ch("../../../../../RS_HandleStyle")` · `RS_DoorStyle` = ƒ`ch("../../../../../RS_DoorStyle")` · `RS_DoorFrameColor` = ƒ`ch("../../../../../RS_DoorFrameColorr")` ƒ`ch("../../../../../RS_DoorFrameColorg")` ƒ`ch("../../../../../RS_DoorFrameColorb")` · `RS_DoorGlassColor` = ƒ`ch("../../../../../RS_DoorGlassColorr")` ƒ`ch("../../../../../RS_DoorGlassColorg")` ƒ`ch("../../../../../RS_DoorGlassColorb")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `DoorsCreateCopies1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/switch1` — `switch`
- inputs: 0 ← `DoorsCreateCopies1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../UVLayoutOn")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `uvtransform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../UdimOn")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/attribdelete3` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = N · `dtldel` = "coverage numnonpacked"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/merge1` — `merge`
- inputs: 0 ← `CeateSteps`; 1 ← `attribdelete3`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/normal3` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/output0` — `output` [display, render]
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `StairCalculation` = ƒ`rint(ch("../../../../../LowerFloorHeight")/.15)`
- spare parms: `copyinput`, `cacheinput`, `StairCalculation`

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps` (116 nodes, context Sop)

- dots: __dot1 ← PlatformOut 0 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_end3` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform1` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs` — `subnet`
- inputs: 0 ← `transform1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/OUT_COMBINED` — `null`
- inputs: 0 ← `foreach_end3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/fuse1` — `fuse::2.0`
- inputs: 0 ← `OUT_COMBINED`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_begin4` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/normal6` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform4` — `xform`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_end6` — `block_end`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform6` — `xform`
- inputs: 0 ← `CreateWindowWallDivs`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_WindowPlaneCreate` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `foreach_WindowPlaneCreate`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/convert1` — `convert`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform16` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/PlatformOut` — `null`
- inputs: 0 ← `transform16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/carve1` — `carve`
- inputs: 0 ← `PlatformOut`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete2` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform7` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.15 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.3 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `transform7`; 2 ← `transform8`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge2` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `skin1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/convert3` — `convert`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert3`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/copy1` — `copyxform`
- inputs: 0 ← `skin1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../CONTROL/StairCalculation")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 -0.15 0.3 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/convert2` — `convert`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife1` — `knife`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete6` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup`(ch("../copy1/ncy")-1) · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete7` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup`(ch("../copy1/ncy")-1) · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/TopPiece` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete8` — `delete`
- inputs: 0 ← `TopPiece`
- parms [defaults: consensus(n=3347)]: `group` = TopPiece · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform18` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-bbox("../TopPiece", D_YSIZE)` ƒ`bbox("../TopPiece", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge12` — `merge`
- inputs: 0 ← `TopPiece`; 1 ← `transform18`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge3` — `merge`
- inputs: 0 ← `attribdelete1`; 1 ← `delete6`; 2 ← `merge12`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/reverse3` — `reverse`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife8` — `knife`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/carve3` — `carve`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/null2` — `null`
- inputs: 0 ← `carve3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/reverse2` — `reverse`
- inputs: 0 ← `null2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/resample2` — `resample`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge4` — `merge`
- inputs: 0 ← `delete2`; 1 ← `transform8`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/skin2` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/copy2` — `copyxform`
- inputs: 0 ← `skin2`
- comment: Referenced from copy1
- parms: `sourcegroup` = ƒ`chs("../copy1/sourcegroup")` · `sourcegrouptype` = ƒ`ch("../copy1/sourcegrouptype")` · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = ƒ`ch("../copy1/pack")` · `pivot` = ƒ`ch("../copy1/pivot")` · `viewportlod` = ƒ`ch("../copy1/viewportlod")` · `xOrd` = ƒ`ch("../copy1/xOrd")` · `rOrd` = ƒ`ch("../copy1/rOrd")` · `t` = ƒ`ch("../copy1/tx")` ƒ`ch("../copy1/ty")` ƒ`ch("../copy1/tz")` · `r` = ƒ`ch("../copy1/rx")` ƒ`ch("../copy1/ry")` ƒ`ch("../copy1/rz")` · `s` = ƒ`ch("../copy1/sx")` ƒ`ch("../copy1/sy")` ƒ`ch("../copy1/sz")` · `shear` = ƒ`ch("../copy1/shear1")` ƒ`ch("../copy1/shear2")` ƒ`ch("../copy1/shear3")` · `scale` = ƒ`ch("../copy1/scale")` · `p` = ƒ`ch("../copy1/px")` ƒ`ch("../copy1/py")` ƒ`ch("../copy1/pz")` · `pr` = ƒ`ch("../copy1/prx")` ƒ`ch("../copy1/pry")` ƒ`ch("../copy1/prz")` · `newgroups` = ƒ`ch("../copy1/newgroups")` · `newgroupprefix` = ƒ`chs("../copy1/newgroupprefix")` · `docopyattrib` = ƒ`ch("../copy1/docopyattrib")` · `copyattrib` = ƒ`chs("../copy1/copyattrib")`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/convert4` — `convert`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife2` — `knife`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/fuse5` — `fuse::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/convert5` — `convert`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/carve2` — `carve`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/resample1` — `resample`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/null1` — `null`
- inputs: 0 ← `resample1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge5` — `merge`
- inputs: 0 ← `resample2`; 1 ← `null1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform10` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../../../../../../LowerFloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../../../LowerFloorHeight")+0.75` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/StepsSideBase` — `null`
- inputs: 0 ← `polyextrude2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife5` — `knife`
- inputs: 0 ← `StepsSideBase`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../StepsSideBase", D_X)` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife4` — `knife`
- inputs: 0 ← `StepsSideBase`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../StepsSideBase", D_X)` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/reverse1` — `reverse`
- inputs: 0 ← `knife4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge6` — `merge`
- inputs: 0 ← `knife5`; 1 ← `reverse1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife3` — `knife`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/fuse6` — `fuse::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.25 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge7` — `merge`
- inputs: 0 ← `knife8`; 1 ← `polyextrude3`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_end7` — `block_end`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate · `templatepath` = ../foreach_WindowPlaneCreate

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/bound4` — `bound`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/GroupWalls3` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound4`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete9` — `delete`
- inputs: 0 ← `GroupWalls3`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "components" · `usesplitgroup` = "off" · `splitgroup` = "" · `extrusionmode` = "primnormal" · `ptnormalsrc` = "precompute" · `ptnormalattrib` = N · `dist` = ƒ`-ch("../../../../../../CreateBldBase/LowerFloor_ModBase/transform1/ty")` · `inset` = 0 · `twist` = 0 · `divs` = 1 · `spinetype` = "straight" · `xformfront` = "off" · `xformspace` = "local" · `rst` = "srt" · `xyz` = "xyz" · `translate` = 0 0 0 · `rotate` = 0 0 0 · `scale` = 1 1 1 · `shear` = 0 0 0 · `pivot` = 0 0 0 · `pivotrotate` = 0 0 0 · `prexform_rst` = "srt" · `prexform_xyz` = "xyz" · `prexform_translate` = 0 0 0 · `prexform_rotate` = 0 0 0 · `prexform_scale` = 1 1 1 · `prexform_shear` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputbackgrp` = "off" · `backgrp` = extrudeBack · `outputside` = "on" · `outputsidegrp` = "off" · `sidegrp` = extrudeSide · `outputfrontseamgrp` = "off" · `frontseamgrp` = extrudeFrontSeam · `outputbackseamgrp` = "off" · `backseamgrp` = extrudeBackSeam · `preservegroups` = "on" · `copyedgegroups` = "off" · `limitinset` = "on" · `commonlimit` = "on" · `addvertexnomrals` = "off" · `cuspangle` = 60 · `cuspfront` = "on" · `cuspback` = "on" · `genuvs` = "on" · `uvstyle` = "proprtional" · `uvscaling` = "matchuv" · `frontmagnitude` = 1 · `backmagnitude` = 1 · `frontstiffness` = 0 · `backstiffness` = 0 · `interpolation` = "rotatingframe" · `spacing` = "arclengthuniform" · `reversespinedirection` = "off" · `axialrotation` = 0 · `frontblend` = 0.1 · `backblend` = 0.1 · `thicknessscale` = 1 · `usethicknessattrib` = "on" · `thicknessattrib` = thickness · `usethicknessramp` = "on" · `thicknessramp` = 2 · `usetwistattrib` = "on" · `twistattrib` = twist · `usetwistramp` = "on" · `twistramp` = 2 · `twistscale` = 180 · `uselocalzscaleattrib` = "off" · `localzscaleattrib` = zscale · `uselocalinsetscaleattrib` = "off" · `localinsetscaleattrib` = insetscale · `uselocaltwistattrib` = "off" · `localtwistscaleattrib` = twistscale · `uselocaldivsattrib` = "off" · `locadivscaleattrib` = divsscale · `uselocalxattrib` = "off" · `localxattrib` = localx · `uselocalzattirb` = "off" · `localzattirb` = localz · `uselocalctrattrib` = "off" · `localctrattrib` = localctr
- spare parms: `group`, `splittype`, `usesplitgroup`, `splitgroup`, `extrusionmode`, `ptnormalsrc`, `ptnormalattrib`, `dist`, `t`, `inset`, `twist`, `divs`, `spinetype`, `xformfront`, `xformspace`, `rst`, `xyz`, `translate`, `rotate`, `scale`, `shear`, `pivot`, `pivotrotate`, `prexform_rst`, `prexform_xyz`, `prexform_translate`, `prexform_rotate`, `prexform_scale`, `prexform_shear`, `outputfront`, `outputfrontgrp`, `frontgrp`, `outputback`, `outputbackgrp`, `backgrp`, `outputside`, `outputsidegrp`, `sidegrp`, `outputfrontseamgrp`, `frontseamgrp`, `outputbackseamgrp`, `backseamgrp`, `preservegroups`, `limitinset`, `commonlimit`, `addvertexnomrals`, `cuspangle`, `cuspfront`, `cuspback`, `genuvs`, `uvstyle`, `uvscaling`, `frontmagnitude`, `backmagnitude`, `frontstiffness`, `backstiffness`, `interpolation`, `spacing`, `reversespinedirection`, `axialrotation`, `frontblend`, `backblend`, `thicknessscale`, `usethicknessattrib`, `thicknessattrib`, `usethicknessramp`, `thicknessramp`, `usetwistattrib`, `twistattrib`, `usetwistramp`, `twistramp`, `twistscale`, `uselocalzscaleattrib`, `localzscaleattrib`, `uselocalinsetscaleattrib`, `localinsetscaleattrib`, `uselocaltwistattrib`, `localtwistscaleattrib`, `uselocaldivsattrib`, `locadivscaleattrib`, `uselocalxattrib`, `localxattrib`, `uselocalzattirb`, `localzattirb`, `uselocalctrattrib`, `localctrattrib`, `copyedgegroups`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge13` — `merge`
- inputs: 0 ← `foreach_end7`; 1 ← `polyextrude4`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/color2` — `color`
- inputs: 0 ← `merge13`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../../../FrontStepColorr")` ƒ`ch("../../../../../../FrontStepColorg")` ƒ`ch("../../../../../../FrontStepColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/fuse7` — `fuse::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/output0` — `output`
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_WindowPlaneCreate_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end7

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife6` — `knife`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/knife7` — `knife`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/bound1` — `bound`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/bound2` — `bound`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound2`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete3` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete4` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge8` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/bound3` — `bound`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/group2` — `groupcreate`
- inputs: 0 ← `bound3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete5` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform11` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`1/$SIZEZ` · `scale` = 1 · `p` = 0 0 ƒ`$ZMIN`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`ch("../polyextrude1/dist")` · `scale` = 1 · `p` = 0 0 ƒ`$ZMIN`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/convert6` — `convert`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/carve4` — `carve`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/resample3` — `resample`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.4 · `dosegs` = "off" · `segs` = 10

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `resample3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../../../../../LowerFloorHeight")*0.8` · `points` = 2 · `order` = 4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `line1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform14` — `xform`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform15` — `xform`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../../../BldCornerSize")-0.3` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/resample4` — `resample`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/resample5` — `resample`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge10` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `resample4`; 2 ← `resample5`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/polywire1` — `polywire`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=68)]: `radius` = 0.04 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/FrontFence` — `attribcreate::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/color1` — `color`
- inputs: 0 ← `FrontFence`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../FrontFenceColorr")` ƒ`ch("../../../../../../FrontFenceColorg")` ƒ`ch("../../../../../../FrontFenceColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/merge11` — `merge`
- inputs: 0 ← `color2`; 1 ← `color1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform17` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../copy1/ncy")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs` (6 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs/WinPlane` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs/knife4` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../WinPlane", D_XMAX)-0.5` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../WinPlane", D_XMIN)+0.5` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs/DoorPlaneGeo` — `groupcreate`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs/color3` — `color` [display, render]
- inputs: 0 ← `DoorPlaneGeo`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/CreateWindowWallDivs/output0` — `output`
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1` (76 nodes, context Sop)

- dots: __dot1 ← foreach_end7 0 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end3` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlanesOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowWallsOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/merge2` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/output1` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform1` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs` — `subnet`
- inputs: 0 ← `transform1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform6` — `xform`
- inputs: 0 ← `CreateWindowWallDivs`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/OUT_COMBINED` — `null`
- inputs: 0 ← `foreach_end3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/fuse1` — `fuse::2.0`
- inputs: 0 ← `OUT_COMBINED`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_begin4` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/normal6` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform4` — `xform`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end6` — `block_end`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_WindowPlaneCreate` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `foreach_WindowPlaneCreate`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end7` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate · `templatepath` = ../foreach_WindowPlaneCreate

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/delete8` — `delete`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=3347)]: `group` = DoorPlaneGeo · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/DoorPlanes` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "DoorAboveAtatchPt1 DoorLeftAtatchPt1 DoorRightAtatchPt1" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = N · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateNameAttr1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/normal5` — `normal`
- inputs: 0 ← `CreateNameAttr1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlanes1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_CreateWindowsAttrs` — `block_begin`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_CreateWindowsAttrs`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end8` — `block_end`
- inputs: 0 ← `magic1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindowsAttrs · `templatepath` = ../foreach_CreateWindowsAttrs

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end8`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribpromote3` — `attribpromote`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/normal7` — `normal`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform7` — `xform`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/fuse5` — `fuse::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end9` — `block_end`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/DoorGenerator1` — `AB::DoorGenerator::4.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `RS_DoorStyle` = "3" · `RS_DoorWidth` = ƒ`point("../foreach_CreateWindows", 0, "width", 0)` · `RS_DoorHeight` = ƒ`point("../foreach_CreateWindows", 0, "height", 0)` · `sepparm2` =  · `CM_DoorWidth` = ƒ`point("../foreach_CreateWindows", 0, "width", 0)` · `CM_DoorHeight` = ƒ`point("../foreach_CreateWindows", 0, "height", 0)` · `sepparm3` =  · `sepparm4` =  · `sepparm5` =  · `sepparm` = 

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribdelete4` — `attribdelete`
- inputs: 0 ← `foreach_end9`
- parms: `ptdel` = Cd

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `DoorGenerator1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end10

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `copytopoints5`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end10` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/delete9` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = DoorPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/DoorWalls` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribdelete5` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `ptdel` = "Cd height width"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end10`
- parms: `ptdel` = "bld_id  colorid" · `primdel` = id

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowPlanes

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/DoorPlanesOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/knife1` — `knife`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../../MD_WindowsCreateCopies1/WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/color1` — `color`
- inputs: 0 ← `knife1`
- parms: `class` = 3 · `color` = ƒ`ch("../colorr")` ƒ`ch("../colorg")` ƒ`ch("../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/WindowWallsOut` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorWalls

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/delete1` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = "DoorAboveAtatchPt1 DoorLeftAtatchPt1 DoorRightAtatchPt1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/AttatchPointsOut` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlanes

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_CreateWindowsAttrs1` — `block_begin`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end11

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/magic2` — `attribwrangle`
- inputs: 0 ← `foreach_CreateWindowsAttrs1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end11` — `block_end`
- inputs: 0 ← `magic2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindowsAttrs1 · `templatepath` = ../foreach_CreateWindowsAttrs1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_begin6` — `block_begin`
- inputs: 0 ← `foreach_end11`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end12

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/attribpromote4` — `attribpromote`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/normal8` — `normal`
- inputs: 0 ← `attribpromote4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform8` — `xform`
- inputs: 0 ← `normal8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/fuse6` — `fuse::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end12` — `block_end`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_begin1", 0, "width", 0)` ƒ`point("../foreach_begin1", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_begin1` — `block_begin`
- inputs: 0 ← `foreach_end12`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `grid1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/DoorPlanes1` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs` (39 nodes, context Sop)

- dots: __dot1 ← knife1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox4`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/WinPlane` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/knife6` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife4/originx")` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/DoorWallSideL` — `groupcreate`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/color1` — `color`
- inputs: 0 ← `DoorWallSideL`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/knife4` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../WinPlane", D_XMAX)-ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../WinPlane", D_XMIN)+ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/DoorPlaneGeo` — `groupcreate`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/color3` — `color`
- inputs: 0 ← `DoorPlaneGeo`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/knife7` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../knife5/originx")` 0 0 · `dir` = 1 0 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/DoorWallSideR` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/color2` — `color`
- inputs: 0 ← `DoorWallSideR`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color3`; 2 ← `color2`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/knife10` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/groupdelete5` — `groupdelete`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/WinWallTop` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/color5` — `color`
- inputs: 0 ← `WinWallTop`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `color5`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform4` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/polyextrude1` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2149)]: `group` = DoorPlaneGeo · `dist` = ƒ`-ch("../../InsetDoorDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = DoorInsetSides

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/switch1` — `switch`
- inputs: 0 ← `transform4`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/knife1` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 3 0 · `dir` = 0 1 0

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/delete7` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = DoorWallSideR · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/normal1` — `normal`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/DoorLeftAtatchPt1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/delete4` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = DoorWallSideL · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/normal2` — `normal`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform5` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/DoorRightAtatchPt1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/delete8` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = WinWallTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/normal3` — `normal`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform6` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/DoorAboveAtatchPt1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/merge6` — `merge`
- inputs: 0 ← `DoorLeftAtatchPt1`; 1 ← `DoorRightAtatchPt1`; 2 ← `DoorAboveAtatchPt1`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/merge7` — `merge`
- inputs: 0 ← `switch1`; 1 ← `merge6`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/output0` — `output`
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts` (6 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/BuildingLightGenerator1` — `AB::BuildingLightGenerator::2.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm` =  · `sepparm2` =  · `sepparm3` =  · `sepparm4` = 

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches` — `subnet`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/foreach_begin1` — `block_begin`
- inputs: 0 ← `AttatchPointsSwitches`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `BuildingLightGenerator1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches` (8 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../CreateDoorWalls/DoorsCreateCopies1/AttatchPointsOut

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/delete12` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = DoorAboveAtatchPt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/delete14` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = DoorLeftAtatchPt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/delete15` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = DoorRightAtatchPt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/merge3` — `merge`
- inputs: 0 ← `delete14`; 1 ← `delete15`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/merge8` — `merge`
- inputs: 0 ← `delete12`; 1 ← `merge3`

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/switch_AttatchPointOptions` — `switch`
- inputs: 0 ← `delete12`; 1 ← `delete14`; 2 ← `delete15`; 3 ← `merge3`; 4 ← `merge8`
- parms [defaults: consensus(n=1222)]: `input` = 3

#### `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/output0` — `output` [display, render]
- inputs: 0 ← `switch_AttatchPointOptions`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/MidFloorWalls` (90 nodes, context Sop)

- dots: __dot1 ← attribdelete1 0 1; __dot3 ← attribdelete10 0 1; __dot4 ← attribdelete7 0 1
- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleFloorFront_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MiddleFloorFront_OUT

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleFloorSides_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MiddleFloorSides_OUT

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorBackWalls

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color10` — `color`
- inputs: 0 ← `object_merge4`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SolidWalls

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/Walls` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../EntryLevelWalls/UpperTrimOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/transform1` — `xform`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../MidFloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/Trim` — `attribcreate::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/merge2` — `merge`
- inputs: 0 ← `MiddleFloorFront_IN`; 1 ← `MiddleFloorSides_IN`; 2 ← `color10`; 3 ← `Walls`; 4 ← `Trim`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete12` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete12`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/normal7` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/output0` — `output`
- inputs: 0 ← `normal7`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorFrontBaseOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `WindowBaseIn2`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color2` — `color`
- inputs: 0 ← `delete4`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete5` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color7` — `color`
- inputs: 0 ← `delete5`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete3` — `attribdelete`
- inputs: 0 ← `color7`
- parms: `primdel` = name

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowsMiddleFloors

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/merge3` — `merge`
- inputs: 0 ← `color2`; 1 ← `attribcreate2`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/normal3` — `normal`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../CreateBldBase/BuidlingTrimLineOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = N · `vtxdel` = Cd

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/transform3` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../EntryFloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/FancyCurves2` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `CurveStyle` = "5" · `sepparm` =  · `sepparm2` = 

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/sweep1` — `sweep::2.0`
- inputs: 0 ← `transform3`; 1 ← `FancyCurves2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/transform2` — `xform`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../FancyCurves1/TrimHeight")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/copy1` — `copyxform`
- inputs: 0 ← `transform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../../MidFloorNumber")+1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../../../../MidFloorHeight")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MF_Trim

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/normal4` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color3` — `color`
- inputs: 0 ← `normal4`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleTrimOut` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete4` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `ptdel` = id

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete7` — `delete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete6` — `attribdelete`
- inputs: 0 ← `delete7`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowShape` = ƒ`ch("../../../../WindowShape4")` · `WindowWidth` = ƒ`point("../foreach_Windows", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_Windows", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../CreateSideWindowPlanes/WindowsCreateCopies2/win_wall_open_z")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../CasingWidth2")` · `WinFrameWidthRect` = ƒ`ch("../../../../WinFrameWidthRect2")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../SK_WinFrameDepthRect2")` · `sepparm3` =  · `ExteriorTrimWidth` = 0.25 · `TopTrimDetailDepth` = 0.1 · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/transform4` — `xform`
- inputs: 0 ← `WindowGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorFrontBaseOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete6` — `delete`
- inputs: 0 ← `WindowBaseIn1`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/normal8` — `normal`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/primitive2` — `primitive`
- inputs: 0 ← `normal8`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/fuse3` — `fuse::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowFrontPoints` — `null`
- inputs: 0 ← `fuse3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/foreach_Windows` — `block_begin`
- inputs: 0 ← `WindowFrontPoints`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform4`; 1 ← `foreach_Windows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_Windows · `templatepath` = ../foreach_Windows

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete5` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = "height width id"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/merge1` — `merge`
- inputs: 0 ← `attribdelete6`; 1 ← `attribdelete5`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/switch4` — `switch`
- inputs: 0 ← `attribdelete4`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleFloorFront_OUT` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes` — `subnet`
- inputs: 0 ← `object_merge3`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MidFloorFrontBaseOut` — `null`
- inputs: 0 ← `CreateFrontWindowPlanes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes` — `subnet`
- inputs: 0 ← `object_merge3`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MidFloorSidesBaseOut` — `null`
- inputs: 0 ← `CreateSideWindowPlanes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorSidesBaseOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete12` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color4` — `color`
- inputs: 0 ← `delete12`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete7` — `attribdelete`
- inputs: 0 ← `WindowBaseIn3`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete11` — `delete`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color8` — `color`
- inputs: 0 ← `delete11`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete8` — `attribdelete`
- inputs: 0 ← `color8`
- parms: `primdel` = name

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowsMiddleFloors

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/merge4` — `merge`
- inputs: 0 ← `color4`; 1 ← `attribcreate3`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/normal6` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete11` — `attribdelete`
- inputs: 0 ← `normal6`
- parms: `ptdel` = id

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete9` — `delete`
- inputs: 0 ← `attribdelete11`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete9` — `attribdelete`
- inputs: 0 ← `delete9`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/merge5` — `merge`
- inputs: 0 ← `attribdelete9`; 1 ← `(__dot3)`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/switch5` — `switch`
- inputs: 0 ← `attribdelete11`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleFloorSides_OUT` — `null`
- inputs: 0 ← `switch5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorSidesBaseOut

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/delete10` — `delete`
- inputs: 0 ← `WindowBaseIn4`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/normal5` — `normal`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/primitive1` — `primitive`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowGenerator2` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../WindowSidePoints", 0, "width", 0)` · `WindowHeight` = ƒ`point("../WindowSidePoints", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../CreateSideWindowPlanes/WindowsCreateCopies2/win_wall_open_z")` · `sepparm` =  · `sepparm3` =  · `ExteriorTrimWidth` = 0.25 · `TopTrimDetailDepth` = 0.1 · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/transform5` — `xform`
- inputs: 0 ← `WindowGenerator2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowSidePoints` — `null`
- inputs: 0 ← `fuse2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform5`; 1 ← `WindowSidePoints`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/attribdelete10` — `attribdelete`
- inputs: 0 ← `copytopoints2`
- parms: `ptdel` = "height width id"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateBackWindowPlanes` — `subnet`
- inputs: 0 ← `object_merge3`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MidFloorBackWalls` — `null`
- inputs: 0 ← `CreateBackWindowPlanes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/MidFloorSolidWalls` — `null`
- inputs: 0 ← `CreateSideWindowPlanes` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorSolidWalls

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/color1` — `color`
- inputs: 0 ← `object_merge5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/SolidWalls` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes` (8 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MidFloorFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BayGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete4`
- parms: `win_wall_open_z` = ƒ`ch("../../../../../win_wall_open_z")` · `WinWallSides` = ƒ`ch("../../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../../AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/delete1` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BayGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies2` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`
- parms: `win_wall_open_z` = ƒ`ch("../../../EntryLevelWalls/WindowsCreateCopies1/win_wall_open_z")` · `WinWallSides` = ƒ`ch("../../../EntryLevelWalls/WindowsCreateCopies1/WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../EntryLevelWalls/WindowsCreateCopies1/WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../EntryLevelWalls/WindowsCreateCopies1/AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/BayGroup` — `groupcreate` [display, render]
- inputs: 0 ← `WindowsCreateCopies2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/merge1` — `merge`
- inputs: 0 ← `WindowsCreateCopies1`; 1 ← `BayGroup`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateFrontWindowPlanes/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes` (9 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/delete8` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MidFloorSides · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/delete7` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = "EntryLevelEndWalls MidFloorEveryOtherBay" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/WindowsCreateCopies2` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete7`
- parms: `win_wall_open_z` = ƒ`ch("../../../../../win_wall_open_z")5` · `WinWallSides` = ƒ`ch("../../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../../AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/output0` — `output`
- inputs: 0 ← `WindowsCreateCopies2`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/delete9` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = "EntryLevelEndWalls MidFloorEveryOtherBay" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/EntryLevelSolidWalls` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/WindowsCreateCopies3` — `AB::WindowsCreateCopies::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `EntryLevelSolidWalls`
- parms: `AddInsetWindows` = "off" · `win_wall_open_z` = ƒ`ch("../../../../../win_wall_open_z")5` · `WinWallSides` = ƒ`ch("../../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../../AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/attribdelete1` — `attribdelete`
- inputs: 0 ← `WindowsCreateCopies3`
- parms: `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateSideWindowPlanes/output1` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 1

### Network `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateBackWindowPlanes` (4 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateBackWindowPlanes/delete13` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MidFloorBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateBackWindowPlanes/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateBackWindowPlanes/attribcreate4` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Walls

#### `/ProcessWalls/ProcessWalls/MidFloorWalls/CreateBackWindowPlanes/output0` — `output`
- inputs: 0 ← `attribcreate4`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/TopFloorWalls` (121 nodes, context Sop)

- dots: __dot2 ← normal3 0 1; __dot3 ← attribdelete10 0 1; __dot4 ← attribdelete7 0 1; __dot5 ← normal7 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete3` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontWallIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorFrontWallOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSideWallsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorSideWallsOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorBackWalls

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color11` — `color`
- inputs: 0 ← `object_merge1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorSolidWalls

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color9` — `color`
- inputs: 0 ← `object_merge5`
- parms: `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/Walls` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontWallIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorFrontWallOut1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge1` — `merge`
- inputs: 0 ← `TopFloorFrontWallIn`; 1 ← `TopFloorSideWallsIn`; 2 ← `color11`; 3 ← `Walls`; 4 ← `TopFloorFrontWallIn1`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/BaseIn` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../EntryLevelWalls/UpperTrimOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform10` — `xform`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform8` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../BaseIn", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/Trim` — `attribcreate::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge9` — `merge`
- inputs: 0 ← `BaseIn`; 1 ← `Trim`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attriubdelete12` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal4` — `normal`
- inputs: 0 ← `attriubdelete12`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/output0` — `output`
- inputs: 0 ← `normal4`
- parms: `outputidx` = 0

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete20` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BayGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowsCreateCopies1` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete20`
- parms: `win_wall_open_z` = ƒ`ch("../../EntryLevelWalls/WindowsCreateCopies1/win_wall_open_z")` · `WinWallSides` = ƒ`ch("../../EntryLevelWalls/WindowsCreateCopies1/WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../EntryLevelWalls/WindowsCreateCopies1/WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../EntryLevelWalls/WindowsCreateCopies1/AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorBayGroupOut` — `null`
- inputs: 0 ← `WindowsCreateCopies1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorBayGroupOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete2` — `attribdelete`
- inputs: 0 ← `TopFloorFrontIn1`
- parms: `ptdel` = N · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete19` — `delete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete6` — `delete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3347)]: `group` = " @name=WindowPlanes" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color2` — `color`
- inputs: 0 ← `delete6`
- parms: `group` = "@name=WindowWalls @name=BuildingTop" · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete5` — `delete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color3` — `color`
- inputs: 0 ← `delete5`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge3` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal3` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete4` — `delete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal1` — `normal`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowGenerator2` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowShape` = ƒ`ch("../../../../WindowShape2")` · `WindowWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../../../../CasingDepth4")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../CasingWidth4")` · `WinFrameWidthRect` = ƒ`ch("../../../../WinFrameWidthRect4")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../SK_WinFrameDepthRect4")` · `sepparm3` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `NumberOfWindowSides` = 3 · `BayWallOpeningWidth` = ƒ`point("../foreach_begin2", 0, "width", 0)+(ch("../../../../WinWallSides")*0.2)` · `BayWallOpeningHeight` = ƒ`point("../foreach_begin2", 0, "height", 0)` · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform2` — `xform`
- inputs: 0 ← `WindowGenerator2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../WindowsCreateCopies1/win_wall_open_z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete7` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete7`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color1` — `color`
- inputs: 0 ← `attribdelete3`
- parms: `group` = @name=WindowWall · `class` = 3 · `color` = 0.2568 0.2784 0.3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge5` — `merge`
- inputs: 0 ← `attribdelete4`; 1 ← `color1`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete13` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorSides · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete1` — `delete`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorEveryOtherBay · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowsCreateCopies2` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`
- parms: `AddInsetWindows` = "on" · `win_wall_open_z` = 0.5 · `WinWallSides` = ƒ`ch("../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../AboveWindowHeight")`
- spare parms: `AddInsetWindows`, `win_wall_open_z`, `win_wall_open_z1`, `WinWallSides`, `WinWallBaseHeight`, `AboveWindowHeight`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSidesOut` — `null`
- inputs: 0 ← `WindowsCreateCopies2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSidesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorSidesOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete12` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color4` — `color`
- inputs: 0 ← `delete12`
- parms: `group` = @name=WindowWalls · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete7` — `attribdelete`
- inputs: 0 ← `TopFloorSidesIn1`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete11` — `delete`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color8` — `color`
- inputs: 0 ← `delete11`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete8` — `attribdelete`
- inputs: 0 ← `color8`
- parms: `primdel` = name

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowsMiddleFloors

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge4` — `merge`
- inputs: 0 ← `color4`; 1 ← `attribcreate3`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal6` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete11` — `attribdelete`
- inputs: 0 ← `normal6`
- parms: `ptdel` = id

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete9` — `delete`
- inputs: 0 ← `attribdelete11`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete9` — `attribdelete`
- inputs: 0 ← `delete9`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge6` — `merge`
- inputs: 0 ← `attribdelete9`; 1 ← `(__dot3)`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/switch5` — `switch`
- inputs: 0 ← `attribdelete11`; 1 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSideWallsOut` — `null`
- inputs: 0 ← `switch5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSidesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorSidesOut

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete10` — `delete`
- inputs: 0 ← `TopFloorSidesIn2`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_begin3` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal5` — `normal`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform6` — `xform`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`point("../foreach_begin4", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin4", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../WindowsCreateCopies2/win_wall_open_z")` · `sepparm` =  · `sepparm3` =  · `ExteriorTrimWidth` = 0.25 · `TopTrimDetailDepth` = 0.1 · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform3` — `xform`
- inputs: 0 ← `WindowGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform5` — `xform` [bypass]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../WindowsCreateCopies1/win_wall_open_z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_end4` — `block_end`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_begin4` — `block_begin`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform5`; 1 ← `foreach_begin4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete10` — `attribdelete`
- inputs: 0 ← `foreach_end3`
- parms: `ptdel` = "height width id"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontWallOut` — `null`
- inputs: 0 ← `merge5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete14` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Walls

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorBackWalls` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete8` — `delete`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorEveryOtherBay · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowsCreateCopies3` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete8`
- parms: `AddInsetWindows` = "off" · `win_wall_open_z` = 0.5 · `WinWallSides` = ƒ`ch("../../../../WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../../../WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../../../AboveWindowHeight")`
- spare parms: `AddInsetWindows`, `win_wall_open_z`, `win_wall_open_z1`, `WinWallSides`, `WinWallBaseHeight`, `AboveWindowHeight`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSolidWalls` — `null`
- inputs: 0 ← `WindowsCreateCopies3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorFrontWindow

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete5` — `attribdelete`
- inputs: 0 ← `TopFloorFrontIn2`
- parms: `ptdel` = N · `primdel` = Cd

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete18` — `delete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=3347)]: `group` = " @name=WindowPlanes" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color5` — `color`
- inputs: 0 ← `delete18`
- parms: `group` = "@name=WindowWalls @name=BuildingTop" · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete15` — `delete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color6` — `color`
- inputs: 0 ← `delete15`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge8` — `merge`
- inputs: 0 ← `color5`; 1 ← `color6`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete13` — `attribdelete`
- inputs: 0 ← `merge8`
- parms: `ptdel` = N

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal7` — `normal`
- inputs: 0 ← `attribdelete13`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete16` — `delete`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_begin6` — `block_begin`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/normal8` — `normal`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform4` — `xform`
- inputs: 0 ← `normal8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_end5` — `block_end`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowGenerator3` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowShape` = ƒ`ch("../../../../WindowShape2")` · `WindowWidth` = ƒ`point("../foreach_begin5", 0, "width", 0)` · `WindowHeight` = ƒ`point("../foreach_begin5", 0, "height", 0)` · `CasingDepth` = ƒ`ch("../../../../CasingDepth4")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../CasingWidth4")` · `WinFrameWidthRect` = ƒ`ch("../../../../WinFrameWidthRect4")` · `SK_WinFrameDepthRect` = ƒ`ch("../../../../SK_WinFrameDepthRect4")` · `sepparm3` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` =  · `NumberOfWindowSides` = 3 · `BayWallOpeningWidth` = ƒ`point("../foreach_begin5", 0, "width", 0)+(ch("../../../../WinWallSides")*0.2)` · `BayWallOpeningHeight` = ƒ`point("../foreach_begin5", 0, "height", 0)` · `CasementColor` = ƒ`ch("../../../../CasementColorr")` ƒ`ch("../../../../CasementColorg")` ƒ`ch("../../../../CasementColorb")` · `FrameColor` = ƒ`ch("../../../../FrameColorr")` ƒ`ch("../../../../FrameColorg")` ƒ`ch("../../../../FrameColorb")` · `GlassColor` = ƒ`ch("../../../../GlassColorr")` ƒ`ch("../../../../GlassColorg")` ƒ`ch("../../../../GlassColorb")` · `WindowTrimColor` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete17` — `delete`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=3347)]: `group` = @name=WindowPlanes · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete14` — `attribdelete`
- inputs: 0 ← `delete17`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/transform7` — `xform`
- inputs: 0 ← `WindowGenerator3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../WindowsCreateCopies1/win_wall_open_z")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `transform7`; 1 ← `foreach_begin5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/foreach_end6` — `block_end`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `ptdel` = "height width"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/color10` — `color`
- inputs: 0 ← `attribdelete6`
- parms: `group` = @name=WindowWall · `class` = 3 · `color` = 0.2568 0.2784 0.3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/merge7` — `merge`
- inputs: 0 ← `attribdelete14`; 1 ← `color10`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontWallOut1` — `null`
- inputs: 0 ← `merge7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/delete21` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = BayGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/WindowsCreateCopies4` — `AB::WindowsCreateCopies::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete21`
- parms: `win_wall_open_z` = ƒ`ch("../../MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies1/win_wall_open_z")` · `WinWallSides` = ƒ`ch("../../MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies1/WinWallSides")` · `WinWallBaseHeight` = ƒ`ch("../../MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies1/WinWallBaseHeight")` · `AboveWindowHeight` = ƒ`ch("../../MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies1/AboveWindowHeight")`

#### `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontWindow` — `null`
- inputs: 0 ← `WindowsCreateCopies4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessWalls/ProcessWalls/TopWalls` (34 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/TopWalls/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WallsOut

#### `/ProcessWalls/ProcessWalls/TopWalls/delete3` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopFrontWall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/delete5` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = "TopSideWalls TopFrontUnderside" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/delete11` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = TopFrontUnderside · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/divide1` — `divide`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/ProcessWalls/ProcessWalls/TopWalls/facet1` — `facet`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.705 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.705 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/delete8` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopFrontWall2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/delete7` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopSideTrimWall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessWalls/ProcessWalls/TopWalls/merge1` — `merge`
- inputs: 0 ← `polyextrude8`; 1 ← `polyextrude2`; 2 ← `polyextrude4`; 3 ← `polyextrude6`

#### `/ProcessWalls/ProcessWalls/TopWalls/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/delete6` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = TopBackWall* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/merge3` — `merge`
- inputs: 0 ← `delete1`; 1 ← `delete6`

#### `/ProcessWalls/ProcessWalls/TopWalls/color1` — `color`
- inputs: 0 ← `merge3`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopWalls/UpperPeakWalls` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/TopWalls/delete4` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/delete9` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = "TopSideWalls " · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/color2` — `color`
- inputs: 0 ← `delete9`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../TrimColor01r")` ƒ`ch("../../../../TrimColor01g")` ƒ`ch("../../../../TrimColor01b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopWalls/UpperPeakTrim` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/TopWalls/delete12` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = TopFrontUnderside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/TopWalls/color4` — `color`
- inputs: 0 ← `delete12`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../../../MainWallColorr")` ƒ`ch("../../../../MainWallColorg")` ƒ`ch("../../../../MainWallColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessWalls/ProcessWalls/TopWalls/Walls` — `attribcreate::2.0`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/TopWalls/merge2` — `merge`
- inputs: 0 ← `UpperPeakWalls`; 1 ← `UpperPeakTrim`; 2 ← `Walls`

#### `/ProcessWalls/ProcessWalls/TopWalls/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessWalls/ProcessWalls/TopWalls/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ProcessWalls/ProcessWalls/TopWalls/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/TopWalls/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/CleanUp` (11 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/CleanUp/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessWalls/ProcessWalls/CleanUp/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=*Walls @name=UpperPeakWalls" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/CleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/ProcessWalls/ProcessWalls/CleanUp/Walls` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/CleanUp/delete2` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Walls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/CleanUp/delete3` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=UpperPeakTrim @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01 @name=Trim" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/CleanUp/delete4` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=UpperPeakTrim @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01 @name=Trim" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/CleanUp/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/ProcessWalls/ProcessWalls/CleanUp/Trim` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessWalls/ProcessWalls/CleanUp/merge1` — `merge` [display, render]
- inputs: 0 ← `Walls`; 1 ← `Trim`; 2 ← `delete4`

#### `/ProcessWalls/ProcessWalls/CleanUp/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/ProcessWalls/ProcessWalls/CreateBaseWalls` (4 nodes, context Sop)


#### `/ProcessWalls/ProcessWalls/CreateBaseWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseIn

#### `/ProcessWalls/ProcessWalls/CreateBaseWalls/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = *Corner* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessWalls/ProcessWalls/CreateBaseWalls/normal1` — `normal` [display, render]
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessWalls/ProcessWalls/CreateBaseWalls/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/ProcessRoofs` (22 nodes, context Sop)

- dots: __dot1 ← polyextrude3 0 1

#### `/ProcessRoofs/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateBldBase/TopBaseOut

#### `/ProcessRoofs/delete5` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "LeftRoof RightRoof" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessRoofs/RoofPlaneIn` — `null`
- inputs: 0 ← `delete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessRoofs/fuse1` — `fuse::2.0`
- inputs: 0 ← `RoofPlaneIn`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ProcessRoofs/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "on"

#### `/ProcessRoofs/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ProcessRoofs/delete6` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeSide extrudeFront extrudeBack" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessRoofs/delete3` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessRoofs/merge2` — `merge`
- inputs: 0 ← `delete6`; 1 ← `delete3`

#### `/ProcessRoofs/color2` — `color`
- inputs: 0 ← `merge2`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 0.1411764770746231 0.5058823823928833 0.9843137264251709 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessRoofs/RoofTrim` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessRoofs/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessRoofs/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessRoofs/Roof` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessRoofs/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessRoofs/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 0.1411764770746231 0.5058823823928833 0.9843137264251709 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessRoofs/Underside` — `attribcreate::2.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/ProcessRoofs/merge1` — `merge`
- inputs: 0 ← `RoofTrim`; 1 ← `Roof`; 2 ← `Underside`

#### `/ProcessRoofs/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessRoofs/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/ProcessRoofs/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ProcessRoofs/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateBldBase` (63 nodes, context Sop)

- dots: __dot1 ← MidFloorBaseOut 0 1; __dot2 ← TopFloorBaseOut 0 1; __dot3 ← TopBaseOut 0 1; __dot4 ← LowerFloorBaseOut 0 1; __dot5 ← GroundFloorBaseOut 0 1

#### `/CreateBldBase/FootprintSquare` — `subnet`

#### `/CreateBldBase/MidFloor_ModBase` — `subnet`

#### `/CreateBldBase/MidFloorBaseOut` — `null`
- inputs: 0 ← `MidFloor_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/TopFloor_ModBase` — `subnet`

#### `/CreateBldBase/TopFloorBaseOut` — `null`
- inputs: 0 ← `TopFloor_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/merge1` — `merge`
- inputs: 0 ← `(__dot4)`; 1 ← `(__dot5)`; 2 ← `(__dot1)`; 3 ← `(__dot2)`; 4 ← `(__dot3)`

#### `/CreateBldBase/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = BayGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/IN1` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/knife1` — `clip::2.0`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = 1 0 0 · `dir` = 1 0 0

#### `/CreateBldBase/knife2` — `clip::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=114)]: `clipop` = "both" · `origin` = ƒ`bbox("../IN1", D_XMAX)-ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateBldBase/FrontMoveGroup` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN1", D_XSIZE)* 0.9` ƒ`bbox("../IN1", D_YSIZE)` ƒ`bbox("../IN1", D_ZSIZE)` · `t` = ƒ`centroid("../IN1", D_X)` ƒ`centroid("../IN1", D_Y)` ƒ`centroid("../IN1", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/transform2` — `xform`
- inputs: 0 ← `FrontMoveGroup`
- parms [defaults: consensus(n=3618)]: `group` = FrontMoveGroup · `t` = 0 0 ƒ`ch("../../BayWallDepth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/delete2` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = BayGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/merge2` — `merge`
- inputs: 0 ← `transform2`; 1 ← `delete2`

#### `/CreateBldBase/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/CreateBldBase/GroundFloor_ModBase` — `subnet`

#### `/CreateBldBase/GroundFloorBaseOut` — `null`
- inputs: 0 ← `GroundFloor_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareFootprintIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareFootprintOut1

#### `/CreateBldBase/LFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LFootprintOut

#### `/CreateBldBase/RoundedFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundedFootprintOut

#### `/CreateBldBase/switch1` — `switch`
- inputs: 0 ← `SquareFootprintIn1`; 1 ← `LFootprintIn`; 2 ← `RoundedFootprintIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/switch3` — `switch`
- inputs: 0 ← `SquareFootprintIn1`; 1 ← `LFootprintIn`; 2 ← `RoundedFootprintIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/switch_ToolModeOn` — `switch`
- inputs: 0 ← `switch1`; 1 ← `switch3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../tool_mode_on")`

#### `/CreateBldBase/CreateNUp2` — `attribwrangle`
- inputs: 0 ← `switch_ToolModeOn`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/BLD_FOOTPRINT_IN1` — `null`
- inputs: 0 ← `CreateNUp2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/BLD_FOOTPRINT_IN` — `null`
- inputs: 0 ← `BLD_FOOTPRINT_IN1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareFootprintOut

#### `/CreateBldBase/CreateNUp` — `attribwrangle`
- inputs: 0 ← `SquareFootprintIn`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/SquareTrimIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareTrimOut1

#### `/CreateBldBase/LTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LTrimOut1

#### `/CreateBldBase/RoundedTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundedTrimOut

#### `/CreateBldBase/switch4` — `switch`
- inputs: 0 ← `SquareTrimIn1`; 1 ← `LTrimIn`; 2 ← `RoundedTrimIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/switch5` — `switch`
- inputs: 0 ← `SquareTrimIn1`; 1 ← `LTrimIn`; 2 ← `RoundedTrimIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/switch_ToolModeOn1` — `switch`
- inputs: 0 ← `switch4`; 1 ← `switch5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../tool_mode_on")`

#### `/CreateBldBase/CreateNUp3` — `attribwrangle`
- inputs: 0 ← `switch_ToolModeOn1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/BuidlingTrimLineOut1` — `null`
- inputs: 0 ← `CreateNUp3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/BuidlingTrimLineOut` — `null`
- inputs: 0 ← `BuidlingTrimLineOut1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareTrimOut

#### `/CreateBldBase/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `SquareTrimIn`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/SquareFootprintOut` — `null`
- inputs: 0 ← `FootprintSquare`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareTrimOut` — `null`
- inputs: 0 ← `FootprintSquare` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/LowerFloor_ModBase` — `subnet`

#### `/CreateBldBase/LowerFloorBaseOut` — `null`
- inputs: 0 ← `LowerFloor_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/Top_ModBase` — `subnet` [display, render]

#### `/CreateBldBase/TopBaseOut` — `null`
- inputs: 0 ← `Top_ModBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/FootprintSquare1` — `subnet`

#### `/CreateBldBase/FootprinL` — `subnet`

#### `/CreateBldBase/FootprintRoundCorner` — `subnet`

#### `/CreateBldBase/SquareFootprintOut1` — `null`
- inputs: 0 ← `FootprintSquare1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/SquareTrimOut1` — `null`
- inputs: 0 ← `FootprintSquare1` (out 1)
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

#### `/CreateBldBase/delete3` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = Lower* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateBldBase/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateBldBase/polyfill1` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateBldBase/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polyfill1`

#### `/CreateBldBase/delete4` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/facet1` — `facet`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/output1` — `output`
- inputs: 0 ← `facet1`
- parms: `outputidx` = 1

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
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare/WallBack` — `groupcreate`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare/merge4` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `WallFront`; 4 ← `Corner_03`; 5 ← `WallRight`; 6 ← `Corner_04`; 7 ← `WallBack`

#### `/CreateBldBase/FootprintSquare/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintSquare/output0` — `output` [display, render]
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

#### `/CreateBldBase/FootprintSquare/output1` — `output`
- inputs: 0 ← `transform9`
- parms: `outputidx` = 1

### Network `/CreateBldBase/MidFloor_ModBase` (31 nodes, context Sop)

- dots: __dot1 ← groupexpression1 0 1

#### `/CreateBldBase/MidFloor_ModBase/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/MidFloor_ModBase/polyext_MidFloor` — `polyextrude::2.0`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../MidFloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `backgrp` = extrudeBack1 · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/CreateBldBase/MidFloor_ModBase/transform6` — `xform`
- inputs: 0 ← `polyext_MidFloor`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/MidFloor_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/MidFloor_ModBase/groupexpression1` — `groupexpression`
- inputs: 0 ← `groupdelete1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .8" · `mergeop1` = "replace"

#### `/CreateBldBase/MidFloor_ModBase/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/CreateBldBase/MidFloor_ModBase/color1` — `color`
- inputs: 0 ← `GroupWalls1`
- parms: `class` = 1 · `color` = 0.5 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/MidFloor_ModBase/delete3` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/MidFloor_ModBase/sort1` — `sort`
- inputs: 0 ← `groupdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/MidFloor_ModBase/sort2` — `sort`
- inputs: 0 ← `groupdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/MidFloor_ModBase/switch1` — `switch`
- inputs: 0 ← `sort1`; 1 ← `sort2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBldBase/MidFloor_ModBase/BayGroup` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/MidFloor_ModBase/DoorWalls` — `grouprange` [display, render]
- inputs: 0 ← `BayGroup`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `group1` = 1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateBldBase/MidFloor_ModBase/MidFloorFront` — `groupcreate`
- inputs: 0 ← `DoorWalls`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/MidFloor_ModBase/delete4` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateBldBase/MidFloor_ModBase/MidFloorSides` — `groupcreate`
- inputs: 0 ← `CreateBays1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/MidFloor_ModBase/delete5` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/MidFloor_ModBase/MidFloorBack` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/MidFloor_ModBase/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/MidFloor_ModBase/MidFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/MidFloor_ModBase/merge1` — `merge`
- inputs: 0 ← `MidFloorFront`; 1 ← `MidFloorSides`; 2 ← `MidFloorBack`; 3 ← `MidFloorCorners`

#### `/CreateBldBase/MidFloor_ModBase/copy1` — `copyxform`
- inputs: 0 ← `merge1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../MidFloorNumber")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../../../MidFloorHeight")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateBldBase/MidFloor_ModBase/transform1` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../EntryFloorHeight")+ch("../../../LowerFloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/MidFloor_ModBase/transform9` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 11 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/MidFloor_ModBase/switchAddMezzanine` — `switch`
- inputs: 0 ← `transform1`; 1 ← `transform9`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBldBase/MidFloor_ModBase/output0` — `output`
- inputs: 0 ← `switchAddMezzanine`
- parms: `outputidx` = 0

### Network `/CreateBldBase/MidFloor_ModBase/CreateBays1` (23 nodes, context Sop)

- dots: __dot1 ← groupdelete1 0 1

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete6` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/MidFloorEndGroup1` — `grouprange`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete7` — `delete`
- inputs: 0 ← `MidFloorEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete8/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete8` — `delete`
- inputs: 0 ← `MidFloorEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = MidFloorEndGroup1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/sort1` — `sort`
- inputs: 0 ← `delete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byz" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = MidFloorEveryOtherBay · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/merge2` — `merge`
- inputs: 0 ← `delete8`; 1 ← `grouprange1`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete9` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/MidFloorEndGroup2` — `grouprange`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete10` — `delete`
- inputs: 0 ← `MidFloorEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete11/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete11` — `delete`
- inputs: 0 ← `MidFloorEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = MidFloorEndGroup2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/grouprange2` — `grouprange`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=378)]: `groupname1` = `chs("../grouprange1/groupname1")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../grouprange1/selectamount1")` · `selecttotal1` = ƒ`ch("../grouprange1/selecttotal1")`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/merge3` — `merge`
- inputs: 0 ← `delete11`; 1 ← `grouprange2`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge3`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `group` = MidFloorEveryOtherBay · `class` = 1 · `color` = 0.30000001192092896 0.07500000298023224 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = "x1 x2"

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete1` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = MidFloorEndGroup* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/MidFloorEndWalls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete1/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/merge1` — `merge`
- inputs: 0 ← `MidFloorEndWalls`; 1 ← `delete2`

#### `/CreateBldBase/MidFloor_ModBase/CreateBays1/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/TopFloor_ModBase` (60 nodes, context Sop)

- dots: __dot1 ← groupexpression1 0 1

#### `/CreateBldBase/TopFloor_ModBase/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/TopFloor_ModBase/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../TopFloorHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_walls

#### `/CreateBldBase/TopFloor_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/groupexpression1` — `groupexpression`
- inputs: 0 ← `groupdelete1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .8" · `mergeop1` = "replace"

#### `/CreateBldBase/TopFloor_ModBase/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/CreateBldBase/TopFloor_ModBase/color1` — `color`
- inputs: 0 ← `GroupWalls1`
- parms: `class` = 1 · `color` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/TopFloor_ModBase/delete3` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/groupdelete7` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/sort1` — `sort`
- inputs: 0 ← `groupdelete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/TopFloor_ModBase/sort2` — `sort`
- inputs: 0 ← `groupdelete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/TopFloor_ModBase/switch1` — `switch`
- inputs: 0 ← `sort1`; 1 ← `sort2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBldBase/TopFloor_ModBase/BayGroup` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/DoorWalls` — `grouprange`
- inputs: 0 ← `BayGroup`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `group1` = 1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateBldBase/TopFloor_ModBase/TopFloorFront` — `groupcreate`
- inputs: 0 ← `DoorWalls`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/delete4` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateBldBase/TopFloor_ModBase/TopFloorSides` — `groupcreate`
- inputs: 0 ← `CreateBays1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/delete5` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/TopFloorBack` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/TopFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/merge1` — `merge`
- inputs: 0 ← `TopFloorFront`; 1 ← `TopFloorSides`; 2 ← `TopFloorBack`; 3 ← `TopFloorCorners`

#### `/CreateBldBase/TopFloor_ModBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateBldBase/TopFloor_ModBase/transform1` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MifFloorIn", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/TopFloor_ModBase/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

#### `/CreateBldBase/TopFloor_ModBase/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MidFloorBaseOut

#### `/CreateBldBase/TopFloor_ModBase/MifFloorIn` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/TopFloor_ModBase/FrontExtrudeGroup` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBldBase/TopFloor_ModBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `FrontExtrudeGroup`
- parms [defaults: consensus(n=2149)]: `group` = FrontExtrudeGroup · `dist` = 4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBldBase/TopFloor_ModBase/Top` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBldBase/TopFloor_ModBase/delete6` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete6`

#### `/CreateBldBase/TopFloor_ModBase/delete7` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/divide1` — `divide`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/TopFloor_ModBase/facet1` — `facet`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/TopFloor_ModBase/delete8` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2 y2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/delete9` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/divide2` — `divide`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/TopFloor_ModBase/facet2` — `facet`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/TopFloor_ModBase/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/TopFloor_ModBase/delete11` — `delete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3347)]: `group` = "Cd_0_075_0_075_0_300 Cd_0_300_0_075_0_188" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/knife2` — `clip::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/CreateBldBase/TopFloor_ModBase/knife1` — `clip::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/CreateBldBase/TopFloor_ModBase/color2` — `color`
- inputs: 0 ← `knife1`
- parms: `class` = 1 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/TopFloor_ModBase/delete15` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/color3` — `color`
- inputs: 0 ← `delete15`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/TopFloor_ModBase/delete14` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorCorners · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/TopFrontWall1` — `groupcreate`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/delete12` — `delete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3347)]: `group` = "Cd_0_075_0_075_0_300 Cd_0_300_0_075_0_188" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/merge4` — `merge`
- inputs: 0 ← `knife2`; 1 ← `color3`; 2 ← `TopFrontWall1`; 3 ← `delete12`

#### `/CreateBldBase/TopFloor_ModBase/delete13` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/groupdelete4` — `groupdelete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/TopFrontWall` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/groupdelete6` — `groupdelete`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/TopFrontUnderside` — `groupcreate`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/merge3` — `merge` [display, render]
- inputs: 0 ← `merge4`; 1 ← `delete13`; 2 ← `TopFrontWall`; 3 ← `TopFrontUnderside`

#### `/CreateBldBase/TopFloor_ModBase/delete10` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorCorners · `negate` = "keep" · `range` = 0 ƒ`$N`

### Network `/CreateBldBase/TopFloor_ModBase/CreateBays1` (23 nodes, context Sop)

- dots: __dot1 ← groupdelete1 0 1

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete6` — `delete` [display, render]
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/TopFloorEndGroup1` — `grouprange`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete7` — `delete`
- inputs: 0 ← `TopFloorEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete8/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete8` — `delete`
- inputs: 0 ← `TopFloorEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../TopFloorEndGroup1/groupname1")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/sort1` — `sort`
- inputs: 0 ← `delete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byz" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = TopFloorEveryOtherBay · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/merge2` — `merge`
- inputs: 0 ← `delete8`; 1 ← `grouprange1`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete9` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/TopFloorEndGroup2` — `grouprange`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete10` — `delete`
- inputs: 0 ← `TopFloorEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete11/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete11` — `delete`
- inputs: 0 ← `TopFloorEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../TopFloorEndGroup2/groupname1")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/grouprange2` — `grouprange`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=378)]: `groupname1` = `chs("../grouprange1/groupname1")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../grouprange1/selectamount1")` · `selecttotal1` = ƒ`ch("../grouprange1/selecttotal1")`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/merge3` — `merge`
- inputs: 0 ← `delete11`; 1 ← `grouprange2`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge3`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `group` = TopFloorEveryOtherBay · `class` = 1 · `color` = 0.30000001192092896 0.07500000298023224 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = "x1 x2"

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete1` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = TopFloorEndGroup* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/TopFloorEndWalls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete1/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/merge1` — `merge`
- inputs: 0 ← `TopFloorEndWalls`; 1 ← `delete2`

#### `/CreateBldBase/TopFloor_ModBase/CreateBays1/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/GroundFloor_ModBase` (27 nodes, context Sop)

- dots: __dot1 ← groupexpression1 0 1

#### `/CreateBldBase/GroundFloor_ModBase/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/GroundFloor_ModBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../EntryFloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/CreateBldBase/GroundFloor_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/GroundFloor_ModBase/groupexpression1` — `groupexpression`
- inputs: 0 ← `groupdelete1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .8" · `mergeop1` = "replace"

#### `/CreateBldBase/GroundFloor_ModBase/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/CreateBldBase/GroundFloor_ModBase/color1` — `color`
- inputs: 0 ← `GroupWalls1`
- parms: `class` = 1 · `color` = 0.07500000298023224 0.30000001192092896 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/GroundFloor_ModBase/delete3` — `delete` [display, render, template]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/GroundFloor_ModBase/sort1` — `sort`
- inputs: 0 ← `groupdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/GroundFloor_ModBase/sort2` — `sort`
- inputs: 0 ← `groupdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/GroundFloor_ModBase/switch1` — `switch`
- inputs: 0 ← `sort1`; 1 ← `sort2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBldBase/GroundFloor_ModBase/BayGroup` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/GroundFloor_ModBase/DoorWalls` — `grouprange`
- inputs: 0 ← `BayGroup`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `group1` = 1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateBldBase/GroundFloor_ModBase/EntryLevelFront` — `groupcreate`
- inputs: 0 ← `DoorWalls`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/GroundFloor_ModBase/delete4` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateBldBase/GroundFloor_ModBase/EntryLevelSides` — `groupcreate`
- inputs: 0 ← `CreateBays1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/GroundFloor_ModBase/delete5` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/GroundFloor_ModBase/EntryLevelBack` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/GroundFloor_ModBase/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/GroundFloor_ModBase/EntryLevelCorners` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/GroundFloor_ModBase/merge1` — `merge`
- inputs: 0 ← `EntryLevelFront`; 1 ← `EntryLevelSides`; 2 ← `EntryLevelBack`; 3 ← `EntryLevelCorners`

#### `/CreateBldBase/GroundFloor_ModBase/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../LowerFloorHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/GroundFloor_ModBase/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/GroundFloor_ModBase/CreateBays1` (23 nodes, context Sop)

- dots: __dot1 ← groupdelete1 0 1

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete6` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/EntryLevelEndGroup1` — `grouprange`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete7` — `delete`
- inputs: 0 ← `EntryLevelEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete8/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete8` — `delete`
- inputs: 0 ← `EntryLevelEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelEndGroup1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/sort1` — `sort`
- inputs: 0 ← `delete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byz" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = EntryLevelEveryOtherBay · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/merge2` — `merge`
- inputs: 0 ← `delete8`; 1 ← `grouprange1`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete9` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/EntryLevelEndGroup2` — `grouprange`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete10` — `delete`
- inputs: 0 ← `EntryLevelEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete11/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete11` — `delete`
- inputs: 0 ← `EntryLevelEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelEndGroup2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/grouprange2` — `grouprange`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=378)]: `groupname1` = `chs("../grouprange1/groupname1")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../grouprange1/selectamount1")` · `selecttotal1` = ƒ`ch("../grouprange1/selecttotal1")`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/merge3` — `merge`
- inputs: 0 ← `delete11`; 1 ← `grouprange2`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge3`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `group` = EntryLevelEveryOtherBay · `class` = 1 · `color` = 0.30000001192092896 0.07500000298023224 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = "x1 x2"

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete1` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = EntryLevelEndGroup* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/EntryLevelEndWalls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete1/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/merge1` — `merge`
- inputs: 0 ← `EntryLevelEndWalls`; 1 ← `delete2`

#### `/CreateBldBase/GroundFloor_ModBase/CreateBays1/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/LowerFloor_ModBase` (28 nodes, context Sop)

- dots: __dot1 ← groupexpression1 0 1

#### `/CreateBldBase/LowerFloor_ModBase/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/LowerFloor_ModBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../LowerFloorHeight")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_walls

#### `/CreateBldBase/LowerFloor_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/LowerFloor_ModBase/groupexpression1` — `groupexpression`
- inputs: 0 ← `groupdelete1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .8" · `mergeop1` = "replace"

#### `/CreateBldBase/LowerFloor_ModBase/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/CreateBldBase/LowerFloor_ModBase/color1` — `color`
- inputs: 0 ← `GroupWalls1`
- parms: `class` = 1 · `color` = 0.07500000298023224 0.1875 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/LowerFloor_ModBase/delete3` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/LowerFloor_ModBase/sort1` — `sort`
- inputs: 0 ← `groupdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/LowerFloor_ModBase/sort2` — `sort`
- inputs: 0 ← `groupdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byx" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/LowerFloor_ModBase/switch1` — `switch`
- inputs: 0 ← `sort1`; 1 ← `sort2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBldBase/LowerFloor_ModBase/BayGroup` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/DoorWalls` — `grouprange`
- inputs: 0 ← `BayGroup`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `group1` = 1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateBldBase/LowerFloor_ModBase/LowerFloorFront` — `groupcreate`
- inputs: 0 ← `DoorWalls`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/delete4` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateBldBase/LowerFloor_ModBase/LowerFloorSides` — `groupcreate`
- inputs: 0 ← `CreateBays`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/delete5` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/LowerFloorBack` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/LowerFloor_ModBase/LowerFloorCorners` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/merge1` — `merge`
- inputs: 0 ← `LowerFloorFront`; 1 ← `LowerFloorSides`; 2 ← `LowerFloorBack`; 3 ← `LowerFloorCorners`

#### `/CreateBldBase/LowerFloor_ModBase/bound1` — `bound`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 1 1 1 · `maxpad` = 1 -1 1

#### `/CreateBldBase/LowerFloor_ModBase/LowerPoints` — `groupcreate`
- inputs: 0 ← `merge1`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/transform1` — `xform` [display, render]
- inputs: 0 ← `LowerPoints`
- parms [defaults: consensus(n=3618)]: `group` = LowerPoints · `t` = 0 -3 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/LowerFloor_ModBase/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/LowerFloor_ModBase/CreateBays` (23 nodes, context Sop)


#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete6` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/GroundLevelEndGroup1` — `grouprange`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete7` — `delete`
- inputs: 0 ← `GroundLevelEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = GroundLevelEndGroup1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete8` — `delete`
- inputs: 0 ← `GroundLevelEndGroup1`
- parms [defaults: consensus(n=3347)]: `group` = GroundLevelEndGroup1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/sort1` — `sort`
- inputs: 0 ← `delete7`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byz" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "on" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = GroundLevelEveryOtherBay · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/merge2` — `merge`
- inputs: 0 ← `delete8`; 1 ← `grouprange1`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete9` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/GroundLevelEndGroup2` — `grouprange`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete10` — `delete`
- inputs: 0 ← `GroundLevelEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = GroundLevelEndGroup2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete11` — `delete`
- inputs: 0 ← `GroundLevelEndGroup2`
- parms [defaults: consensus(n=3347)]: `group` = GroundLevelEndGroup2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/grouprange2` — `grouprange`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=378)]: `groupname1` = `chs("../grouprange1/groupname1")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../grouprange1/selectamount1")` · `selecttotal1` = 2

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/merge3` — `merge`
- inputs: 0 ← `delete11`; 1 ← `grouprange2`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge3`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `group` = GroundLevelEveryOtherBay · `class` = 1 · `color` = 0.30000001192092896 0.07500000298023224 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = "x1 x2"

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete1` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = GroundLevelEndGroup* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/GroundLevelEndWalls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/delete2` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = `chs("../delete1/group")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/merge1` — `merge` [display, render]
- inputs: 0 ← `GroundLevelEndWalls`; 1 ← `delete2`

#### `/CreateBldBase/LowerFloor_ModBase/CreateBays/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateBldBase/Top_ModBase` (108 nodes, context Sop)

- dots: __dot1 ← groupexpression1 0 1; __dot2 ← groupexpression2 0 1; __dot3 ← GroupWalls6 0 1; __dot4 ← GroupWalls6 0 1; __dot5 ← GroupWalls2 0 1; __dot6 ← GroupWalls6 0 1

#### `/CreateBldBase/Top_ModBase/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT_IN

#### `/CreateBldBase/Top_ModBase/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../PeakHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_walls

#### `/CreateBldBase/Top_ModBase/delete19` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2 y2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/delete23` — `delete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3347)]: `group` = TopCorners1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete23`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBldBase/Top_ModBase/delete27` — `delete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/TopSideTrimWall` — `groupcreate`
- inputs: 0 ← `delete27`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete26` — `delete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/TopSideWalls` — `groupcreate`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../TopHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_walls

#### `/CreateBldBase/Top_ModBase/groupdelete10` — `groupdelete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/groupexpression2` — `groupexpression`
- inputs: 0 ← `groupdelete10`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .8" · `mergeop1` = "replace"

#### `/CreateBldBase/Top_ModBase/delete11` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/GroupWalls4` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete11`

#### `/CreateBldBase/Top_ModBase/color2` — `color`
- inputs: 0 ← `GroupWalls4`
- parms: `class` = 1 · `color` = 0.5 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/Top_ModBase/delete14` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete13` — `groupdelete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopFront1` — `groupcreate`
- inputs: 0 ← `groupdelete13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete13` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete12` — `groupdelete`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopSides1` — `groupcreate`
- inputs: 0 ← `groupdelete12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete12` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete11` — `groupdelete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopBack1` — `groupcreate`
- inputs: 0 ← `groupdelete11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete15` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete14` — `groupdelete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopCorners1` — `groupcreate`
- inputs: 0 ← `groupdelete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/merge4` — `merge`
- inputs: 0 ← `TopFront1`; 1 ← `TopSides1`; 2 ← `TopBack1`; 3 ← `TopCorners1`

#### `/CreateBldBase/Top_ModBase/transform3` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../TopFloorIn", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/Top_ModBase/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateBldBase/Top_ModBase/FrontExtrudeGroup1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBldBase/Top_ModBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `FrontExtrudeGroup1`
- parms [defaults: consensus(n=2149)]: `group` = FrontExtrudeGroup* · `dist` = 4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBldBase/Top_ModBase/Top1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBldBase/Top_ModBase/delete20` — `delete`
- inputs: 0 ← `Top1`
- parms [defaults: consensus(n=3347)]: `group` = Top1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/GroupWalls6` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete20`

#### `/CreateBldBase/Top_ModBase/delete18` — `delete`
- inputs: 0 ← `GroupWalls6`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2 " · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/divide7` — `divide`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/Top_ModBase/facet6` — `facet`
- inputs: 0 ← `divide7`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/Top_ModBase/GroupWalls5` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `facet6`

#### `/CreateBldBase/Top_ModBase/delete17` — `delete`
- inputs: 0 ← `GroupWalls5`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete16` — `groupdelete`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopFrontWall2` — `groupcreate`
- inputs: 0 ← `groupdelete16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete16` — `delete`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/delete22` — `delete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=3347)]: `group` = TopCorners1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete15` — `groupdelete`
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopBackWall2` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete15`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete21` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/divide8` — `divide`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/Top_ModBase/facet7` — `facet`
- inputs: 0 ← `divide8`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/Top_ModBase/TopFrontUnderside` — `groupcreate`
- inputs: 0 ← `facet7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete24` — `delete`
- inputs: 0 ← `(__dot6)`
- parms [defaults: consensus(n=3347)]: `group` = TopCorners1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/delete25` — `delete`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/merge5` — `merge`
- inputs: 0 ← `TopSideTrimWall`; 1 ← `TopSideWalls`; 2 ← `TopFrontWall2`; 3 ← `TopBackWall2`; 4 ← `TopFrontUnderside`; 5 ← `delete25`

#### `/CreateBldBase/Top_ModBase/delete8` — `delete`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2 y2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/knife1` — `clip::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBldBase/Top_ModBase/divide3` — `divide`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/Top_ModBase/facet3` — `facet`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/Top_ModBase/groupdelete6` — `groupdelete`
- inputs: 0 ← `facet3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/LeftRoof` — `groupcreate`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/knife2` — `clip::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBldBase/Top_ModBase/divide4` — `divide`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/Top_ModBase/facet4` — `facet`
- inputs: 0 ← `divide4`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/Top_ModBase/groupdelete7` — `groupdelete`
- inputs: 0 ← `facet4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/RightRoof` — `groupcreate`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/groupexpression1` — `groupexpression`
- inputs: 0 ← `groupdelete1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .8" · `mergeop1` = "replace"

#### `/CreateBldBase/Top_ModBase/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/CreateBldBase/Top_ModBase/color1` — `color`
- inputs: 0 ← `GroupWalls1`
- parms: `class` = 1 · `color` = 0.5 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/Top_ModBase/delete3` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopFront` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete4` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopSides` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete5` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopBack` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopCorners` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/merge1` — `merge`
- inputs: 0 ← `TopFront`; 1 ← `TopSides`; 2 ← `TopBack`; 3 ← `TopCorners`

#### `/CreateBldBase/Top_ModBase/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../TopFloorIn", D_YMAX)+ch("../../../TopHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBldBase/Top_ModBase/IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBldBase/Top_ModBase/TopPoints` — `groupcreate`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN", D_XSIZE)+1` ƒ`bbox("../IN", D_YSIZE)` ƒ`bbox("../IN", D_ZSIZE)+1` · `t` = 0 ƒ`centroid("../IN", D_Y)+2` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/transform2` — `xform`
- inputs: 0 ← `TopPoints`
- parms [defaults: consensus(n=3618)]: `group` = TopPoints · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/CreateBldBase/Top_ModBase/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateBldBase/Top_ModBase/FrontExtrudeGroup` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBldBase/Top_ModBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `FrontExtrudeGroup`
- parms [defaults: consensus(n=2149)]: `group` = FrontExtrudeGroup · `dist` = 4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBldBase/Top_ModBase/Top` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBldBase/Top_ModBase/delete6` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete6`

#### `/CreateBldBase/Top_ModBase/delete7` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = "z1 z2 " · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/divide1` — `divide`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreateBldBase/Top_ModBase/facet1` — `facet`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreateBldBase/Top_ModBase/GroupWalls3` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `facet1`

#### `/CreateBldBase/Top_ModBase/delete9` — `delete`
- inputs: 0 ← `GroupWalls3`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete8` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopFrontWall` — `groupcreate`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/delete10` — `delete`
- inputs: 0 ← `GroupWalls3`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBldBase/Top_ModBase/groupdelete9` — `groupdelete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBldBase/Top_ModBase/TopBackWall` — `groupcreate`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/Top_ModBase/merge3` — `merge`
- inputs: 0 ← `LeftRoof`; 1 ← `RightRoof`; 2 ← `TopFrontWall`; 3 ← `TopBackWall`

#### `/CreateBldBase/Top_ModBase/merge6` — `merge`
- inputs: 0 ← `merge5`; 1 ← `merge3`

#### `/CreateBldBase/Top_ModBase/groupdelete17` — `groupdelete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=1061)]: `group1` = "x1 x2 y2"

#### `/CreateBldBase/Top_ModBase/output0` — `output`
- inputs: 0 ← `groupdelete17`
- parms: `outputidx` = 0

#### `/CreateBldBase/Top_ModBase/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TopFloorBaseOut

#### `/CreateBldBase/Top_ModBase/TopFloorIn` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBldBase/FootprintSquare1` (35 nodes, context Sop)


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
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare1/WallLeft` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` ƒ`ch("../add2/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")++ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")++ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprintSquare1/color9` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/Corner_02` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BuildingWidth")-(ch("../../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/CreateBldBase/FootprintSquare1/color10` — `color`
- inputs: 0 ← `add4`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/resample2` — `resample`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "off" · `length` = 8 · `dosegs` = "on" · `segs` = 2

#### `/CreateBldBase/FootprintSquare1/WallFront` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add4/pt1x")` ƒ`ch("../add4/pt1y")` ƒ`ch("../add4/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")-ch("../../../BldCornerSize")`

#### `/CreateBldBase/FootprintSquare1/color11` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/Corner_03` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`(ch("pt0z")-ch("../../../BuildingDepth"))+(ch("../../../BldCornerSize")*2)`

#### `/CreateBldBase/FootprintSquare1/color12` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/resample3` — `resample`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare1/WallRight` — `groupcreate`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")-ch("../../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/CreateBldBase/FootprintSquare1/color13` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/Corner_04` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt2x")` ƒ`ch("../add7/pt2y")` ƒ`ch("../add7/pt2z")` · `pt1` = ƒ`ch("../add1/pt0x")` ƒ`ch("../add1/pt0y")` ƒ`ch("../add1/pt0z")`

#### `/CreateBldBase/FootprintSquare1/color14` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintSquare1/resample4` — `resample`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprintSquare1/WallBack` — `groupcreate`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBldBase/FootprintSquare1/merge4` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `WallFront`; 4 ← `Corner_03`; 5 ← `WallRight`; 6 ← `Corner_04`; 7 ← `WallBack`

#### `/CreateBldBase/FootprintSquare1/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintSquare1/output0` — `output` [display, render]
- inputs: 0 ← `transform8`
- parms: `outputidx` = 0

#### `/CreateBldBase/FootprintSquare1/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../../../BuildingWidth")` 0 0 · `pt2` = ƒ`ch("../../../BuildingWidth")` 0 ƒ`ch("../../../BuildingDepth")` · `pt3` = 0 0 ƒ`ch("../../../BuildingDepth")`

#### `/CreateBldBase/FootprintSquare1/convert1` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateBldBase/FootprintSquare1/transform9` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprintSquare1/output1` — `output`
- inputs: 0 ← `transform9`
- parms: `outputidx` = 1

### Network `/CreateBldBase/FootprinL` (49 nodes, context Sop)


#### `/CreateBldBase/FootprinL/add11` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../../BuildingDepth")` · `pt2` = ƒ`ch("../../../BuildingWidth")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt2z")*0.5` · `pt4` = ƒ`ch("pt3x")*0.5` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("pt4x")` 0 0

#### `/CreateBldBase/FootprinL/transform7` — `xform`
- inputs: 0 ← `add11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBldBase/FootprinL/null1` — `null` [display, render]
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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

#### `/CreateBldBase/FootprinL/color1` — `color`
- inputs: 0 ← `resample4`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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

### Network `/CreateBldBase/FootprintRoundCorner` (78 nodes, context Sop)


#### `/CreateBldBase/FootprintRoundCorner/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FootprintSquare1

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBldBase/FootprintRoundCorner/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../../base_mod_size")` · `dosegs` = "off" · `segs` = 10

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

#### `/CreateBldBase/FootprintRoundCorner/output0` — `output` [display, render]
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

#### `/CreateBldBase/FootprintRoundCorner/output1` — `output`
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

## Code (wrangles, Python, multi-line strings) in full

### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/magic` · `snippet` (attribwrangle)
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

### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/magic` · `snippet` (attribwrangle)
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

### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/magic1` · `snippet` (attribwrangle)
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

### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/asign_instance_id` · `snippet` (attribwrangle)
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

### `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/magic2` · `snippet` (attribwrangle)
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

### `/CreateBldBase/TopFloor_ModBase/attribwrangle1` · `snippet` (attribwrangle)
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

### `/CreateBldBase/Top_ModBase/attribwrangle1` · `snippet` (attribwrangle)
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
