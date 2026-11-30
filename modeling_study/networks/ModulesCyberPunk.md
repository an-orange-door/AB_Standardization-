# ModulesCyberPunk 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModulesCyberPunk.2.0.hda`
- extracted: `C:/abtmp/mx/ModulesCyberPunk_2.0/AB_8_8Sop_1ModulesCyberPunk_8_82.0`
- operator: `AB::ModulesCyberPunk::2.0` label "AB Modules Cyber Punk"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1017
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MastertModuleSwitch` "Module Switch" integer · default `0` · range `1! 13!`
- `newparameter` "Align Modules" toggle · default `1`

## Node type census

`polyextrude::2.0` 113, `blast` 81, `output` 76, `edit` 73, `knife` 70, `subnet` 48, `null` 40, `groupcreate` 37, `merge` 37, `polybevel::3.0` 36, `fuse::2.0` 34, `color` 32, `polybridge` 30, `normal` 28, `groupdelete` 27, `polysplit::2.0` 27, `dissolve::2.0` 23, `delete` 22, `uvunwrap` 21, `xform` 21, `attribdelete` 16, `attribcreate::2.0` 14, `uvlayout::3.0` 14, `bound` 10, `grid` 9, `switch` 7, `file` 6, `box` 4, `uvflatten::3.0` 4, `boolean::2.0` 4, `parameter` 4, `reverse` 4, `attribwrangle` 3, `attribpromote` 3, `principledshader::2.0` 3, `polyfill` 3, `resample` 3, `copyxform` 2, `circle` 2, `uvtransform::2.0` 2, `name` 2, `matnet` 1, `tube` 1, `scatter::2.0` 1, `triangulate2d::3.0` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aanoise` 1, `bind` 1, `voronoifracture::2.0` 1, `block_end` 1, `block_begin` 1, `circlefromedges` 1, `curve::2.0` 1, `sweep::2.0` 1, `polyreduce::2.0` 1, `xformbyattrib` 1, `rop_fbx` 1, `attribcopy` 1, `AB::FlangeGenerator::2.0` 1, `labs::align_and_distribute` 1

## Nested HDA types used

- `labs::align_and_distribute` ×1
- `AB::FlangeGenerator::2.0` ×1

## Networks

### Network `/ (asset root)` (64 nodes, context Sop)


#### `/WallBase_001` — `subnet`

#### `/WallBase_002` — `subnet`

#### `/WallBase_006` — `subnet`

#### `/WallBase_007` — `subnet`

#### `/WallBase_005` — `subnet`

#### `/WB_005_01` — `null`
- inputs: 0 ← `WallBase_005`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_001_01` — `null`
- inputs: 0 ← `WallBase_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_002_01` — `null`
- inputs: 0 ← `WallBase_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallBase_003` — `subnet`

#### `/WallBase_004` — `subnet`

#### `/WB_004_01` — `null`
- inputs: 0 ← `WallBase_004`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_006_01` — `null`
- inputs: 0 ← `WallBase_006`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_007_01` — `null`
- inputs: 0 ← `WallBase_007`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallBase_008` — `subnet`

#### `/WallBase_009` — `subnet`

#### `/WallBase_010` — `subnet`

#### `/WallBase_011` — `subnet`

#### `/WallBase_012` — `subnet`

#### `/WallBase_013` — `subnet` [display, render]

#### `/WB_008_01` — `null`
- inputs: 0 ← `WallBase_008`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_009_01` — `null`
- inputs: 0 ← `WallBase_009`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_010_01` — `null`
- inputs: 0 ← `WallBase_010`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_011_01` — `null`
- inputs: 0 ← `WallBase_011`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_012_01` — `null`
- inputs: 0 ← `WallBase_012`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_013_01` — `null`
- inputs: 0 ← `WallBase_013`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_003_01` — `null`
- inputs: 0 ← `WallBase_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_005_02` — `null`
- inputs: 0 ← `WallBase_005` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_005_03` — `null`
- inputs: 0 ← `WallBase_005` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_001_02` — `null`
- inputs: 0 ← `WallBase_001` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_001_03` — `null`
- inputs: 0 ← `WallBase_001` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_002_02` — `null`
- inputs: 0 ← `WallBase_002` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_002_03` — `null`
- inputs: 0 ← `WallBase_002` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_003_02` — `null`
- inputs: 0 ← `WallBase_003` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_003_03` — `null`
- inputs: 0 ← `WallBase_003` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `WB_001_01`; 1 ← `WB_002_01`; 2 ← `WB_003_01`; 3 ← `WB_004_01`; 4 ← `WB_005_01`; 5 ← `WB_006_01`; 6 ← `WB_007_01`; 7 ← `WB_008_01`; 8 ← `WB_009_01`; 9 ← `WB_010_01`; 10 ← `WB_011_01`; 11 ← `WB_012_01`; 12 ← `WB_013_01`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MastertModuleSwitch")-1`

#### `/WB_004_02` — `null`
- inputs: 0 ← `WallBase_004` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_006_02` — `null`
- inputs: 0 ← `WallBase_006` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_007_02` — `null`
- inputs: 0 ← `WallBase_007` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_008_02` — `null`
- inputs: 0 ← `WallBase_008` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_009_02` — `null`
- inputs: 0 ← `WallBase_009` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_010_02` — `null`
- inputs: 0 ← `WallBase_010` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_011_02` — `null`
- inputs: 0 ← `WallBase_011` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_012_02` — `null`
- inputs: 0 ← `WallBase_012` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_013_02` — `null`
- inputs: 0 ← `WallBase_013` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `WB_001_02`; 1 ← `WB_002_02`; 2 ← `WB_003_02`; 3 ← `WB_004_02`; 4 ← `WB_005_02`; 5 ← `WB_006_02`; 6 ← `WB_007_02`; 7 ← `WB_008_02`; 8 ← `WB_009_02`; 9 ← `WB_010_02`; 10 ← `WB_011_02`; 11 ← `WB_012_02`; 12 ← `WB_013_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/WB_004_03` — `null`
- inputs: 0 ← `WallBase_004` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `WB_001_01`; 1 ← `WB_002_01`; 2 ← `WB_003_01`; 3 ← `WB_004_01`; 4 ← `WB_005_01`; 5 ← `WB_006_01`; 6 ← `WB_007_01`; 7 ← `WB_008_01`; 8 ← `WB_009_01`; 9 ← `WB_010_01`; 10 ← `WB_011_01`; 11 ← `WB_012_01`; 12 ← `WB_013_01`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/align_and_distribute1` — `labs::align_and_distribute`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `attribdelete1`
- parms: `split_by` = "1" · `offset` = 0 · `sepparm` =  · `axis_align` = "off" · `fd_alignment` = 0 · `mAlignMode` = "0" · `fd_linear` = 0 · `fd_grid` = 0

#### `/switch4` — `switch`
- inputs: 0 ← `switch1`; 1 ← `align_and_distribute1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../newparameter")`

#### `/output0` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

#### `/output1` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 1

#### `/WB_006_03` — `null`
- inputs: 0 ← `WallBase_006` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_007_03` — `null`
- inputs: 0 ← `WallBase_007` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_008_03` — `null`
- inputs: 0 ← `WallBase_008` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_009_03` — `null`
- inputs: 0 ← `WallBase_009` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_010_03` — `null`
- inputs: 0 ← `WallBase_010` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_011_03` — `null`
- inputs: 0 ← `WallBase_011` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_012_03` — `null`
- inputs: 0 ← `WallBase_012` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WB_013_03` — `null`
- inputs: 0 ← `WallBase_013` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch3` — `switch`
- inputs: 0 ← `WB_001_03`; 1 ← `WB_002_03`; 2 ← `WB_003_03`; 3 ← `WB_004_03`; 4 ← `WB_005_03`; 5 ← `WB_006_03`; 6 ← `WB_007_03`; 7 ← `WB_008_03`; 8 ← `WB_009_03`; 9 ← `WB_010_03`; 10 ← `WB_011_03`; 11 ← `WB_012_03`; 12 ← `WB_013_03`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/output2` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 2

#### `/WallBase_014` — `subnet`

#### `/WallBase_015` — `subnet`

### Network `/WallBase_001` (11 nodes, context Sop)


#### `/WallBase_001/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_001/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WallBase_001/normal4` — `normal`
- inputs: 0 ← `uvunwrap8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/WallBase_001/normal1` — `normal`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_001

#### `/WallBase_001/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `attribcreate1`
- parms: `class` = "vertex" · `snippet` = "u@st = (vector2) v@uv;" · `bindings` = 0 · `groupbindings` = 0

#### `/WallBase_001/switch3` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/WallBase_001/color1` — `color`
- inputs: 0 ← `switch3`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_001/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/WallBase_001/output1` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 1

#### `/WallBase_001/output2` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 2

### Network `/WallBase_002` (35 nodes, context Sop)

- dots: __dot1 ← polyextrude2 0 1

#### `/WallBase_002/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_002/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=702)]: `spacing` = 1

#### `/WallBase_002/normal4` — `normal`
- inputs: 0 ← `uvunwrap8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/WallBase_002/knife1` — `knife`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.29999998211860657 0.29999998211860657 0 · `dir` = 0.7071067811865475 0.7071067811865475 0

#### `/WallBase_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0 · `inset` = 0.005 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_002/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_002/CP_WallEmits_002` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_002/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_002/Fronts` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 1

#### `/WallBase_002/delete3` — `delete`
- inputs: 0 ← `Fronts`
- parms [defaults: consensus(n=3347)]: `group` = Fronts · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WallBase_002/delete4` — `delete`
- inputs: 0 ← `Fronts`
- parms [defaults: consensus(n=3347)]: `group` = Fronts · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_002/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/WallBase_002/merge1` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/WallBase_002/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_002/CP_WallBase_002` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_002/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `CP_WallEmits_002`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/WallBase_002/merge2` — `merge`
- inputs: 0 ← `CP_WallBase_002`; 1 ← `uvunwrap3`

#### `/WallBase_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_002/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_002/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `group` = CP_WallBase_002 · `deleteallcolorattribs` = "on" · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_002/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CP_WallEmits_002 · `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `color2`
- parms: `dtldel` = "coverage numnonpacked"

#### `/WallBase_002/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_002/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_002

#### `/WallBase_002/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `attribcreate1`
- parms: `class` = "vertex" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/WallBase_002/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/WallBase_002/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `primdel` = name

#### `/WallBase_002/switch2` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `attribdelete3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/WallBase_002/attribpromote1` — `attribpromote` [display, render]
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/WallBase_002/output0` — `output`
- inputs: 0 ← `attribpromote1`
- parms: `outputidx` = 0

#### `/WallBase_002/output1` — `output`
- inputs: 0 ← `attribpromote1`
- parms: `outputidx` = 1

#### `/WallBase_002/output2` — `output`
- inputs: 0 ← `attribpromote1`
- parms: `outputidx` = 2

### Network `/WallBase_006` (47 nodes, context Sop)

- dots: __dot1 ← delete3 0 1

#### `/WallBase_006/mats` — `matnet`

#### `/WallBase_006/subnet1` — `subnet`

#### `/WallBase_006/subnet2` — `subnet`

#### `/WallBase_006/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.13257166743278503 0.023675978183746338 0.12000000476837158 · `t` = 0.41815975308418274 -0.08999999612569809 -0.03999999165534973 · `divrate` = 2 2 2

#### `/WallBase_006/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e2:0.660272 · `pathtype` = "quadcut"

#### `/WallBase_006/edit5` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p1-3 · `grouptype` = "edges" · `t` = 0 0 -0.04852375574409962 · `s` = 1 1 1 · `p` = 0.3374283015727997 -0.10999999940395355 0.02000001072883606 · `leadislandhint` = p1-3 · `distmetric` = "surface"

#### `/WallBase_006/group2` — `groupcreate`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 9 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/WallBase_006/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=385)]: `group` = group2 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/WallBase_006/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_006/SmallDetails` — `groupcreate`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_006/copy1` — `copyxform`
- inputs: 0 ← `SmallDetails`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 7 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 -0.035 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/WallBase_006/merge3` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `copy1`

#### `/WallBase_006/boolean1` — `boolean::2.0`
- inputs: 0 ← `subnet1`; 1 ← `merge3`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/WallBase_006/knife1` — `knife`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.09999999403953552 0.44999998807907104 0 · `dir` = 0 1 0

#### `/WallBase_006/knife15` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.19999998807907104 0.09999999403953552 -0.08000384271144867 · `dir` = -1 6.123234262925839e-17 0

#### `/WallBase_006/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.001642240909859538 0.1287030577659607 -0.08000384271144867 · `dir` = 0 1 0

#### `/WallBase_006/fuse1` — `fuse::2.0`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_006/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.25999998301267624 0.3346273601055145 0.6816545128822327 · `t` = -0.16999999061226845 -0.31731365621089935 0.15917274355888367 · `divrate` = 2 2 2

#### `/WallBase_006/polybevel10` — `polybevel::3.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=385)]: `group` = "p2-7 p6-3" · `grouptype` = "edges" · `offset` = 0.06 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_006/boolean2` — `boolean::2.0`
- inputs: 0 ← `fuse1`; 1 ← `polybevel10`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/WallBase_006/normal2` — `normal`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_006/group1` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 1 0.31067702174186707 · `t` = 0 0 -0.34466148912906647 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_006/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_006/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "Base Emit SmallDetails" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_006/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_006/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "Base Emit SmallDetails" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_006/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_006/blast4` — `blast`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1024)]: `group` = 524-532 · `negate` = "off"

#### `/WallBase_006/color4` — `color`
- inputs: 0 ← `blast4`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_006/blast5` — `blast`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1024)]: `group` = 524-532 · `negate` = "on" · `removegrp` = "off"

#### `/WallBase_006/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_006/blast1` — `blast`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1024)]: `group` = "714-716 884" · `negate` = "on"

#### `/WallBase_006/blast2` — `blast`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1024)]: `group` = "714-716 884" · `negate` = "off"

#### `/WallBase_006/blast6` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "60-101 714-846" · `negate` = "on"

#### `/WallBase_006/merge1` — `merge`
- inputs: 0 ← `blast5`; 1 ← `blast1`; 2 ← `blast6`

#### `/WallBase_006/color5` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_006/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "60-101 714-846" · `negate` = "off"

#### `/WallBase_006/color6` — `color`
- inputs: 0 ← `blast3`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_006/merge5` — `merge`
- inputs: 0 ← `color4`; 1 ← `color5`; 2 ← `color6`

#### `/WallBase_006/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_006/normal3` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_006/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `dtldel` = *

#### `/WallBase_006/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_006

#### `/WallBase_006/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_006/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_006/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_006/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_006/mats` (3 nodes, context Vop)


#### `/WallBase_006/mats/Base` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/WallBase_006/mats/Emit` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/WallBase_006/mats/Fronts` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/WallBase_006/subnet1` (29 nodes, context Sop)


#### `/WallBase_006/subnet1/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_006/subnet1/knife1` — `knife`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.09999999403953552 0.09999999403953552 0 · `dir` = 0 1 0

#### `/WallBase_006/subnet1/knife15` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dist` = -0.3999999761581421 · `dir` = 0 1 0

#### `/WallBase_006/subnet1/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.4000000059604645 -2.4492937051703357e-17 1.055695543343457e-17 · `dir` = -1 6.123234262925839e-17 -2.6392388583586424e-17

#### `/WallBase_006/subnet1/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.3999999463558197 2.4492933742980907e-17 -1.0556953779073345e-17 · `dir` = -1 6.123234262925839e-17 -2.6392388583586424e-17

#### `/WallBase_006/subnet1/knife18` — `knife`
- inputs: 0 ← `knife17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.09999999403953552 0.09999999403953552 -1.0556953779073345e-17 · `dir` = -1 6.123234262925839e-17 -2.6392388583586424e-17

#### `/WallBase_006/subnet1/knife19` — `knife`
- inputs: 0 ← `knife18`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.4492933742980907e-17 0.3999999463558197 -1.0690703093858881e-17 · `dir` = -6.123234262925839e-17 -1 2.672676145695996e-17

#### `/WallBase_006/subnet1/knife20` — `knife`
- inputs: 0 ← `knife19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 3.491673226108105e-7 -0.00037370837526395917 0 · `dir` = 0.0009343306301161647 -0.9999995827674866 0

#### `/WallBase_006/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife20`
- parms [defaults: consensus(n=2149)]: `group` = "17 19" · `dist` = -0.181226447224617 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 18 · `grouptype` = "prims" · `t` = 0 0 0.13671369850635529 · `s` = 1 1 1 · `p` = 0.2499999850988388 -0.19999997317790985 -0.1157284677028656 · `leadislandhint` = 18 · `distmetric` = "surface"

