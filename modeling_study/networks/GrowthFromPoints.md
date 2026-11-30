# GrowthFromPoints 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.GrowthFromPoints.1.0.hda`
- extracted: `C:/abtmp/mx/GrowthFromPoints_1.0/AB_8_8Sop_1GrowthFromPoints_8_81.0`
- operator: `AB::GrowthFromPoints::1.0` label "AB Growth From Points"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 69
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `GeoType` "Geo Type" ordinal · default `0` · menu: 0 `0` Surface, 1 `1` Volume
- `npts` "Force Total Count" integer · default `1000` · range `1 100000`
- `noisetype` "Noise Type" string · default `noise` · menu: 0 `noise` Perlin, 1 `xnoise` Simplex
- `freq` "Frequency" float size 3 · default `2.7 2.7 2.7` · range `0 10`
- `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
- `amp` "Amplitude" float · default `0.167` · range `-1 1`
- `rough` "Roughness" float · default `0.5` · range `0 1`
- `thresholddist` "Distance Threshold" float · default `0.01` · range `0 10`
- `blendwidth` "Blend Width" float · default `0.02` · range `0 10`
- `ColorRamp` "Color Ramp" ramp_rgb · default `2` · range `1! 10`

## Node type census

`parameter` 6, `object_merge` 6, `color` 4, `null` 4, `scatter::2.0` 3, `switch` 3, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `luminance` 2, `aanoise` 2, `bind` 2, `multiply` 2, `constant` 2, `groupcreate` 2, `delete` 2, `smooth::2.0` 2, `output` 2, `rampparm` 1, `add` 1, `colormix` 1, `fit` 1, `vectofloat` 1, `solver` 1, `grouprange` 1, `attribtransfer` 1, `polywire` 1, `fuse::2.0` 1, `polypath` 1, `subnet` 1, `volumevop` 1, `volumevopglobal` 1, `volumevopoutput` 1, `aaflownoise` 1, `vdbfrompolygons` 1, `sphere` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (37 nodes, context Sop)


#### `/in_seed` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_SEED

#### `/color2` — `color`
- inputs: 0 ← `in_seed`
- parms: `color` = 0.9 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/seed` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/in_food` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_FOOD

#### `/color1` — `color`
- inputs: 0 ← `in_food`
- parms: `color` = 0.9 0.9 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/food` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/solver1` — `solver`
- inputs: 0 ← `seed`; 1 ← `food`

#### `/delete2` — `delete`
- inputs: 0 ← `solver1`
- parms [defaults: consensus(n=3347)]: `group` = food · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/smooth1` — `smooth::2.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=4)]: `group` = "" · `contrainedboundary` = "groupboundary" · `constrainedpoints` = "" · `attributes` = P · `method` = "uniform" · `strength` = 100 · `filterquality` = 2 · `updateaffectednmls` = "off"

#### `/in_food1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_FOOD

#### `/color4` — `color`
- inputs: 0 ← `in_food1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribtransfer1` — `attribtransfer`
- inputs: 0 ← `smooth1`; 1 ← `color4`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "point" · `dstgroups` = "" · `dstgrouptype` = "point" · `cardswitcher` = 1 1 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = Cd · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 0.01 · `maxsamplecount` = 1 · `threshold` = "on" · `thresholddist` = ƒ`ch("../thresholddist")` · `blendwidth` = ƒ`ch("../blendwidth")` · `uniformbias` = 0.5

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `attribtransfer1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ColorRamp` = ƒ`ch("../ColorRamp")` · `ColorRamp1pos` = ƒ`ch("../ColorRamp1pos")` · `ColorRamp1c` = ƒ`ch("../ColorRamp1cr")` ƒ`ch("../ColorRamp1cg")` ƒ`ch("../ColorRamp1cb")` · `ColorRamp1interp` = ƒ`ch("../ColorRamp1interp")` · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `amp` = ƒ`ch("../amp")` · `rough` = ƒ`ch("../rough")` · `noisetype` = ƒ`chs("../noisetype")` · `ColorRamp2pos` = ƒ`ch("../ColorRamp2pos")` · `ColorRamp2c` = ƒ`ch("../ColorRamp2cr")` ƒ`ch("../ColorRamp2cg")` ƒ`ch("../ColorRamp2cb")` · `ColorRamp2interp` = ƒ`ch("../ColorRamp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ColorRamp`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`

#### `/INPUT_1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `INPUT_1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/scatter2` — `scatter::2.0`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../npts")` · `usedensityattrib` = "on" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/ProcessVolume` — `subnet`
- inputs: 0 ← `INPUT_1`

