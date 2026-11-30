# BuildingFootprintGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.BuildingFootprintGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/BuildingFootprintGenerator_1.0/AB_8_8Sop_1BuildingFootprintGenerator_8_81.0`
- operator: `AB::BuildingFootprintGenerator::1.0` label "BuildingFootprintGenerator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 189
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `BuildingShape` "BuildingShape" ordinal · default `0` · menu: 0 `0` Rectangular, 1 `1` L, 2 `2` Rounded Corner
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `BuildingWidth` "Building Width" float · default `100` · range `4! 100`
- `BuildingDepth` "Building Depth" float · default `100` · range `4! 100`
- `BldCornerSize` "Building Corner Size" float · default `4` · range `0.1 10`
- `CornerStyle` "Corner Style" ordinal · default `0` · menu: 0 `0` Right Angle, 1 `1` Chamfer, 2 `2` Fillet · help: Right Angle keeps the true corner; Chamfer cuts across it; Fillet rounds it. Overridable per corner with a corner_style point attribute on the outline.
- `RoundCornerRatio` "Round Corner Ratio" float · default `0.4` · range `0 0.5` · help: Fillet radius of the Rounded Corner shape, as a fraction of Building Width. 0.4 reproduces the previous hardcoded value.
- `CornerDivs` "Corner Divisions" integer · default `12` · range `2 64` · help: Segments in a filleted corner.
- `LegacyNames` "Legacy Group Names" toggle · default `1` · help: Also emit WallFront / WallBack / WallLeft / WallRight for four-cornered footprints, so existing tools keep working while they are migrated to Wall_01..NN. Deprecated.
- `ModuleWidth` "Module Width" float · default `10` · range `1! 20`

## Node type census

`add` 32, `color` 30, `groupcreate` 30, `resample` 16, `null` 10, `output` 9, `xform` 9, `switch` 8, `object_merge` 8, `merge` 6, `delete` 6, `convert` 5, `subnet` 4, `attribwrangle` 4, `reverse` 2, `grouprange` 2, `join` 2, `mirror` 2, `circle` 1, `copytopoints::2.0` 1, `ends` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (29 nodes, context Sop)


#### `/FootprintSquare` — `subnet`

#### `/SquareFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareFootprintOut

#### `/LFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LFootprintOut

#### `/RoundedFootprintIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundedFootprintOut

#### `/switch1` — `switch`
- inputs: 0 ← `SquareFootprintIn`; 1 ← `LFootprintIn`; 2 ← `RoundedFootprintIn`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BuildingShape")`

#### `/switch3` — `switch`
- inputs: 0 ← `SquareFootprintIn`; 1 ← `LFootprintIn`; 2 ← `RoundedFootprintIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/switch_ToolModeOn` — `switch`
- inputs: 0 ← `switch1`; 1 ← `switch3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ToolModeOn")`

#### `/CreateNUp` — `attribwrangle`
- inputs: 0 ← `switch_ToolModeOn`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/BLD_FOOTPRINT_IN` — `null` [display, render]
- inputs: 0 ← `CreateNUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FootprinL` — `subnet`

#### `/FootprintRoundCorner` — `subnet`

#### `/SquareTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareTrimOut

#### `/LTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LTrimOut1

#### `/RoundedTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundedTrimOut

#### `/switch4` — `switch`
- inputs: 0 ← `SquareTrimIn`; 1 ← `LTrimIn`; 2 ← `RoundedTrimIn`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BuildingShape")`

#### `/switch5` — `switch`
- inputs: 0 ← `SquareTrimIn`; 1 ← `LTrimIn`; 2 ← `RoundedTrimIn`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/switch_ToolModeOn1` — `switch`
- inputs: 0 ← `switch4`; 1 ← `switch5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ToolModeOn")`

#### `/CreateNUp1` — `attribwrangle`
- inputs: 0 ← `switch_ToolModeOn1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/BuidlingTrimLineOut` — `null`
- inputs: 0 ← `CreateNUp1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareFootprintOut` — `null`
- inputs: 0 ← `FootprintSquare`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareTrimOut` — `null`
- inputs: 0 ← `FootprintSquare` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LFootprintOut` — `null`
- inputs: 0 ← `FootprinL`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LTrimOut1` — `null`
- inputs: 0 ← `FootprinL` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundedFootprintOut` — `null`
- inputs: 0 ← `FootprintRoundCorner`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundedTrimOut` — `null`
- inputs: 0 ← `FootprintRoundCorner` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FootprintOutline` — `attribwrangle`
- comment: Outline only. Shape is data; structure is computed downstream.
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/FootprintClassify` — `attribwrangle`
- inputs: 0 ← `FootprintOutline`
- comment: Classification. Replaces 277 nodes across three subnets.
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/output0` — `output`
- inputs: 0 ← `FootprintClassify`
- parms: `outputidx` = 0

#### `/output1` — `output`
- inputs: 0 ← `BuidlingTrimLineOut`
- parms: `outputidx` = 1

### Network `/FootprintSquare` (35 nodes, context Sop)


#### `/FootprintSquare/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../BldCornerSize")` 0 0 · `pt2` = 0 0 ƒ`ch("../../BldCornerSize")`

#### `/FootprintSquare/color2` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/Corner_01` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`ch("../../BuildingDepth")-ch("../../BldCornerSize")`

#### `/FootprintSquare/color8` — `color`
- inputs: 0 ← `add2`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintSquare/WallLeft` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` ƒ`ch("../add2/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z") + ch("../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x") + ch("../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/FootprintSquare/color9` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/Corner_02` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../BuildingWidth")-(ch("../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/FootprintSquare/color10` — `color`
- inputs: 0 ← `add4`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/resample2` — `resample`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintSquare/WallFront` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add4/pt1x")` ƒ`ch("../add4/pt1y")` ƒ`ch("../add4/pt1z")` · `pt1` = ƒ`ch("pt0x") + ch("../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z") - ch("../../BldCornerSize")`

