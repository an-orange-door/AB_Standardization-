# WindowsCreateCopies 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingHelpers/AB.WindowsCreateCopies.2.0.hda`
- extracted: `C:/abtmp/mx/WindowsCreateCopies_2.0/AB_8_8Sop_1WindowsCreateCopies_8_82.0`
- operator: `AB::WindowsCreateCopies::2.0` label "AB Windows Create Copies"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 87
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `AddInsetWindows` "Add Window Inset" toggle · default `1`
- `win_wall_open_z` "Window Depth" float · default `0.1` · range `0.01 10`
- `WinWallSides` "Win Wall Sides" float · default `0.5` · range `0.0001! 4`
- `WinWallBaseHeight` "Below Win Height" float · default `0.75` · range `0.0001 2`
- `AboveWindowHeight` "Above Win Height" float · default `0.75` · range `0.0001 2`

## Node type census

`knife` 8, `block_begin` 7, `block_end` 6, `null` 6, `attribdelete` 5, `groupdelete` 5, `groupcreate` 5, `xform` 5, `color` 5, `object_merge` 4, `merge` 4, `attribwrangle` 3, `normal` 3, `fuse::2.0` 3, `output` 2, `switch` 2, `attribpromote` 2, `copytopoints::2.0` 2, `grid` 2, `delete` 2, `attribcreate::2.0` 2, `subnet` 1, `polyextrude::2.0` 1, `uvunwrap` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (54 nodes, context Sop)

- dots: __dot1 ← foreach_end7 0 1

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowPlanesOut

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowWallsOut

#### `/merge2` — `merge` [display, render]
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/output1` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/transform1` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWindowWallDivs` — `subnet`
- inputs: 0 ← `transform1`

#### `/transform6` — `xform`
- inputs: 0 ← `CreateWindowWallDivs`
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

#### `/foreach_WindowPlaneCreate` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `foreach_WindowPlaneCreate`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/foreach_end7` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate · `templatepath` = ../foreach_WindowPlaneCreate

#### `/delete8` — `delete`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=3347)]: `group` = WinPlaneGeo · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `ptdel` = "height width" · `primdel` = Cd

#### `/WinPlanes` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WinWalls

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = N · `primdel` = Cd

#### `/CreateNameAttr1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowWalls

#### `/normal5` — `normal`
- inputs: 0 ← `CreateNameAttr1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WinPlanes

#### `/foreach_CreateWindowsAttrs` — `block_begin`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_CreateWindowsAttrs`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`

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

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_CreateWindows", 0, "width", 0)` ƒ`point("../foreach_CreateWindows", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `foreach_end9`
- parms: `ptdel` = Cd

#### `/foreach_CreateWindows` — `block_begin`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `grid1`; 1 ← `foreach_CreateWindows`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/foreach_CreateWindows_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end10

#### `/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `copytopoints5`; 1 ← `foreach_CreateWindows_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end10` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateWindows · `templatepath` = ../foreach_CreateWindows

#### `/delete9` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = WinPlaneGeo · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WinWalls` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `ptdel` = "Cd height width"

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `foreach_end10`
- parms: `ptdel` = "bld_id  colorid" · `primdel` = id

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowPlanes

#### `/WindowPlanesOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WindowWallsOut` — `null`
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateWindowWallDivs` (32 nodes, context Sop)

- dots: __dot1 ← knife1 0 1; __dot2 ← (__dot3) 0 1; __dot3 ← merge1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/CreateWindowWallDivs/WinPlane` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWindowWallDivs/knife6` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife4/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateWindowWallDivs/groupdelete` — `groupdelete`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWindowWallDivs/WinWallSideL` — `groupcreate`
- inputs: 0 ← `groupdelete`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWallDivs/color1` — `color`
- inputs: 0 ← `WinWallSideL`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWindowWallDivs/knife4` — `knife`
- inputs: 0 ← `WinPlane`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../WinPlane", D_XMAX)-ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/CreateWindowWallDivs/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../WinPlane", D_XMIN)+ch("../../WinWallSides")` 0 0 · `dir` = 1 0 0

#### `/CreateWindowWallDivs/groupdelete2` — `groupdelete`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWindowWallDivs/WinPlaneGeo` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWallDivs/color3` — `color`
- inputs: 0 ← `WinPlaneGeo`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWindowWallDivs/knife7` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../knife5/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateWindowWallDivs/groupdelete3` — `groupdelete`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWindowWallDivs/WinWallSideR` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWallDivs/color2` — `color`
- inputs: 0 ← `WinWallSideR`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWindowWallDivs/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color3`; 2 ← `color2`

#### `/CreateWindowWallDivs/knife3` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/CreateWindowWallDivs/knife9` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../WinWallBaseHeight")` 0 · `dir` = 0 1 0

#### `/CreateWindowWallDivs/groupdelete4` — `groupdelete`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1061)]: `group1` = WinPlaneGeo

#### `/CreateWindowWallDivs/WinWallBase` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWallDivs/color4` — `color`
- inputs: 0 ← `WinWallBase`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWindowWallDivs/merge3` — `merge`
- inputs: 0 ← `knife3`; 1 ← `color4`

#### `/CreateWindowWallDivs/switch2` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateWindowWallDivs/knife10` — `knife`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/CreateWindowWallDivs/groupdelete5` — `groupdelete`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1061)]: `group1` = WinPlaneGeo

#### `/CreateWindowWallDivs/WinWallTop` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWallDivs/color5` — `color`
- inputs: 0 ← `WinWallTop`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWindowWallDivs/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `color5`

#### `/CreateWindowWallDivs/transform4` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/CreateWindowWallDivs/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2149)]: `group` = WinPlaneGeo · `dist` = ƒ`-ch("../../win_wall_open_z")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = WinInsetSides

#### `/CreateWindowWallDivs/switch1` — `switch`
- inputs: 0 ← `transform4`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddInsetWindows")`

#### `/CreateWindowWallDivs/knife1` — `knife` [display, render]
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../WinPlane", D_YMAX)-ch("../../AboveWindowHeight")` 0 · `dir` = 0 1 0

#### `/CreateWindowWallDivs/output0` — `output`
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
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```