#### `/WallBase_006/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=385)]: `group` = p32-31 · `grouptype` = "edges" · `offsettingsection` = 1 · `offset` = 0.05 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_006/subnet1/polybevel10` — `polybevel::3.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = "p28-35 p13-34 p26-33 p9-30" · `grouptype` = "edges" · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_006/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybevel10`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_006/subnet1/polybevel11` — `polybevel::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=385)]: `group` = "p17-69 p67-74-122-123-124-125-126-28-141-140-139-138-137-72-27-79-142-143-144-145-146-26-161-160-159-158-157-77-66-92-93-94-95-96-9-91-90-89-88-87-64-17 p69-102-103-104-105-106-13-121-120-119-118-117-67" · `grouptype` = "edges" · `offset` = 0.006 · `collisionsandlimits` = 1 · `filletshape` = "round" · `divisions` = 6

#### `/WallBase_006/subnet1/blast3` — `blast`
- inputs: 0 ← `polybevel11`
- parms [defaults: consensus(n=1024)]: `group` = "0 2-3 40" · `negate` = "off"

#### `/WallBase_006/subnet1/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "2-3 5-6 8 13-14 37-38" · `negate` = "off"

#### `/WallBase_006/subnet1/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 30 · `negate` = "off"

#### `/WallBase_006/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=2149)]: `group` = "p169-168-167-166-165-164-163-162-161-160-159-158-157-156 p196-195-194-193-192-191-190-189-188-187-186-185-184-183" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1.2 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 487-500 · `grouptype` = "points" · `t` = -0.019120484590530396 0 0 · `s` = 0 1 1 · `p` = -0.4808795154094696 -0.20036974549293518 0 · `leadislandhint` = 500 · `distmetric` = "surface"

#### `/WallBase_006/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=2149)]: `group` = "p487-183-182-181-180-179-178-177-176-175-174-173-172-171-170-169-486 p473-156-155-154-153-152-151-150-149-202-201-200-199-198-197-196-500" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.05329269170761109 0 · `scale` = 1 1.43 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet1/edit7` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 28 · `grouptype` = "points" · `t` = 0 0 0.038512748666107655 · `s` = 1 1 1 · `p` = 0.09999995678663254 -0.3999999463558197 -0.04451274871826172 · `leadislandhint` = 28 · `distmetric` = "surface"

#### `/WallBase_006/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_006/subnet1/blast6` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = 0-7 · `negate` = "off"

#### `/WallBase_006/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2149)]: `group` = "p487-0 p488-487 p489-488 p490-489 p491-490 p492-491 p493-492 p5-493 p494-5 p495-494 p496-495 p497-496 p498-497 p499-498 p500-499 p1-500" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.20842320919036866 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet1/edit8` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 501-517 · `grouptype` = "points" · `t` = 0 0.09999999403953552 0 · `s` = 1 1 1 · `p` = 0 -0.5999999642372131 0 · `leadislandhint` = 517 · `distmetric` = "surface"

#### `/WallBase_006/subnet1/fuse8` — `fuse::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_006/subnet1/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=2149)]: `group` = "p510-509 p501-502-503-504-505-506-507-508-509 p510-511-512-513-514-515-516-517 p518-0-472-471-470-469-468-467-466-465-464-463-462-461-460-459-517 p534-533-532-531-530-529-528-527-526-525-524-523-522-521-520-519-518 p501-486-485-484-483-482-481-480-479-478-477-476-475-474-473-1-534" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.2 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `polyextrude18`
- parms [defaults: consensus(n=158)]: `group` = "p536-535 p537-536 p538-537 p539-538 p540-539 p541-540 p542-541 p543-542 p544-543 p545-544 p546-545 p547-546 p548-547 p549-548 p550-549 p551-550 p552-551 p553-552 p554-553 p555-554 p556-555 p557-556 p558-557 p559-558 p560-559 p561-560 p562-561 p563-562 p564-563 p565-564 p566-565 p567-566 p568-567 p569-568 p570-569 p571-570 p572-571 p573-572 p574-573 p575-574 p576-575 p577-576 p578-577 p579-578 p580-579 p581-580 p582-581 p583-582 p584-583 p585-584 p586-585 p587-586 p588-587 p589-588 p590-589 p591-590 p592-591 p593-592 p594-593 p595-594 p596-595 p597-596 p598-597 p535-598" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/WallBase_006/subnet1/fuse9` — `fuse::2.0` [display, render]
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/WallBase_006/subnet2` (21 nodes, context Sop)


#### `/WallBase_006/subnet2/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.1199999749660492 0.85999995470047 0.13999998569488525 · `t` = 0.25999999046325684 -0.030000001192092896 -0.030000001192092896 · `divrate` = 2 2 2

#### `/WallBase_006/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e3:0.854624 · `pathtype` = "quadcut"

#### `/WallBase_006/subnet2/edit9` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = p0-1 · `grouptype` = "edges" · `t` = 0 0 -0.03132198750972748 · `s` = 1 1 1 · `p` = 0.25999999046325684 -0.4599999785423279 0.03999999165534973 · `leadislandhint` = p0-1 · `distmetric` = "surface"

#### `/WallBase_006/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 8e2:0.119118 · `pathtype` = "quadcut"

#### `/WallBase_006/subnet2/edit10` — `edit`
- inputs: 0 ← `polysplit2`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = p3-2 · `grouptype` = "edges" · `t` = 0 0 -0.023471325635910034 · `s` = 1 1 1 · `p` = 0.25999999046325684 0.3999999761581421 0.03999999165534973 · `leadislandhint` = p3-2 · `distmetric` = "surface"

#### `/WallBase_006/subnet2/polybevel12` — `polybevel::3.0`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=385)]: `group` = "p5-0 p1-4 p7-2 p3-6" · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 11

#### `/WallBase_006/subnet2/polybevel13` — `polybevel::3.0`
- inputs: 0 ← `polybevel12`
- parms [defaults: consensus(n=385)]: `group` = p21-18-70-71-72-73-65-74-78-77-76-75-19-0-4-12-60-61-62-63-59-44-49-48-47-46-13-10-30-31-32-33-25-34-38-37-36-35-11-5-1-20-100-101-102-103-99-84-89-88-87-86-21 · `grouptype` = "edges" · `offset` = 0.008 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_006/subnet2/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polybevel13`
- parms [defaults: consensus(n=2149)]: `group` = "2 6-7" · `dist` = 0 · `inset` = 0.022 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet2/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = 679-681 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.03 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_006/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_006/subnet2/polybevel14` — `polybevel::3.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=385)]: `group` = p625-626-627-628-629-630-631-624-625 · `grouptype` = "edges" · `offset` = 0.0030666634279014767 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_006/subnet2/blast1` — `blast`
- inputs: 0 ← `polybevel14`
- parms [defaults: consensus(n=1024)]: `group` = 627-629 · `negate` = "off"

#### `/WallBase_006/subnet2/EdbeBev1` — `groupcreate`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p634-650-701-702-703-704-705-626-690-689-688-687-686-647-188-540-541-542-543-65-291-290-289-288-125-64 p182-183-184-185-186-187-188-189-190-191-192-193-194-195-196-197-198-199-200-201-202-203-204-205-206-207-156-157-158-159-160-161-162-163-164-165-166-167-168-169-170-171-172-173-174-175-176-177-178-179-180-181-182 p24-151-392-393-394-395-25-439-438-437-436-162-643-666-667-668-669-670-630-725-724-723-722-721-654-638 p633-649-696-697-698-699-700-625-695-694-693-692-691-640-176-492-493-494-495-99-339-338-337-336-137-94 p637-653-716-717-718-719-720-629-675-674-673-672-671-644-202-596-597-598-599-59-235-234-233-232-111-54" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_006/subnet2/blast4` — `blast`
- inputs: 0 ← `EdbeBev1`
- parms [defaults: consensus(n=1024)]: `group` = "3 7-8" · `negate` = "off"

#### `/WallBase_006/subnet2/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = EdbeBev1 · `alignments` = 0 · `layoutseamgroup` = EdbeBev1 · `lalignments` = 0

#### `/WallBase_006/subnet2/Base` — `groupcreate`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_006/subnet2/blast5` — `blast`
- inputs: 0 ← `polybevel14`
- parms [defaults: consensus(n=1024)]: `group` = 627-629 · `negate` = "on"

#### `/WallBase_006/subnet2/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WallBase_006/subnet2/Emit` — `groupcreate`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_006/subnet2/merge1` — `merge`
- inputs: 0 ← `Base`; 1 ← `Emit`

#### `/WallBase_006/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/WallBase_007` (65 nodes, context Sop)


#### `/WallBase_007/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_007/knife2` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 -0.47999998927116394 0 · `dir` = 0 1 0

#### `/WallBase_007/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.47999998927116394 0 · `dir` = 0 1 0

#### `/WallBase_007/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.47999998927116394 -2.939152380029954e-17 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/WallBase_007/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.47999998927116394 0 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/WallBase_007/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2149)]: `group` = 4 · `dist` = -0.4413016438484192 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_007/knife6` — `knife`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.09999999403953552 0 · `dir` = 0 1 0

#### `/WallBase_007/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = 15 · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_007/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 17 · `dist` = 0.6324318647384644 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_007/knife7` — `knife`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.38999998569488525 0 · `dir` = 0 1 0

#### `/WallBase_007/edit1` — `edit`
- inputs: 0 ← `knife7`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 32 · `grouptype` = "prims" · `t` = 0 0 0.5195768773555756 · `s` = 1 1 1 · `p` = 1.4901161193847656e-8 0.4300000071525574 0.19113019108772278 · `leadislandhint` = 32 · `distmetric` = "surface"

#### `/WallBase_007/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = p31-30 · `grouptype` = "edges" · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_007/blast1` — `blast`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1024)]: `group` = "21-25 32-46" · `negate` = "off"

#### `/WallBase_007/color1` — `color`
- inputs: 0 ← `blast1`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_007/blast2` — `blast`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1024)]: `group` = "21-25 32-46" · `negate` = "on"

#### `/WallBase_007/polybridge1` — `polybridge`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p3-9-0 · `dstgroup` = "p8-2 p1-8"

#### `/WallBase_007/fuse2` — `fuse::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_007/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=160)]: `group` = "p11-8 p9-10 p9-8"

#### `/WallBase_007/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=385)]: `group` = "p6-9 p7-8" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4

#### `/WallBase_007/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=385)]: `group` = "p2-37-44-6-43-36-39-46-7-49-38-3-2 p34-10 p13-41-48-8-47-40-35-42-9-45-34 p12-0-1-11-14-15-16-17-18-5 p29-10 p30-29 p31-30 p32-31 p33-32 p5-33 p19-12 p20-19 p21-20 p22-21 p23-22 p4-23 p13-24-25-26-27-28-4 p3-0 p1-2" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 6

#### `/WallBase_007/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.8299999833106995 0.33731366880238056 1.17840176820755 · `t` = 0.004999995231628418 0.19865683373063803 0.40754637122154236 · `divrate` = 2 2 2

#### `/WallBase_007/polybevel10` — `polybevel::3.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=385)]: `group` = "p2-7 p6-3 p4-1 p0-5" · `grouptype` = "edges" · `offset` = 0.06 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_007/boolean2` — `boolean::2.0`
- inputs: 0 ← `polybevel5`; 1 ← `polybevel10`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/WallBase_007/fuse3` — `fuse::2.0`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_007/edgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p30-503-505-507-509-511-500-498-496-494-492-490-489-486-487-488-491-493-495-497-499-501-510-508-506-504-502-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28-29-30 p487-537-536-535-534-533-532-531-530-529-528-527-526-525-524-523-522-521-520-519-518-517-516-515-514-513-512-486" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_007/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `edgeBev1`
- parms [defaults: consensus(n=385)]: `group` = edgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_007/fuse4` — `fuse::2.0`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.0001 · `deldegenpoints` = "on"

#### `/WallBase_007/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "x" · `cap` = "on" · `t` = 0 0.25999999046325684 0.29999998211860657 · `rad` = 0.5 0.5 · `radscale` = 0.04 · `height` = 1 · `cols` = 24