#### `/FootprintSquare/color11` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/Corner_03` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`(ch("pt0z")-ch("../../BuildingDepth"))+(ch("../../BldCornerSize")*2)`

#### `/FootprintSquare/color12` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/resample3` — `resample`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintSquare/WallRight` — `groupcreate`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")-ch("../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/FootprintSquare/color13` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/Corner_04` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt2x")` ƒ`ch("../add7/pt2y")` ƒ`ch("../add7/pt2z")` · `pt1` = ƒ`ch("../add1/pt0x")` ƒ`ch("../add1/pt0y")` ƒ`ch("../add1/pt0z")`

#### `/FootprintSquare/color14` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintSquare/resample4` — `resample`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintSquare/WallBack` — `groupcreate`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintSquare/merge4` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `WallFront`; 4 ← `Corner_03`; 5 ← `WallRight`; 6 ← `Corner_04`; 7 ← `WallBack`

#### `/FootprintSquare/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FootprintSquare/output0` — `output`
- inputs: 0 ← `transform8`
- parms: `outputidx` = 0

#### `/FootprintSquare/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../../BuildingWidth")` 0 0 · `pt2` = ƒ`ch("../../BuildingWidth")` 0 ƒ`ch("../../BuildingDepth")` · `pt3` = 0 0 ƒ`ch("../../BuildingDepth")`

#### `/FootprintSquare/convert1` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/FootprintSquare/transform9` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FootprintSquare/output1` — `output` [display, render]
- inputs: 0 ← `transform9`
- parms: `outputidx` = 1

### Network `/FootprinL` (49 nodes, context Sop)


#### `/FootprinL/add11` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../BuildingDepth")` · `pt2` = ƒ`ch("../../BuildingWidth")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt2z")*0.5` · `pt4` = ƒ`ch("pt3x")*0.5` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("pt4x")` 0 0

#### `/FootprinL/transform7` — `xform`
- inputs: 0 ← `add11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FootprinL/null1` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FootprinL/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../BldCornerSize") - ch("../../BuildingDepth")` 0 0 · `pt2` = 0 0 ƒ`ch("../../BldCornerSize") - ch("../../BuildingDepth")`

#### `/FootprinL/color5` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/Corner_01` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`(ch("../../BuildingDepth")*0.5) - ch("../../BldCornerSize")`

#### `/FootprinL/resample4` — `resample`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprinL/color1` — `color`
- inputs: 0 ← `resample4`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/WallRight_01` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 0 ƒ`ch("../add2/pt1z")` · `pt1` = 0 0 ƒ`ch("../add2/pt1z") + ch("../../BldCornerSize")` · `pt2` = ƒ`-ch("../../BldCornerSize")` 0 ƒ`ch("../add2/pt1z") + ch("../../BldCornerSize")`

#### `/FootprinL/color6` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/Corner_02` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`-(ch("../add3/pt2x") + (ch("../../BuildingWidth")* 0.5))` 0 ƒ`ch("pt0z")`

#### `/FootprinL/resample5` — `resample`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprinL/color7` — `color`
- inputs: 0 ← `resample5`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/WallFront_01` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add4/pt1x")` ƒ`ch("../add4/pt1y")` ƒ`ch("../add4/pt1z")` · `pt1` = ƒ`ch("pt0x")-ch("../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")-ch("../../BldCornerSize")`

#### `/FootprinL/color8` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/Corner_03` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")-ch("../../BuildingDepth")+(ch("../../BldCornerSize")*2)`

#### `/FootprinL/color9` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/resample6` — `resample`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprinL/WallLeft` — `groupcreate`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")+ch("../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/FootprinL/color10` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/Corner_04` — `groupcreate`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt2x")` ƒ`ch("../add7/pt2y")` ƒ`ch("../add7/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../BuildingWidth")-(ch("../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/FootprinL/color11` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/resample7` — `resample`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprinL/WallBack` — `groupcreate`
- inputs: 0 ← `resample7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add8/pt1x")` ƒ`ch("../add8/pt1y")` ƒ`ch("../add8/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")+ch("../../BldCornerSize")`

#### `/FootprinL/color12` — `color`
- inputs: 0 ← `add9`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/Corner_05` — `groupcreate`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add10` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add9/pt2x")` ƒ`ch("../add9/pt2y")` ƒ`ch("../add9/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")+(ch("../../BuildingDepth")*0.5)-(ch("../../BldCornerSize")*2)`

#### `/FootprinL/color14` — `color`
- inputs: 0 ← `add10`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/resample8` — `resample`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprinL/WallRight_02` — `groupcreate`
- inputs: 0 ← `resample8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add12` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add10/pt1x")` ƒ`ch("../add10/pt1y")` ƒ`ch("../add10/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")+ch("../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x")-ch("../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/FootprinL/color13` — `color`
- inputs: 0 ← `add12`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/Corner_06` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/add13` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add12/pt2x")` ƒ`ch("../add12/pt2y")` ƒ`ch("../add12/pt2z")` · `pt1` = ƒ`ch("../add1/pt0x")` ƒ`ch("../add1/pt0y")` ƒ`ch("../add1/pt0z")`

#### `/FootprinL/color15` — `color`
- inputs: 0 ← `add13`
- parms: `class` = 1 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprinL/resample9` — `resample`
- inputs: 0 ← `color15`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprinL/WallFront_02` — `groupcreate`
- inputs: 0 ← `resample9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprinL/merge1` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallRight_01`; 2 ← `Corner_02`; 3 ← `WallFront_01`; 4 ← `Corner_03`; 5 ← `WallLeft`; 6 ← `Corner_04`; 7 ← `WallBack`; 8 ← `Corner_05`; 9 ← `WallRight_02`; 10 ← `Corner_06`; 11 ← `WallFront_02`

#### `/FootprinL/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FootprinL/output0` — `output`
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

#### `/FootprinL/output1` — `output` [display, render]
- inputs: 0 ← `null1`
- parms: `outputidx` = 1

### Network `/FootprintRoundCorner` (61 nodes, context Sop)


#### `/FootprintRoundCorner/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FootprintSquare

