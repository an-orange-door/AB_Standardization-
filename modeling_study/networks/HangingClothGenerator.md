# HangingClothGenerator 1.5 — network description

- source: `U:/Git/AssetBashTools/Sops/SetDressing/AB.HangingClothGenerator.1.5.hda`
- extracted: `C:/abtmp/mx/HangingClothGenerator_1.5/AB_8_8Sop_1HangingClothGenerator_8_81.5`
- operator: `AB::HangingClothGenerator::1.5` label "AB Hanging Cloth Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 103
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `resimulate` "Reset Simulation" button · default `0`
- `objpath1` "Object 1" oppath · default ``
- `newparameter` "Label" vector size 3 · default `0 0 0` · range `-1 1`
- **[group] Cloth Options** (`folder0`)
  - `dist` "Rope Length" float · default `10` · range `0 10`
  - `points` "Rope Points" integer · default `12` · range `0! 50`
  - `CL_clothLength` "Cloth Length" float · default `4` · range `0 10`
  - `segs` "Cloth Pieces" integer · default `4` · range `1! 50`
  - `freq` "Edge Noise Frequency" float size 3 · default `1 1 1` · range `0 10`
  - `amp` "Edge Noise Amp" float · default `14.9` · range `-1 1`
  - `rough` "Edge Noise Roughness" float · default `0.056` · range `0 1`
  - `cuspangle` "Normal Angle" float · default `180` · range `0! 180!`
  - `frame` "Frame" float · default `[ $F hscript-expr ]` · range `0 10`
- **[group] Sim Options** (`folder0_1`)
  - `dragnormal` "Rope Normal Drag" float · default `10` · range `0! 10`
  - `stretchstiffness` "Rope Stretch" float · default `100` · range `0 10`
  - `bendstiffness` "Rope Bend" float · default `100` · range `0 10`
  - `substeps` "Rope Substeps" integer · default `1` · range `1 10`
  - `niter` "Rope Constraints" integer · default `100` · range `0 200`
  - `collisionsiter` "Rope Collision Passes" integer · default `10` · range `0 10`
  - `dragnormal2` "Cloth Normal Drag" float · default `10` · range `0! 10`
  - `stretchstiffness2` "Cloth Stretch" float · default `0.5` · range `0 10`
  - `bendstiffness2` "Cloth Bend" float · default `0.5` · range `0 10`
  - `substeps2` "Cloth Substeps" integer · default `5` · range `1 10`
  - `niter2` "Cloth Constraints" integer · default `200` · range `0 200`
  - `collisionsiter2` "Cloth Collision Passes" integer · default `20` · range `0 10`
  - `gravity` "Gravity" vector size 3 · default `0 -9.80665 0` · range `-1 1`
  - `static_threshold` "Static Threshold" float · default `10` · range `0 10`

## Node type census

`parameter` 12, `null` 6, `object_merge` 4, `vectofloat` 4, `mulconst` 4, `xform` 4, `subnet` 3, `merge` 3, `output` 3, `resample` 3, `grouprange` 3, `principledshader::2.0` 2, `delete` 2, `uvflatten::3.0` 2, `attribdelete` 2, `carve` 2, `vellumconstraints` 2, `vellumsolver` 2, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `aanoise` 2, `add` 2, `floattovec` 2, `convert` 2, `groupcreate` 2, `switch` 2, `matnet` 1, `timeshift` 1, `remesh::2.0` 1, `uvlayout::3.0` 1, `groupdelete` 1, `connectivity` 1, `partition` 1, `fuse::2.0` 1, `uvunwrap` 1, `normal` 1, `attribcopy` 1, `material` 1, `name` 1, `pack` 1, `line` 1, `texture` 1, `primitive` 1, `block_end` 1, `block_begin` 1, `skin` 1, `polywire` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/sim_geo` — `subnet` [display, render]

#### `/SIM_OUT` — `null`
- inputs: 0 ← `sim_geo`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_final_geo` — `subnet`

#### `/output0` — `output`
- inputs: 0 ← `process_final_geo`
- parms: `outputidx` = 0

#### `/prep_geometry` — `subnet`

### Network `/sim_geo` (30 nodes, context Sop)


#### `/sim_geo/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../prep_geometry/OUT_TO_VELLUM