#### `/WallBase_007/boolean3` — `boolean::2.0`
- inputs: 0 ← `fuse4`; 1 ← `tube1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/WallBase_007/color2` — `color`
- inputs: 0 ← `boolean3`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_007/curve1` — `curve::2.0` [display, render]
- extra files (locked/stashed data?): curve1.data
- parms: `sepparm3` =  · `outputtype` = "polygon" · `convertcurves` = "on" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = "" · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjAuNzAyJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxE/KwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgFam9yZGEmCCsJCHNvZnR3YXJlJgkrChBIb3VkaW5pIDIwLjAuNzAyJgorCwRkYXRlJgsrDBMyMDI0LTA1LTI4IDA4OjQzOjM2JgwrDQhob3N0bmFtZSYNKw4JQU9ELUFXLTAxJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8pMBICAgIDI4IHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIGNvcm5lcnB0cywgcm91bmRjb3JuZXJyYWRpdXMsIGhhbmRsZXAxcG9zLCBoYW5kbGVwdHMsIHBsYW5lbm1sLCBwaXZvdHRyYW5zbGF0ZSwgcm91bmRjb3JuZXJwdHMsIGhhbmRsZXAycG9zLCBvcmRlciwgcGl2b3Ryb3RhdGUsIG9wdHlwZSwgYXV0b2JlemllciwgZ3JvdXBzaW5nbGVwb2ludCwgaW50ZXJwbWV0aG9kLCBhZGRwdHMsIG91dHB1dHR5cGUsIHRyYW5zbGF0ZSwgUCwgYWN0aXZlcHJpbSwgcm90YXRlCiAgICAgMSBnbG9iYWwgYXR0cmlidXRlczoJdmFybWFwCn0rEQh0b3BvbG9neSYRWysSCHBvaW50cmVmJhJbKxMHaW5kaWNlcyYTQBIAXV0rFAphdHRyaWJ1dGVzJhRbKxUPcG9pbnRhdHRyaWJ1dGVzJhVbW1srFgVzY29wZSYWKxcGcHVibGljJhcrGAR0eXBlJhgrGQdudW1lcmljJhkrGgRuYW1lJhorGwFQJhsrHAdvcHRpb25zJhx7Jhh7JhgrHQZzdHJpbmcmHSseBXZhbHVlJh4rHwVwb2ludCYffX1dWysgBHNpemUmIBEDKyEHc3RvcmFnZSYhKyIIZnByZWFsMzImIisjCGRlZmF1bHRzJiNbJiARASYhKyQIZnByZWFsNjQmJCslBnZhbHVlcyYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiIrJghwYWdlc2l6ZSYmEgAEKycRY29uc3RhbnRwYWdlZmxhZ3MmJ1tAEAEBAAAAXSsoC3Jhd3BhZ2VkYXRhJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYdJhorKQxhY3RpdmVwb2ludHMmKSYce31dWyYgEQEmISsqBWludDMyJiorKwdzdHJpbmdzJitbKywDNSA2JiwrLQE1Ji0rLgE0Ji4rLwEzJi8rMAEyJjArMQMzIDQmMSsyATEmMiszATAmMys0BTIgMyA0JjRdJhNbJiARASYhJiomJhIABCYoQBM///////////////////////////8AAAAAAQAAAAIAAAADAAAABAAAAAUAAAAEAAAABgAAAAcAAAAHAAAABgAAAAQAAAAEAAAABQAAAAYAAAAEAAAABQAAAAcAAAAHAAAABwAAAAYAAAAEAAAABQAAAAQAAAACAAAAAwAAAAIAAAADAAAABAAAAAQAAAADAAAAAwAAAAMAAAAEAAAACAAAAAgAAAD/////AQAAAAYAAAABAAAAAQAAAAEAAAAEAAAAAwAAAAMAAAACAAAABAAAAAYAAAAIAAAAAQAAAAYAAAABAAAABAAAAAMAAAAGAAAABwAAAAMAAAACAAAAXV1dW1smFiYXJhgmGSYaKzUKYWN0aXZlcHJpbSY1Jhx7Jhh7JhgmHSYeKzYVbm9uYXJpdGhtZXRpY19pbnRlZ2VyJjZ9fV1bJiARASYhJiomI1smIBEBJiErNwVpbnQ2NCY3JiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYdJhorOAZhZGRwdHMmOCYce31dWyYgEQEmISYqJitbKzkwMC4wLDAuMCwwLjAgMC4wLDAuMCwwLjAgMC4wLDUuMCwwLjAgMC4wLDUuMCwwLjAgJjkrOkMwLjAsNS4wLDAuMCAtMS45MDcxMTQ1MDU3Njc4MjIzLDguMDQzNjc2ODUzMTc5OTMyLDAuMCAtMi4wLDguMCwwLjAgJjorO0UtMi4wOTI4ODU0OTQyMzIxNzc3LDcuOTU2MzIyNjY5OTgyOTEsMC4wIC0yLjAsMTIuMCwwLjAgLTIuMCwxMi4wLDAuMCAmOys8jS0wLjA2NDczNDIwNTYwMzU5OTU1LDAuMTc4NzE0ODcxNDA2NTU1MTgsMC40OTAwMDAwMDk1MzY3NDMxNiAtMC4wMTE4MDE0MTg0NTYwMzg5MzMsMC4zNjk4NDIwMTM1NjMzNzgyLDAuNDg5OTk5OTgwODg4MDUzODUgMC43NTk2NzczNzU3NDg1MyAtMSY8Kz1BMC4wLC0wLjE2MTMyNTc5MDg4NzI0ODk0LDAuMDIzNTczMTMwNzU0NTYxMjQ1IDAuMzY1NTYxODMyOTE0MTUzMzQmPSs+bjAuMCwtMC4xODk5OTk5OTc2MTU4MTQyLDAuMTA5OTk5OTk5NDAzOTUzNTUgMC4wLC0wLjI4MjkwODI3NTk3NjYzOTYsMC4xNjU4NjkwMDIxNzU5NTQwNyAwLjQwNDg5MDg0NDkzNzU4MjE1IC0xJj5dJhNbJiARASYhJiomJhIABCYoQBM/AAAAAAEAAAACAAAA////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////AwAAAP////////////////////////////////////////////////////8EAAAA////////////////BQAAAP//////////////////////////////////////////////////////////////////////////////////////////XV1dW1smFiYXJhgmGSYaKz8RYXBwcm94ZW5kdGFuZ2VudHMmPyYceyYYeyYYJh0mHiY2fX1dWyYgEQEmISYqJiNbJiARASYhJjcmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJhkmGitACmF1dG9iZXppZXImQCYceyYYeyYYJh0mHiY2fX1dWyYgEQEmISYqJiNbJiARASYhJjcmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJhkmGitBE2NvbnN0cmFpbnN0cmFpZ2h0ZW4mQSYceyYYeyYYJh0mHiY2fX1dWyYgEQEmISYqJiNbJiARASYhJjcmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGitCCWNvcm5lcnB0cyZCJhx7fV1bJiARASYhJiomK1srQwMwIDMmQytEBTAgMyA5JkRdJhNbJiARASYhJiomJhIABCYoQBM//////wAAAAAAAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAXV1dW1smFiYXJhgmGSYaK0UQZ3JvdXBzaW5nbGVwb2ludCZFJhx7Jhh7JhgmHSYeJjZ9fV1bJiARASYhJiomI1smIBEBJiEmNyYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYoQBM/AQAAAAEAAAABAAAAAQAAAAEAAAAAAAAAAQAAAAEAAAABAAAAAQAAAAAAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAAAAAAEAAAABAAAAAAAAAAEAAAABAAAAAQAAAAEAAAABAAAAAAAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAAAAAAAAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAAAAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAXV1dW1smFiYXJhgmGSYaK0YLaGFuZGxlcDBwb3MmRiYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAACAvwAAAAAAAAAAXV1dW1smFiYXJhgmGSYaK0cLaGFuZGxlcDFwb3MmRyYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAAAAAAAAAAAAAAAAXV1dW1smFiYXJhgmGSYaK0gLaGFuZGxlcDJwb3MmSCYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAACAPwAAAAAAAAAAXV1dW1smFiYXJhgmGSYaK0kJaGFuZGxlcHRzJkkmHHsmGHsmGCYdJh4mNn19XVsmIBEDJiEmKiYjWyYgEQEmISY3JiVAFAH//////////10mJVsmIBEDJiEmKiYmEgAEJidbQBABAQAAAF0mKEATA////////////////11dXVtbJhYmFyYYJhkmGitKDGludGVycG1ldGhvZCZKJhx7Jhh7JhgmHSYeJjZ9fV1bJiARASYhJiomI1smIBEBJiEmNyYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmGSYaK0sNbWFpbnRhaW5wb2ludCZLJhx7Jhh7JhgmHSYeJjZ9fV1bJiARASYhJiomI1smIBEBJiEmNyYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaK0wGb3B0eXBlJkwmHHt9XVsmIBEBJiEmKiYrWytNC2FwcGVuZHBvaW50Jk0rTgNub3AmTitPBmRlbGV0ZSZPK1AJdHJhbnNmb3JtJlArUQRwdWxsJlErUgZpbnNlcnQmUl0mE1smIBEBJiEmKiYmEgAEJihAEz8AAAAAAAAAAAAAAAABAAAAAQAAAAIAAAADAAAAAwAAAAMAAAADAAAAAgAAAAMAAAADAAAAAwAAAAIAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAAEAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAUAAAADAAAAAwAAAAMAAAAEAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAABdXV1bWyYWJhcmGCYZJhorUwVvcmRlciZTJhx7Jhh7JhgmHSYeJjZ9fV1bJiARASYhJiomI1smIBEBJiEmNyYlQBQBBAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEEAAAAXV1dW1smFiYXJhgmHSYaK1QKb3V0cHV0dHlwZSZUJhx7fV1bJiARASYhJiomK1srVQZiZXppZXImVStWB3BvbHlnb24mVl0mE1smIBEBJiEmKiYmEgAEJihAEz8AAAAAAAAAAAAAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAABdXV1bWyYWJhcmGCYZJhorVwtwaXZvdHJvdGF0ZSZXJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYZJhorWA5waXZvdHRyYW5zbGF0ZSZYJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYoQBm9AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA6/gCwIymH0EAAAAA1vEFwDKa/kAAAAAAAAAAAAAAoEAAAAAAAAAAAAAAoEAAAAAAAAAAAAAAoEAAAAAAnxtvP0dJtkAAAAAAAAAAAP//n0AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAjpwHvsGgK78AAAAAjZdtwIabUEAAAAAA////v////0AAAAAAZmYGwP7/X0AAAAAAAAAAwAAAQEEAAAAAmJmZPsDMzL0AAAAA0MzMvdDMTD4AAAAARMenvmBMqj4AAAAAAAAAAMzMzL4AAAAAjO3muXxN9L4AAAAAAAAAAI/C9b4AAAAAAAAAAMzMTL4AAAAAzMxMvgAAAAAAAAAAzMxMvpmZmT4AAAAAAAAAAAAAAACZmZk+AAAAAKRwvT5H4fo+AAAAAKRwvT5H4fo+GzK3voT8Mj5J4fo+DdBYvXIqNz5I4fo+AAAAAMzMzD0AAAA/AAAAAMzMzL0AAAAAmZmZvszMTD4AAAAAKVyPvilcDz4AAAAA4XqUvilcDz4AAAAAj8J1vSlcj70AAAAAzMxMvjIzMz4AAAAAzMzMPTIzMz4AAAAAAAAAAAAAAAAAAAAAAAAAAJcyJb5wHME8AAAAAJmZmb6ZmZm+AAAAAMzMTL4pXI89AAAAAOF6lL4K1yM+AAAAAGjSSb6iQtU9AAAAALRGvj3wMbA+zMxMvlyPQj7MzMw+AAAAAJmZmT6F69E+zMxMvmZm5j7MzMw+AAAAAAAAAADrUbg+AAAAAHA9ir5wPYq+AAAAAK5H4T0AAMA+AAAAAMzMTL7MzMw9AAAAAHA9ir6ZmZm+uB4FvpmZGb4AAAAAj8J1vpDC9bwAAAAAj8J1vrgehT6QwvU8AAAAAMzMzL4AAAAAAAAAAI/C9b6ZmZm+j8J1vrgehT4AAAAAj8J1vqRwvT6QwvU8XV1dW1smFiYXJhgmGSYaK1kIcGxhbmVubWwmWSYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAAAAAAAAgD8AAAAAXV1dW1smFiYXJhgmGSYaK1oJcGxhbmVvcmlnJlomHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIiYmEgAEJidbQBABAQAAAF0mKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJhkmGitbBnJvdGF0ZSZbJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYdJhorXA5yb3VuZGNvcm5lcnB0cyZcJhx7fV1bJiARASYhJiomK1tdJhNbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwH/////XV1dW1smFiYXJhgmGSYaK10Rcm91bmRjb3JuZXJyYWRpdXMmXSYce31dWyYgEQEmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQEmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkBAAAAAF1dXVtbJhYmFyYYJhkmGiteBXNjYWxlJl4mHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAADwP10mJVsmIBEDJiEmIiYmEgAEJidbQBABAQAAAF0mKEAZAwAAgD8AAIA/AACAP11dXVtbJhYmFyYYJh0mGitfCXNtb290aHB0cyZfJhx7fV1bJiARASYhJiomK1srYAEqJmArYQE2JmFdJhNbJiARASYhJiomJhIABCYoQBM/AAAAAP////8BAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAXV1dW1smFiYXJhgmGSYaK2IJdHJhbnNsYXRlJmImHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIiYmEgAEJihAGb0AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADQOr49gOYyPQAAAABEsMk+0HZvPwAAAACOr7w/QDvqPgAAAAAAAAAAAAAAtQAAAAAAAAAAAAAAAAAAAACNl23A8MjevwAAAAAAAAAAzMzMvgAAAACOnAe+waArvwAAAAAAAAAAAAAAAAAAAABgZYBA7AFXwAAAAADMzMy9AACQwAAAAAD///8/MTNTwAAAAAAvDtY/na06wQAAAACYmZm+2MzMvQAAAADIzMy90MxMvgAAAAC8wQI+OJYFvQAAAACM7ea5wAKevQAAAACM7eY5gIk6uwAAAAAAAAAAAAAAAJmZmb4AAAAAzMzMvZmZmb7MzEw+AAAAAJmZmT7MzEw+LFyPPUfh+j4AAAAAzMzMPc7MTD4ZGJy+wL2FuwAAADMAAAAAAAAAAAAAAAAQxGw9FJ1mPknh+r4v/3y+0BKtPEjh+r4AAAAAzMxMvgAAAL+PwnW9jML1PAAAAAAA16M8jMJ1vQAAAAAA1yO8AAAAAAAAAAAA1yO8AAAAAAAAAAAJ1yO9DNejPAAAAACZmZk+AAAAAAAAAADMzEy+zMxMPczMzD4AAAAAAAAAAAAAAAAAAAAA1GgevRoqPj0AAAAAkML1PJDC9TwAAAAA7FG4vetRuD0AAAAAAAAAAAAAAAAAAAAAAJk+u2Bdh7sAAAAAtEa+vbD/gTzMzEw+rEfhPSDXIzwAAAAAzMzMvRDXo7zMzEw+KFwPvgDXI7wAAAAA61G4vQAAAAAAAAAAAAAAAJDC9byPwnW+jsJ1PetRuL64HgW+zMxMPczMzL0AAAAAuB4FvpmZmT6OwnU9ENcjvAAAAAAAAAAAkML1PAAAAAAAAAAAAAAAAJDC9bwAAAAAzMzMPQAAAAAAAAAAAAAAAJmZmT4AAAAAANcjvAAAAAAAAAAAAAAAAJDC9bxdXV1dK2MQZ2xvYmFsYXR0cmlidXRlcyZjW1tbJhYmFyYYJh0mGitkBnZhcm1hcCZkJhx7fV1bJiARGyYhJiomK1srZRBvcHR5cGUgLT4gT1BUWVBFJmUrZhhhdXRvYmV6aWVyIC0+IEFVVE9CRVpJRVImZitnHGFjdGl2ZXBvaW50cyAtPiBBQ1RJVkVQT0lOVFMmZytoJGdyb3Vwc2luZ2xlcG9pbnQgLT4gR1JPVVBTSU5HTEVQT0lOVCZoK2kQYWRkcHRzIC0+IEFERFBUUyZpK2oYYWN0aXZlcHJpbSAtPiBBQ1RJVkVQUklNJmorax5tYWludGFpbnBvaW50IC0+IE1BSU5UQUlOUE9JTlQmaytsJmFwcHJveGVuZHRhbmdlbnRzIC0+IEFQUFJPWEVORFRBTkdFTlRTJmwrbRhvdXRwdXR0eXBlIC0+IE9VVFBVVFRZUEUmbStuDm9yZGVyIC0+IE9SREVSJm4rbyZyb3VuZGNvcm5lcnJhZGl1cyAtPiBST1VORENPUk5FUlJBRElVUyZvK3AWY29ybmVycHRzIC0+IENPUk5FUlBUUyZwK3EWc21vb3RocHRzIC0+IFNNT09USFBUUyZxK3Igcm91bmRjb3JuZXJwdHMgLT4gUk9VTkRDT1JORVJQVFMmcitzKmNvbnN0cmFpbnN0cmFpZ2h0ZW4gLT4gQ09OU1RSQUlOU1RSQUlHSFRFTiZzK3QcaW50ZXJwbWV0aG9kIC0+IElOVEVSUE1FVEhPRCZ0K3UWdHJhbnNsYXRlIC0+IFRSQU5TTEFURSZ1K3YQcm90YXRlIC0+IFJPVEFURSZ2K3cOc2NhbGUgLT4gU0NBTEUmdyt4IHBpdm90dHJhbnNsYXRlIC0+IFBJVk9UVFJBTlNMQVRFJngreRpwaXZvdHJvdGF0ZSAtPiBQSVZPVFJPVEFURSZ5K3oWaGFuZGxlcHRzIC0+IEhBTkRMRVBUUyZ6K3saaGFuZGxlcDBwb3MgLT4gSEFORExFUDBQT1Mmeyt8GmhhbmRsZXAxcG9zIC0+IEhBTkRMRVAxUE9TJnwrfRpoYW5kbGVwMnBvcyAtPiBIQU5ETEVQMlBPUyZ9K34WcGxhbmVvcmlnIC0+IFBMQU5FT1JJRyZ+K38UcGxhbmVubWwgLT4gUExBTkVOTUwmf10mE1smIBEbJiEmKiYmEgAEJidbQBABAQAAAF0mKEATGwAAAAABAAAAAgAAAAMAAAAEAAAABQAAAAYAAAAHAAAACAAAAAkAAAAKAAAACwAAAAwAAAANAAAADgAAAA8AAAAQAAAAEQAAABIAAAATAAAAFAAAABUAAAAWAAAAFwAAABgAAAAZAAAAGgAAAF1dXV1dK4AKcHJpbWl0aXZlcyaAW10nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = 4 · `cornerpts` = "0 3 9" · `smoothpts` = 6 · `pivottransformfolder` = 0 · `pivottranslate` = -0.23999999463558197 0.3700000047683716 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/WallBase_007/polybevel7` — `polybevel::3.0`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=385)]: `group` = "1-3 5" · `grouptype` = "points" · `offset` = 0.07 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_007/resample3` — `resample`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.3 · `dosegs` = "on" · `segs` = 65

#### `/WallBase_007/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

#### `/WallBase_007/triangulate2d1` — `triangulate2d::3.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2)]: `points` = "" · `planepossrc` = "fitplane" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 1 0 · `pos2attrib` = "" · `options` = 0 · `useconstredges` = "off" · `constredges` = "" · `useconstrpolys` = "off" · `constrpolys` = "" · `ignorepolybridges` = "off" · `usesilhouettepolys` = "off" · `silhouettepolys` = "" · `allowconstrsplit` = "on" · `useexactconstruction` = "off" · `ignorenonconstrpts` = "off" · `outsideremoval` = 0 · `removefromconvexhull` = "off" · `removefromconstrpolys` = "off" · `removeoutsidesilhouette` = "off" · `refinement` = 0 · `refine` = "on" · `allowrefineonstrsplit` = "on" · `encroachangle` = 180 · `minangle` = 0 · `trianglesize` = "settargetedgelength" · `maxarea` = 10000 · `targetedgelength` = 0.01 · `minedgelength` = 0.0001 · `maxnewpts` = 5000 · `lloydsteps` = 0 · `allowmovinginteriorpts` = "off" · `outputgeo` = 0 · `restorepos` = "off" · `keepprims` = "off" · `updatenmls` = "on" · `removeunusedpoints` = "on" · `removeduplicatepoints` = "on" · `outputgrps` = 0 · `usecontrsplitptgrp` = "off" · `constrsplitptgrp` = constrsplitpts · `useconstrdedges` = "off" · `constrdedges` = constrdedges · `randseed` = 5678