#### `/FootprintRoundCorner/IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FootprintRoundCorner/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`bbox("../IN", D_XSIZE)*0.4` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 90

#### `/FootprintRoundCorner/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FootprintRoundCorner/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FootprintRoundCorner/arc` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../BldCornerSize")` 0 0 · `pt2` = 0 0 ƒ`ch("../../BldCornerSize")`

#### `/FootprintRoundCorner/color3` — `color`
- inputs: 0 ← `add1`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/Corner_01` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add1/pt2x")` ƒ`ch("../add1/pt2y")` ƒ`ch("../add1/pt2z")` · `pt1` = 0 0 ƒ`ch("../../BuildingDepth") - ch("../../BldCornerSize")`

#### `/FootprintRoundCorner/color8` — `color`
- inputs: 0 ← `add2`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/resample1` — `resample`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintRoundCorner/WallLeft` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` ƒ`ch("../add2/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")+ ch("../../BldCornerSize")` · `pt2` = ƒ`ch("pt1x") + ch("../../BldCornerSize")` ƒ`ch("pt1y")` ƒ`ch("pt1z")`

#### `/FootprintRoundCorner/color9` — `color`
- inputs: 0 ← `add3`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/Corner_02` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt2x")` ƒ`ch("../add3/pt2y")` ƒ`ch("../add3/pt2z")` · `pt1` = ƒ`ch("pt0x")+ch("../../BuildingWidth") - (ch("../../BldCornerSize")*2)` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/FootprintRoundCorner/color10` — `color`
- inputs: 0 ← `add9`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/resample5` — `resample`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintRoundCorner/WallFront` — `groupcreate`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add9/pt1x")` ƒ`ch("../add9/pt1y")` ƒ`ch("../add9/pt1z")` · `pt1` = ƒ`ch("pt0x")+ch("../../BldCornerSize")` ƒ`ch("pt0y")` ƒ`ch("pt0z")` · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")` ƒ`ch("pt1z")-ch("../../BldCornerSize")`

#### `/FootprintRoundCorner/color11` — `color`
- inputs: 0 ← `add5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/Corner_03` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt2x")` ƒ`ch("../add5/pt2y")` ƒ`ch("../add5/pt2z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`((ch("pt0z")-ch("../../BuildingDepth"))+(ch("../../BldCornerSize")*2)) + ch("../circle1/radx")`

#### `/FootprintRoundCorner/color12` — `color`
- inputs: 0 ← `add6`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/resample6` — `resample`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintRoundCorner/WallRight` — `groupcreate`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add6/pt1x")` ƒ`ch("../add6/pt1y")` ƒ`ch("../add6/pt1z")` · `pt1` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")-ch("../../BldCornerSize")`

#### `/FootprintRoundCorner/color13` — `color`
- inputs: 0 ← `add7`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/Corner_04` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/resample3` — `resample`
- inputs: 0 ← `arc`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintRoundCorner/delete1` — `delete`
- inputs: 0 ← `Corner_04`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/FootprintRoundCorner/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `resample3`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/FootprintRoundCorner/color16` — `color`
- inputs: 0 ← `copytopoints1`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/LastPnt1` — `grouprange`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/FootprintRoundCorner/delete2` — `delete`
- inputs: 0 ← `LastPnt1`
- parms [defaults: consensus(n=3347)]: `group` = LastPnt1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/FootprintRoundCorner/transform9` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../BldCornerSize")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FootprintRoundCorner/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `transform9`

#### `/FootprintRoundCorner/add8` — `add`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/FootprintRoundCorner/color14` — `color`
- inputs: 0 ← `add8`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/Corner_05` — `groupcreate`
- inputs: 0 ← `color14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/LastPnt2` — `grouprange`
- inputs: 0 ← `Corner_05`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/FootprintRoundCorner/delete4` — `delete`
- inputs: 0 ← `LastPnt2`
- parms [defaults: consensus(n=3347)]: `group` = LastPnt2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/FootprintRoundCorner/Corner_01_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Corner_01

#### `/FootprintRoundCorner/delete3` — `delete`
- inputs: 0 ← `Corner_01_IN`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/FootprintRoundCorner/merge5` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete3`

#### `/FootprintRoundCorner/add10` — `add`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/FootprintRoundCorner/color15` — `color`
- inputs: 0 ← `add10`
- parms: `class` = 1 · `color` = ƒ`ch("../color8/colorr")` ƒ`ch("../color8/colorg")` ƒ`ch("../color8/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FootprintRoundCorner/resample7` — `resample`
- inputs: 0 ← `color15`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`ch("../../ModuleWidth")` · `dosegs` = "off" · `segs` = 10

#### `/FootprintRoundCorner/WallRight1` — `groupcreate`
- inputs: 0 ← `resample7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FootprintRoundCorner/merge4` — `merge`
- inputs: 0 ← `Corner_01`; 1 ← `WallLeft`; 2 ← `Corner_02`; 3 ← `WallFront`; 4 ← `Corner_03`; 5 ← `WallRight`; 6 ← `Corner_04`; 7 ← `color16`; 8 ← `Corner_05`; 9 ← `WallRight1`

#### `/FootprintRoundCorner/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FootprintRoundCorner/transform10` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/FootprintRoundCorner/mirror1` — `mirror`
- inputs: 0 ← `transform10`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/FootprintRoundCorner/switch1` — `switch`
- inputs: 0 ← `mirror1`; 1 ← `transform10`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/FootprintRoundCorner/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/FootprintRoundCorner/CurvePreperation` — `subnet`
- inputs: 0 ← `transform8`