#### `/sim_geo/vellumhair1` — `vellumconstraints`
- inputs: 0 ← `object_merge1`
- parms: `constrainttype` = "hair" · `linear` = "off" · `grouptype` = "prims" · `sepparm` =  · `domass` = "calcvarying" · `density` = 0.001 · `scaledensitymode` = "none" · `thickness` = 0.059999999999999998 · `scalethicknessmode` = "none" · `sepparm2` =  · `targetgrouptype` = "prims" · `dragnormal` = ƒ`ch("../../dragnormal")` · `pingroup` = pinPts1 · `pintype` = "hard" · `slidingscalemode` = "none" · `stretchstiffness` = ƒ`ch("../../stretchstiffness")` · `stretchdampingratio` = 0.01 · `stretchvelblendscalemode` = "none" · `dostretchgrp` = "on" · `bendstiffness` = ƒ`ch("../../bendstiffness")` · `bendstiffnessexp` = "-3" · `benddampingratio` = 0.050000000000000003 · `dobendgrp` = "on"

#### `/sim_geo/vellumsolver1` — `vellumsolver`
- inputs: 0 ← `vellumhair1`; 1 ← `vellumhair1` (out 1)
- parms: `substeps` = ƒ`ch("../../substeps")` · `niter` = ƒ`ch("../../niter")` · `collisionsiter` = ƒ`ch("../../collisionsiter")` · `sepparm` =  · `targetmethod` = "first" · `ignorepiece` = "off" · `showguide` = "on" · `guide_showthickness` = "off" · `guide_thicknesscolor` = 0 0.90000000000000002 0 · `guide_showthicknessextrude` = "off" · `guide_showfailedself` = "off" · `guide_failedself` = 0.90000000000000002 0 0 · `guide_showfailedexternal` = "off" · `guide_failedexternal` = 0.90000000000000002 0.45000000000000001 0 · `guide_showwelds` = "off" · `guide_weldcolor` = 0 0.90000000000000002 0.45000000000000001 · `guide_colvisscale` = 1 · `guide_usegroup` = "off" · `guide_constraintgroup` = "" · `guide_showpin` = "off" · `guide_pincolor` = 0.25 0 0.5 · `guide_showstitch` = "off" · `guide_stitchcolor` = 0.90000000000000002 0.90000000000000002 0 · `guide_showattach` = "off" · `guide_attachcolor` = 0 0.45000000000000001 0.90000000000000002 · `guide_constraintvisradius` = 0.01 · `vis_mode` = "none" · `vis_displaygeo` = "on" · `vis_maxstretchstress` = 0.01 · `vis_maxbendstress` = 0.001 · `vis_maxstretchdistance` = 0.01 · `vis_maxstretchratio` = 0.10000000000000001 · `vis_maxbendangle` = 5 · `vis_maxstretchplasticflow` = 1 · `vis_maxbendplasticflow` = 10 · `vis_maxvolumestress` = 0.01 · `vis_maxvolumedistance` = 0.0001 · `vis_maxvolumeratio` = 0.10000000000000001

#### `/sim_geo/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../prep_geometry/OUT_TO_CLOTH

#### `/sim_geo/transform4` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/sim_geo/foreach_begin1` — `block_begin`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/sim_geo/resample3` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 6

#### `/sim_geo/convert1` — `convert`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/sim_geo/transform2` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../transform1/tz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/sim_geo/attribvop3` — `attribvop`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = ƒ`ch("../../amp")` · `rough` = ƒ`ch("../../rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `amp`, `rough`, `maxoctave`, `noisetype`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/sim_geo/null1` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_geo/transform1` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../CL_clothLength")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/sim_geo/attribvop4` — `attribvop`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../freq1")` ƒ`ch("../../freq2")` ƒ`ch("../../freq3")` · `amp` = ƒ`ch("../../amp")` · `rough` = ƒ`ch("../../rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `amp`, `rough`, `maxoctave`, `noisetype`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/sim_geo/merge1` — `merge`
- inputs: 0 ← `attribvop3`; 1 ← `null1`; 2 ← `attribvop4`

#### `/sim_geo/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/sim_geo/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 31 · `orderu` = 4

#### `/sim_geo/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/sim_geo/foreach_end1` — `block_end`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/sim_geo/transform3` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.17051947116851807 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/sim_geo/polywire1` — `polywire`
- inputs: 0 ← `vellumsolver1`
- parms [defaults: consensus(n=68)]: `radius` = 0.029999999999999999 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/sim_geo/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ƒ`chsop("../../objpath1")`

#### `/sim_geo/switch1` — `switch`
- inputs: 0 ← `polywire1`; 1 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch2/input")`