#### `/WallBase_007/density_uniform_to_start` — `attribcreate::2.0`
- inputs: 0 ← `triangulate2d1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = density · `createvarmap1` = "on" · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `default1v` = 0.1 0 0 0 · `writevalues1` = "off" · `string1` = ""

#### `/WallBase_007/attribvop1` — `attribvop`
- inputs: 0 ← `density_uniform_to_start`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `rough` = 1
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`

#### `/WallBase_007/scatter_by_density_1` — `scatter::2.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=36)]: `forcetotal` = "off" · `npts` = 1000 · `densityscale` = 45 · `usedensityattrib` = "on" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 0.5 · `useoutputradiusattrib` = "on" · `vertattribs` = ""

#### `/WallBase_007/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `circle1`; 1 ← `scatter_by_density_1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/WallBase_007/foreach_begin1` — `block_begin`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/WallBase_007/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/WallBase_007/circlefromedges1` — `circlefromedges`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=1)]: `group` = "" · `grouptype` = "auto" · `getboundary` = "on" · `explicitradius` = "off" · `radius` = 1 · `scale` = 1 · `outputedgegroup` = ""

#### `/WallBase_007/transform1` — `xform`
- inputs: 0 ← `circlefromedges1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.62 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WallBase_007/resample2` — `resample`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 24

#### `/WallBase_007/foreach_end1` — `block_end`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/WallBase_007/transform2` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 0.05 · `addattrib` = "on"

#### `/WallBase_007/sweep1` — `sweep::2.0`
- inputs: 0 ← `resample3`; 1 ← `transform2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `fulltwists` = -1 · `incroll` = 4.6 · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/WallBase_007/reverse1` — `reverse`
- inputs: 0 ← `sweep1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WallBase_007/normal3` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/WallBase_007/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_007/transform4` — `xform`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=3618)]: `t` = -0.06018146499991417 0 -0.07202285900712013 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/WallBase_007/color3` — `color`
- inputs: 0 ← `transform4`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_007/merge4` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`; 2 ← `color3`

#### `/WallBase_007/normal2` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_007/groupdelete4` — `groupdelete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_007/CP_WallBase_007` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_007/groupdelete5` — `groupdelete`
- inputs: 0 ← `CP_WallBase_007`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_007/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_007/normal4` — `normal`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_007/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal4`
- parms: `dtldel` = *

#### `/WallBase_007/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_007

#### `/WallBase_007/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_007/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_007/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_007/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_007/attribvop1` (8 nodes, context Vop)


#### `/WallBase_007/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/WallBase_007/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/WallBase_007/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/WallBase_007/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/WallBase_007/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/WallBase_007/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/WallBase_007/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/WallBase_007/attribvop1/bind1` — `bind`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/WallBase_005` (42 nodes, context Sop)

- dots: __dot1 ← attribcreate1 0 1

#### `/WallBase_005/output0` — `output` [display, render]
- inputs: 0 ← `(__dot1)`
- parms: `outputidx` = 0

#### `/WallBase_005/subnet1` — `subnet`

#### `/WallBase_005/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=2149)]: `group` = "p10-22 p1395-1334-1341-1339-1338-10 p22-1424-1425-1436-1422-1423-1395" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -2.9936005592346193 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = p1473-1472-1471-1470-1469-1468 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -2 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/blast3` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = "333 522" · `negate` = "off"

#### `/WallBase_005/subnet5` — `subnet`
- inputs: 0 ← `blast3`

#### `/WallBase_005/WB_005_Walkway` — `groupcreate`
- inputs: 0 ← `subnet5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/subnet4` — `subnet`
- inputs: 0 ← `blast3`

#### `/WallBase_005/blast1` — `blast`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=1024)]: `group` = "1161 1191 1253 1255-1257 1284 1286-1305 1323-1335 1394-1397 1399-1401" · `negate` = "off"

#### `/WallBase_005/WB_005_Interior` — `groupcreate`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/blast4` — `blast`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=1024)]: `group` = "1161 1191 1253 1255-1257 1284 1286-1305 1323-1335 1394-1397 1399-1401" · `negate` = "on"

#### `/WallBase_005/WB_005_Fronts` — `groupcreate`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/merge6` — `merge`
- inputs: 0 ← `WB_005_Walkway`; 1 ← `WB_005_Interior`; 2 ← `WB_005_Fronts`

#### `/WallBase_005/null1` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallBase_005/blast5` — `blast`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1024)]: `group` = 1405-1408 · `negate` = "off"

#### `/WallBase_005/edit1` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1530-1541 1606-1607 1611-1612 1618-1627 1638-1647" · `grouptype` = "points" · `t` = 0 0 0.5 · `s` = 1 1 1 · `p` = 3 2.584343671798706 -2.9936203956604004 · `leadislandhint` = 1647 · `distmetric` = "surface"

#### `/WallBase_005/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = 1404 · `dist` = -0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=385)]: `group` = p1834-1833-1832-1831-1830-1829-1828-1827-1826-1825-1824-1823-1822-1821-1820-1847-1846-1845-1844-1843-1842-1841-1840-1839-1838-1837-1836-1835-1834 · `grouptype` = "edges" · `offset` = 0.054 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_005/blast7` — `blast`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1024)]: `group` = "24-27 1415" · `negate` = "on"

#### `/WallBase_005/color2` — `color`
- inputs: 0 ← `blast7`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_005/blast6` — `blast`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1024)]: `group` = "24-27 1415" · `negate` = "off"

#### `/WallBase_005/color3` — `color`
- inputs: 0 ← `blast6`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_005/merge2` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/WallBase_005/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2149)]: `group` = p140-1438-1439-1441-1434-1605-1613-1614-1615-1616-1617-1493-1632-1631-1630-1629-1628-1603-1610-1633-1634-1635-1636-1637-1516-1652-1651-1650-1649-1648-1608-1515-1529-1518-1517-152 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.07 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/WallBase_005/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_005/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.19800937175750732 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/WallBase_005/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = 0.057 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 179-213 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -2.2 · `scale` = 1 1 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=385)]: `group` = p145-146-148-150-152-154-156-158-160-162-164-166-168-170-172-174-176-178-180-182-184-186-188-190-192-194-196-198-200-202-204-206-208-210-212-214 · `grouptype` = "edges" · `offset` = 0.032 · `filletshape` = "round" · `divisions` = 6

#### `/WallBase_005/color1` — `color`
- inputs: 0 ← `polybevel1`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_005/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color1`

#### `/WallBase_005/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/WallBase_005/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_005/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_005/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_005/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `normal2`

#### `/WallBase_005/attribdelete1` — `attribdelete`
- inputs: 0 ← `transformbyattrib1`
- parms: `dtldel` = *

#### `/WallBase_005/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_005/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_005

#### `/WallBase_005/polyreduce1` — `polyreduce::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 30 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/WallBase_005/output1` — `output`
- inputs: 0 ← `polyreduce1`
- parms: `outputidx` = 1

#### `/WallBase_005/output2` — `output`
- inputs: 0 ← `polyreduce1`
- parms: `outputidx` = 2

### Network `/WallBase_005/subnet1` (2 nodes, context Sop)


#### `/WallBase_005/subnet1/subnet3` — `subnet` [display, render]

#### `/WallBase_005/subnet1/output0` — `output`
- inputs: 0 ← `subnet3`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet1/subnet3` (33 nodes, context Sop)


#### `/WallBase_005/subnet1/subnet3/subnet1` — `subnet`

#### `/WallBase_005/subnet1/subnet3/normal1` — `normal`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/WallBase_005/subnet1/subnet3/subnet2` — `subnet`
- inputs: 0 ← `normal1`

#### `/WallBase_005/subnet1/subnet3/transform2` — `xform`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 10 · `p` = ƒ`$XMIN` ƒ`$YMIN` 0 · `addattrib` = "on"

#### `/WallBase_005/subnet1/subnet3/polyfill2` — `polyfill`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=158)]: `group` = p567-566-565-564-563-562-561-560-559-558-557-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-571-570-569-568-567 · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/WallBase_005/subnet1/subnet3/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=385)]: `group` = p557-558-559-560-561-562-563-564-565-566-567-568-569-570-571-572-573-574-575-576-577-578-579-580-581-582-583-584-585-586-587-588-589-590-591-592-557 · `grouptype` = "edges" · `offset` = 0.066 · `filletshape` = "round" · `divisions` = 4

#### `/WallBase_005/subnet1/subnet3/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p366-486-489-490-491-492-493-494-495-496-497-498-499-364-532-531-530-529-528-527-526-525-524-523-522-485 p414-485 p414-419-420-421-422-423-424-425-426-427-428-429-365-484-483-482-481-480-479-478-477-476-475-474-413-367 p366-381-537-555-556-387-542-541-534 p369-380-538-549-550-386-548-547-533 p384-382-540-553-554-388-544-543-535 p367-384 p385-384 p383-385 p383-539-551-552-389-546-545-536 p370-385" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/subnet1/subnet3/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4

#### `/WallBase_005/subnet1/subnet3/blast3` — `blast`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1024)]: `group` = 494 · `negate` = "off"

#### `/WallBase_005/subnet1/subnet3/blast6` — `blast`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1024)]: `group` = 494 · `negate` = "on"

#### `/WallBase_005/subnet1/subnet3/group2` — `groupcreate`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/subnet1/subnet3/merge4` — `merge`
- inputs: 0 ← `blast3`; 1 ← `group2`

#### `/WallBase_005/subnet1/subnet3/knife1` — `knife`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2 5 -0.859976053237915 · `dir` = -1 6.123234262925839e-17 0

#### `/WallBase_005/subnet1/subnet3/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 4 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet1/subnet3/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.400000095367432 4 0.017100006341934204 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3 0 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 0.19999980926513672 -0.859976053237915 · `dir` = 6.123234262925839e-17 1 0

#### `/WallBase_005/subnet1/subnet3/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.19999980926513672 5 -0.859976053237915 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.799999237060547 4.699999809265137 -0.859976053237915 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 9.799999237060547 -0.859976053237915 · `dir` = -6.123234262925839e-17 -1 0

#### `/WallBase_005/subnet1/subnet3/blast4` — `blast`
- inputs: 0 ← `knife8`
- extra files (locked/stashed data?): blast4.data
- parms [defaults: consensus(n=1024)]: `group` = "1155-1158 1176-1177 1189-1190 1272-1276 1282 1285-1289 1313" · `negate` = "off"

#### `/WallBase_005/subnet1/subnet3/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = "p1358-1382 p1399-1532 p1382-1383-1385-1384 p1532-1533-1528 p1522-1488 p1507-1522 p1506-1507 p1505-1506" · `dist` = 0 · `inset` = 0 · `divs` = 2 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 2 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/knife9` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 6 7 -0.859976053237915 · `dir` = -6.123234262925839e-17 -1 0

#### `/WallBase_005/subnet1/subnet3/edit1` — `edit`
- inputs: 0 ← `knife9`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "p1574-1488 p1557-1556 p1564-1563-1562-1561-1560-1574 p1488-1489-1490-1491-1492-1493-1517-1516-1515-1501-1502" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.7999999046325712 0 0 · `scale` = 0.7 1 1 · `pivot` = 0 -0.35033929347991943 1.9543064311146736 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/normal4` — `normal`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/WallBase_005/subnet1/subnet3/fuse2` — `fuse::2.0`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet1/subnet3/knife10` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.199999809265137 5 -0.859976053237915 · `dir` = -1 6.123234262925839e-17 1.5034045683459455e-17

#### `/WallBase_005/subnet1/subnet3/blast7` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = "1308-1329 1394-1410" · `negate` = "on"

#### `/WallBase_005/subnet1/subnet3/blast8` — `blast`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1024)]: `group` = "1155-1158 1176-1177 1189-1190 1258-1262 1268 1271-1275 1299" · `negate` = "off"

#### `/WallBase_005/subnet1/subnet3/merge6` — `merge`
- inputs: 0 ← `blast7`; 1 ← `blast8`

#### `/WallBase_005/subnet1/subnet3/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge6`
- extra files (locked/stashed data?): fuse3.data
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet1/subnet3/output0` — `output` [display, render]
- inputs: 0 ← `fuse3`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet1/subnet3/subnet1` (45 nodes, context Sop)


#### `/WallBase_005/subnet1/subnet3/subnet1/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_005/subnet1/subnet3/subnet1/knife2` — `knife`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.3999999761581421 -0.14000000059604645 0 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 -0.14000000059604645 0 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife3` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.3999999761581421 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife5` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 -0.3999999761581421 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = -0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 18-19 · `grouptype` = "points" · `t` = 0 0 -0.09999998658895493 · `s` = 1 1 1 · `p` = -0.19999998807907104 0.3999999761581421 -0.10000000149011612 · `leadislandhint` = 19 · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = "p18-10 p9-19 p16-13 p14-17" · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 8

#### `/WallBase_005/subnet1/subnet3/subnet1/fuse5` — `fuse::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet1/subnet3/subnet1/edit2` — `edit`
- inputs: 0 ← `fuse5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 8 · `grouptype` = "prims" · `t` = 0 0 0.03674387186765671 · `s` = 1 1 1 · `p` = -0.19999998807907104 0 -0.14999999105930328 · `leadislandhint` = 8 · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=385)]: `group` = p33-24-46-47-48-17-45-44-43-23-26-52-53-54-16-63-62-61-25-39-82-83-84-19-81-80-79-38-34-70-71-72-18-69-68-67-33 · `grouptype` = "edges" · `offset` = 0.017 · `filletshape` = "round" · `divisions` = 8

#### `/WallBase_005/subnet1/subnet3/subnet1/knife6` — `knife`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.09999999403953552 0 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = 339 · `dist` = -0.09504707902669907 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 399 · `grouptype` = "points" · `t` = 0 0.01178913563489914 0.0943131148815155 · `s` = 1 1 1 · `p` = -0.382999986410141 -0.011789120733737946 -0.20756924152374268 · `leadislandhint` = 399 · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/subnet1/fuse6` — `fuse::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.0001 · `deldegenpoints` = "on"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2149)]: `group` = "8 357" · `dist` = 0.00015491758883927781 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.005281650389285075 0 -0.02094402655237837 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=385)]: `group` = "p436-434-433-432-431-430-429-428-427-426-425-424-423-422-421-420-419-418-417-416-435-453-452-451-450-449-448-447-446-445-444-443-442-441-440-439-438-437-436 p434-435" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_005/subnet1/subnet3/subnet1/fuse7` — `fuse::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.0001 · `deldegenpoints` = "on"

#### `/WallBase_005/subnet1/subnet3/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=160)]: `group` = p381-398-399-400-401-402-403-404-405-406-407-408-409-410-411-412-413-414-415-380

#### `/WallBase_005/subnet1/subnet3/subnet1/knife7` — `knife`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.07283923774957657 0.0015363882994279265 0 · `dir` = 0.9965432342401004 0.08307576235149297 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.30877867341041565 -0.04652535170316696 -0.13693593442440033 · `dir` = -0.9893341660499573 0.14566367864608765 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.4462798535823822 0.02384977601468563 -0.13693593442440033 · `dir` = 0.9985750913619995 0.05336515232920647 0

#### `/WallBase_005/subnet1/subnet3/subnet1/edit4` — `edit`
- inputs: 0 ← `knife9`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1086-1087 · `grouptype` = "prims" · `t` = 0 0 0.0032971128821372986 · `s` = 1 1 1 · `p` = 0.20707206428050995 0 0 · `leadislandhint` = 1087 · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = 1086-1087 · `dist` = -0.03194287791848183 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = 1091 · `dist` = -0.02400965988636017 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = 1088-1089 · `dist` = 0.011005742475390434 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = 1100-1101 · `dist` = 0.0010109584321130213 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = 1106 · `dist` = 0.012800418771803379 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=385)]: `group` = p1138-1137 · `grouptype` = "edges" · `offset` = 0.008 · `filletshape` = "round" · `divisions` = 61

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel7` — `polybevel::3.0`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=385)]: `group` = "p1137-1122 p1137-1141" · `grouptype` = "edges" · `offset` = 0.16 · `filletshape` = "round" · `divisions` = 24

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel8` — `polybevel::3.0`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=385)]: `group` = p1136-1121 · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 24