#### `/FootprintRoundCorner/transform11` — `xform`
- inputs: 0 ← `CurvePreperation`
- comment: Referenced from transform10
- parms [defaults: consensus(n=3618)]: `group` = ƒ`chs("../transform10/group")` · `grouptype` = ƒ`ch("../transform10/grouptype")` · `xOrd` = ƒ`ch("../transform10/xOrd")` · `rOrd` = ƒ`ch("../transform10/rOrd")` · `t` = ƒ`ch("../transform10/tx")` ƒ`ch("../transform10/ty")` ƒ`ch("../transform10/tz")` · `r` = ƒ`ch("../transform10/rx")` ƒ`ch("../transform10/ry")` ƒ`ch("../transform10/rz")` · `s` = ƒ`ch("../transform10/sx")` ƒ`ch("../transform10/sy")` ƒ`ch("../transform10/sz")` · `shear` = ƒ`ch("../transform10/shear1")` ƒ`ch("../transform10/shear2")` ƒ`ch("../transform10/shear3")` · `scale` = ƒ`ch("../transform10/scale")` · `p` = ƒ`ch("../transform10/px")` ƒ`ch("../transform10/py")` ƒ`ch("../transform10/pz")` · `pr` = ƒ`ch("../transform10/prx")` ƒ`ch("../transform10/pry")` ƒ`ch("../transform10/prz")` · `prexform_xOrd` = ƒ`ch("../transform10/prexform_xOrd")` · `prexform_rOrd` = ƒ`ch("../transform10/prexform_rOrd")` · `prexform_t` = ƒ`ch("../transform10/prexform_tx")` ƒ`ch("../transform10/prexform_ty")` ƒ`ch("../transform10/prexform_tz")` · `prexform_r` = ƒ`ch("../transform10/prexform_rx")` ƒ`ch("../transform10/prexform_ry")` ƒ`ch("../transform10/prexform_rz")` · `prexform_s` = ƒ`ch("../transform10/prexform_sx")` ƒ`ch("../transform10/prexform_sy")` ƒ`ch("../transform10/prexform_sz")` · `prexform_shear` = ƒ`ch("../transform10/prexform_shear1")` ƒ`ch("../transform10/prexform_shear2")` ƒ`ch("../transform10/prexform_shear3")` · `movecentroid` = ƒ`ch("../transform10/movecentroid")` · `attribs` = ƒ`chs("../transform10/attribs")` · `updatenmls` = ƒ`ch("../transform10/updatenmls")` · `updateaffectednmls` = ƒ`ch("../transform10/updateaffectednmls")` · `vlength` = ƒ`ch("../transform10/vlength")` · `invertxform` = ƒ`ch("../transform10/invertxform")` · `addattrib` = ƒ`ch("../transform10/addattrib")` · `outputattrib` = ƒ`chs("../transform10/outputattrib")` · `outputmerge` = ƒ`ch("../transform10/outputmerge")`

#### `/FootprintRoundCorner/mirror2` — `mirror`
- inputs: 0 ← `transform11`
- comment: Referenced from mirror1
- parms: `group` = ƒ`chs("../mirror1/group")` · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = ƒ`ch("../mirror1/originx")` ƒ`ch("../mirror1/originy")` ƒ`ch("../mirror1/originz")` · `dir` = ƒ`ch("../mirror1/dirx")` ƒ`ch("../mirror1/diry")` ƒ`ch("../mirror1/dirz")` · `dist` = ƒ`ch("../mirror1/dist")` · `reversenml` = ƒ`ch("../mirror1/reversenml")` · `keepOriginal` = ƒ`ch("../mirror1/keepOriginal")` · `consolidatepts` = ƒ`ch("../mirror1/consolidatepts")` · `consolidatetol` = ƒ`ch("../mirror1/consolidatetol")` · `consolidateunshared` = "on" · `createoutputgroup` = ƒ`ch("../mirror1/createoutputgroup")` · `outputgroup` = ƒ`chs("../mirror1/outputgroup")`

#### `/FootprintRoundCorner/switch2` — `switch`
- inputs: 0 ← `mirror2`; 1 ← `transform11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/FootprintRoundCorner/output1` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 1

### Network `/FootprintRoundCorner/CurvePreperation` (14 nodes, context Sop)

- dots: __dot1 ← convert1 0 1

#### `/FootprintRoundCorner/CurvePreperation/add11` — `add`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/FootprintRoundCorner/CurvePreperation/convert1` — `convert`
- inputs: 0 ← `add11`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/FootprintRoundCorner/CurvePreperation/join2` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/FootprintRoundCorner/CurvePreperation/reverse1` — `reverse`
- inputs: 0 ← `join2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FootprintRoundCorner/CurvePreperation/ends1` — `ends`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/FootprintRoundCorner/CurvePreperation/output0` — `output` [display, render]
- inputs: 0 ← `ends1`
- parms: `outputidx` = 0

#### `/FootprintRoundCorner/CurvePreperation/delete2` — `delete`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3347)]: `group` = arc · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FootprintRoundCorner/CurvePreperation/convert3` — `convert`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FootprintRoundCorner/CurvePreperation/convert2` — `convert`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/FootprintRoundCorner/CurvePreperation/resample1` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 44

#### `/FootprintRoundCorner/CurvePreperation/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = arc · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FootprintRoundCorner/CurvePreperation/convert4` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/FootprintRoundCorner/CurvePreperation/join3` — `join`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/FootprintRoundCorner/CurvePreperation/merge1` — `merge`
- inputs: 0 ← `join3`; 1 ← `convert4`

## Code (wrangles, Python, multi-line strings) in full

