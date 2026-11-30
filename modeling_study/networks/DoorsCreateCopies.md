# DoorsCreateCopies 1.2 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingHelpers/AB.DoorsCreateCopies.1.2.hda`
- extracted: `C:/abtmp/mx/DoorsCreateCopies_1.2/AB_8_8Sop_1DoorsCreateCopies_8_81.2`
- operator: `AB::DoorsCreateCopies::1.2` label "AB Doors Create Copies"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 135
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `door_bank_sytle` "Door Bank Style" ordinal · default `1` · menu: 0 `0`  Single, 1 `1` Double, 2 `2` Triple, 3 `3` Quad
- `AddDoorInset` "Add Door Inset" toggle · default `1`
- `InsetDoorDepth` "Inset Door Depth" float · default `1` · range `0.01 2`
- `WinWallSides` "Door Wall Sides" float · default `0.5` · range `0.0001! 4`
- `DoorHeight` "Door Height" float · default `2.134` · range `0.0001 2`
- `MasterDoorStyle` "Door Style" ordinal · default `1` · menu: 0 `0` Residential, 1 `1` Commercial, 2 `2` Industrial, 3 `3` Roll Up, 4 `4` Specialty
- `handle_side` "Handle Position" ordinal · default `0` · menu: 0 `0` Right, 1 `1` Left
- `CM_DoorStyle` "Door Style" ordinal · default `0` · hidewhen `{ MasterDoorStyle != 1 }` · menu: 0 `0` Single Light
- `CM_DoorDepth` "Door Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_doorStileWidth` "Stile Width" float · default `0.15` · range `0.001 0.2` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorBottomRail` "Bottom Rail" float · default `0.4` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorTopRail` "Top Rail" float · default `0.15` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `HW_PullBarStyle` "Pull Bar Style" ordinal · default `1` · hidewhen `{ MasterDoorStyle != 1 }` · menu: 0 `0` 01, 1 `1` 02, 2 `3` 02
- `PB_01_PullBarLength` "Length" float · default `0.34` · range `0.001 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `PB_01_PullBarDepth` "Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorFrameColor` "Door Frame" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ MasterDoorStyle != 1 }`
- `CM_DoorGlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1` · hidewhen `{ MasterDoorStyle != 1 }`

## Node type census

`delete` 11, `block_begin` 10, `block_end` 9, `groupcreate` 9, `xform` 9, `null` 8, `object_merge` 7, `attribdelete` 7, `normal` 7, `fuse::2.0` 7, `attribwrangle` 6, `merge` 6, `knife` 6, `color` 5, `grid` 5, `output` 4, `attribpromote` 4, `switch` 3, `copytopoints::2.0` 3, `groupdelete` 2, `subnet` 2, `AB::DoorGenerator::4.0` 1, `polyextrude::2.0` 1, `attribcreate::2.0` 1, `uvunwrap` 1

## Nested HDA types used

- `AB::DoorGenerator::4.0` ×1

## Networks

### Network `/ (asset root)` (87 nodes, context Sop)

- dots: __dot1 ← foreach_end7 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/DoorGenerator1` — `AB::DoorGenerator::4.0`
- nested HDA instance, locked (matches definition)
- parms: `MasterDoorStyle` = ƒ`ch("../MasterDoorStyle")` · `handle_side` = ƒ`ch("../handle_side")` · `RS_DoorStyle` = "3" · `RS_DoorWidth` = ƒ`point("../foreach_CreateWindows", 0, "width", 0)` · `RS_DoorHeight` = ƒ`point("../foreach_CreateWindows", 0, "height", 0)` · `sepparm2` =  · `CM_DoorStyle` = ƒ`ch("../CM_DoorStyle")` · `CM_DoorWidth` = ƒ`point("../foreach_CreateWindows", 0, "width", 0)` · `CM_DoorHeight` = ƒ`point("../foreach_CreateWindows", 0, "height", 0)` · `CM_DoorDepth` = ƒ`ch("../CM_DoorDepth")` · `CM_doorStileWidth` = ƒ`ch("../CM_doorStileWidth")` · `CM_DoorBottomRail` = ƒ`ch("../CM_DoorBottomRail")` · `CM_DoorTopRail` = ƒ`ch("../CM_DoorTopRail")` · `HW_PullBarStyle` = ƒ`ch("../HW_PullBarStyle")` · `PB_01_PullBarLength` = ƒ`ch("../PB_01_PullBarLength")` · `PB_01_PullBarDepth` = ƒ`ch("../PB_01_PullBarDepth")` · `CM_DoorFrameColor` = ƒ`ch("../CM_DoorFrameColorr")` ƒ`ch("../CM_DoorFrameColorg")` ƒ`ch("../CM_DoorFrameColorb")` · `CM_DoorGlassColor` = ƒ`ch("../CM_DoorGlassColorr")` ƒ`ch("../CM_DoorGlassColorg")` ƒ`ch("../CM_DoorGlassColorb")` · `sepparm3` =  · `IN_DoorWidth` = 1 · `IN_DoorHeight` = 2.5 · `sepparm4` =  · `sepparm5` =  · `SpecialityDoorWidth` = 1 · `SpecialityDoorHeight` = 2.5 · `sepparm` = 

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorsOut

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallsOut

#### `/merge2` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/output1` — `output` [display, render, template]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_DoorPlaneCreate", 0, "width", 0)` ƒ`point("../foreach_DoorPlaneCreate", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/transform1` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorWallDivs` — `subnet`
- inputs: 0 ← `transform1`

#### `/transform6` — `xform`
- inputs: 0 ← `CreateDoorWallDivs`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/OUT_COMBINED` — `null`
- inputs: 0 ← `foreach_end3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `OUT_COMBINED`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/normal6` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/transform4` — `xform`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/foreach_end6` — `block_end`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/foreach_DoorPlaneCreate` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `foreach_DoorPlaneCreate`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/foreach_end7` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_DoorPlaneCreate · `templatepath` = ../foreach_DoorPlaneCreate

#### `/delete8` — `delete`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=3347)]: `group` = DoorPlaneGeo · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/DoorPlanes` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorWalls

#### `/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "DoorAboveAtatchPt1 DoorLeftAtatchPt1 DoorRightAtatchPt1" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = N · `primdel` = Cd

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateNameAttr1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowWalls

#### `/normal5` — `normal`
- inputs: 0 ← `CreateNameAttr1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlanes1

#### `/foreach_CreateWindowsAttrs` — `block_begin`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_CreateWindowsAttrs`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/foreach_end8` — `block_end`
- inputs: 0 ← `magic1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindowsAttrs · `templatepath` = ../foreach_CreateWindowsAttrs

#### `/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end8`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/attribpromote3` — `attribpromote`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/normal7` — `normal`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/transform7` — `xform`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/fuse5` — `fuse::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/foreach_end9` — `block_end`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `foreach_end9`
- parms: `ptdel` = Cd

#### `/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `DoorGenerator1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end10

#### `/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `copytopoints5`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end10` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/delete9` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = DoorPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/DoorWalls` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `ptdel` = "Cd height width"

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end10`
- parms: `ptdel` = "bld_id colorid height width" · `primdel` = id

#### `/attribdelete8` — `attribdelete`
- inputs: 0 ← `foreach_end10`
- parms: `vtxdel` = Cd

#### `/delete4` — `delete`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=3347)]: `group` = " @name=DoorGlass" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete4`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 4 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/delete5` — `delete`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=3347)]: `group` = "@name=Backplate @name=DoorFrame @name=DoorFrameMetal @name=PullBar" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete5`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 3 · `Ramp_Color` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.3330000042915344 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.6660000085830688 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 1 · `Ramp_Color4c` = 1 1 1 · `Ramp_Color4interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/merge3` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle4`

#### `/switch1` — `switch`
- inputs: 0 ← `attribdelete8`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/attribdelete7` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `ptdel` = "height width SeqID id"

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/DoorsOut` — `null`
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/group1` — `groupcreate`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/color2` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = 0.2568 0.2784 0.3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallsOut` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorWalls

#### `/delete1` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = "DoorAboveAtatchPt1 DoorLeftAtatchPt1 DoorRightAtatchPt1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/AttatchPointsOut` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlanes

#### `/foreach_CreateWindowsAttrs1` — `block_begin`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end11

#### `/magic2` — `attribwrangle`
- inputs: 0 ← `foreach_CreateWindowsAttrs1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/foreach_end11` — `block_end`
- inputs: 0 ← `magic2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindowsAttrs1 · `templatepath` = ../foreach_CreateWindowsAttrs1

#### `/foreach_begin6` — `block_begin`
- inputs: 0 ← `foreach_end11`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end12

#### `/attribpromote4` — `attribpromote`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/normal8` — `normal`
- inputs: 0 ← `attribpromote4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/transform8` — `xform`
- inputs: 0 ← `normal8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/fuse6` — `fuse::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/foreach_end12` — `block_end`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/CreateDoorPlanes` — `subnet`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `foreach_end12`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `CreateDoorPlanes`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/DoorPlanes1` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AttatchPointsOut

