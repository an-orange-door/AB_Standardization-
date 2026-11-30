# PipeCreator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.PipeCreator.2.0.hda`
- extracted: `C:/abtmp/mx/PipeCreator_2.0/AB_8_8Sop_1PipeCreator_8_82.0`
- operator: `AB::PipeCreator::2.0` label "AB Pipe Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 139
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `UVLayoutON` "Uv Layout On" toggle · default `0`
- `PackGeo` "Pack Geo" toggle · default `0`
- `PipeRadius` "Pipe Radius" float · default `0.05` · range `0 1`
- `CornerBevel` "Corner Bevel" float · default `0.1` · range `0! 1`
- `divisions` "Corner Divisions" integer · default `6` · range `1! 20`
- `FlangeThickness` "Flange Thickness" float · default `0.01` · range `-1 1`
- `FlangeHeight` "Flange Height" float · default `0.01` · range `0.001 1`
- `Flange_Color` "Flange Color" ramp_rgb · default `2` · range `1! 10`
- `Pipe_Color` "Pipe Color" ramp_rgb · default `2` · range `1! 10`

## Node type census

`merge` 9, `attribdelete` 9, `null` 8, `attribwrangle` 8, `object_merge` 7, `switch` 6, `block_begin` 6, `delete` 6, `output` 5, `xform` 4, `attribcreate::2.0` 4, `circle` 3, `polybevel::3.0` 3, `block_end` 3, `groupcreate` 3, `grouprange` 3, `groupdelete` 3, `skin` 3, `carve` 3, `principledshader::2.0` 3, `copytopoints::2.0` 2, `subnet` 2, `convert` 2, `normal` 2, `aanoise` 2, `curve` 1, `sweep::2.0` 1, `reverse` 1, `color` 1, `uvunwrap` 1, `fuse::2.0` 1, `polyframe` 1, `divide` 1, `attribpromote` 1, `pack` 1, `uvlayout::3.0` 1, `material` 1, `matnet` 1, `materialbuilder` 1, `global` 1, `collect` 1, `surfaceexports` 1, `displaceexports` 1, `properties` 1, `layermix` 1, `colormix` 1, `edgefalloff` 1, `luminance` 1, `pow` 1, `subtract` 1, `curvature` 1, `AB::HardwareMaker::2.0` 1, `connectivity` 1, `resample` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (81 nodes, context Sop)

- dots: __dot1 ← object_merge3 0 1; __dot2 ← PipeFlangesIn 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`

#### `/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 -1.91069e-15,-4.37114e-08,-1 1,-1.31134e-07,-2 2,-1.74846e-07,-2 2,-1.31134e-07,-1 3,-1.74846e-07,-1 " · `close` = "off"

#### `/IN` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch_check_input` — `switch`
- inputs: 0 ← `curve1`; 1 ← `IN`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`fit01(npoints("../IN"), 0,1)`

#### `/CURVES_IN` — `null`
- inputs: 0 ← `switch_check_input`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../PipeRadius")` · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CURVES_IN

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../CornerBevel")` · `filletshape` = "round" · `divisions` = ƒ`ch("../divisions")`

#### `/color1` — `color`
- inputs: 0 ← `polybevel1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/group1` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/sweep1` — `sweep::2.0`
- inputs: 0 ← `group1`; 1 ← `reverse1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `uvseams_folder` = 1 · `attributes_folder` = 1

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CURVE_FOR_FLANGE

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `foreach_begin1`
- parms: `ptdel` = uv

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `(__dot1)`; 1 ← `attribdelete4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/delete3` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = CopyCurves · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = ""

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Flange

#### `/FlangeOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.1 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = CopyCurves · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = DeletePoints · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = DeletePoints · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/resample1` — `resample`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 10

#### `/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `resample1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/merge2` — `merge`
- inputs: 0 ← `FlangeOut`; 1 ← `copytopoints3`

#### `/switch2` — `switch`
- inputs: 0 ← `FlangeOut`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `switch2`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/PipesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PipesOut

#### `/PipesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PipesOut1

#### `/merge1` — `merge`
- inputs: 0 ← `PipesIn`; 1 ← `PipesIn1`

#### `/CreateFlange` — `subnet`

#### `/FLANGE_OUT` — `null`
- inputs: 0 ← `CreateFlange`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FLANGE_OUT

#### `/ProcessCurveForFlange` — `subnet`