#### `/scatter3` — `scatter::2.0`
- inputs: 0 ← `ProcessVolume`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../npts")` · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/switch2` — `switch`
- inputs: 0 ← `scatter2`; 1 ← `scatter3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../GeoType")`

#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/scatter4` — `scatter::2.0`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../npts")` · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/switch4` — `switch`
- inputs: 0 ← `switch2`; 1 ← `scatter4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1/") == 0`

#### `/OUT_FOOD` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_FOOD

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 100

#### `/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/OUT_SEED` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutPolyPath

#### `/polywire1` — `polywire`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=68)]: `radius` = 1 · `usescaleattrib` = "attrib" · `scaleattrib` = width · `jointcorrect` = "on" · `maxscale` = 1 · `smooth` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polypath1` — `polypath`
- inputs: 0 ← `fuse1`

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutPolyPath

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `polywire1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/smooth2` — `smooth::2.0`
- inputs: 0 ← `polypath1`
- parms [defaults: consensus(n=4)]: `group` = "" · `contrainedboundary` = "groupboundary" · `constrainedpoints` = "" · `attributes` = P · `method` = "uniform" · `strength` = 50 · `filterquality` = 5 · `updateaffectednmls` = "off"

#### `/OutPolyPath` — `null`
- inputs: 0 ← `smooth2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (19 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 2.7 2.7 2.7 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.167 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 2.7 2.7 2.7 · `amp` = 0.167 · `rough` = 0.5

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/attribvop1/luminance1` — `luminance`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/attribvop1/fit1` — `fit`
- inputs: 0 ← `luminance1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.598 · `destmin` = 0 · `destmax` = 1

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=86)]: `parmname` = ColorRamp · `parmlabel` = "Color Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`; 3 ← `ramp1`

#### `/attribvop1/colormix1` — `colormix`
- inputs: 2 ← `fit1`
- parms [defaults: consensus(n=42)]: `primary` = 1 1 1 · `secondary` = 0 0 0

#### `/attribvop1/luminance2` — `luminance`
- inputs: 0 ← `colormix1`

#### `/attribvop1/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 0.005 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `luminance2`; 1 ← `const1`

#### `/attribvop1/bind1` — `bind`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=51)]: `parmname` = width · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

#### `/attribvop1/vectofloat1` — `vectofloat`

### Network `/attribvop2` (4 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `aanoise1`

#### `/attribvop2/bind1` — `bind`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/ProcessVolume` (3 nodes, context Sop)


#### `/ProcessVolume/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.01 · `group` = "" · `builddistance` = "off" · `distancename` = surface · `buildfog` = "on" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/ProcessVolume/volumevop1` — `volumevop` [display, render]
- inputs: 0 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=2)]: `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vexsnippet` = "" · `vex_exportlist` = * · `vex_strict` = "off" · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `prunevdbblocks` = "on" · `vex_geometrygenerator` = "off" · `vdb_signedflood` = "on" · `autobind` = "on" · `bindeach` = "off" · `bindings` = 0 · `vex_precision` = auto
- spare parms: `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vexsnippet`, `vex_exportlist`, `vex_strict`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `prunevdbblocks`, `vex_geometrygenerator`, `vdb_signedflood`, `autobind`, `bindeach`, `bindings`, `bindprimname#`, `bindprim#`, `bindname#`, `vex_precision`, `P`, `ix`, `iy`, `iz`, `resx`, `resy`, `resz`, `dPdx`, `dPdy`, `dPdz`, `center`, `Time`, `Timeinc`, `Frame`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `density`

#### `/ProcessVolume/output0` — `output`
- inputs: 0 ← `volumevop1`
- parms: `outputidx` = 0

### Network `/ProcessVolume/volumevop1` (5 nodes, context Vop)


#### `/ProcessVolume/volumevop1/volumevopglobal1` — `volumevopglobal` [display, render]

#### `/ProcessVolume/volumevop1/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `volumevopglobal1`
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/ProcessVolume/volumevop1/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 10 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/ProcessVolume/volumevop1/multiply1` — `multiply`
- inputs: 0 ← `aaflownoise1`; 1 ← `const1`

#### `/ProcessVolume/volumevop1/volumevopoutput1` — `volumevopoutput`
- inputs: 0 ← `multiply1`

## Code (wrangles, Python, multi-line strings) in full