### `/FootprintOutline` · `snippet` (attribwrangle)
```c
// AB::BuildingFootprintGenerator — outline generation. Detail wrangle.
//
// Emits ONE closed polygon: the building outline, plus the per-corner
// `corner_style` / `corner_radius` point attributes. It feeds
// footprint_classify.vex, which turns the outline into the alternating
// Corner_k / Wall_k structure.
//
// ─── WHY THE SPLIT ───────────────────────────────────────────────────────────
// Shape is DATA; structure is COMPUTED. Today each shape is its own subnet
// (75 / 110 / 92 nodes) because the corners and walls are hand-authored per
// shape, so a new shape costs a new network. Here a shape is a point list and
// classification is shared, so adding one costs a menu entry and a few lines.
//
// ─── THE OUTLINES ────────────────────────────────────────────────────────────
// Derived by measuring the shipping tool, not invented — see
// parity_l_rounded.py. All are centred on the origin.
//   0 Rectangular    W x D
//   1 L              W x D with a W/2 x D/2 notch in the +X/+Z quadrant
//   2 Rounded Corner W x D with the +X/+Z corner filleted
//
// ⚠ MENU ORDER IS APPEND-ONLY. The ordinal is stored in every saved scene, so
// reordering silently repoints existing nodes at a different shape. New entries
// go after 2, never before.

int   SHAPE = chi("../BuildingShape");
float W     = chf("../BuildingWidth");
float D     = chf("../BuildingDepth");

// ⚠ MEASURED: the shipping Rounded Corner arc is 0.40 x BuildingWidth, every
// time, and is independent of BldCornerSize. That ratio was hardcoded with no
// parameter — a user could not control the arc at all. It is a parm now, and
// this default preserves the existing look.
float RRATIO = ch("../RoundCornerRatio");

float hw = W * 0.5;
float hd = D * 0.5;

vector P[];
float  style[];
float  radius[];

// -1 style means "inherit the global", so a shape that sets no per-corner
// override does not silently pin every corner. Radius 0 likewise.
if (SHAPE == 1) {
    // L — the reflex vertex first is deliberate only for readability; the
    // classifier normalises the start vertex to the bounding-box minimum, so
    // the order written here does not decide Corner_01.
    P = array(set(0, 0, 0),
              set(0, 0, hd),
              set(-hw, 0, hd),
              set(-hw, 0, -hd),
              set(hw, 0, -hd),
              set(hw, 0, 0));
    for (int i = 0; i < 6; i++) { append(style, -1); append(radius, 0.0); }

} else {
    // 0 Rectangular and 2 Rounded Corner share the outline; 2 only differs by
    // filleting ONE corner. That is the whole difference, and it is why the
    // shipping tool needed a separate 92-node subnet for it.
    P = array(set(-hw, 0, -hd),
              set(-hw, 0,  hd),
              set( hw, 0,  hd),
              set( hw, 0, -hd));
    for (int i = 0; i < 4; i++) { append(style, -1); append(radius, 0.0); }
    if (SHAPE == 2) {
        style[2]  = 2;                 // the +X/+Z corner
        radius[2] = W * RRATIO;
    }
}

int poly = addprim(0, "poly");
for (int i = 0; i < len(P); i++) {
    int pt = addpoint(0, P[i]);
    setpointattrib(0, "corner_style",  pt, style[i]);
    setpointattrib(0, "corner_radius", pt, radius[i]);
    addvertex(0, poly, pt);
}
setprimintrinsic(0, "closed", poly, 1);
```