#### `/WallBase_005/subnet1/subnet3/subnet1/polybevel9` — `polybevel::3.0`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=385)]: `group` = p1157-1156-1155-1158-1157 · `grouptype` = "edges" · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_005/subnet1/subnet3/subnet1/knife10` — `knife`
- inputs: 0 ← `polybevel9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.29999998211860657 0.09999999403953552 0 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.29999998211860657 0.09999999403953552 0 · `dist` = 0.09999999403953552 · `dir` = 1 0 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife12` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.19999998807907104 0.25999999046325684 0 · `dir` = 0.7071067811865475 0.7071067811865475 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.25 0.29999998211860657 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet1/subnet3/subnet1/knife14` — `knife`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.29999998211860657 0.09999999403953552 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=2149)]: `group` = "1509 1571 1579" · `dist` = -0.02407319918548557 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = 1630 · `dist` = -0.01421987172216177 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=160)]: `group` = p1738-1597-1613-1614-1615-1616-1617-1605-1604-1603-1602-1601-1600-1599-1593-1594-1595-1596-1588-1587-1586-1585-1584-1583-1620-1619-1623

#### `/WallBase_005/subnet1/subnet3/subnet1/edit5` — `edit`
- inputs: 0 ← `dissolve2`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1160 · `grouptype` = "points" · `t` = 0.0006669089198112488 -0.007999999760607723 0 · `s` = 1 1 1 · `p` = 0.07296732068061829 2.1745958367347384e-9 -0.028645765036344528 · `leadislandhint` = 1160 · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/subnet1/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=160)]: `group` = "p1605-1604-1614-1615-1616-1617-1618-1619-1629-1628-1627-1626-1625-1606-1602-1600-1596-1578-1577 p1605-1608-1609-1610-1611-1612-1613-1624-1623-1622-1621-1620-1607-1603-1601-1599-1597-1598"

#### `/WallBase_005/subnet1/subnet3/subnet1/edit6` — `edit`
- inputs: 0 ← `dissolve3`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1598 · `grouptype` = "points" · `t` = 0.0020586252212524414 0 0 · `s` = 1 1 1 · `p` = -0.302058607339859 0.3620585799217224 -0.2733404040336609 · `leadislandhint` = 1598 · `distmetric` = "surface"

#### `/WallBase_005/subnet1/subnet3/subnet1/fuse2` — `fuse::2.0` [display, render]
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet1/subnet3/subnet1/output0` — `output`
- inputs: 0 ← `fuse2`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet1/subnet3/subnet2` (13 nodes, context Sop)


#### `/WallBase_005/subnet1/subnet3/subnet2/blast3` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "352-370 1030-1048 1197 1233 1247 1292 1305 1351-1352 1391 1466" · `negate` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=160)]: `group` = "p1426-1425 p1426-1427-1428-1429-1430-1442-1441-1440-1439 p1423-1425 p1423-1424"

#### `/WallBase_005/subnet1/subnet3/subnet2/blast4` — `blast`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=1024)]: `group` = "345-1004 1146-1182 1194-1212 1222-1251 1268-1285 1298-1299 1304-1310 1318-1323 1331 1336-1343 1348-1353 1358-1372 1377-1383 1392-1397" · `negate` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=160)]: `group` = "p631-630 p631-632-638-639-640-641-646-645-644-642 p608-609-610-625-626-627-621-620-619-618-617"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = "p606-608-614-615-616-613-612-611-610-609 p624-617 p624-625-626-627-623-622-621-620-619 p618-617 p607-606"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve5` — `dissolve::2.0`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=160)]: `group` = "p619-621-622-623-624-612-611-610-609-608 p620-619 p382-378 p382-395-396-397-387-386-385-384-381 p644-642-643 p649-665-666-667-648-647-646-645-644 p378-379 p402-377 p402-438 p377-383-392-393-394-391-390-389-388-380 p651-650 p651-664-668-669-670-663-662-661-660 p659-660 p618-617 p618-632-633-634-631-627-628-629-630-636-635-626-606-607-613-614-615-616-639-638-637-625"

#### `/WallBase_005/subnet1/subnet3/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `dissolve5`
- parms [defaults: consensus(n=2149)]: `group` = p107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-92-91-90-89-88-123-122-121-120-119-118-117-116-115-114-113-112-111-110-109-108-107 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.19999998807906993 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve6` — `dissolve::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=160)]: `group` = "p584-585-595-592-593-591-590-594-588 p589-588 p587-589 p587-586"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve7` — `dissolve::2.0`
- inputs: 0 ← `dissolve6`
- parms [defaults: consensus(n=160)]: `group` = p402-399-400-401-403-404-402

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve8` — `dissolve::2.0`
- inputs: 0 ← `dissolve7`
- parms [defaults: consensus(n=160)]: `group` = "p377-506 p507-506 p505-506-28 p27-28 p29-28 p6-28 p381-382 p21-4 p15-21 p20-21 p22-21 p5-31-11 p30-31 p32-31 p433-36 p380-433 p432-433 p434-433 p35-36 p37-36-7 p388-389 p383-384 p8-388 p390-376 p12-387 p386-387"

#### `/WallBase_005/subnet1/subnet3/subnet2/dissolve9` — `dissolve::2.0`
- inputs: 0 ← `dissolve8`
- parms [defaults: consensus(n=160)]: `group` = p485-19

#### `/WallBase_005/subnet1/subnet3/subnet2/polybevel1` — `polybevel::3.0` [display, render]
- inputs: 0 ← `dissolve9`
- parms [defaults: consensus(n=385)]: `group` = p13-18-43-44-45-6-48-47-46-19-24-73-74-75-4-66-65-64-25-20-61-62-63-5-54-53-52-21-12-37-38-39-7-30-29-28-13 · `grouptype` = "edges" · `offset` = 0.008 · `filletshape` = "round" · `divisions` = 4

#### `/WallBase_005/subnet1/subnet3/subnet2/output0` — `output`
- inputs: 0 ← `polybevel1`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet5` (7 nodes, context Sop)


#### `/WallBase_005/subnet5/subnet4` — `subnet`
- inputs: 0 ← `(0)`

#### `/WallBase_005/subnet5/fuse3` — `fuse::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet5/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p42-40-37 p42-32 p37-26-20-32 p48-47-51-50 p48-49-46-50 p39-43 p39-38 p30-43 p30-18-24-38 p52-55 p52-56 p55-54 p56-57-53-54" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/subnet5/EdgeBev2` — `groupcreate`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p13-17 p15-16" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_005/subnet5/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/WallBase_005/subnet5/polybevel2` — `polybevel::3.0` [display, render]
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = 4 · `offset` = 0.021 · `filletshape` = "round" · `divisions` = 6

#### `/WallBase_005/subnet5/output0` — `output`
- inputs: 0 ← `polybevel2`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet5/subnet4` (4 nodes, context Sop)


#### `/WallBase_005/subnet5/subnet4/subnet2` — `subnet`
- inputs: 0 ← `(0)`

#### `/WallBase_005/subnet5/subnet4/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=160)]: `group` = p40-41-43-39

#### `/WallBase_005/subnet5/subnet4/dissolve2` — `dissolve::2.0` [display, render]
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = p39-43-42-40

#### `/WallBase_005/subnet5/subnet4/output0` — `output`
- inputs: 0 ← `dissolve2`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet5/subnet4/subnet2` (11 nodes, context Sop)


#### `/WallBase_005/subnet5/subnet4/subnet2/blast5` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "0-21 32-38" · `negate` = "on"

#### `/WallBase_005/subnet5/subnet4/subnet2/knife1` — `knife`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 3 0.6000001430511475 0.050000011920928955 · `dir` = 0 0 1

#### `/WallBase_005/subnet5/subnet4/subnet2/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 3 0.6000001430511475 1.9499999284744263 · `dir` = -6.210735413355169e-17 6.123234262925839e-17 1

#### `/WallBase_005/subnet5/subnet4/subnet2/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 3 0.25 0.9599999785423279 · `dir` = 5.260793587837636e-17 -1 6.123234262925839e-17

#### `/WallBase_005/subnet5/subnet4/subnet2/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 3 0.24999189376831055 1.0000656843185425 · `dir` = 2.058052991864392e-17 -0.8879556655883789 0.45992910861968994

#### `/WallBase_005/subnet5/subnet4/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2149)]: `group` = "11 33 47 54" · `dist` = -0.1939089298248291 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet5/subnet4/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p45-33 p46-34 p35-47 p59-35 p58-34 p57-33 p57-21 p22-58 p23-59 p13-23 p14-22 p15-21 p50-14 p13-49 p15-51 p25-49 p26-50 p27-51 p38-26 p25-37 p39-27" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3 0.974698543548584 1.024999976158142 · `leadislandhint` = p39-27 · `distmetric` = "surface"

#### `/WallBase_005/subnet5/subnet4/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=160)]: `group` = "p45-33 p46-34 p35-47 p59-35 p58-34 p57-33 p57-21 p22-58 p23-59 p13-23 p14-22 p15-21 p50-14 p13-49 p15-51 p25-49 p26-50 p27-51 p38-26 p25-37 p39-27"

#### `/WallBase_005/subnet5/subnet4/subnet2/edit2` — `edit`
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "19 23" · `grouptype` = "points" · `t` = 0 0 0.04000043869018555 · `s` = 1 1 1 · `p` = 3 1.000000238418579 0.9599995613098145 · `leadislandhint` = 23 · `distmetric` = "surface"

#### `/WallBase_005/subnet5/subnet4/subnet2/fuse2` — `fuse::2.0` [display, render]
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet5/subnet4/subnet2/output0` — `output`
- inputs: 0 ← `fuse2`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet4` (11 nodes, context Sop)


#### `/WallBase_005/subnet4/subnet3` — `subnet`
- inputs: 0 ← `(0)`

#### `/WallBase_005/subnet4/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=2149)]: `group` = "p419-425-426-427-428-423-440-439-438-437-418 p405-418" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.5 0 · `pivot` = -0.0020856857299804688 0.024230003356933594 -0.1285194754600525 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_005/subnet4/edit1` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1473-1483 · `grouptype` = "points" · `t` = -0.0031747817993164063 0.038083553314208984 0.037732601165771484 · `s` = 0 0 0 · `p` = 5.532313346862793 7.367447376251221 -0.32419028878211975 · `leadislandhint` = 1483 · `distmetric` = "surface"

#### `/WallBase_005/subnet4/fuse2` — `fuse::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet4/knife1` — `knife`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.999999523162842 5.099999904632568 0 · `dir` = 0 1 0

#### `/WallBase_005/subnet4/edit2` — `edit`
- inputs: 0 ← `knife1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1533-1542 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0 0 0 · `p` = 5.721336841583252 5.099999904632568 -0.3233497738838196 · `leadislandhint` = 1542 · `distmetric` = "surface"

#### `/WallBase_005/subnet4/blast4` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = 1346 · `negate` = "off"

#### `/WallBase_005/subnet4/edit3` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1533-1542 · `grouptype` = "points" · `t` = 0 0 0.03672921657562256 · `s` = 1 1 1 · `p` = 5.721336841583252 5.099999904632568 -0.3233497738838196 · `leadislandhint` = 1542 · `distmetric` = "surface"

#### `/WallBase_005/subnet4/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=385)]: `group` = "p1443-1371 p1399-1444" · `grouptype` = "edges" · `offset` = 0.4 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_005/subnet4/fuse4` — `fuse::2.0` [display, render, template]
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_005/subnet4/output0` — `output`
- inputs: 0 ← `fuse4`
- parms: `outputidx` = 0

### Network `/WallBase_005/subnet4/subnet3` (4 nodes, context Sop)


#### `/WallBase_005/subnet4/subnet3/blast4` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "0-21 32-38" · `negate` = "off"

#### `/WallBase_005/subnet4/subnet3/knife1` — `knife`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.900000095367432 9.199999809265137 -1.3567783832550049 · `dir` = -6.123234262925839e-17 -1 0

#### `/WallBase_005/subnet4/subnet3/knife2` — `knife` [display, render]
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.4960150718688965 0.8000805377960205 -1.3567783832550049 · `dir` = -6.123234262925839e-17 -1 0

#### `/WallBase_005/subnet4/subnet3/output0` — `output`
- inputs: 0 ← `knife2`
- parms: `outputidx` = 0

### Network `/WallBase_003` (40 nodes, context Sop)

- dots: __dot1 ← polyextrude2 0 1

#### `/WallBase_003/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_003/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=702)]: `spacing` = 1

#### `/WallBase_003/normal4` — `normal`
- inputs: 0 ← `uvunwrap8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/WallBase_003/knife1` — `knife`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.4 0.29999998211860657 0 · `dir` = 1 0 0

#### `/WallBase_003/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.2 0.29999998211860657 0 · `dir` = 1 0 0

#### `/WallBase_003/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.2 -0.5 0 · `dir` = 0 1 0

#### `/WallBase_003/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.2 0.1 0 · `dir` = 0 1 0

#### `/WallBase_003/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.005 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_003/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_003/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_003/Fronts` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 1

#### `/WallBase_003/delete3` — `delete`
- inputs: 0 ← `Fronts`
- parms [defaults: consensus(n=3347)]: `group` = Fronts · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_003/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WallBase_003/delete4` — `delete`
- inputs: 0 ← `Fronts`
- parms [defaults: consensus(n=3347)]: `group` = Fronts · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_003/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/WallBase_003/merge1` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/WallBase_003/groupdelete4` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_003/CP_WallBase_003` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_003/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_003/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_003/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/WallBase_003/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_003/CP_WallEmits_003` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_003/merge2` — `merge`
- inputs: 0 ← `CP_WallBase_003`; 1 ← `CP_WallEmits_003`

#### `/WallBase_003/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_003/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_003/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `group` = CP_WallBase_003 · `deleteallcolorattribs` = "on" · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_003/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = CP_WallEmits_003 · `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_003/groupdelete3` — `groupdelete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_003/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `dtldel` = *

#### `/WallBase_003/attribpromote2` — `attribpromote` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/WallBase_003/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_003

#### `/WallBase_003/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_003/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/WallBase_003/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribpromote1`
- parms: `primdel` = name

#### `/WallBase_003/transform1` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/WallBase_003/SP_WallModule_003` — `rop_fbx`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = Z:/FBX/Geometry/Urban/Architecture/Modules/CyberPunk/$OS/$OS.fbx

#### `/WallBase_003/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_003/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_003/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_004` (25 nodes, context Sop)


#### `/WallBase_004/subnet1` — `subnet`

#### `/WallBase_004/blast2` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "80-81 102-128" · `negate` = "on"

#### `/WallBase_004/subnet3` — `subnet`
- inputs: 0 ← `blast2`

#### `/WallBase_004/color8` — `color`
- inputs: 0 ← `subnet3`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_004/subnet2` — `subnet`
- inputs: 0 ← `blast2`; 1 ← `subnet1`

#### `/WallBase_004/fuse2` — `fuse::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_004/edit1` — `edit`
- inputs: 0 ← `fuse2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "112-113 115" · `grouptype` = "points" · `t` = 0.012402921915054321 0 0 · `s` = 0 1 1 · `p` = 0.4275970757007599 -0.33999598026275635 -0.012402914464473724 · `leadislandhint` = 115 · `distmetric` = "surface"

#### `/WallBase_004/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = "p1-107-96-16 p0-101-90-14-16 p1-0 p1-4-2-106-95 p86-16 p95-86-87 p14-87-94 p105-94-95 p106-105-3-5-0" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 6

#### `/WallBase_004/edit2` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 64 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -0.4059476852416992 -0.33999598026275635 -0.012402914464473724 · `leadislandhint` = 64 · `distmetric` = "surface"

#### `/WallBase_004/blast4` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "41-43 64 77 102 106" · `negate` = "off"

#### `/WallBase_004/color6` — `color`
- inputs: 0 ← `blast4`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_004/blast5` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "41-43 64 77 102 106" · `negate` = "on"

#### `/WallBase_004/color7` — `color`
- inputs: 0 ← `blast5`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_004/merge2` — `merge`
- inputs: 0 ← `color6`; 1 ← `color7`

#### `/WallBase_004/merge1` — `merge`
- inputs: 0 ← `color8`; 1 ← `merge2`

#### `/WallBase_004/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_004/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_004/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_004/groupdelete3` — `groupdelete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_004/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `dtldel` = *

#### `/WallBase_004/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_004

#### `/WallBase_004/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_004/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_004/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_004/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_004/subnet1` (62 nodes, context Sop)