#### `/sim_geo/vellumcloth1` — `vellumconstraints`
- inputs: 0 ← `transform3`; 2 ← `switch1`
- parms: `constrainttype` = "cloth" · `linear` = "off" · `grouptype` = "prims" · `sepparm` =  · `domass` = "calcvarying" · `scaledensitymode` = "none" · `dothickness` = "calcuniform" · `scalethicknessmode` = "none" · `sepparm2` =  · `targetgrouptype` = "prims" · `dragnormal` = ƒ`ch("../../dragnormal2")` · `pintype` = "hard" · `slidingscalemode` = "none" · `stretchstiffness` = ƒ`ch("../../stretchstiffness2")` · `docompress` = "on" · `stretchvelblendscalemode` = "none" · `dostretchgrp` = "on" · `bendstiffness` = ƒ`ch("../../bendstiffness2")` · `bendstiffnessexp` = "-4" · `dobendgrp` = "on"

#### `/sim_geo/vellumsolver2` — `vellumsolver`
- inputs: 0 ← `vellumcloth1`; 1 ← `vellumcloth1` (out 1); 2 ← `vellumcloth1` (out 2)
- parms: `resimulate` = ƒ`ch("../../resimulate")` · `substeps` = ƒ`ch("../../substeps2")` · `niter` = ƒ`ch("../../niter2")` · `collisionsiter` = ƒ`ch("../../collisionsiter2")` · `gravity` = ƒ`ch("../../gravityx")` ƒ`ch("../../gravityy")` ƒ`ch("../../gravityz")` · `wind` = 0 0 KEYFRAMED(2 seg) bezier(); bezier() · `static_threshold` = ƒ`ch("../../static_threshold")` · `sepparm` =  · `targetmethod` = "first" · `ignorepiece` = "off" · `showguide` = "on" · `guide_showthickness` = "off" · `guide_thicknesscolor` = 0 0.90000000000000002 0 · `guide_showthicknessextrude` = "off" · `guide_showfailedself` = "off" · `guide_failedself` = 0.90000000000000002 0 0 · `guide_showfailedexternal` = "off" · `guide_failedexternal` = 0.90000000000000002 0.45000000000000001 0 · `guide_showwelds` = "off" · `guide_weldcolor` = 0 0.90000000000000002 0.45000000000000001 · `guide_colvisscale` = 1 · `guide_usegroup` = "off" · `guide_constraintgroup` = "" · `guide_showpin` = "off" · `guide_pincolor` = 0.25 0 0.5 · `guide_showstitch` = "off" · `guide_stitchcolor` = 0.90000000000000002 0.90000000000000002 0 · `guide_showattach` = "off" · `guide_attachcolor` = 0 0.45000000000000001 0.90000000000000002 · `guide_constraintvisradius` = 0.01 · `vis_mode` = "none" · `vis_displaygeo` = "on" · `vis_maxstretchstress` = 0.01 · `vis_maxbendstress` = 0.001 · `vis_maxstretchdistance` = 0.01 · `vis_maxstretchratio` = 0.10000000000000001 · `vis_maxbendangle` = 5 · `vis_maxstretchplasticflow` = 1 · `vis_maxbendplasticflow` = 10 · `vis_maxvolumestress` = 0.01 · `vis_maxvolumedistance` = 0.0001 · `vis_maxvolumeratio` = 0.10000000000000001

#### `/sim_geo/rope` — `groupcreate`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/sim_geo/null2` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_geo/switch2` — `switch`
- inputs: 0 ← `rope`; 1 ← `null2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/sim_geo/cloth` — `groupcreate`
- inputs: 0 ← `vellumsolver2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/sim_geo/merge2` — `merge`
- inputs: 0 ← `switch2`; 1 ← `cloth`

#### `/sim_geo/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/sim_geo/attribvop3` (15 nodes, context Vop)


#### `/sim_geo/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/sim_geo/attribvop3/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop3/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = subnet · `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop3/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop3/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.056000000000000001 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop3/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop3/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop3/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.056000000000000001

#### `/sim_geo/attribvop3/vectofloat2` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/sim_geo/attribvop3/mulconst1` — `mulconst`
- inputs: 0 ← `vectofloat2`
- parms [defaults: consensus(n=7)]: `signature` = default · `mulconst` = 0

#### `/sim_geo/attribvop3/mulconst2` — `mulconst`
- inputs: 0 ← `vectofloat2`
- parms [defaults: consensus(n=7)]: `signature` = default · `mulconst` = 0

#### `/sim_geo/attribvop3/floattovec1` — `floattovec`
- inputs: 0 ← `mulconst1`; 1 ← `mulconst2`; 2 ← `vectofloat2` (out 2)

#### `/sim_geo/attribvop3/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/sim_geo/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

#### `/sim_geo/attribvop3/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