### `/FootprintClassify` · `snippet` (attribwrangle)
```c
// AB::BuildingFootprintGenerator — footprint classification. Detail wrangle.
//
// Takes ONE closed planar polygon (the outline) and emits the alternating
// Corner / Wall structure the building tools consume, for ANY vertex count.
//
// ─── WHY THIS REPLACES THREE HAND-BUILT SUBNETS ──────────────────────────────
// Today Rectangular, L and Rounded Corner are separate networks totalling 277
// nodes, and the node count scales with EDGE COUNT: a 4-edge rectangle has 8
// groupcreate / 8 color / 8 attribcreate, a 6-edge L has 12 of each. Adding a U
// meant hand-authoring 8 walls and 8 corners, which is why FootprintU was
// abandoned half-built. Here the shape is data and the structure is computed.
//
// ─── THE INVARIANT, AND WHERE IT STOPS BEING TRUE ────────────────────────────
// MEASURED across all 162 baseline cases: prim 2k is named as a corner, prim
// 2k+1 as a wall, N corners == N walls, covering every prim.
// ⚠ THAT HOLDS POSITIONALLY AND NOT GEOMETRICALLY. Checked against the actual
// geometry at W=D=100, corner 0.5:
//   * Rectangular — 0 chain breaks, every corner spans 0.71. Correct.
//   * L           — 12 of 12 prims do NOT chain, and `Corner_01` spans 140.71
//                   where it should span 0.71. A defect, not a convention.
//   * Rounded     — 10 of 10 do not chain; `arc` (chord 56.57 = 40*sqrt(2)) is
//                   geometrically a CORNER sitting in a wall slot.
// So parity against the baseline must FAIL in enumerated places — footprint_plan §6c.
//
// ─── NAMING ──────────────────────────────────────────────────────────────────
//     Corner_01 … Corner_NN        Wall_01 … Wall_NN      zero-padded
// Wall_k FOLLOWS Corner_k around the perimeter, so a consumer can find the
// walls adjoining any corner arithmetically. No such relation exists today.
//
// ─── FIXES FROM THE ADVERSARIAL REVIEW ───────────────────────────────────────
// Every item below shipped broken in the first version and was found by review,
// not by the test — which is why the test now names the defect each assertion
// trips on.
//   A  input validation: multiple prims, open, non-planar, self-intersecting,
//      duplicate points. A SECOND input primitive survived and INVERTED the
//      invariant (corners landed on odd indices) with no error at all.
//   B  a collinear vertex was classified REFLEX (turn == 0 fell to the -1
//      branch), so a resampled curve got an inner fillet cut into a flat wall.
//   C  zero-length walls were emitted silently; footprint_area reported the
//      INPUT outline's area, up to 30% wrong.
//   D  corner treatment is PER CORNER. It has to be: the shipping Rounded shape
//      is three 90-degree chamfers plus ONE fillet, which a global toggle
//      cannot express. The old arc was also a quadratic Bezier, not an arc —
//      measured 80% radius variation against the shipping tool's 0.005%.
//   E  compass aliases were assigned by LOOP INDEX (`COMPASS[i % 4]`), so
//      WallFront landed on the back wall. Now derived from direction.
//   F  the start vertex is normalised, so Corner_01 is the same physical corner
//      regardless of input vertex order.

int    LEGACY   = chi("../LegacyNames");
float  CORNER   = chf("../BldCornerSize");
int    STYLE    = chi("../CornerStyle");     // 0 RIGHT ANGLE (default), 1 chamfer, 2 fillet
int    ARCDIV   = max(chi("../CornerDivs"), 2);

float  EPS      = 1e-5;
float  MINWALL  = 1e-4;

// ── A. read and VALIDATE the outline ─────────────────────────────────────────
int nprim = nprimitives(0);
if (nprim != 1) {
    error("Footprint expects exactly ONE closed polygon; got %d primitives. A second primitive survives into the output and inverts the corner/wall ordering.", nprim);
}
int inprim = 0;
int pts[] = primpoints(0, inprim);
int n = len(pts);
if (n < 3) {
    error("Footprint needs at least 3 points, got %d.", n);
}
if (primintrinsic(0, "closed", inprim) == 0) {
    error("Footprint outline must be CLOSED. An open polyline is otherwise silently closed with a phantom wall.");
}

vector P[];
for (int i = 0; i < n; i++) {
    // assign to a typed temp first: append() cannot resolve its overload from a
    // bare point() call, and the error names both candidates, not the cause.
    vector p = point(0, "P", pts[i]);
    if (abs(p.y) > 1e-3) {
        error("Footprint must be planar on Y=0; point %d is at y=%g. Angles are computed in the ground plane and would be silently wrong.", i, p.y);
    }
    append(P, p);
}
for (int i = 0; i < n; i++) {
    if (distance(P[i], P[(i + 1) % n]) < EPS) {
        error("Duplicate consecutive points at index %d. They produce a phantom reflex corner and a zero-length wall.", i);
    }
}

// ── enforce winding, then NORMALISE THE START VERTEX (F) ─────────────────────
// Shoelace on XZ: a footprint lies in the ground plane, not XY.
//
// ⚠ SIGN CONVENTION — Jordan, 2026-08-15: "running counter clockwise creates
// negative winding." In the (x,z) algebra a positive shoelace is
// counter-clockwise in an ABSTRACT 2D plane, but viewed from above in a Y-up
// world the Z axis is effectively flipped, so **counter-clockwise from above is
// NEGATIVE**. The shipping tool's rectangle measures -10000 and is the correct
// one. An earlier version of this file enforced POSITIVE, which reversed the
// traversal against the house convention — geometry identical, order backwards,
// and every corner index running the wrong way round the building.
float area2 = 0;
for (int i = 0; i < n; i++) {
    vector a = P[i], b = P[(i + 1) % n];
    area2 += a.x * b.z - b.x * a.z;
}
if (area2 > 0) {                    // clockwise from above -> reverse
    vector r[];
    append(r, P[0]);
    for (int i = n - 1; i >= 1; i--) append(r, P[i]);
    P = r;
    area2 = -area2;
}
// area2 is now NEGATIVE, i.e. counter-clockwise seen from above.

// Corner_01 must be the same PHYSICAL corner however the input was ordered, or
// every wall index shuffles and downstream bindings rebind to the wrong wall —
// silently. Rule: start at the vertex nearest the bounding-box minimum.
vector lo = P[0];
foreach (vector p; P) { lo.x = min(lo.x, p.x); lo.z = min(lo.z, p.z); }
int start = 0;
float best = 1e30;
for (int i = 0; i < n; i++) {
    float d = (P[i].x - lo.x) * (P[i].x - lo.x) + (P[i].z - lo.z) * (P[i].z - lo.z);
    if (d < best - EPS) { best = d; start = i; }
}
if (start != 0) {
    vector r[];
    for (int i = 0; i < n; i++) append(r, P[(start + i) % n]);
    P = r;
}

// self-intersection, once ordering is settled
for (int i = 0; i < n; i++) {
    vector a = P[i], b = P[(i + 1) % n];
    for (int j = i + 2; j < n; j++) {
        if (i == 0 && j == n - 1) continue;
        vector c = P[j], d = P[(j + 1) % n];
        float d1 = (d.x-c.x)*(a.z-c.z) - (d.z-c.z)*(a.x-c.x);
        float d2 = (d.x-c.x)*(b.z-c.z) - (d.z-c.z)*(b.x-c.x);
        float d3 = (b.x-a.x)*(c.z-a.z) - (b.z-a.z)*(c.x-a.x);
        float d4 = (b.x-a.x)*(d.z-a.z) - (b.z-a.z)*(d.x-a.x);
        if (((d1 > 0) != (d2 > 0)) && ((d3 > 0) != (d4 > 0))) {
            error("Footprint outline SELF-INTERSECTS between edges %d and %d. Winding and interior are undefined for such a polygon.", i, j);
        }
    }
}

// ── B. per-vertex classification ─────────────────────────────────────────────
float angle[];      // interior angle, degrees
int   convex[];     // +1 convex, 0 collinear, -1 reflex
float ext[];        // how far the corner reaches along each adjacent edge
int   style[];      // per-corner treatment
float radius[];     // fillet radius, INDEPENDENT of BldCornerSize

for (int i = 0; i < n; i++) {
    vector prev = P[(i - 1 + n) % n];
    vector cur  = P[i];
    vector next = P[(i + 1) % n];
    vector din  = normalize(cur - prev);
    vector dout = normalize(next - cur);

    // `turn` is the 2D cross product on the ground plane, in the SAME
    // handedness as the shoelace above. (It is the NEGATION of the 3D cross
    // product's Y component — an earlier comment claimed otherwise, which is a
    // trap for the next person making a sign fix in this file.)
    // With the outline wound negative (CCW from above), a CONVEX corner turns
    // NEGATIVE — so the sign test below is inverted relative to the abstract
    // 2D case. Keep it tied to the shoelace, never to intuition about "CCW".
    float turn = din.x * dout.z - din.z * dout.x;
    float dotv = clamp(dot(-din, dout), -1.0, 1.0);
    float interior = degrees(acos(dotv));
    if (turn > 0) interior = 360.0 - interior;      // reflex

    // three-way, not two. A straight-through vertex is COLLINEAR, not reflex:
    // convex and reflex get opposite treatments, so misclassifying it cuts an
    // inner fillet into a flat wall.
    int cvx = (abs(turn) < EPS) ? 0 : (turn < 0 ? 1 : -1);
    if (cvx == 0) interior = 180.0;

    append(angle, interior);
    append(convex, cvx);

    float lprev = length(cur - prev);
    float lnext = length(next - cur);

    // ⭐ A FILLET RADIUS IS NOT A CORNER SIZE. Jordan, 2026-08-15, on the
    // shipping Rounded Corner shape: "this is one big arc on one corner, not
    // all corners rounded."
    // MEASURED: that arc's radius is 0.40 x BuildingWidth — 40 on a 100-wide
    // building, 80 at 200, 24 at 60 — and it is INDEPENDENT of BldCornerSize
    // (4 and 25 give the same arc). It is a hardcoded ratio with no parameter,
    // so today a user cannot control it at all.
    // So radius is its own per-corner value. For a fillet the tangent length is
    // derived FROM the radius (t = r / tan(interior/2)); for a right angle or
    // chamfer the corner size is the tangent length directly.
    float rad = CORNER;
    if (haspointattrib(0, "corner_radius")) {
        float rv = point(0, "corner_radius", pts[i]);
        if (rv > 0) rad = rv;          // 0 or negative means inherit
    }
    append(radius, rad);

    // ⚠ A per-point override must be OPT-IN PER POINT. Reading the attribute
    // whenever it merely EXISTS means anything that creates it — for any one
    // corner — silently pins every other corner to its default and the global
    // parm stops working. Negative means inherit.
    int st0 = STYLE;
    if (haspointattrib(0, "corner_style")) {
        int sv = point(0, "corner_style", pts[i]);
        if (sv >= 0) st0 = sv;
    }

    float t;
    if (st0 == 2 && cvx != 0) {
        float a_arc = (cvx > 0) ? interior : 360.0 - interior;
        float half  = radians(a_arc * 0.5);
        t = rad / max(tan(half), EPS);
    } else {
        t = CORNER;
    }
    // ⚠ CLAMP SO A WALL ALWAYS SURVIVES, and warn rather than error.
    // 18 of the 162 baseline cases are degenerate — e.g. width 40 with corner
    // size 25 gives a nominal wall of -10 — and the shipping tool emits a wall
    // running BACKWARDS along the perimeter there. Erroring instead would be a
    // regression from the artist's side: a red node where the old tool made
    // something. Clamping to leave MINWALL on every edge means the geometry is
    // always valid, and the warning says why the corner stopped growing.
    // Each vertex clamps to half of (its shortest edge - MINWALL), so the two
    // corners sharing an edge can never together exceed it.
    float room = 0.5 * (min(lprev, lnext) - MINWALL);
    float e = cvx == 0 ? 0.0 : min(t, max(room, 0.0));
    if (cvx != 0 && t > room + EPS) {
        warning("Corner %d clamped from %g to %g: the corner cannot consume more than half its shortest adjoining wall (%g).", i + 1, t, e, min(lprev, lnext));
    }
    append(ext, e);

    // per-corner style. A `corner_style` point attribute on the input outline
    // overrides the global — which is what lets ONE shape mix right angles with
    // a single large fillet, as the shipping Rounded shape does.
    append(style, cvx == 0 ? 0 : st0);
}

// ── emit: Corner k, then Wall k, alternating ─────────────────────────────────
float  emitted2 = 0;      // shoelace of what is actually EMITTED (C)
vector firstpt  = {0, 0, 0};
vector prevpt   = {0, 0, 0};
int    started  = 0;

for (int i = 0; i < n; i++) {
    vector prev = P[(i - 1 + n) % n];
    vector cur  = P[i];
    vector next = P[(i + 1) % n];
    vector din  = normalize(cur - prev);
    vector dout = normalize(next - cur);

    vector cstart = cur - din * ext[i];
    vector cend   = cur + dout * ext[i];

    vector cpts[];
    if (style[i] == 2 && ext[i] > EPS) {
        // A TRUE CIRCULAR FILLET, tangent to both walls. For tangent length t
        // and interior angle a, radius = t*tan(a/2) and the centre sits on the
        // interior bisector at t/cos(a/2). The previous version swept a
        // quadratic Bezier through the vertex — a parabola, measured at 80%
        // radius variation where the shipping tool holds 0.005%.
        // ⚠ A REFLEX corner fillets on the OTHER SIDE. Using the interior
        // angle regardless sends cos(half) negative at 270 degrees, putting the
        // centre on the wrong side and producing a self-intersecting outline —
        // caught on the filleted L. Use the angle on the side the arc actually
        // sits, and flip the bisector for reflex.
        float a_arc = (convex[i] > 0) ? angle[i] : 360.0 - angle[i];
        float half  = radians(a_arc * 0.5);
        vector bis  = normalize(dout - din) * (convex[i] > 0 ? 1.0 : -1.0);
        vector ctr  = cur + bis * (ext[i] / max(cos(half), EPS));
        vector v0 = cstart - ctr, v1 = cend - ctr;
        float r  = length(v0);
        float a0 = atan2(v0.z, v0.x), a1 = atan2(v1.z, v1.x);
        while (a1 - a0 >  PI) a1 -= 2 * PI;
        while (a0 - a1 >  PI) a1 += 2 * PI;
        for (int s = 0; s <= ARCDIV; s++) {
            float t = (float)s / (float)ARCDIV;
            float a = a0 + (a1 - a0) * t;
            append(cpts, ctr + set(cos(a) * r, 0, sin(a) * r));
        }
    } else if (style[i] == 1 && ext[i] > EPS) {
        append(cpts, cstart);
        append(cpts, cend);
    } else {
        // RIGHT ANGLE — the default, and what the shipping tool does. THREE
        // points: along one wall to the vertex, turn, along the other. The
        // corner ELEMENT occupies `ext` of each adjoining wall, but the
        // geometry keeps the true interior angle.
        // ⚠ Jordan, 2026-08-15: an earlier version emitted a 2-point diagonal
        // here, which chamfers every corner. "Sometimes that might be
        // desirable but mostly they should be real 90 degree corners."
        // Verified against the shipping tool: its Corner_01 is 3 points
        // spanning 0.71 at corner size 0.5 — i.e. cstart, the vertex, cend.
        append(cpts, cstart);
        append(cpts, cur);
        append(cpts, cend);
    }

    int cp = addprim(0, "polyline");
    foreach (vector p; cpts) {
        if (started) emitted2 += prevpt.x * p.z - p.x * prevpt.z;
        else { firstpt = p; started = 1; }
        prevpt = p;
        addvertex(0, cp, addpoint(0, p));
    }
    setprimattrib(0, "name",          cp, sprintf("Corner_%02d", i + 1));
    setprimattrib(0, "corner_index",  cp, i + 1);
    setprimattrib(0, "corner_angle",  cp, angle[i]);
    setprimattrib(0, "corner_convex", cp, convex[i]);
    setprimattrib(0, "corner_style",  cp, style[i]);
    setprimattrib(0, "element",       cp, "corner");
    setprimgroup(0, sprintf("Corner_%02d", i + 1), cp, 1);

    // --- wall k ---
    int j = (i + 1) % n;
    vector ndin   = normalize(P[j] - P[i]);
    // every style now consumes `ext` of the wall, including the right angle —
    // the corner element covers that run, the wall covers the rest
    vector wstart = (ext[i] > EPS) ? cend : cur;
    vector wend   = (ext[j] > EPS) ? P[j] - ndin * ext[j] : P[j];
    float  wlen   = length(wend - wstart);
    if (wlen < MINWALL * 0.5) {
        // should be unreachable given the clamp above; kept as a tripwire
        error("Wall %d collapsed to %g despite the corner clamp — the clamp is wrong, not the input.", i + 1, wlen);
    }

    int wp = addprim(0, "polyline");
    vector wpts[];
    append(wpts, wstart);
    append(wpts, wend);
    foreach (vector p; wpts) {
        if (started) emitted2 += prevpt.x * p.z - p.x * prevpt.z;
        else { firstpt = p; started = 1; }
        prevpt = p;
        addvertex(0, wp, addpoint(0, p));
    }
    setprimattrib(0, "name",        wp, sprintf("Wall_%02d", i + 1));
    setprimattrib(0, "wall_index",  wp, i + 1);
    setprimattrib(0, "wall_length", wp, wlen);
    setprimattrib(0, "element",     wp, "wall");
    setprimgroup(0, sprintf("Wall_%02d", i + 1), wp, 1);

    // --- E. compass aliases, DERIVED FROM DIRECTION ---
    // Jordan's convention: the FRONT of the building faces down Z — its outward
    // normal is +Z, the wall seen from the default camera. That also matches
    // what the shipping tool produces, so the aliases stay compatible.
    // Emitted only for 4-corner outlines, and only as a migration aid: there is
    // no "Front" on a 12-gon.
    if (LEGACY && n == 4) {
        vector dir = normalize(wend - wstart);
        // outward normal for a wall on a NEGATIVE-wound (CCW from above)
        // outline. This flipped with the winding fix above; verified against
        // the shipping tool, whose z=-30 wall is WallBack.
        vector nrm = normalize(set(-dir.z, 0, dir.x));
        string cname = (abs(nrm.z) > abs(nrm.x))
                     ? (nrm.z > 0 ? "WallFront" : "WallBack")
                     : (nrm.x > 0 ? "WallRight" : "WallLeft");
        setprimgroup(0, cname, wp, 1);
        setprimattrib(0, "compass", wp, cname);
    }
}

if (started) emitted2 += prevpt.x * firstpt.z - firstpt.x * prevpt.z;

setdetailattrib(0, "footprint_corners", n, "set");
setdetailattrib(0, "footprint_walls",   n, "set");
setdetailattrib(0, "footprint_area",    emitted2 * 0.5, "set");   // C: emitted
setdetailattrib(0, "outline_area",      area2 * 0.5, "set");      // the input

// ── drop the source outline ──────────────────────────────────────────────────
// A Detail wrangle passes its input through, so the original polygon would
// survive alongside the emitted pieces, shifting every prim index by one and
// breaking the "prim 2k is a corner" invariant. Its points are already read.
removeprim(0, inprim, 1);
```