#### `/WallBase_004/subnet1/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_004/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=744)]: `splitloc` = 0e2:0.596486 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 1e0:0.858294 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e1:0.061891 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 1e0:0.941886 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/edit1` — `edit`
- inputs: 0 ← `polysplit4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 8-11 · `grouptype` = "points" · `t` = 0 -0.038109034299850464 0 · `s` = 1 1 1 · `p` = 0 0.43810901045799255 0 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/knife1` — `knife`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.09999999403953552 -0.29999998211860657 0 · `dir` = 0 1 0

#### `/WallBase_004/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = 0.5076941847801208 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=744)]: `splitloc` = 14e2:0.725654 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=385)]: `group` = 23 · `grouptype` = "points" · `offset` = 0.08 · `filletshape` = "round" · `divisions` = 1

#### `/WallBase_004/subnet1/edit2` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "20 31" · `grouptype` = "points" · `t` = 0 0.04454910755157471 0 · `s` = 1 1 1 · `p` = 0.22999998927116394 -0.4399999976158142 0.5076941847801208 · `leadislandhint` = 31 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=385)]: `group` = "20 31" · `grouptype` = "points" · `offset` = 0 · `filletshape` = "round" · `divisions` = 1

#### `/WallBase_004/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=744)]: `splitloc` = 16e1:0.024812 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 24e0:0.207068 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=385)]: `group` = "p42-43-44 p45-42 p46-45 p47-46" · `grouptype` = "edges" · `offset` = 0.002059324528803882 · `filletshape` = "round" · `divisions` = 1

#### `/WallBase_004/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=744)]: `splitloc` = 15e1:0.783629 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 38e2:0.527508 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 36e1:0.216390 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 40e0:0.829701 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/edit3` — `edit`
- inputs: 0 ← `polysplit11`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 66-76 · `grouptype` = "points" · `t` = 0 -0.001688838005065918 0 · `s` = 1 1 1 · `p` = 0 -0.3083111643791199 0.2538470923900604 · `leadislandhint` = 76 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "51 53 55 57 59 61 63 65" · `dist` = -0.008071862161159515 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = -0.23525184392929077 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = 86 · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 61-65 · `dist` = -0.008662103675305843 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1024)]: `group` = 92 · `negate` = "off"

#### `/WallBase_004/subnet1/edit4` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 113 · `grouptype` = "points" · `t` = 0 0 0.008662104606628418 · `s` = 1 1 1 · `p` = 0.46480223536491394 -0.32999998331069946 -0.016733966767787933 · `leadislandhint` = 113 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/blast2` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = 97 · `negate` = "off"

#### `/WallBase_004/subnet1/edit5` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 100 · `grouptype` = "points" · `t` = 0 0 -0.008662104606628418 · `s` = 1 1 1 · `p` = -0.361895352602005 -0.33000001311302185 -0.008071862161159515 · `leadislandhint` = 100 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_004/subnet1/edit6` — `edit`
- inputs: 0 ← `fuse1`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/WallBase_004/subnet1/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 80e3:0.641613 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = 98e1:0.305665 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 98e0:0.312965 · `pathtype` = "quadcut"

#### `/WallBase_004/subnet1/edit7` — `edit`
- inputs: 0 ← `polysplit14`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 118-130 · `grouptype` = "points" · `t` = 0 0.013965487480163574 0 · `s` = 1 1 1 · `p` = 0 0.18603450059890747 -0.11762592196464539 · `leadislandhint` = 130 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/blast3` — `blast`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=1024)]: `group` = "89 95 97" · `negate` = "off"

#### `/WallBase_004/subnet1/edit8` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 94 · `grouptype` = "prims" · `t` = 0 0 0.1509406417608261 · `s` = 1 1 1 · `p` = 0.09999999403953552 0.3999999761581421 -0.23525184392929077 · `leadislandhint` = 94 · `distmetric` = "surface"

#### `/WallBase_004/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=2149)]: `group` = "91 102-103" · `dist` = -0.06 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_004/subnet1/blast5` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = "2-7 32-34 43-45 58-60 68-70 73-75 79-81 84-86" · `negate` = "on"

#### `/WallBase_004/subnet1/blast9` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 18-20 · `negate` = "on"

#### `/WallBase_004/subnet1/blast4` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = "2-7 32-34 43-45 58-60 68-70 73-75 79-81 84-86" · `negate` = "off"

#### `/WallBase_004/subnet1/blast7` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 94-96 · `negate` = "on"

#### `/WallBase_004/subnet1/merge4` — `merge`
- inputs: 0 ← `blast9`; 1 ← `blast7`

#### `/WallBase_004/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_004/subnet1/EmitRect` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_004/subnet1/blast6` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 94-96 · `negate` = "off"

#### `/WallBase_004/subnet1/Fronts` — `groupcreate`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 1

#### `/WallBase_004/subnet1/blast8` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 18-20 · `negate` = "off"

#### `/WallBase_004/subnet1/merge3` — `merge`
- inputs: 0 ← `Fronts`; 1 ← `blast8`

#### `/WallBase_004/subnet1/delete4` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = Fronts · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_004/subnet1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/WallBase_004/subnet1/Base` — `groupcreate`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_004/subnet1/delete3` — `delete`
- inputs: 0 ← `Fronts`
- parms [defaults: consensus(n=3347)]: `group` = Fronts · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_004/subnet1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WallBase_004/subnet1/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `EmitRect`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/WallBase_004/subnet1/merge1` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `Base`

#### `/WallBase_004/subnet1/groupdelete4` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_004/subnet1/CP_WallBase_004` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_004/subnet1/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_004/subnet1/CP_WallEmits_004` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_004/subnet1/merge5` — `merge` [display, render]
- inputs: 0 ← `CP_WallBase_004`; 1 ← `CP_WallEmits_004`

#### `/WallBase_004/subnet1/output0` — `output`
- inputs: 0 ← `merge5`
- parms: `outputidx` = 0

### Network `/WallBase_004/subnet3` (12 nodes, context Sop)


#### `/WallBase_004/subnet3/blast3` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0-1 · `negate` = "off"

#### `/WallBase_004/subnet3/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=160)]: `group` = p29-27-25-23

#### `/WallBase_004/subnet3/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = p22-23-24-25

#### `/WallBase_004/subnet3/fuse1` — `fuse::2.0`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_004/subnet3/knife1` — `knife`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.12000009417533875 -0.37000003457069397 0.24548010528087616 · `dir` = 1 1.1920928955078125e-7 1.4272086726959017e-14

#### `/WallBase_004/subnet3/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.41999998688697815 -0.37000003457069397 -0.019999999552965164 · `dir` = 1 1.1920928955078125e-7 1.4272086726959017e-14

#### `/WallBase_004/subnet3/polybridge1` — `polybridge`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p14-23 p29-17" · `dstgroup` = "p45-2 p3-30"

#### `/WallBase_004/subnet3/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=744)]: `splitloc` = "38v2 38v0" · `pathtype` = "shortest"

#### `/WallBase_004/subnet3/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "38v3 38v1" · `pathtype` = "shortest"

#### `/WallBase_004/subnet3/polybridge2` — `polybridge`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p29-30 · `dstgroup` = p45-23

#### `/WallBase_004/subnet3/polybridge3` — `polybridge` [display, render]
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p28-29 · `dstgroup` = p23-22

#### `/WallBase_004/subnet3/output0` — `output`
- inputs: 0 ← `polybridge3`
- parms: `outputidx` = 0

### Network `/WallBase_004/subnet2` (8 nodes, context Sop)


#### `/WallBase_004/subnet2/blast1` — `blast`
- inputs: 0 ← `(1)`
- parms [defaults: consensus(n=1024)]: `group` = "80-81 102-128" · `negate` = "off"

#### `/WallBase_004/subnet2/blast4` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0-1 · `negate` = "on"

#### `/WallBase_004/subnet2/merge1` — `merge`
- inputs: 0 ← `blast4`; 1 ← `blast1`

#### `/WallBase_004/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "p24-64 p127-145-159 p93-92 p144-158 p144-134 p73-26-20" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.3040778413414955 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_004/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 193 · `grouptype` = "points" · `t` = 0.03592216968536377 0 0 · `s` = 1 1 1 · `p` = 0.40407782793045044 -0.29999998211860657 0 · `leadislandhint` = 193 · `distmetric` = "surface"

#### `/WallBase_004/subnet2/blast5` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = "79-80 110" · `negate` = "off"

#### `/WallBase_004/subnet2/edit2` — `edit` [display, render]
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 144 · `grouptype` = "points" · `t` = 0.008662104606628418 0 -0.008662104606628418 · `s` = 1 1 1 · `p` = 0.10807185620069504 -0.33000001311302185 -0.008071862161159515 · `leadislandhint` = 144 · `distmetric` = "surface"

#### `/WallBase_004/subnet2/output0` — `output`
- inputs: 0 ← `edit2`
- parms: `outputidx` = 0

### Network `/WallBase_008` (15 nodes, context Sop)


#### `/WallBase_008/subnet1` — `subnet`

#### `/WallBase_008/polyfill1` — `polyfill`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=158)]: `group` = "p243-15 p243-244-226-14-15" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on" · `patchgroup` = Base1

#### `/WallBase_008/transform2` — `xform`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `scale` = 1

#### `/WallBase_008/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_008/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_008/color4` — `color`
- inputs: 0 ← `normal2`
- parms: `group` = " Base*" · `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_008/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = Emits · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_008/groupdelete3` — `groupdelete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_008/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `dtldel` = *

#### `/WallBase_008/transform3` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WallBase_008/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_008

#### `/WallBase_008/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_008/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_008/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_008/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_008/subnet1` (2 nodes, context Sop)


#### `/WallBase_008/subnet1/file1` — `file` [display, render]
- extra files (locked/stashed data?): file1.data
- parms [defaults: consensus(n=86)]: `file` = `chs("../../SC001_CityFronts_008/sopoutput")` · `index` = ƒ`$FF-ch("f1")`

#### `/WallBase_008/subnet1/output0` — `output`
- inputs: 0 ← `file1`
- parms: `outputidx` = 0

### Network `/WallBase_009` (18 nodes, context Sop)


#### `/WallBase_009/subnet1` — `subnet`

#### `/WallBase_009/blast1` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = 478 · `negate` = "off"

#### `/WallBase_009/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "431 435" · `negate` = "off"

#### `/WallBase_009/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_009/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_009/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/WallBase_009/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribcopy1`
- parms: `dtldel` = *

#### `/WallBase_009/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_009/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_009/color4` — `color`
- inputs: 0 ← `normal2`
- parms: `group` = " Base" · `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_009/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = Emits · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_009/groupdelete3` — `groupdelete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_009/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `dtldel` = *

#### `/WallBase_009/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_009

#### `/WallBase_009/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_009/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_009/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_009/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_009/subnet1` (2 nodes, context Sop)


#### `/WallBase_009/subnet1/subnet2` — `subnet` [display, render]
- extra files (locked/stashed data?): subnet2.data

#### `/WallBase_009/subnet1/output0` — `output`
- inputs: 0 ← `subnet2`
- parms: `outputidx` = 0

### Network `/WallBase_009/subnet1/subnet2` (9 nodes, context Sop)


#### `/WallBase_009/subnet1/subnet2/subnet1` — `subnet`

#### `/WallBase_009/subnet1/subnet2/blast1` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "275-277 307-309 649 654-656" · `negate` = "off"

#### `/WallBase_009/subnet1/subnet2/blast2` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "275-277 307-309 649 654-656" · `negate` = "on"

#### `/WallBase_009/subnet1/subnet2/Emits` — `groupcreate`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_009/subnet1/subnet2/Base` — `groupcreate`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_009/subnet1/subnet2/merge1` — `merge`
- inputs: 0 ← `Base`; 1 ← `Emits`

#### `/WallBase_009/subnet1/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_009/subnet1/subnet2/normal1` — `normal` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_009/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/WallBase_009/subnet1/subnet2/subnet1` (3 nodes, context Sop)


#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2` — `subnet`

#### `/WallBase_009/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_009/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `fuse1`
- parms: `outputidx` = 0

### Network `/WallBase_009/subnet1/subnet2/subnet1/subnet2` (26 nodes, context Sop)


#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = p971-57 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.22999998927116394 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = p593-979 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.17750003933906555 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = p1001-1000 · `dist` = 0.020000010729643674 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "570 573-574 576 578 581-582 585-586 588 590 592 711-715 726 742 788" · `grouptype` = "points" · `t` = -0.0024999678134918213 0 0 · `s` = 1 1 1 · `p` = -0.4775000214576721 0 -0.004166603088378906 · `leadislandhint` = 742 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = p582-581-578-576-573-574-788-590-588-585-586-592-741-591 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.31359544532185313 · `scale` = 1 1 0.0017238059039899854 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1004-1017 · `grouptype` = "points" · `t` = 0 0 -0.3203125 · `s` = 1 1 1 · `p` = -0.47999998927116394 0.47999998927116394 0.3203125 · `leadislandhint` = 1017 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "p1017-1016-1015-1014-1013-1012-1011-1010-1009-1008-1007 p1006-1007" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.019999980926513672 0 0 · `pivot` = 0 0.3816666528582573 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = p1017-1029 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.04109007120132446 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = p1031-1030 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.00897681713104248 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = p1033-1032 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.12963640689849854 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = p1035-1034 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.008600592613220215 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = p1037-1036 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.008362740278244019 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = p1039-1038 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.02000001072883606 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "p705-704 p732-705 p568-732" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0.09058458013649726 -0.09058717631463792 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/edit3` — `edit`
- inputs: 0 ← `polyextrude12`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1043-1045 · `grouptype` = "points" · `t` = -0.01916685700416565 0 0 · `s` = 1 1 1 · `p` = -0.4608331322669983 -0.47999998927116394 0.033333420753479004 · `leadislandhint` = 1045 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p712-711 p713-712 p742-713 p714-742 p715-714" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.0008546898342263187 0.026421089634743822 0.020305479057545706 · `pivot` = 0.09824633048363723 0 0.004135380966758917 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = p1039-1041 · `dist` = 0.13602808117866516 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/edit4` — `edit`
- inputs: 0 ← `polyextrude14`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p994-995 · `grouptype` = "edges" · `t` = 0.0033232569694519043 0 0 · `s` = 1 1 1 · `p` = 0.32999998331069946 -0.47999998927116394 0 · `leadislandhint` = p994-995 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p192-107 · `dstgroup` = p10-193

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p107-135-170-187-134 · `dstgroup` = "p116-8 p169-116 p152-169 p117-152"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polybridge3` — `polybridge`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p949-904 p950-949" · `dstgroup` = p924-930-929

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/polybridge4` — `polybridge`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p274-380-59 · `dstgroup` = "p335-273 p115-335"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/edit5` — `edit` [display, render]
- inputs: 0 ← `polybridge4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1-3 16 27 60 67 74 288 296 316 389 421 752 754 997-999" · `grouptype` = "points" · `t` = 0.02000001072883606 0 0 · `s` = 1 1 1 · `p` = 0.47999998927116394 0 5.960464477539063e-8 · `leadislandhint` = 999 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `edit5`
- parms: `outputidx` = 0

### Network `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1` (23 nodes, context Sop)


#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = `chs("../../../../../../SC001_CityFronts_009/sopoutput")` · `index` = ƒ`$FF-ch("f1")`

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `file1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "586 597 732 749 755-763 813" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -0.40103286504745483 0.13583333790302277 -0.004166603088378906 · `leadislandhint` = 813 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `edit1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = p926-848-886 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0.47999998927116394 -0.07989907264709473 · `leadislandhint` = p848-886 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p926-848-886 · `dstgroup` = "p847-925 p879-847"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p895-894-879 · `dstgroup` = p713-714-54

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = "p56-57 p54-55-56 p895-54 p953-895 p933-953 p824-933 p610-824" · `dist` = 0.0004267096519470215 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.02 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1009-1017 · `grouptype` = "points" · `t` = 0 -0.0004267096519470215 0 · `s` = 1 1 0 · `p` = -0.026249974966049194 0.500426709651947 0 · `leadislandhint` = 1017 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p22-30 p5-22 p8-5" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.02 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = p1018-30 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.016666769981384277 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = p1023-1022 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.11905597150325775 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = p1025-1024 · `dist` = 0.008229896426200867 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p1027-1026 · `grouptype` = "edges" · `t` = -0.008356302976608276 0 0 · `s` = 1 1 1 · `p` = -0.12728586792945862 -0.47999998927116394 0 · `leadislandhint` = p1027-1026 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = "p911-910 p869-870 p30-0" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.045465242117643356 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1033 · `grouptype` = "points" · `t` = 0 0 -0.045465242117643356 · `s` = 1 1 1 · `p` = 0.016666769981384277 -0.47999998927116394 0.045465242117643356 · `leadislandhint` = 1033 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p1027-1026 · `dist` = 0.023121193051338196 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = p1035-1034 · `grouptype` = "edges" · `t` = -0.009359404444694519 0 0 · `s` = 1 1 1 · `p` = -0.1587633639574051 -0.47999998927116394 0 · `leadislandhint` = p1035-1034 · `distmetric` = "surface"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=2149)]: `group` = p1035-1034 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0.04276418685913086 · `pivot` = 0.010000020265579224 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "p818-585 p834-818 p942-834" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.019999951124191284 0 · `pivot` = 0.04997318983078003 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = p8-1021 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.07191246747970581 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = p1043-1042 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.13333335518836975 0 0 · `pivot` = 0 0.010000020265579224 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = p1045-1044 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.016666650772094727 0 0 · `pivot` = 0 0.010000020265579224 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/dissolve1` — `dissolve::2.0` [display, render]
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=160)]: `group` = p580-581