#### `/CURVE_FOR_FLANGE` — `null`
- inputs: 0 ← `ProcessCurveForFlange`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/divide1` — `divide`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=182)]: `group` = endcaps · `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `ptdel` = Cd

#### `/normal2` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/delete8` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = @name=Flange · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `ptdel` = tangentu · `vtxdel` = Cd

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribdelete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Flange_Color` = ƒ`ch("../Flange_Color")` · `Flange_Color1pos` = ƒ`ch("../Flange_Color1pos")` · `Flange_Color1c` = ƒ`ch("../Flange_Color1cr")` ƒ`ch("../Flange_Color1cg")` ƒ`ch("../Flange_Color1cb")` · `Flange_Color1interp` = ƒ`ch("../Flange_Color1interp")` · `Flange_Color2pos` = ƒ`ch("../Flange_Color2pos")` · `Flange_Color2c` = ƒ`ch("../Flange_Color2cr")` ƒ`ch("../Flange_Color2cg")` ƒ`ch("../Flange_Color2cb")` · `Flange_Color2interp` = ƒ`ch("../Flange_Color2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Flange_Color`

#### `/normal3` — `normal`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = id

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/pack1` — `pack`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/switch1` — `switch`
- inputs: 0 ← `attribpromote1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PackGeo")`

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/switch3` — `switch`
- inputs: 0 ← `switch1`; 1 ← `attribdelete6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutON")`

#### `/material1` — `material`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/Metal_GalvanizedRusty_01

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = relative/path/to/shader/inside/Unreal/project

#### `/unity_material` — `attribcreate::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unity_material · `type1` = "index" · `string1` = relative/path/to/.mat/within/your/unity/project/including/the/.mat/extension

#### `/switch4` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`; 2 ← `unity_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Pipe

#### `/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribcreate2`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `foreach_end2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Pipe_Color` = ƒ`ch("../Pipe_Color")` · `Pipe_Color1pos` = ƒ`ch("../Pipe_Color1pos")` · `Pipe_Color1c` = ƒ`ch("../Pipe_Color1cr")` ƒ`ch("../Pipe_Color1cg")` ƒ`ch("../Pipe_Color1cb")` · `Pipe_Color1interp` = ƒ`ch("../Pipe_Color1interp")` · `Pipe_Color2pos` = ƒ`ch("../Pipe_Color2pos")` · `Pipe_Color2c` = ƒ`ch("../Pipe_Color2cr")` ƒ`ch("../Pipe_Color2cg")` ƒ`ch("../Pipe_Color2cb")` · `Pipe_Color2interp` = ƒ`ch("../Pipe_Color2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Pipe_Color`

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `attribwrangle4`
- parms: `ptdel` = id

#### `/mats` — `matnet`

#### `/PipeFlangesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PipeFlangesOut

#### `/delete5` — `delete`
- inputs: 0 ← `PipeFlangesIn`
- parms [defaults: consensus(n=3347)]: `group` = @name=Flange · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `delete5`

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/foreach_begin3_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`; 1 ← `foreach_begin3_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/attribdelete7` — `attribdelete`
- inputs: 0 ← `foreach_end3`
- parms: `ptdel` = tangentu · `vtxdel` = Cd

#### `/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `attribdelete7`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Hardware_Color1pos` = 0 · `Hardware_Color1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Hardware_Color1interp` = "linear" · `Hardware_Color2pos` = 1 · `Hardware_Color2c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Hardware_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Hardware_Color`

#### `/attribdelete10` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `ptdel` = id

#### `/attribdelete9` — `attribdelete`
- inputs: 0 ← `attribwrangle5`
- parms: `ptdel` = id · `primdel` = class

#### `/merge4` — `merge`
- inputs: 0 ← `attribdelete10`; 1 ← `attribdelete9`

#### `/PipesOut` — `null`
- inputs: 0 ← `attribdelete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PipesOut1` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PipeFlangesOut` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFlange` (28 nodes, context Sop)


#### `/CreateFlange/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../PipeRadius")+.02` · `order` = 2 · `divs` = ƒ`ch("../../circle1/divs")` · `arc` = "closed" · `angle` = 0 360

#### `/CreateFlange/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../PipeRadius")` · `order` = 2 · `divs` = ƒ`ch("../../circle1/divs")` · `arc` = "closed" · `angle` = 0 360

#### `/CreateFlange/transform4` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../FlangeThickness")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFlange/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../FlangeThickness")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFlange/merge1` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform1`

#### `/CreateFlange/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateFlange/transform2` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../FlangeThickness")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFlange/merge3` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/CreateFlange/skin2` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateFlange/transform3` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../FlangeThickness")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFlange/merge2` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/CreateFlange/skin3` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateFlange/merge4` — `merge`
- inputs: 0 ← `skin1`; 1 ← `skin2`; 2 ← `skin3`

#### `/CreateFlange/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFlange/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateFlange/EdgeBev` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateFlange/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 4

#### `/CreateFlange/switch_AddFlangeBevels` — `switch`
- inputs: 0 ← `EdgeBev`; 1 ← `polybevel4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateFlange/groupdelete3` — `groupdelete`
- inputs: 0 ← `switch_AddFlangeBevels`
- parms [defaults: consensus(n=1061)]: `group1` = "edgefilletpolys extrudeBack1 extrudeFront1 pointfilletpolys EdgeBev extrudeBackSeam"

#### `/CreateFlange/carve1` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFlange/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `carve1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFlange/carve2` — `carve`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFlange/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `carve2`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFlange/merge5` — `merge`
- inputs: 0 ← `attribwrangle1`; 1 ← `attribwrangle2`

#### `/CreateFlange/CopyCurves` — `groupcreate`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFlange/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFlange/merge6` — `merge`
- inputs: 0 ← `CopyCurves`; 1 ← `uvunwrap2`

#### `/CreateFlange/output0` — `output` [display, render]
- inputs: 0 ← `merge6`
- parms: `outputidx` = 0

### Network `/ProcessCurveForFlange` (9 nodes, context Sop)


#### `/ProcessCurveForFlange/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CURVES_IN

#### `/ProcessCurveForFlange/grouprange2` — `grouprange`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/ProcessCurveForFlange/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../CornerBevel")` · `filletshape` = "chamfer" · `divisions` = 1 · `useptfilletedges` = "on"

#### `/ProcessCurveForFlange/convert1` — `convert`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ProcessCurveForFlange/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessCurveForFlange/grouprange3` — `grouprange`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=378)]: `groupname1` = DeleteEdges · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/ProcessCurveForFlange/delete4` — `delete`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=3347)]: `group` = DeleteEdges · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessCurveForFlange/polyframe3` — `polyframe`
- inputs: 0 ← `delete4`

#### `/ProcessCurveForFlange/output0` — `output` [display, render]
- inputs: 0 ← `polyframe3`
- parms: `outputidx` = 0

### Network `/mats` (2 nodes, context Vop)


#### `/mats/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/mats/principledshader1` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/mats/Metal_GalvanizedRusty_01` (18 nodes, context Vop)


#### `/mats/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.4 · `metallic` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.5 0.5 0.5 · `amp` = 2 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/colormix2` — `colormix`
- inputs: 2 ← `aanoise4`
- parms [defaults: consensus(n=42)]: `primary` = 0.13300000131130219 0.09063949435949326 0.04827899858355522 · `secondary` = 0.0820000022649765 0.05461199954152107 0.02722400240600109

#### `/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix2`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/curvature1` — `curvature`
- inputs: 0 ← `global1` (out 3); 1 ← `global1` (out 8)
- parms: `mode` = 0 · `space` = 1 · `smooth` = "on" · `tolerance` = 1e-5 · `convexscale` = 0 · `convexbias` = 0 · `concavescale` = 1 · `concavebias` = 0.1 · `biasmap` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/pow2` — `pow`
- inputs: 0 ← `curvature1`
- parms [defaults: consensus(n=46)]: `exp` = 1.25

#### `/mats/Metal_GalvanizedRusty_01/subtract1` — `subtract`
- inputs: 0 ← `pow2`; 1 ← `aanoise1`

#### `/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `subtract1`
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

#### `/mats/Metal_GalvanizedRusty_01/edgefalloff1` — `edgefalloff`
- inputs: 0 ← `global1` (out 5); 1 ← `global1` (out 8)
- parms [defaults: consensus(n=4)]: `basecolor` = 1 1 1 · `falloff` = 2

#### `/mats/Metal_GalvanizedRusty_01/luminance3` — `luminance`
- inputs: 0 ← `edgefalloff1`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Flange_Color', r));
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Pipe_Color', r));
```

### `/attribwrangle6` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Hardware_Color', r));
```