#### `/output2` — `output`
- inputs: 0 ← `object_merge9`
- parms: `outputidx` = 1

### Network `/CreateDoorWallDivs` (41 nodes, context Sop)

- dots: __dot1 ← knife1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox4`

#### `/CreateDoorWallDivs/WinPlane` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDoorWallDivs/knife6` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife4/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateDoorWallDivs/DoorWallSideL` — `groupcreate`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/color1` — `color`
- inputs: 0 ← `DoorWallSideL`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDoorWallDivs/knife4` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../WinPlane", D_XMAX)-ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/CreateDoorWallDivs/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../WinPlane", D_XMIN)+ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/CreateDoorWallDivs/DoorPlaneGeo` — `groupcreate`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/color3` — `color`
- inputs: 0 ← `DoorPlaneGeo`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDoorWallDivs/knife7` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../knife5/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateDoorWallDivs/DoorWallSideR` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/color2` — `color`
- inputs: 0 ← `DoorWallSideR`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDoorWallDivs/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color3`; 2 ← `color2`

#### `/CreateDoorWallDivs/knife10` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/CreateDoorWallDivs/groupdelete5` — `groupdelete`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateDoorWallDivs/WinWallTop` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/color5` — `color`
- inputs: 0 ← `WinWallTop`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDoorWallDivs/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `color5`

#### `/CreateDoorWallDivs/transform4` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/CreateDoorWallDivs/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2149)]: `group` = DoorPlaneGeo · `dist` = ƒ`-ch("../../InsetDoorDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = DoorInsetSides

#### `/CreateDoorWallDivs/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateDoorWallDivs/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateDoorWallDivs/switch1` — `switch` [display, render]
- inputs: 0 ← `transform4`; 1 ← `delete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddDoorInset")`

#### `/CreateDoorWallDivs/knife1` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../DoorHeight")` 0 · `dir` = 0 1 0

#### `/CreateDoorWallDivs/delete7` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = DoorWallSideR · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateDoorWallDivs/normal1` — `normal`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateDoorWallDivs/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateDoorWallDivs/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/CreateDoorWallDivs/DoorLeftAtatchPt1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/delete4` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = DoorWallSideL · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateDoorWallDivs/normal2` — `normal`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateDoorWallDivs/transform5` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateDoorWallDivs/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/CreateDoorWallDivs/DoorRightAtatchPt1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/delete8` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = WinWallTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateDoorWallDivs/normal3` — `normal`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateDoorWallDivs/transform6` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateDoorWallDivs/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/CreateDoorWallDivs/DoorAboveAtatchPt1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorWallDivs/merge6` — `merge`
- inputs: 0 ← `DoorLeftAtatchPt1`; 1 ← `DoorRightAtatchPt1`; 2 ← `DoorAboveAtatchPt1`

#### `/CreateDoorWallDivs/merge7` — `merge`
- inputs: 0 ← `switch1`; 1 ← `merge6`

#### `/CreateDoorWallDivs/output0` — `output`
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/CreateDoorPlanes` (6 nodes, context Sop)


#### `/CreateDoorPlanes/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../../foreach_begin1", 0, "width", 0)` ƒ`point("../../foreach_begin1", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/CreateDoorPlanes/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../../foreach_begin1", 0, "width", 0)` ƒ`point("../../foreach_begin1", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 3

#### `/CreateDoorPlanes/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../../foreach_begin1", 0, "width", 0)` ƒ`point("../../foreach_begin1", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 4

#### `/CreateDoorPlanes/grid5` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../../foreach_begin1", 0, "width", 0)` ƒ`point("../../foreach_begin1", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 5

#### `/CreateDoorPlanes/switch1` — `switch` [display, render]
- inputs: 0 ← `grid1`; 1 ← `grid3`; 2 ← `grid4`; 3 ← `grid5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../door_bank_sytle")`

#### `/CreateDoorPlanes/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/magic` · `snippet` (attribwrangle)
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

### `/magic1` · `snippet` (attribwrangle)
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

### `/asign_instance_id` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/magic2` · `snippet` (attribwrangle)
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