#### `/WallBase_009/subnet1/subnet2/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `dissolve1`
- parms: `outputidx` = 0

### Network `/WallBase_010` (22 nodes, context Sop)


#### `/WallBase_010/subnet1` — `subnet`

#### `/WallBase_010/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_010/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_010/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_010/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_010/blast1` — `blast`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1024)]: `group` = "94 137 154 173-174 246-247 271-276 302-303 374" · `negate` = "off"

#### `/WallBase_010/blast3` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "32-41 46-59 301-322" · `negate` = "off"

#### `/WallBase_010/group1` — `groupcreate`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/WallBase_010/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=385)]: `group` = group1 · `grouptype` = "guess" · `offset` = 0.002 · `collisionsandlimits` = 1 · `filletshape` = "round" · `divisions` = 4

#### `/WallBase_010/switch1` — `switch`
- inputs: 0 ← `blast3`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/WallBase_010/color1` — `color`
- inputs: 0 ← `switch1`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_010/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "32-41 46-59 301-322" · `negate` = "on"

#### `/WallBase_010/color3` — `color`
- inputs: 0 ← `blast4`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_010/blast2` — `blast`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1024)]: `group` = "94 137 154 173-174 246-247 271-276 302-303 374" · `negate` = "on"

#### `/WallBase_010/color2` — `color`
- inputs: 0 ← `blast2`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_010/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color3`; 2 ← `color2`

#### `/WallBase_010/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `dtldel` = *

#### `/WallBase_010/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_010

#### `/WallBase_010/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_010/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_010/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_010/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_010/subnet1` (2 nodes, context Sop)


#### `/WallBase_010/subnet1/subnet2` — `subnet` [display, render]
- extra files (locked/stashed data?): subnet2.data

#### `/WallBase_010/subnet1/output0` — `output`
- inputs: 0 ← `subnet2`
- parms: `outputidx` = 0

### Network `/WallBase_010/subnet1/subnet2` (6 nodes, context Sop)


#### `/WallBase_010/subnet1/subnet2/subnet1` — `subnet`

#### `/WallBase_010/subnet1/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=2149)]: `group` = p472-456-492-491-174-356-200-17-58-493-33-26-5 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.10000002384185791 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "p18-0 p18-484-485-62-9-188-349-159-480-481-482-441-457" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.04583334922790527 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_010/subnet1/subnet2/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_010/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/WallBase_010/subnet1/subnet2/subnet1` (11 nodes, context Sop)


#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2` — `subnet`

#### `/WallBase_010/subnet1/subnet2/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=160)]: `group` = "p509-508 p511-510 p513-512 p514-513 p516-515 p517-516 p518-517 p519-518 p520-519 p521-520 p522-521 p523-522 p525-524 p334-333-332-391-331"

#### `/WallBase_010/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 330 · `grouptype` = "points" · `t` = 0 0 -0.008947134017944336 · `s` = 1 1 1 · `p` = 0.16310781240463257 0.3999999463558197 -0.0743863582611084 · `leadislandhint` = 330 · `distmetric` = "surface"

#### `/WallBase_010/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "p143-279 p260-144" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.021209001541137695 · `pivot` = 0.04322052747011185 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "p505-504 p507-506 p303-304" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.0371243953704834 · `pivot` = -0.04322051256895065 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "p509-508 p511-510 p513-512" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.02500009350478649 · `pivot` = 0.290112741291523 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 515 · `grouptype` = "points" · `t` = -0.02499985694885254 0 0 · `s` = 1 1 1 · `p` = 0.07666677236557007 0.3999999463558197 -1.862645149230957e-9 · `leadislandhint` = 515 · `distmetric` = "surface"

#### `/WallBase_010/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = p325-422-326 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.03333302409006349 0 0 · `pivot` = 0 -0.07459235191212915 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p17-369 · `dstgroup` = p370-200

#### `/WallBase_010/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_010/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `fuse1`
- parms: `outputidx` = 0

### Network `/WallBase_010/subnet1/subnet2/subnet1/subnet2` (22 nodes, context Sop)


#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=160)]: `group` = p386-385-384-383-382-381-380-379-378-377-388-387-376

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p156-206 · `dstgroup` = p207-154

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = p158-217-156-154-152-150-146-147 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.1499955654144287 · `pivot` = 0 0.25 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "p434-433 p435-434 p436-435 p437-436 p438-437 p439-438 p440-439" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.10000443458557129 · `pivot` = 0 0.25 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "p442-441 p443-442 p444-443 p445-444 p446-445 p447-446 p448-447 p130-132-134-383-136-138-140-142-144" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.08333349227905273 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "p450-449 p451-450 p452-451 p453-452 p454-453 p455-454 p456-455 p458-457 p459-458 p460-459 p461-460 p462-461 p463-462 p464-463 p465-464" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0899999737739563 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 4 9-10 18-19 61-62 108-111 114 116-118 121-124 145-148 159-161 186-188 224-227 251-252 270-271 289-290 353-354 396-397 427-430 433-434 441-442 449-450 466-467" · `grouptype` = "points" · `t` = 0 0.04583334922790527 0 · `s` = 1 1 1 · `p` = 0 -0.4958333373069763 -0.16666674613952637 · `leadislandhint` = 467 · `distmetric` = "surface"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "p290-148 p271-290 p147-271" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.1499955654144287 · `pivot` = -0.16666661202907562 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "p484-483 p485-484 p486-485" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.10000443458557129 · `pivot` = -0.16666661202907562 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=744)]: `splitloc` = "440v0 440e2:0.459434" · `pathtype` = "shortest"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "252 483" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0 0 0 · `p` = 0.07666677236557007 -0.4541666507720947 -0.18333792686462402 · `leadislandhint` = 483 · `distmetric` = "surface"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "p488-491 p489-488 p490-489" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.058333396911621094 · `pivot` = -0.1625000238418579 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "p493-492 p494-493 p495-494 p224-160 p124-160" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.02500009536743164 · `pivot` = 0.1625000238418579 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/blast1` — `blast`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1024)]: `group` = "134 450-451" · `negate` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p160-159 · `dstgroup` = p496-492

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polybridge3` — `polybridge`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p430-397 · `dstgroup` = p121-429

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=2149)]: `group` = p121-397-122 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.016666650772094727 · `pivot` = -0.07459235191345215 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "p501-500 p502-501 p111-108" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.03333330154418945 · `pivot` = 0 -0.24125909805297852 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "p18-0 p507-506 p504-503 p504-505 p62-9-188-354-159-496-497-498-499 p449-466" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `pivot` = -0.038333386182785034 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/edit3` — `edit` [display, render]
- inputs: 0 ← `polyextrude11`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p509-508 p511-510 p513-512 p514-513 p516-515 p517-516 p518-517 p519-518 p520-519 p521-520 p522-521 p523-522 p525-524" · `grouptype` = "edges" · `t` = 0 0.15416663885116577 0 · `s` = 1 1 1 · `p` = -0.5 -0.6541666388511658 0 · `leadislandhint` = p525-524 · `distmetric` = "surface"

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `edit3`
- parms: `outputidx` = 0

### Network `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1` (5 nodes, context Sop)


#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = `chs("../../../../../../SC001_CityFronts_010/sopoutput")` · `index` = ƒ`$FF-ch("f1")`

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1/transform3` — `xform` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.13245058059692383 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = -0.5 0.5 0.13245058059692383

#### `/WallBase_010/subnet1/subnet2/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

### Network `/WallBase_011` (31 nodes, context Sop)


#### `/WallBase_011/subnet2` — `subnet` [display, render]

#### `/WallBase_011/blast1` — `blast`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1024)]: `group` = 14-121 · `negate` = "off"

#### `/WallBase_011/blast6` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "33-37 150" · `negate` = "off"

#### `/WallBase_011/color7` — `color`
- inputs: 0 ← `blast6`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_011/blast7` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "33-37 150" · `negate` = "on"

#### `/WallBase_011/blast3` — `blast`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1024)]: `group` = 14-121 · `negate` = "on"

#### `/WallBase_011/blast5` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 102-107 · `negate` = "on"

#### `/WallBase_011/merge1` — `merge`
- inputs: 0 ← `blast7`; 1 ← `blast5`

#### `/WallBase_011/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_011/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 102-107 · `negate` = "off"

#### `/WallBase_011/color6` — `color`
- inputs: 0 ← `blast4`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_011/merge5` — `merge`
- inputs: 0 ← `color7`; 1 ← `color1`; 2 ← `color6`

#### `/WallBase_011/transform2` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 10 · `p` = ƒ`$XMIN` ƒ`$YMIN` 0 · `addattrib` = "on"

#### `/WallBase_011/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_011/FlangeGenerator1` — `AB::FlangeGenerator::2.0`
- nested HDA instance, locked (matches definition)
- parms: `flange_height` = 0.8 · `flange_depth` = 0.7 · `sepparm` =  · `Bevel_Options` = 0 · `setinset` = 0 0

#### `/WallBase_011/transform3` — `xform`
- inputs: 0 ← `FlangeGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 4.531501829624176 1.7414854764938354 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.54 · `p` = 0 0 ƒ`-$ZMIN`

#### `/WallBase_011/copy1` — `copyxform`
- inputs: 0 ← `transform3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = -0.9 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/WallBase_011/color8` — `color`
- inputs: 0 ← `copy1`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_011/merge4` — `merge`
- inputs: 0 ← `color8`; 1 ← `uvunwrap1`

#### `/WallBase_011/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_011/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_011/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_011/transform4` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.1

#### `/WallBase_011/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WallBase_011/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` 1 1 · `scale` = 1

#### `/WallBase_011/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform6`
- parms: `dtldel` = *

#### `/WallBase_011/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_011

#### `/WallBase_011/output3` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_011/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_011/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_011/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_011/subnet2` (34 nodes, context Sop)

- dots: __dot1 ← blast1 0 1

#### `/WallBase_011/subnet2/subnet1` — `subnet`

#### `/WallBase_011/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_011/subnet2/fuse2` — `fuse::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=879)]: `querygroup` = 381-386 · `deldegenpoints` = "on"

#### `/WallBase_011/subnet2/blast1` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = "371-380 387-396" · `negate` = "off"

#### `/WallBase_011/subnet2/blast4` — `blast`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1024)]: `group` = 371-376 · `negate` = "off"

#### `/WallBase_011/subnet2/blast5` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 371-376 · `negate` = "on"

#### `/WallBase_011/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = p432-431-422-401-402-443-449-450-397-398-432 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.02 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "p601-600 p602-601 p603-602 p604-603 p605-604 p606-605 p607-606 p608-607 p609-608 p600-609" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.012580431510698986 -0.003947908297718072 0 · `scale` = 0.962 0.962 0.962 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 156 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -0.5 -0.28333333134651184 0 · `leadislandhint` = 156 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/blast6` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 156 · `grouptype` = "points" · `negate` = "off"

#### `/WallBase_011/subnet2/edit2` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 9-11 · `grouptype` = "points" · `t` = -0.03742941468954086 0 0 · `s` = 1 1 1 · `p` = -0.012570582330226898 -0.1607608050107956 0.11253461241722107 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 3e0:0.283932 · `pathtype` = "quadcut"

#### `/WallBase_011/subnet2/blast7` — `blast`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=1024)]: `group` = "4 6" · `negate` = "off"

#### `/WallBase_011/subnet2/edit3` — `edit`
- inputs: 0 ← `blast6`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "184 195 198 201 214-215 222-223 425-426 599-618" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 0 · `p` = -0.25623413920402527 -0.22067849338054657 0.019401663914322853 · `leadislandhint` = 617 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=160)]: `group` = "p616-606-430-379-234 p155-234"

#### `/WallBase_011/subnet2/edit4` — `edit`
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 606 · `grouptype` = "points" · `t` = -0.00013113394379615784 -0.01822763681411743 0 · `s` = 1 1 1 · `p` = -0.03824443742632866 -0.27259451150894165 0.019401663914322853 · `leadislandhint` = 606 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p610-609-608-607 · `dstgroup` = "p612-611 p604-612 p605-604"

#### `/WallBase_011/subnet2/edit5` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 6-8 · `grouptype` = "points" · `t` = 0 0 -0.002521887421607971 · `s` = 1 1 1 · `p` = -0.029999999329447746 -0.1599999964237213 0.11252188682556152 · `leadislandhint` = 8 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.004 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `splittype` = "elements" · `dist` = 0 · `inset` = 0.004 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/delete1` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_011/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.010214641690254211 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/delete2` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_011/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.005 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/reverse1` — `reverse`
- inputs: 0 ← `polyextrude5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WallBase_011/subnet2/merge1` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `polyextrude6`

#### `/WallBase_011/subnet2/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `polybridge1`

#### `/WallBase_011/subnet2/normal1` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "on"

#### `/WallBase_011/subnet2/edit6` — `edit`
- inputs: 0 ← `normal1`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "154-167 255 258 366 533 622 640 708" · `grouptype` = "points" · `t` = -0.00017815828323364258 0 0 · `s` = 0 1 1 · `p` = 0.44017818570137024 -0.051224857568740845 -0.09999999403953552 · `leadislandhint` = 708 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/blast8` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 276-289 · `negate` = "off"

#### `/WallBase_011/subnet2/blast9` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 276-289 · `negate` = "on"

#### `/WallBase_011/subnet2/merge3` — `merge`
- inputs: 0 ← `blast9`; 1 ← `blast8`

#### `/WallBase_011/subnet2/edit7` — `edit`
- inputs: 0 ← `merge3`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 585 · `grouptype` = "points" · `t` = 0.0008528530597686768 0.0005297809839248657 0 · `s` = 1 1 1 · `p` = 0.017617493867874146 0.23035387694835663 0.005763888359069824 · `leadislandhint` = 585 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `edit7`
- parms: `outputidx` = 0

### Network `/WallBase_011/subnet2/subnet1` (6 nodes, context Sop)


#### `/WallBase_011/subnet2/subnet1/subnet2` — `subnet`

#### `/WallBase_011/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=2149)]: `group` = "p12-220-431-213-195-449-23-312-328-99-157-25-535-534-502 p518-502" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.014422953128814697 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "9-12 20-28 38-42 52-61 71-80 99-103 121-128 137-138 150-162 181-185 193-202 211-216 219-224 231 233-235 280-282 302-312 324-328 340-349 373 376-381 395-397 400-432 444-450 466-469 471-472 475-476 478-481 483-484 486-490 501-507 518-523 534-535 546-559 582-593 609-624" · `grouptype` = "points" · `t` = 9.799003601074219e-5 -0.06554007530212402 0 · `s` = 1 1 1 · `p` = 0.49990200996398926 -0.434459924697876 0 · `leadislandhint` = 624 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = p11-201-202 · `dist` = 0.00021475553512573242 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.08549275994300842 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/edit2` — `edit` [display, render]
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit2.data, edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 627 · `grouptype` = "points" · `t` = 1.0609626770019531e-5 0.02284058928489685 0 · `s` = 1 1 1 · `p` = -0.500018835067749 -0.35617390275001526 0 · `leadislandhint` = 627 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `edit2`
- parms: `outputidx` = 0

### Network `/WallBase_011/subnet2/subnet1/subnet2` (22 nodes, context Sop)


#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/WallBase_011/subnet2/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "142-143 145-156 266 306 309 311 390-398 400-401 425 541-542 560 569" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.3909350037574768 0.025000005960464478 -0.1875 · `leadislandhint` = 569 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p113-280 · `dstgroup` = p97-173

#### `/WallBase_011/subnet2/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=744)]: `splitloc` = 521e1:0.397146 · `pathtype` = "quadcut"