### Network `/sim_geo/attribvop4` (15 nodes, context Vop)


#### `/sim_geo/attribvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/sim_geo/attribvop4/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop4/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = subnet · `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop4/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop4/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.056000000000000001 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop4/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop4/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/sim_geo/attribvop4/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.056000000000000001

#### `/sim_geo/attribvop4/vectofloat2` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/sim_geo/attribvop4/mulconst1` — `mulconst`
- inputs: 0 ← `vectofloat2`
- parms [defaults: consensus(n=7)]: `signature` = default · `mulconst` = 0

#### `/sim_geo/attribvop4/mulconst2` — `mulconst`
- inputs: 0 ← `vectofloat2`
- parms [defaults: consensus(n=7)]: `signature` = default · `mulconst` = 0

#### `/sim_geo/attribvop4/floattovec1` — `floattovec`
- inputs: 0 ← `mulconst1`; 1 ← `mulconst2`; 2 ← `vectofloat2` (out 2)

#### `/sim_geo/attribvop4/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/sim_geo/attribvop4/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

#### `/sim_geo/attribvop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

### Network `/process_final_geo` (22 nodes, context Sop)


#### `/process_final_geo/mats` — `matnet`

#### `/process_final_geo/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SIM_OUT

#### `/process_final_geo/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge2`
- parms: `ptdel` = "* ^P" · `vtxdel` = * · `primdel` = * · `dtldel` = *

#### `/process_final_geo/delete2` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = rope · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_final_geo/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/process_final_geo/delete1` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = rope · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/process_final_geo/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/process_final_geo/remesh1` — `remesh::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hardenuvseams` = "off" · `uvattriv` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.10000000000000001 · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "adaptive" · `targetsize` = 0.20000000000000001 · `usemaxsize` = "on" · `maxsize` = 0.5 · `useminsize` = "on" · `minsize` = 0.10000000000000001 · `density` = 2 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/process_final_geo/fuse1` — `fuse::2.0`
- inputs: 0 ← `remesh1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_final_geo/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=108)]: `connecttype` = "point" · `createvarmap` = "on" · `varname` = $CLASS

#### `/process_final_geo/partition1` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = cloth$CLASS

#### `/process_final_geo/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/process_final_geo/merge3` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvflatten1`

#### `/process_final_geo/timeshift1` — `timeshift`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`ch("../../frame")` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND`

#### `/process_final_geo/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `timeshift1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/process_final_geo/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../cuspangle")` · `origifzero` = "on"

#### `/process_final_geo/attribdelete2` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = class · `dtldel` = *

#### `/process_final_geo/material1` — `material`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = cloth* · `shop_materialpath1` = ../mats/CL_cloth · `group2` = rope · `shop_materialpath2` = ../mats/CL_rope

#### `/process_final_geo/attribcopy1` — `attribcopy`
- inputs: 0 ← `material1`; 1 ← `material1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/process_final_geo/name1` — `name`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = cloth0 · `name1` = cloth0

#### `/process_final_geo/pack1` — `pack`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = *

#### `/process_final_geo/output0` — `output` [display, render]
- inputs: 0 ← `pack1`
- parms: `outputidx` = 0

### Network `/process_final_geo/mats` (2 nodes, context Vop)


#### `/process_final_geo/mats/CL_cloth` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/process_final_geo/mats/CL_rope` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/prep_geometry` (13 nodes, context Sop)


#### `/prep_geometry/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../dist")` · `points` = ƒ`ch("../../points")` · `order` = 4

#### `/prep_geometry/uvtexture1` — `texture`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/prep_geometry/resample1` — `resample`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/prep_geometry/pinPts1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/prep_geometry/OUT_TO_VELLUM` — `null`
- inputs: 0 ← `pinPts1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/prep_geometry/carve1` — `carve`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.050000000000000003 · `secondu` = "on" · `domainu2` = 0.94999999999999996 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/prep_geometry/resample2` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../segs")`

#### `/prep_geometry/noisePts1` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/prep_geometry/OUT_TO_VELLUM1` — `null`
- inputs: 0 ← `noisePts1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/prep_geometry/carve2` — `carve`
- inputs: 0 ← `noisePts1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/prep_geometry/primitive1` — `primitive`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=73)]: `s` = 0.79000000000000004 0.79000000000000004 0.79000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/prep_geometry/groupraPge1` — `grouprange`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3 · `selectoffset1` = 4

#### `/prep_geometry/OUT_TO_CLOTH` — `null` [display, render]
- inputs: 0 ← `groupraPge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