#### `/WallBase_011/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 301 · `grouptype` = "points" · `t` = -0.0065244585275650024 0 0.006340980529785156 · `s` = 1 1 1 · `p` = 0.05641818046569824 0.3975502848625183 -0.0063408613204956055 · `leadislandhint` = 301 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p70-113 · `dstgroup` = p173-174

#### `/WallBase_011/subnet2/subnet1/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = p301-303 · `dist` = 0.016659051179885864 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/edit3` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 585 · `grouptype` = "points" · `t` = 0.0006521493196487427 -0.016659051179885864 -0.0006338203675113618 · `s` = 1 1 1 · `p` = 0.0492415726184845 0.4142093360424042 0.0006339395768009126 · `leadislandhint` = 585 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 252e2:0.275767 · `pathtype` = "quadcut"

#### `/WallBase_011/subnet2/subnet1/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 498e0:0.086514 · `pathtype` = "quadcut"

#### `/WallBase_011/subnet2/subnet1/subnet2/edit4` — `edit`
- inputs: 0 ← `polysplit3`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p620-621 · `grouptype` = "edges" · `t` = 0.0038923360407352448 0 -0.00027130485977977514 · `s` = 1 1 1 · `p` = 0.031266894191503525 0.3975502848625183 0 · `leadislandhint` = p620-621 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 567e0:0.054409 · `pathtype` = "quadcut"

#### `/WallBase_011/subnet2/subnet1/subnet2/edit5` — `edit`
- inputs: 0 ← `polysplit4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p622-623 · `grouptype` = "edges" · `t` = -0.005776086822152138 0 -1.4880642993375659e-5 · `s` = 1 1 1 · `p` = 0.02424643374979496 0.3975502848625183 -0.0002564242167863995 · `leadislandhint` = p622-623 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_011/subnet2/subnet1/subnet2/polybridge3` — `polybridge`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p574-606 · `dstgroup` = p372-371

#### `/WallBase_011/subnet2/subnet1/subnet2/polybridge4` — `polybridge`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p574-340 · `dstgroup` = p293-298

#### `/WallBase_011/subnet2/subnet1/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybridge4`
- parms [defaults: consensus(n=2149)]: `group` = p300-70 · `dist` = 0.005369246006011963 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/edit6` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 295 · `grouptype` = "points" · `t` = -4.9795955419540405e-5 0 4.170835018157959e-5 · `s` = 1 1 1 · `p` = -0.0029549598693847656 0.2308836579322815 0.0054697394371032715 · `leadislandhint` = 295 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=160)]: `group` = "p294-295 p465-464"

#### `/WallBase_011/subnet2/subnet1/subnet2/edit7` — `edit`
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 463 · `grouptype` = "points" · `t` = 0.0313664972782135 -0.0005297809839248657 0.0002745985984802246 · `s` = 1 1 1 · `p` = -0.013749003410339355 0.2308836579322815 0.0054892897605896 · `leadislandhint` = 463 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/polybridge5` — `polybridge` [display, render]
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p323-300 · `dstgroup` = p604-186

#### `/WallBase_011/subnet2/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `polybridge5`
- parms: `outputidx` = 0

### Network `/WallBase_011/subnet2/subnet1/subnet2/subnet1` (35 nodes, context Sop)


#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = `chs("../../../../../SC001_CityFronts_011/sopoutput")` · `index` = ƒ`$FF-ch("f1")`

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.19366157054901123 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = -0.5 0.5 0.19366157054901123

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `fuse1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "2-13 154 359-360" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.4399999976158142 0 -0.41652733087539673 · `leadislandhint` = 360 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "2-13 154 359-360" · `dist` = 0.05994340777397156 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 463-477 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.46996447443962097 0 -0.3330419063568115 · `leadislandhint` = 477 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "448-462 478-494" · `negate` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "p498-497 p499-498 p500-499 p512-500 p501-512 p502-501 p503-502 p504-503 p505-504 p506-505 p507-506 p508-507 p509-508 p510-509 p511-510" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 3.552436828613281e-5 0 0.3330291509628296 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 497-528 · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "p514-513 p515-514 p516-515 p517-516 p518-517 p519-518 p520-519 p521-520 p522-521 p523-522 p524-523 p525-524 p526-525 p527-526 p528-527" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.029999971389770508 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "p530-529 p531-530 p532-531 p533-532 p534-533 p535-534 p536-535 p537-536 p538-537 p539-538 p540-539 p541-540 p542-541 p543-542 p544-543" · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 497-544 · `grouptype` = "points" · `t` = -0.030195921659469604 0 0 · `s` = 1 1 1 · `p` = 0.5149822235107422 0 -0.1665145754814148 · `leadislandhint` = 544 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=160)]: `group` = p159-431-160-161-162-163

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p310-56 · `dstgroup` = p156-311

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = p507-491 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.029804080724716187 -2.5510787963867188e-5 0 · `pivot` = -1.7762184143066406e-5 -0.1665145754814148 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = p540-539 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.04940396547317505 0 -0.00027865171432495117 · `pivot` = -1.773238182067871e-5 0 -0.1665145754814148 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge2` — `polybridge`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p56-25 · `dstgroup` = p542-541

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=744)]: `splitloc` = 467e1:0.683070 · `pathtype` = "quadcut"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge3` — `polybridge`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p144-51 p143-144" · `dstgroup` = p505-544-522

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `polybridge3`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 280 · `grouptype` = "points" · `t` = 0 0 -0.021598517894744873 · `s` = 1 1 1 · `p` = 0.0835924744606018 0.5 -0.06173473596572876 · `leadislandhint` = 280 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = p174-37-143-522-538 · `dist` = 0.0024496912956237793 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = p174-571 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.3609287887811661 0 0 · `pivot` = 0 -0.05122482776641846 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge4` — `polybridge`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p254-188 · `dstgroup` = p253-205

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polybridge4`
- parms [defaults: consensus(n=2149)]: `group` = p573-572 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0.16651058197021484 · `pivot` = 0 0.05122482776641846 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = p575-574 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.12830263376235962 0 0 · `pivot` = 0 -0.05122482776641846 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = p577-576 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.009981513023376465 0 0 · `pivot` = 0 -0.05122482776641846 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = p579-578 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.029794812202453613 0 0 · `pivot` = 0 -0.05122482776641846 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude13`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-2 13-14 35-37 49-51 68-70 93-98 111-115 137-138 141-145 171-176 188-190 205-207 219-220 227 244-247 253-254 278-280 296-305 324-327 340-343 368-375 397-398 445-447 465-468 503-505 520-522 536-538 543-545 567-581" · `grouptype` = "points" · `t` = 0 -0.10244971513748169 0 · `s` = 1 1 1 · `p` = 0.4998040497303009 0.6024497151374817 0 · `leadislandhint` = 581 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge5` — `polybridge`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p71-99 · `dstgroup` = p160-72

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `polybridge5`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 58 · `grouptype` = "points" · `t` = 0.020833313465118408 0 -0.020833373069763184 · `s` = 1 1 1 · `p` = 0.0627591609954834 -0.4999999701976776 -0.020833373069763184 · `leadislandhint` = 58 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge6` — `polybridge`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p58-126 · `dstgroup` = p159-160

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/polybridge7` — `polybridge`
- inputs: 0 ← `polybridge6`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p352-316 · `dstgroup` = p332-353

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/edit7` — `edit` [display, render]
- inputs: 0 ← `polybridge7`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "24-37 142-143 145-151 257 266 399 401 423 507-538 540 542 567-570" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 0 · `p` = 0.375 0.025000005960464478 0.0010727642802521586 · `leadislandhint` = 570 · `distmetric` = "surface"

#### `/WallBase_011/subnet2/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `edit7`
- parms: `outputidx` = 0

### Network `/WallBase_012` (32 nodes, context Sop)


#### `/WallBase_012/subnet2` — `subnet`

#### `/WallBase_012/groupdelete4` — `groupdelete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_012/blast1` — `blast`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1024)]: `group` = "599-608 708 759-762 793 795 797 799 801 803 805" · `negate` = "off"

#### `/WallBase_012/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 748 · `negate` = "off"

#### `/WallBase_012/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "585 598" · `negate` = "off"

#### `/WallBase_012/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=744)]: `splitloc` = 746e0:0.210656 · `pathtype` = "quadcut"

#### `/WallBase_012/edit1` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 705 · `grouptype` = "points" · `t` = 0 0 0.00021605100482702255 · `s` = 1 1 1 · `p` = 0 -0.3333333134651184 0.009428739547729492 · `leadislandhint` = 705 · `distmetric` = "surface"

#### `/WallBase_012/polybridge1` — `polybridge`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p704-705 · `dstgroup` = p702-703

#### `/WallBase_012/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p702-705 · `dstgroup` = p863-861

#### `/WallBase_012/polybridge3` — `polybridge`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p706-702 p682-683 p725-706 p722-725 p723-722 p718-723 p811-718 p708-811 p709-708 p716-709 p712-716 p713-712" · `dstgroup` = p861-859-857-855-854-880-881-882-883-884-885-886

#### `/WallBase_012/blast5` — `blast`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=1024)]: `group` = 660 · `negate` = "on"

#### `/WallBase_012/reverse2` — `reverse`
- inputs: 0 ← `blast5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WallBase_012/normal1` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/WallBase_012/blast4` — `blast`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=1024)]: `group` = 660 · `negate` = "off"

#### `/WallBase_012/blast7` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "285-287 664-666" · `negate` = "on"

#### `/WallBase_012/normal3` — `normal`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/WallBase_012/merge1` — `merge`
- inputs: 0 ← `normal1`; 1 ← `normal3`

#### `/WallBase_012/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_012/blast6` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "285-287 664-666" · `negate` = "off"

#### `/WallBase_012/blast8` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = "444 448" · `negate` = "off"

#### `/WallBase_012/blast9` — `blast`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=1024)]: `group` = 489 · `negate` = "off"

#### `/WallBase_012/color2` — `color`
- inputs: 0 ← `blast9`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_012/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/WallBase_012/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_012/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_012/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = *

#### `/WallBase_012/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_012

#### `/WallBase_012/output3` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_012/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_012/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_012/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

#### `/WallBase_012/reverse1` — `reverse`
- parms: `group` = 660 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/WallBase_012/subnet2` (2 nodes, context Sop)


#### `/WallBase_012/subnet2/subnet1` — `subnet` [display, render]
- extra files (locked/stashed data?): subnet1.data

#### `/WallBase_012/subnet2/output0` — `output`
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/WallBase_012/subnet2/subnet1` (4 nodes, context Sop)


#### `/WallBase_012/subnet2/subnet1/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = `chs("../../../SC001_CityFronts_012/sopoutput")` · `index` = ƒ`$FF-ch("f1")`

#### `/WallBase_012/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WallBase_012/subnet2/subnet1/transform2` — `xform` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.045566678047180176 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0.5 0.5 0.045566678047180176

#### `/WallBase_012/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/WallBase_013` (15 nodes, context Sop)


#### `/WallBase_013/subnet2` — `subnet`

#### `/WallBase_013/groupdelete4` — `groupdelete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_013/blast1` — `blast`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1024)]: `group` = "66 143-146 149 237-238 291 299" · `negate` = "off"

#### `/WallBase_013/color1` — `color`
- inputs: 0 ← `blast1`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_013/blast2` — `blast`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1024)]: `group` = "66 143-146 149 237-238 291 299" · `negate` = "on"

#### `/WallBase_013/color6` — `color`
- inputs: 0 ← `blast2`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallBase_013/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color6`

#### `/WallBase_013/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallBase_013/normal2` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_013/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = *

#### `/WallBase_013/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CP_WallBase_013

#### `/WallBase_013/output3` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/WallBase_013/output1` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 1

#### `/WallBase_013/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WallBase_013/output2` — `output`
- inputs: 0 ← `bound1`
- parms: `outputidx` = 2

### Network `/WallBase_013/subnet2` (2 nodes, context Sop)


#### `/WallBase_013/subnet2/subnet1` — `subnet` [display, render]
- extra files (locked/stashed data?): subnet1.data

#### `/WallBase_013/subnet2/output0` — `output`
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/WallBase_013/subnet2/subnet1` (4 nodes, context Sop)


#### `/WallBase_013/subnet2/subnet1/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = `chs("../../../SC001_CityFronts_013/sopoutput")` · `index` = ƒ`$FF-ch("f1")`

#### `/WallBase_013/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WallBase_013/subnet2/subnet1/transform3` — `xform` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.13854598999023438 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0.5 0.5 0.13854598999023438

#### `/WallBase_013/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

### Network `/WallBase_014` (30 nodes, context Sop)

- dots: __dot1 ← polyextrude6 0 1

#### `/WallBase_014/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_014/knife2` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)-1` 0 0 · `dir` = 1 0 0

#### `/WallBase_014/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)+1` 0 0 · `dir` = 1 0 0

#### `/WallBase_014/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)-1` 0 · `dir` = 0 1 0

#### `/WallBase_014/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/WallBase_014/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `ignoregroup` = 1 · `offset` = 1 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_014/edgeExapand` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on"

#### `/WallBase_014/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edgeExapand`
- parms [defaults: consensus(n=2149)]: `group` = edgeExapand · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/WallBase_014/delete6` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_014/knife6` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallBase_014/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallBase_014/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)` 0 · `dir` = 0 1 0

#### `/WallBase_014/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife8/originy")` 0 · `dir` = 0 1 0

#### `/WallBase_014/merge6` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `knife9`

#### `/WallBase_014/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.3 · `inset` = 0.3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_014/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_014/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_014/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WallBase_014/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_014/WallMod_01_Walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_014/delete2` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_014/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_014/WallMod_01_Glass` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_014/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `WallMod_01_Glass`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_014/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 0.1427335888147354 0.14290805160999298 0 · `s` = 0.726 0.726 0.726

#### `/WallBase_014/merge1` — `merge`
- inputs: 0 ← `WallMod_01_Walls`; 1 ← `uvtransform1`

#### `/WallBase_014/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_014/WallMod_01` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_014/name2` — `name`
- inputs: 0 ← `WallMod_01`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = WallMod_01* · `group1` = WallMod_01 · `name1` = WallMod_01

#### `/WallBase_014/output0` — `output` [display, render]
- inputs: 0 ← `name2`
- parms: `outputidx` = 0

### Network `/WallBase_015` (31 nodes, context Sop)

- dots: __dot1 ← polyextrude6 0 1

#### `/WallBase_015/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallBase_015/knife2` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)-1` 0 0 · `dir` = 1 0 0

#### `/WallBase_015/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)+1` 0 0 · `dir` = 1 0 0

#### `/WallBase_015/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)-1` 0 · `dir` = 0 1 0

#### `/WallBase_015/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/WallBase_015/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `ignoregroup` = 1 · `offset` = 4.033176156304698 · `filletshape` = "round" · `divisions` = 12

#### `/WallBase_015/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `rad` = 4 4 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/WallBase_015/edgeExapand` — `groupcreate`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on"

#### `/WallBase_015/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edgeExapand`
- parms [defaults: consensus(n=2149)]: `group` = edgeExapand · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/WallBase_015/delete6` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_015/knife6` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallBase_015/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallBase_015/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)` 0 · `dir` = 0 1 0

#### `/WallBase_015/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife8/originy")` 0 · `dir` = 0 1 0

#### `/WallBase_015/merge6` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `knife9`

#### `/WallBase_015/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.3 · `inset` = 0.3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallBase_015/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallBase_015/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallBase_015/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WallBase_015/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_015/WallMod_01_Walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_015/delete2` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallBase_015/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallBase_015/WallMod_01_Glass` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_015/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `WallMod_01_Glass`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallBase_015/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 0.1427335888147354 0.14290805160999298 0 · `s` = 0.726 0.726 0.726

#### `/WallBase_015/merge1` — `merge`
- inputs: 0 ← `WallMod_01_Walls`; 1 ← `uvtransform1`

#### `/WallBase_015/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallBase_015/WallMod_01` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallBase_015/name2` — `name`
- inputs: 0 ← `WallMod_01`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = WallMod_01* · `group1` = WallMod_01 · `name1` = WallMod_01

#### `/WallBase_015/output0` — `output` [display, render]
- inputs: 0 ← `name2`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/WallBase_002/attribwrangle1` · `snippet` (attribwrangle)
```c
u@st = (vector2) v@uv;
```

### `/WallBase_002/attribwrangle2` · `snippet` (attribwrangle)
```c
s@path = s@name;
```
