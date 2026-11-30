# FuturisticBuildings 2.2 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.FuturisticBuildings.2.2.hda`
- extracted: `C:/abtmp/mx/FuturisticBuildings_2.2/AB_8_8Sop_1FuturisticBuildings_8_82.2`
- operator: `AB::FuturisticBuildings::2.2` label "AB Futuristic Buildings"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 575
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `FT_BuildingStyle` "Building Style" ordinal · default `0` · menu: 0 `0` FT 01, 1 `1` FT 02
- `FT_GF_Height` "GF Height" float · default `15` · range `1! 10`
- `FT_MZ_Height` "MZ Height" float · default `10` · range `1! 10`
- `FT_MF_Height` "MF Height" float · default `5` · range `1! 10`
- `FT_TF_Height` "TF Height" float · default `10` · range `1! 10`
- `BD_NumberOfFloors` "Number of Floors" integer · default `60` · range `4! 300`
- **[group] FT_01** (`folder1_1`)
  - `freq` "Frequency" float size 3 · default `2.8 1 2.8` · range `0 10`
  - `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
  - `amp` "Amplitude" float · default `1` · range `-1 1`
  - `rough` "Roughness" float · default `0` · range `0 1`
  - `flow` "Flow" float · default `1` · range `0 1`
  - `flowrate` "Flow Rate" float · default `1` · range `0 1`
  - `advect` "Self-Advection" float · default `1` · range `0 1`
  - `NoiseMult` "Noise Mult" ramp_flt · default `2` · range `1! 10`
- **[group] FT_02** (`folder1_1_1`)
  - `npts` "Force Total Count" integer · default `100` · range `1 100000`
  - `seed` "Global Seed" float · default `4.09` · range `0 10`
  - `scale_min` "Scale Min" float · default `1` · range `1 10`
  - `scale_max` "Scale Max" float · default `5` · range `1 10`
  - `bld_footprint_x` "Building Width" float · default `100` · range `1! 1000`
  - `bld_footprint_z` "Building Depth" float · default `100` · range `1! 10`
  - `sepparm` "Separator" separator · default ``
  - `WallModuleSize` "Wall Module Size" integer · default `10` · range `1! 40`
  - `RoofModuleSize` "Roof Module Size" integer · default `10` · range `1! 40`
  - `bld_footprint_y` "Building Height" float · default `300` · range `1! 1000`

## Node type census

`delete` 58, `groupcreate` 34, `color` 31, `null` 27, `polyextrude::2.0` 25, `knife` 21, `merge` 21, `groupdelete` 21, `xform` 19, `convert` 18, `block_begin` 17, `block_end` 16, `object_merge` 16, `fuse::2.0` 15, `normal` 12, `uvtransform::2.0` 12, `attribcreate::2.0` 11, `subnet` 10, `attribdelete` 10, `output` 10, `divide` 9, `groupexpression` 8, `uvunwrap` 8, `parameter` 8, `reverse` 8, `attribwrangle` 7, `principledshader::2.0` 5, `name` 5, `carve` 5, `polywire` 5, `measure::2.0` 4, `xformbyattrib` 4, `grouprange` 4, `sort` 4, `grid` 4, `polybevel::3.0` 3, `scatter::2.0` 3, `uvlayout::3.0` 3, `attribpromote` 3, `tube` 3, `ends` 3, `skin` 3, `polyfill` 3, `subdivide` 3, `resample` 3, `switch` 3, `box` 2, `copytopoints::2.0` 2, `boolean::2.0` 2, `connectivity` 2, `texture` 2, `voronoifracture::2.0` 2, `circle` 2, `uvflatten::3.0` 2, `matnet` 1, `attribrandomize` 1, `vdbfrompolygons` 1, `material` 1, `facet` 1, `primitive` 1, `grouprename` 1, `pack` 1, `bound` 1, `AB::ModulesCyberPunk::2.0` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aaflownoise` 1, `displacenml` 1, `normalize` 1, `uvcoords::2.0` 1, `rampparm` 1, `polyextrude` 1, `creep` 1, `voronoisplit` 1, `smooth` 1, `polydoctor` 1, `polyreduce::2.0` 1, `clay` 1, `ray` 1, `clip::2.0` 1, `attribtransfer` 1, `AB::GroupWalls::2.0` 1, `file` 1, `edit` 1, `rop_fbx` 1, `stash` 1

## Nested HDA types used

- `AB::ModulesCyberPunk::2.0` ×1
- `AB::GroupWalls::2.0` ×1

## Networks

### Network `/ (asset root)` (14 nodes, context Sop)

- network boxes: `__netbox1`

#### `/FT_Style_02` — `subnet`

#### `/FT_Style_01` — `subnet`

#### `/OutFT_Style_02` — `null`
- inputs: 0 ← `FT_Style_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OutFT_Style_01` — `null`
- inputs: 0 ← `FT_Style_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutFT_Style_02

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutFT_Style_01

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../FT_BuildingStyle")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/WallMod_001` — `subnet`

#### `/WallMod_003` — `subnet`

#### `/WallMod_002` — `subnet`

#### `/OutWallMod_001` — `null`
- inputs: 0 ← `WallMod_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OutWallMod_002` — `null`
- inputs: 0 ← `WallMod_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OutWallMod_003` — `null` [display, render]
- inputs: 0 ← `WallMod_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/FT_Style_02` (193 nodes, context Sop)

- dots: __dot1 ← foreach_end6 0 1

#### `/FT_Style_02/mats` — `matnet`

#### `/FT_Style_02/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToRoofs

#### `/FT_Style_02/foreach_begin2` — `block_begin`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/FT_Style_02/transform5` — `xform`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/FT_Style_02/PosY` — `groupcreate`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/FT_Style_02/divide-SetRoofDivSize` — `divide`
- inputs: 0 ← `PosY`
- parms [defaults: consensus(n=182)]: `group` = PosY · `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 10 10 · `removesh` = "off"

#### `/FT_Style_02/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `divide-SetRoofDivSize`

#### `/FT_Style_02/foreach_end2` — `block_end`
- inputs: 0 ← `transformbyattrib2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/FT_Style_02/measure4` — `measure::2.0`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/FT_Style_02/groupexpression2` — `groupexpression`
- inputs: 0 ← `measure4`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = NotModules · `snippet1` = "@area < 90" · `mergeop1` = "replace"

#### `/FT_Style_02/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutWallsPrep

#### `/FT_Style_02/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/FT_Style_02/transform4` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/FT_Style_02/divide-SetWallModSize` — `divide`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = ƒ`ch("../../WallModuleSize")` ƒ`ch("../../WallModuleSize")` ƒ`ch("../../WallModuleSize")` · `removesh` = "off"

#### `/FT_Style_02/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `divide-SetWallModSize`

#### `/FT_Style_02/foreach_end1` — `block_end`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/FT_Style_02/foreach_begin3` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/FT_Style_02/group_if_prim_is_a_square` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `vex_strictvariables`

#### `/FT_Style_02/foreach_end3` — `block_end`
- inputs: 0 ← `group_if_prim_is_a_square`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/FT_Style_02/y1` — `groupcreate`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/FT_Style_02/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/FT_Style_02/measure3` — `measure::2.0`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/FT_Style_02/groupexpression3` — `groupexpression`
- inputs: 0 ← `measure3`
- parms: `grouptype` = "primitive" · `expressions` = 2 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < 99" · `mergeop1` = "union" · `enable2` = "on" · `groupname2` = group1 · `snippet2` = @numvtx>4 · `mergeop2` = "union"

#### `/FT_Style_02/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../bld_footprint_x")` ƒ`ch("../../bld_footprint_y")` ƒ`ch("../../bld_footprint_z")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/FT_Style_02/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FT_Style_02/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 10 · `group` = "" · `builddistance` = "off" · `distancename` = surface · `buildfog` = "on" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/FT_Style_02/scatter1` — `scatter::2.0`
- inputs: 0 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../npts")` · `usedensityattrib` = "off" · `seed` = ƒ`ch("../../seed")` · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/FT_Style_02/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `scatter1`
- parms: `name` = pscale · `min` = ƒ`ch("../../scale_min")` 0 0 0 · `max` = ƒ`ch("../../scale_max")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 3248 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/FT_Style_02/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 20 20 20 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/FT_Style_02/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `box2`; 1 ← `attribrandomize1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/FT_Style_02/PRE_VIS_OUT` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/boolean1` — `boolean::2.0`
- inputs: 0 ← `PRE_VIS_OUT`; 1 ← `PRE_VIS_OUT`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/FT_Style_02/transform3` — `xform`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -20 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FT_Style_02/knife1` — `knife`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/FT_Style_02/roofs` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/FT_Style_02/delete3` — `delete`
- inputs: 0 ← `roofs`
- parms [defaults: consensus(n=3347)]: `group` = roofs · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/x1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/FT_Style_02/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/FT_Style_02/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/FT_Style_02/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/FT_Style_02/color1` — `color`
- inputs: 0 ← `z2`
- parms: `group` = x1 · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = x2 · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = z1 · `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = z2 · `class` = 3 · `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/delete2` — `delete`
- inputs: 0 ← `roofs`
- parms [defaults: consensus(n=3347)]: `group` = roofs · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/measure1` — `measure::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `userangemin` = "on" · `rangemin` = 100 · `userangemax` = "on" · `rangemax` = 1000 · `colorramp` = 2 · `attribname` = area · `totalattribname` = totalarea · `userangegroup` = "on" · `colorramp1pos` = 0.5280066132545471 · `colorramp2pos` = 1 · `colorramp2c` = 1 0 0

#### `/FT_Style_02/delete4` — `delete`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=3347)]: `group` = inrange · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 14.4 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_02/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_02/delete5` — `delete`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=3347)]: `group` = inrange · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/merge2` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `delete5`

#### `/FT_Style_02/color5` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = roofs · `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutWallsPrep1

#### `/FT_Style_02/bound1` — `bound`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/FT_Style_02/delete19` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 4 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/transform6` — `xform`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.25

#### `/FT_Style_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 20.8 · `filletshape` = "round" · `divisions` = 20

#### `/FT_Style_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1.5686531066894531 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/FT_Style_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = 0 · `inset` = 8.8 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = sidewalk

#### `/FT_Style_02/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainWallsOut

#### `/FT_Style_02/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallsCornersOut

#### `/FT_Style_02/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutRoofs

#### `/FT_Style_02/merge1` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`; 2 ← `object_merge9`

#### `/FT_Style_02/attribpromote1` — `attribpromote`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/FT_Style_02/material1` — `material`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=77)]: `num_materials` = 4 · `group1` = Roofs · `shop_materialpath1` = ../mats/Roofs · `group2` = WallsMain · `shop_materialpath2` = ../mats/Walls · `group3` = Glows · `shop_materialpath3` = ../mats/WindowsLit · `group4` = Details · `shop_materialpath4` = ../mats/Walls

#### `/FT_Style_02/divide1` — `divide`
- inputs: 0 ← `material1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/FT_Style_02/pack1` — `pack`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = *

#### `/FT_Style_02/output0` — `output`
- inputs: 0 ← `pack1`
- parms: `outputidx` = 0

#### `/FT_Style_02/MASTER_OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/roofs_final` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `roofs_final`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FT_Style_02/groupdelete2` — `groupdelete`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/delete11` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = WallMod_01_Glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/groupdelete8` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/walls` — `groupcreate`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/groupdelete3` — `groupdelete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SWalkIn

#### `/FT_Style_02/groupdelete10` — `groupdelete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/sidewalk` — `groupcreate`
- inputs: 0 ← `groupdelete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `sidewalk`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FT_Style_02/OutWallsPrep` — `null`
- inputs: 0 ← `walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/OutToRoofs` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/delete12` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = NotModules · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/color7` — `color`
- inputs: 0 ← `delete12`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/delete13` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = NotModules · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/merge5` — `merge`
- inputs: 0 ← `color7`; 1 ← `delete13`

#### `/FT_Style_02/color10` — `color`
- inputs: 0 ← `merge5`
- parms: `color` = 0.07500000298023224 0.1875 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/groupdelete6` — `groupdelete`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=1061)]: `group1` = "NotModules PosY"

#### `/FT_Style_02/grouprename1` — `grouprename`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = roofs_final · `newname1` = Roofs · `conflict1` = "warn"

#### `/FT_Style_02/attribdelete6` — `attribdelete`
- inputs: 0 ← `grouprename1`
- parms: `primdel` = area

#### `/FT_Style_02/name2` — `name`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Roofs · `name1` = Roofs

#### `/FT_Style_02/normal4` — `normal`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/FT_Style_02/OutRoofs` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/BaseIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseOut

#### `/FT_Style_02/delete15` — `delete`
- inputs: 0 ← `BaseIn1`
- parms [defaults: consensus(n=3347)]: `group` = " y1 y2 group1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/grouprange1` — `grouprange`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=378)]: `groupname1` = ColorGroup · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 4 · `selecttotal1` = 10

#### `/FT_Style_02/facet1` — `facet`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/FT_Style_02/normal3` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/FT_Style_02/foreach_begin4` — `block_begin`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/FT_Style_02/primitive2` — `primitive`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/FT_Style_02/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/FT_Style_02/foreach_end4` — `block_end`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/FT_Style_02/ModulesCyberPunk2` — `AB::ModulesCyberPunk::2.0`
- nested HDA instance, locked (matches definition)
- parms: `MastertModuleSwitch` = ƒ`point("../forMainWalls", 0, "WallModuleSwitch", 0)` · `newparameter` = "off"

#### `/FT_Style_02/transform7` — `xform`
- inputs: 0 ← `ModulesCyberPunk2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 10

#### `/FT_Style_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = WallModuleSwitch · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)* 12)` 0 0 0 · `string1` = ""

#### `/FT_Style_02/forMainWalls` — `block_begin`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/FT_Style_02/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `transform7`; 1 ← `forMainWalls`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/FT_Style_02/BaseIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseOut

#### `/FT_Style_02/delete23` — `delete`
- inputs: 0 ← `BaseIn2`
- parms [defaults: consensus(n=3347)]: `group` = " y1 y2 group1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/delete16` — `delete`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FT_Style_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FT_Style_02/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete4`
- parms: `vtxdel` = Cd · `primdel` = area · `dtldel` = *

#### `/FT_Style_02/forMainWalls_meta` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end5

#### `/FT_Style_02/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `copytopoints3`; 1 ← `forMainWalls_meta`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/FT_Style_02/foreach_end5` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../forMainWalls · `templatepath` = ../forMainWalls

#### `/FT_Style_02/merge6` — `merge`

#### `/FT_Style_02/delete6` — `delete`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/foreach_begin5` — `block_begin`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/FT_Style_02/group_if_prim_is_a_square1` — `attribwrangle`
- inputs: 0 ← `foreach_begin5`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `vex_strictvariables`

#### `/FT_Style_02/foreach_end6` — `block_end`
- inputs: 0 ← `group_if_prim_is_a_square1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/FT_Style_02/delete7` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/delete10` — `delete`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/connectivity1` — `connectivity`
- inputs: 0 ← `delete10`

#### `/FT_Style_02/foreach_begin6` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/FT_Style_02/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/FT_Style_02/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_02/foreach_end7` — `block_end`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/FT_Style_02/merge3` — `merge`
- inputs: 0 ← `foreach_end7`; 1 ← `delete7`

#### `/FT_Style_02/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FT_Style_02/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FT_Style_02/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/ExtCeilings` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/attribdelete3` — `attribdelete`
- inputs: 0 ← `ExtCeilings`
- parms: `vtxdel` = Cd · `primdel` = "area class" · `dtldel` = *

#### `/FT_Style_02/merge4` — `merge`
- inputs: 0 ← `attribdelete2`; 1 ← `attribdelete3`

#### `/FT_Style_02/normal5` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/FT_Style_02/fuse3` — `fuse::2.0`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_02/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "vertex" · `outclass` = "primitive" · `method` = "mean"

#### `/FT_Style_02/groupexpression1` — `groupexpression`
- inputs: 0 ← `attribpromote2`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Red · `snippet1` = "@Cd.r > .9" · `mergeop1` = "replace"

#### `/FT_Style_02/groupexpression4` — `groupexpression`
- inputs: 0 ← `groupexpression1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Green · `snippet1` = "@Cd.g > .9" · `mergeop1` = "replace"

#### `/FT_Style_02/groupexpression5` — `groupexpression`
- inputs: 0 ← `groupexpression4`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Blue · `snippet1` = "@Cd.b > .9" · `mergeop1` = "replace"

#### `/FT_Style_02/delete1` — `delete`
- inputs: 0 ← `groupexpression5`
- parms [defaults: consensus(n=3347)]: `group` = Red · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/color13` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 0.07500000298023224 0.1875 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/WallsMain` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/delete20` — `delete`
- inputs: 0 ← `groupexpression5`
- parms [defaults: consensus(n=3347)]: `group` = Green · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete20`
- parms: `primdel` = Cd

#### `/FT_Style_02/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribdelete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0 1 1 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 1 0 1 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`, `vex_strictvariables`

#### `/FT_Style_02/Glows` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/delete24` — `delete`
- inputs: 0 ← `groupexpression5`
- parms [defaults: consensus(n=3347)]: `group` = Blue · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/attribdelete8` — `attribdelete`
- inputs: 0 ← `delete24`
- parms: `primdel` = Cd

#### `/FT_Style_02/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribdelete8`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.07500000298023224 0.1875 0.30000001192092896 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`, `vex_strictvariables`

#### `/FT_Style_02/Details` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/merge10` — `merge`
- inputs: 0 ← `WallsMain`; 1 ← `Glows`; 2 ← `Details`

#### `/FT_Style_02/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=301)]: `group` = @name=CP_WallBase_002 · `t` = 1 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform6`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform7`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform9` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform8`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform10` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform9`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = ƒ`opdigits(".")-1` 0 0 · `s` = 1 1 1

#### `/FT_Style_02/uvtransform11` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform10`
- parms [defaults: consensus(n=301)]: `group` = "@name=CP_WallBase_`padzero(3, opdigits("."))" · `t` = 0 1 0 · `s` = 1 1 1

#### `/FT_Style_02/attribdelete4` — `attribdelete`
- inputs: 0 ← `uvtransform11`
- parms: `ptdel` = "WallModuleSwitch bld_id colorid" · `primdel` = "Cd shop_materialpath id"

#### `/FT_Style_02/Walls` — `groupcreate`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/color8` — `color`
- inputs: 0 ← `Walls`
- parms: `color` = 0.07500000298023224 0.1875 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/delete8` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = WallMod_01_Glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/sort1` — `sort`
- inputs: 0 ← `delete8`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/FT_Style_02/grouprange2` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = WindowsLit · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/FT_Style_02/delete18` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/groupdelete7` — `groupdelete`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_02/Windows` — `groupcreate`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/color11` — `color`
- inputs: 0 ← `Windows`
- parms: `color` = 0 0.25 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/groupdelete9` — `groupdelete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=1061)]: `group1` = "WallMod_01 WallMod_01_Glass @name=WallMod_01"

#### `/FT_Style_02/delete17` — `delete`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_02/color6` — `color`
- inputs: 0 ← `delete17`
- parms: `group` = WallMod_01_Glass · `color` = 0.07500000298023224 0.30000001192092896 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `color6`
- parms: `group` = WindowsLit · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_Windows_Lit` = 1 · `Windows_Lit` = 6 · `Windows_Lit1pos` = 0 · `Windows_Lit1c` = 1 0.5 0 · `Windows_Lit1interp` = "constant" · `Windows_Lit2pos` = 0.15461847186088562 · `Windows_Lit2c` = 1 0.7360000014305115 0 · `Windows_Lit2interp` = "constant" · `Windows_Lit3pos` = 0.2871485948562622 · `Windows_Lit3c` = 0.30000001192092896 0.1875 0.07500000298023224 · `Windows_Lit3interp` = "constant" · `Windows_Lit4pos` = 0.45113787055015564 · `Windows_Lit4c` = 1 0.7360000014305115 0 · `Windows_Lit4interp` = "constant" · `Windows_Lit5pos` = 0.6044176816940308 · `Windows_Lit5c` = 1 0.25999999046325684 0 · `Windows_Lit5interp` = "constant" · `Windows_Lit6pos` = 0.7864792346954346 · `Windows_Lit6c` = 1 1 0 · `Windows_Lit6interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_Windows_Lit`, `Windows_Lit`, `vex_strictvariables`

#### `/FT_Style_02/merge8` — `merge`
- inputs: 0 ← `color11`; 1 ← `attribwrangle1`

#### `/FT_Style_02/merge7` — `merge`
- inputs: 0 ← `color8`; 1 ← `merge8`

#### `/FT_Style_02/attribdelete5` — `attribdelete`
- inputs: 0 ← `merge7`
- parms: `ptdel` = "bld_id colorid" · `primdel` = id · `dtldel` = "coverage numnonpacked"

#### `/FT_Style_02/name1` — `name`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `numnames` = 3 · `group1` = Walls · `name1` = Walls

#### `/FT_Style_02/color9` — `color`
- inputs: 0 ← `fuse3`
- parms: `color` = ƒ`ch("../color13/colorr")` ƒ`ch("../color13/colorg")` ƒ`ch("../color13/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/SWalkIn` — `null`
- inputs: 0 ← `uvunwrap3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/Sidewalk` — `groupcreate`
- inputs: 0 ← `groupdelete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_02/color12` — `color`
- inputs: 0 ← `Sidewalk`
- parms: `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_02/normal6` — `normal`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/FT_Style_02/name4` — `name`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Sidewalk · `name1` = Sidewalk

#### `/FT_Style_02/OutSidewalk` — `null`
- inputs: 0 ← `name4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/BaseOut` — `null`
- inputs: 0 ← `groupexpression3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/MainWallsOut` — `null`
- inputs: 0 ← `attribdelete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_02/WallsCornersOut` — `null`
- inputs: 0 ← `color9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/FT_Style_02/mats` (5 nodes, context Vop)


#### `/FT_Style_02/mats/Roofs` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePackedColor` = "on" · `rough` = 0.65 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/FT_Style_02/mats/Walls` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePackedColor` = "on" · `rough` = 0.2 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/FT_Style_02/mats/Sidewalk` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/FT_Style_02/mats/Windows` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePackedColor` = "on" · `rough` = 0.1 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/FT_Style_02/mats/WindowsLit` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePackedColor` = "on" · `rough` = 0.1 · `emitint` = 1 · `emitcolor_usePointColor` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/FT_Style_01` (89 nodes, context Sop)


#### `/FT_Style_01/knife1` — `knife`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../FT_GF_Height")` 0 · `dir` = 0 1 0

#### `/FT_Style_01/color1` — `color`
- inputs: 0 ← `knife1`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/convert2` — `convert`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/carve1` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/FT_Style_01/CreateBuildingBase` — `subnet`

#### `/FT_Style_01/BuildingBaseOut` — `null`
- inputs: 0 ← `CreateBuildingBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/delete2` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/delete4` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/delete5` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/merge3` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete4`; 2 ← `delete5`

#### `/FT_Style_01/sort1` — `sort`
- inputs: 0 ← `merge3`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byy" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/FT_Style_01/skin5` — `skin`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/FT_Style_01/carve5` — `carve`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = 20 · `divsv` = 300 · `allubreakpoints` = "off"

#### `/FT_Style_01/carve6` — `carve`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = 20 · `divsv` = 100 · `allubreakpoints` = "off"

#### `/FT_Style_01/merge4` — `merge`
- inputs: 0 ← `carve5`; 1 ← `carve6`

#### `/FT_Style_01/convert12` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/polywire1` — `polywire`
- inputs: 0 ← `convert12`
- parms [defaults: consensus(n=68)]: `radius` = 0.3 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/FT_Style_01/color5` — `color`
- inputs: 0 ← `polywire1`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/null2` — `null`
- inputs: 0 ← `color5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/CreepShape` — `subnet`

#### `/FT_Style_01/CreepOut` — `null`
- inputs: 0 ← `CreepShape`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BuildingBaseOut

#### `/FT_Style_01/convert14` — `convert`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert14`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FT_Style_01/scatter1` — `scatter::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=36)]: `npts` = 100 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/FT_Style_01/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `polyfill1`; 1 ← `scatter1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/FT_Style_01/voronoisplit1` — `voronoisplit`
- parms [defaults: consensus(n=1)]: `group` = "" · `clipptsgrp` = "" · `offset` = 0 · `interior` = "off" · `transferattribs` = "on" · `stamppieces` = "off" · `pieceattrib` = piece · `clipptattrib` = clippt · `useweightattrib` = "off" · `weightattrib` = pscale · `weightmethod` = "power"

#### `/FT_Style_01/connectivity1` — `connectivity`
- inputs: 0 ← `voronoifracture1`

#### `/FT_Style_01/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/FT_Style_01/delete7` — `delete`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=3347)]: `group` = "inside patch" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/divide2` — `divide`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/FT_Style_01/reverse5` — `reverse`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/polywire2` — `polywire`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=68)]: `radius` = 1 · `jointcorrect` = "on" · `maxscale` = 100 · `smooth` = 0 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/FT_Style_01/ends2` — `ends`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/FT_Style_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/polywire3` — `polywire`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=68)]: `radius` = 2 · `jointcorrect` = "on" · `maxscale` = 1 · `div` = 12 · `segs` = 2 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/FT_Style_01/smooth2` — `smooth`
- inputs: 0 ← `polywire3`
- parms [defaults: consensus(n=1)]: `group` = "" · `applyto` = "ptpos" · `attribname` = "" · `frequency` = 0.1 · `iterations` = 4

#### `/FT_Style_01/subdivide3` — `subdivide`
- inputs: 0 ← `smooth2`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "houdini" · `iterations` = 2 · `overridecrease` = "off" · `creaseweight` = 0.16 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "stitch" · `surroundpoly` = "triangulate" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/FT_Style_01/resample1` — `resample`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `measure` = "chord" · `dolength` = "on" · `length` = 0 · `dosegs` = "on" · `segs` = 1 · `treatpolysas` = "interp"

#### `/FT_Style_01/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/FT_Style_01/convert15` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/FT_Style_01/resample2` — `resample`
- inputs: 0 ← `convert15`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = 5 · `dosegs` = "off" · `segs` = 10

#### `/FT_Style_01/fuse3` — `fuse::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/polywire4` — `polywire`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=68)]: `radius` = 1 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/FT_Style_01/foreach_end1` — `block_end`
- inputs: 0 ← `polywire4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/FT_Style_01/boolean1` — `boolean::2.0`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end1`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/FT_Style_01/polydoctor1` — `polydoctor`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/FT_Style_01/polyreduce1` — `polyreduce::2.0`
- inputs: 0 ← `polydoctor1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 10 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `usenormaldevthreshold` = "off" · `normaldevthreshold` = 90 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/FT_Style_01/foreach_begin2` — `block_begin`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/FT_Style_01/foreach_end2` — `block_end`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/FT_Style_01/transform2` — `xform`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/FT_Style_01/divide1` — `divide`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `smooth` = "on" · `brick` = "off" · `size` = 20 20 20 · `removesh` = "on"

#### `/FT_Style_01/convert16` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/convert19` — `convert` [bypass]
- inputs: 0 ← `convert16`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/FT_Style_01/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `convert19`

#### `/FT_Style_01/foreach_end3` — `block_end`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/FT_Style_01/delete6` — `delete`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=3347)]: `group` = "inside patch" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/divide3` — `divide`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off" · `dual` = "on"

#### `/FT_Style_01/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `type` = "nurbs" · `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 12 · `cols` = 11

#### `/FT_Style_01/clay1` — `clay`
- inputs: 0 ← `convert16`; 1 ← `grid1`
- parms [defaults: consensus(n=1)]: `group` = "" · `uwarp` = "on" · `vwarp` = "on" · `uvswitcher` = 0 0 · `u` = 0 · `uusebias` = "off" · `ubias` = 0.5 · `usharp` = 0 · `v` = 0.712 · `vusebias` = "off" · `vbias` = 0.5 · `vsharp` = 0 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `dist` = 1 · `normal` = "on" · `dir` = 0 0 1 · `coord` = 0 0 0 · `uvsnap` = 0 0

#### `/FT_Style_01/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 1 · `cols` = 3 · `orderv` = 4

#### `/FT_Style_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`ch("../CreateBuildingBase/tube1/rad1")` ƒ`ch("../CreateBuildingBase/tube1/rad2")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/FT_Style_01/resample3` — `resample`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../WallModuleSize")` · `dosegs` = "off" · `segs` = 10

#### `/FT_Style_01/reverse8` — `reverse`
- inputs: 0 ← `resample3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../FT_GF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../FT_MZ_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = ƒ`ch("../../FT_MF_Height")*ch("../../BD_NumberOfFloors")` · `inset` = 0 · `divs` = ƒ`ch("../../BD_NumberOfFloors")-1` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = ƒ`ch("../../FT_TF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/rev` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 2 1 2 · `scale` = 1

#### `/FT_Style_01/convert20` — `convert`
- inputs: 0 ← `rev`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 2 · `orderv` = 2

#### `/FT_Style_01/reverse6` — `reverse`
- inputs: 0 ← `convert20`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/normal2` — `normal`
- inputs: 0 ← `reverse6`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/FT_Style_01/convert21` — `convert`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/FT_Style_01/divide4` — `divide`
- inputs: 0 ← `convert21`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 5 5 5 · `removesh` = "off"

#### `/FT_Style_01/transform5` — `xform`
- inputs: 0 ← `divide4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1.05 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FT_Style_01/ray1` — `ray`
- inputs: 0 ← `normal2`; 1 ← `transform5`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `rtolerance` = 0.001 · `bias` = 1.28 · `getptattribs` = "off"

#### `/FT_Style_01/transform3` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.89 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FT_Style_01/null1` — `null`
- inputs: 0 ← `ray1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/convert17` — `convert`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/reverse7` — `reverse`
- inputs: 0 ← `convert17`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BuildingBaseOut

#### `/FT_Style_01/transform4` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../BD_NumberOfFloors")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FT_Style_01/normal3` — `normal`
- inputs: 0 ← `reverse7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/FT_Style_01/CreateBuilding_01` — `subnet` [display, render]

#### `/FT_Style_01/BLD_01` — `null`
- inputs: 0 ← `CreateBuilding_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/switch1` — `switch`
- inputs: 0 ← `BLD_01`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/FT_Style_01/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/FT_Style_01/CreateBuildingBase` (20 nodes, context Sop)


#### `/FT_Style_01/CreateBuildingBase/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "nurbs" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = ƒ`ch("../../../bld_footprint_x")*0.5` ƒ`ch("rad1")` · `radscale` = 1 · `height` = ƒ`ch("../../../FT_GF_Height")+ch("../../../FT_MZ_Height")+((ch("../../../FT_MF_Height")*ch("../../../BD_NumberOfFloors")-3))+ch("../../../FT_TF_Height")` · `rows` = 200 · `cols` = 200

#### `/FT_Style_01/CreateBuildingBase/transform2` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/FT_Style_01/CreateBuildingBase/uvtexture1` — `texture`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/FT_Style_01/CreateBuildingBase/normal1` — `normal`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/FT_Style_01/CreateBuildingBase/MasterNoise` — `attribvop`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../../freq1")` ƒ`ch("../../../freq2")` ƒ`ch("../../../freq3")` · `offset` = ƒ`ch("../../../offset1")` ƒ`ch("../../../offset2")` ƒ`ch("../../../offset3")` · `amp` = ƒ`ch("../../../amp")` · `rough` = ƒ`ch("../../../rough")` · `maxoctave` = 4 · `flow` = ƒ`ch("../../../flow")` · `flowrate` = ƒ`ch("../../../flowrate")` · `advect` = ƒ`ch("../../../advect")` · `NoiseMult` = ƒ`ch("../../../NoiseMult")` · `NoiseMult1pos` = ƒ`ch("../../../NoiseMult1pos")` · `NoiseMult1value` = ƒ`ch("../../../NoiseMult1value")` · `NoiseMult1interp` = ƒ`ch("../../../NoiseMult1interp")` · `NoiseMult2pos` = ƒ`ch("../../../NoiseMult2pos")` · `NoiseMult2value` = ƒ`ch("../../../NoiseMult2value")` · `NoiseMult2interp` = ƒ`ch("../../../NoiseMult2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `flow`, `flowrate`, `advect`, `st`, `NoiseMult`, `vex_strictvariables`

#### `/FT_Style_01/CreateBuildingBase/ends1` — `ends`
- inputs: 0 ← `MasterNoise`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure" · `closev` = "unroll"

#### `/FT_Style_01/CreateBuildingBase/uvtexture2` — `texture`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1 · `fixseams` = "on"

#### `/FT_Style_01/CreateBuildingBase/NoiseOut` — `null`
- inputs: 0 ← `uvtexture2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/CreateBuildingBase/transform3` — `xform`
- inputs: 0 ← `NoiseOut`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FT_Style_01/CreateBuildingBase/convert1` — `convert`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/CreateBuildingBase/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `convert1`

#### `/FT_Style_01/CreateBuildingBase/convert11` — `convert`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/CreateBuildingBase/output0` — `output`
- inputs: 0 ← `convert11`
- parms: `outputidx` = 0

#### `/FT_Style_01/CreateBuildingBase/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`2*$PI*ch("../../../bld_footprint_x")` ƒ`ch("../tube1/height")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/FT_Style_01/CreateBuildingBase/divide1` — `divide`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 10 10 · `removesh` = "off"

#### `/FT_Style_01/CreateBuildingBase/measure1` — `measure::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/FT_Style_01/CreateBuildingBase/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < 99" · `mergeop1` = "replace"

#### `/FT_Style_01/CreateBuildingBase/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuildingBase/normal2` — `normal` [display, render]
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/FT_Style_01/CreateBuildingBase/GridPlaneOut` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/FT_Style_01/CreateBuildingBase/MasterNoise` (15 nodes, context Vop)


#### `/FT_Style_01/CreateBuildingBase/MasterNoise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/normalize1` — `normalize`
- inputs: 0 ← `geometryvopglobal1` (out 8)

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/uvcoords1` — `uvcoords::2.0`

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = NoiseMult · `parmlabel` = "Noise Mult" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/displacenml1` — `displacenml`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `normalize1`; 2 ← `aaflownoise1`; 3 ← `ramp1`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/FT_Style_01/CreateBuildingBase/MasterNoise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`; 4 ← `displacenml1` (out 1)

### Network `/FT_Style_01/CreepShape` (13 nodes, context Sop)


#### `/FT_Style_01/CreepShape/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateBuilding_01/Building_001/skin7

#### `/FT_Style_01/CreepShape/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "off" · `consolidatepts` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 0.1 · `cols` = 48

#### `/FT_Style_01/CreepShape/polyextrude1` — `polyextrude`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 0.5 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = 0 · `localsym` = "symmnone" · `keepshared` = "on" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "on" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "off" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/FT_Style_01/CreepShape/panel_element_XY` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/CreepShape/normalize_scale` — `xform`
- inputs: 0 ← `panel_element_XY`
- parms [defaults: consensus(n=3618)]: `xOrd` = "tsr" · `t` = ƒ`-$CEX` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` ƒ`(1/$SIZEX+1/$SIZEY)/2` · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/FT_Style_01/CreepShape/fit_to_xy_01_domain` — `xform`
- inputs: 0 ← `normalize_scale`
- parms [defaults: consensus(n=3618)]: `t` = 0.5 0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/FT_Style_01/CreepShape/reverse1` — `reverse`
- inputs: 0 ← `fit_to_xy_01_domain`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/CreepShape/convert2` — `convert`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/CreepShape/foreach_begin1` — `block_begin`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/FT_Style_01/CreepShape/convert1` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/FT_Style_01/CreepShape/creep2` — `creep`
- inputs: 0 ← `reverse1`; 1 ← `convert1`
- parms [defaults: consensus(n=1)]: `group` = "" · `path` = "" · `Initialize` = 0 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `douv` = "off" · `uvname` = creepuv · `doattr` = "off" · `_label_` = Set Mult Add Sub · `setpt` = * · `mulpt` = "" · `addpt` = "" · `subpt` = "" · `setprim` = "" · `mulprim` = "" · `addprim` = "" · `subprim` = "" · `setvtx` = "" · `mulvtx` = "" · `addvtx` = "" · `subvtx` = ""

#### `/FT_Style_01/CreepShape/foreach_end1` — `block_end`
- inputs: 0 ← `creep2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/FT_Style_01/CreepShape/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/FT_Style_01/CreateBuilding_01` (4 nodes, context Sop)


#### `/FT_Style_01/CreateBuilding_01/Building_001` — `subnet`

#### `/FT_Style_01/CreateBuilding_01/Building_002` — `subnet`

#### `/FT_Style_01/CreateBuilding_01/switch1` — `switch` [display, render]
- inputs: 0 ← `Building_001`; 1 ← `Building_002`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/FT_Style_01/CreateBuilding_01/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/FT_Style_01/CreateBuilding_01/Building_001` (78 nodes, context Sop)

- dots: __dot1 ← groupdelete1 0 1; __dot2 ← BuildingMainOut 0 1

#### `/FT_Style_01/CreateBuilding_01/Building_001/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BuildingBaseOut

#### `/FT_Style_01/CreateBuilding_01/Building_001/convert18` — `convert`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/CreateBuilding_01/Building_001/fuse5` — `fuse::2.0`
- inputs: 0 ← `convert18`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/knife11` — `knife`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../FT_GF_Height")` 0 · `dir` = 0 1 0

#### `/FT_Style_01/CreateBuilding_01/Building_001/knife13` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../FT_GF_Height")+ch("../../../../FT_MZ_Height")` 0 · `dir` = 0 1 0

#### `/FT_Style_01/CreateBuilding_01/Building_001/GeeForKnife1` — `null`
- inputs: 0 ← `knife13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/knife14` — `knife`
- inputs: 0 ← `GeeForKnife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../GeeForKnife1", D_YMAX)-ch("../../../../FT_TF_Height")` 0 · `dir` = 0 1 0

#### `/FT_Style_01/CreateBuilding_01/Building_001/convert22` — `convert`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/FT_Style_01/CreateBuilding_01/Building_001/carve7` — `carve`
- inputs: 0 ← `convert22`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = ƒ`ch("../../../../BD_NumberOfFloors")-2` · `allubreakpoints` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/skin6` — `skin`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/carve1` — `carve`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 45 · `allubreakpoints` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/skin7` — `skin`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/SkinOut` — `null`
- inputs: 0 ← `skin7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/convert1` — `convert`
- inputs: 0 ← `SkinOut`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/CreateBuilding_01/Building_001/reverse1` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/CreateBuilding_01/Building_001/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/BuildingMainOut` — `null`
- inputs: 0 ← `fuse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyfill2` — `polyfill`
- inputs: 0 ← `BuildingMainOut`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete8` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete8`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete9` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../FT_TF_Height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoofPlane · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_Base

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = RoofPlane · `dist` = 0 · `inset` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_begin1` — `block_begin`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_WindowFrame

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_end1` — `block_end`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete1` — `delete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = TF_Base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude4/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = TF_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TF_WindowFrame

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_end2` — `block_end`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete2` — `delete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = TF_Base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/RF_Master` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_01/CreateBuilding_01/Building_001/merge2` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `RF_Master`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete10` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../../../../FT_MZ_Height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MZ_

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`ch("../../../../FT_GF_Height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = FT_BuildingBase · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete3` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = MZ_ · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_begin3` — `block_begin`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MZ_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MZ_WindowFrame

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_end3` — `block_end`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete4` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = GF_ · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_begin4` — `block_begin`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/FT_Style_01/CreateBuilding_01/Building_001/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MZ_WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MZ_WindowFrame

#### `/FT_Style_01/CreateBuilding_01/Building_001/foreach_end4` — `block_end`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/FT_Style_01/CreateBuilding_01/Building_001/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `merge2`; 2 ← `foreach_end3`; 3 ← `foreach_end4`

#### `/FT_Style_01/CreateBuilding_01/Building_001/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = *WindowFrame · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_001/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = *WindowGlass · `class` = 3 · `color` = 0.1860790103673935 0.31700000166893005 0.31700000166893005 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_001/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = RF_Master · `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = "GF_ MZ_ TF_Base extrudeFront patch y1"

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete12` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "MF_WindowGlass MZ_WindowGlass TF_WindowGlass" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete13` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = "MF_WindowGlass MZ_WindowGlass TF_WindowGlass" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/sort1` — `sort`
- inputs: 0 ← `delete13`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_001/grouprange1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete14` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete15` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_01/CreateBuilding_01/Building_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_01/CreateBuilding_01/Building_001/WindowsUnlit` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_01/CreateBuilding_01/Building_001/color4` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `class` = 3 · `color` = 1 0.6744999885559082 0.3489999771118164 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_001/WindowsnLit` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FT_Style_01/CreateBuilding_01/Building_001/merge3` — `merge`
- inputs: 0 ← `delete12`; 1 ← `WindowsnLit`; 2 ← `WindowsUnlit`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete25` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = *WindowFrame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete26` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = *WindowFrame · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete27` — `delete`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=3347)]: `group` = "RF_Master RoofPlane" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete28` — `delete`
- inputs: 0 ← `delete27`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete29` — `delete`
- inputs: 0 ← `delete27`
- parms [defaults: consensus(n=3347)]: `group` = RoofPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete30` — `delete`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=3347)]: `group` = WindowsUnlit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/delete31` — `delete`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=3347)]: `group` = WindowsnLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_001/WindowFrame` — `attribcreate::2.0`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_001/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `delete30`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_001/WindowGlassLit` — `attribcreate::2.0`
- inputs: 0 ← `delete31`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_001/Parapet` — `attribcreate::2.0`
- inputs: 0 ← `delete29`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_001/RoofPlane` — `attribcreate::2.0`
- inputs: 0 ← `delete28`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_001/merge4` — `merge`
- inputs: 0 ← `WindowFrame`; 1 ← `Parapet`; 2 ← `RoofPlane`; 3 ← `WindowGlass`; 4 ← `WindowGlassLit`

#### `/FT_Style_01/CreateBuilding_01/Building_001/groupdelete4` — `groupdelete` [display, render]
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_01/CreateBuilding_01/Building_001/output0` — `output`
- inputs: 0 ← `groupdelete4`
- parms: `outputidx` = 0

### Network `/FT_Style_01/CreateBuilding_01/Building_002` (61 nodes, context Sop)

- dots: __dot3 ← fuse3 0 1; __dot4 ← subdivide2 0 1

#### `/FT_Style_01/CreateBuilding_01/Building_002/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../Building_001/BuildingMainOut

#### `/FT_Style_01/CreateBuilding_01/Building_002/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/scatter1` — `scatter::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=36)]: `npts` = 20 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/FT_Style_01/CreateBuilding_01/Building_002/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `transform1`; 1 ← `scatter1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `outputpieceattrib` = "on" · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/FT_Style_01/CreateBuilding_01/Building_002/fuse3` — `fuse::2.0`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.2 · `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/foreach_begin5` — `block_begin`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete16` — `delete`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=3347)]: `group` = outside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/divide1` — `divide`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/convert2` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/FT_Style_01/CreateBuilding_01/Building_002/ends1` — `ends`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/FT_Style_01/CreateBuilding_01/Building_002/foreach_end5` — `block_end`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = name · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/FT_Style_01/CreateBuilding_01/Building_002/reverse2` — `reverse`
- inputs: 0 ← `(__dot3)`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete17` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = inside · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/polyfill1` — `polyfill`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_002/groupexpression1` — `groupexpression`
- inputs: 0 ← `polyfill1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = @numvtx==3 · `mergeop1` = "replace"

#### `/FT_Style_01/CreateBuilding_01/Building_002/groupexpression2` — `groupexpression`
- inputs: 0 ← `groupexpression1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = grou2 · `snippet1` = @numvtx==5 · `mergeop1` = "replace"

#### `/FT_Style_01/CreateBuilding_01/Building_002/reverse3` — `reverse`
- inputs: 0 ← `groupexpression2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FT_Style_01/CreateBuilding_01/Building_002/color6` — `color`
- inputs: 0 ← `reverse3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/convert3` — `convert`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FT_Style_01/CreateBuilding_01/Building_002/fuse7` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.2 · `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/subdivide1` — `subdivide`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/FT_Style_01/CreateBuilding_01/Building_002/fuse8` — `fuse::2.0`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.2 · `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/polywire1` — `polywire`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=68)]: `radius` = 1 · `jointcorrect` = "on" · `maxscale` = 2 · `maxvalence` = 10 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/FT_Style_01/CreateBuilding_01/Building_002/fuse9` — `fuse::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/subdivide2` — `subdivide`
- inputs: 0 ← `fuse9`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/FT_Style_01/CreateBuilding_01/Building_002/color5` — `color`
- inputs: 0 ← `subdivide2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/attribtransfer1` — `attribtransfer`
- inputs: 0 ← `color6`; 1 ← `color5`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "primitive" · `dstgroups` = "" · `dstgrouptype` = "primitive" · `cardswitcher` = 1 1 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = "" · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 6 · `maxsamplecount` = 6 · `threshold` = "on" · `thresholddist` = 6 · `blendwidth` = 0 · `uniformbias` = 0.5

#### `/FT_Style_01/CreateBuilding_01/Building_002/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribtransfer1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/FT_Style_01/CreateBuilding_01/Building_002/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `attribpromote1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete20` — `delete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_255_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/BuildingSkin` — `attribcreate::2.0`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete19` — `delete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_002/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = WindowGlass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete21` — `delete`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3347)]: `group` = WindowGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/WindowFrame` — `attribcreate::2.0`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete22` — `delete`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3347)]: `group` = WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/sort2` — `sort`
- inputs: 0 ← `delete22`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/WindowsLit` — `grouprange`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete23` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_002/delete24` — `delete`
- inputs: 0 ← `WindowsLit`
- parms [defaults: consensus(n=3347)]: `group` = WindowsLit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FT_Style_01/CreateBuilding_01/Building_002/WindowGlassLit` — `attribcreate::2.0`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_002/merge5` — `merge`
- inputs: 0 ← `BuildingSkin`; 1 ← `WindowFrame`; 2 ← `WindowGlass`; 3 ← `WindowGlassLit`

#### `/FT_Style_01/CreateBuilding_01/Building_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FT_Style_01/CreateBuilding_01/Building_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvunwrap1`
- parms: `primdel` = Cd

#### `/FT_Style_01/CreateBuilding_01/Building_002/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_01/CreateBuilding_01/Building_002/color7` — `color`
- inputs: 0 ← `groupdelete4`
- parms: `group` = @name=BuildingSkin · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = @name=WindowFrame · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = @name=WindowGlass · `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/color10` — `color`
- inputs: 0 ← `color9`
- parms: `group` = @name=WindowGlassLit · `class` = 3 · `color` = 1 0.7105000019073486 0.42100000381469727 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/ExteriorSupports` — `attribcreate::2.0`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FT_Style_01/CreateBuilding_01/Building_002/color11` — `color`
- inputs: 0 ← `ExteriorSupports`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FT_Style_01/CreateBuilding_01/Building_002/merge4` — `merge`
- inputs: 0 ← `color10`; 1 ← `color11`

#### `/FT_Style_01/CreateBuilding_01/Building_002/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN -10` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FT_Style_01/CreateBuilding_01/Building_002/knife1` — `clip::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/FT_Style_01/CreateBuilding_01/Building_002/attribdelete2` — `attribdelete`
- inputs: 0 ← `knife1`
- parms: `primdel` = piece · `dtldel` = xform

#### `/FT_Style_01/CreateBuilding_01/Building_002/groupdelete5` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FT_Style_01/CreateBuilding_01/Building_002/normal2` — `normal` [display, render]
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 89 · `origifzero` = "on"

#### `/FT_Style_01/CreateBuilding_01/Building_002/output0` — `output`
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

### Network `/WallMod_001` (30 nodes, context Sop)

- dots: __dot1 ← polyextrude6 0 1

#### `/WallMod_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallMod_001/knife2` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)-1` 0 0 · `dir` = 1 0 0

#### `/WallMod_001/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)+1` 0 0 · `dir` = 1 0 0

#### `/WallMod_001/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)-1` 0 · `dir` = 0 1 0

#### `/WallMod_001/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/WallMod_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `ignoregroup` = 1 · `offset` = 1 · `filletshape` = "round" · `divisions` = 12

#### `/WallMod_001/edgeExapand` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on"

#### `/WallMod_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edgeExapand`
- parms [defaults: consensus(n=2149)]: `group` = edgeExapand · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/WallMod_001/delete6` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallMod_001/knife6` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallMod_001/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallMod_001/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)` 0 · `dir` = 0 1 0

#### `/WallMod_001/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife8/originy")` 0 · `dir` = 0 1 0

#### `/WallMod_001/merge6` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `knife9`

#### `/WallMod_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.3 · `inset` = 0.3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallMod_001/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallMod_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallMod_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WallMod_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallMod_001/WallMod_01_Walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_001/delete2` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallMod_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallMod_001/WallMod_01_Glass` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `WallMod_01_Glass`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallMod_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 0.1427335888147354 0.14290805160999298 0 · `s` = 0.726 0.726 0.726

#### `/WallMod_001/merge1` — `merge`
- inputs: 0 ← `WallMod_01_Walls`; 1 ← `uvtransform1`

#### `/WallMod_001/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallMod_001/WallMod_01` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_001/name2` — `name`
- inputs: 0 ← `WallMod_01`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = WallMod_01* · `group1` = WallMod_01 · `name1` = WallMod_01

#### `/WallMod_001/output0` — `output` [display, render]
- inputs: 0 ← `name2`
- parms: `outputidx` = 0

### Network `/WallMod_003` (21 nodes, context Sop)


#### `/WallMod_003/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/SC_Bld_tile_001.bgeo.sc · `index` = ƒ`$FF-ch("f1")`

#### `/WallMod_003/stash1` — `stash`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=26)]: `stash` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxLkAisEC3ZlcnRleGNvdW50JgQSUAsrBQ5wcmltaXRpdmVjb3VudCYFEuYCKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMDgtMTMgMTI6MjI6NTUmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBje06L8ATpU7AAAAAAAAIEHn+x/BAAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnFSAgICAgICAgNzQyIFBvbHlnb25zCisREWF0dHJpYnV0ZV9zdW1tYXJ5JhEnOyAgICAgMiB2ZXJ0ZXggYXR0cmlidXRlczoJdXYsIE4KICAgICAxIHBvaW50IGF0dHJpYnV0ZXM6CVAKfSsSCHRvcG9sb2d5JhJbKxMIcG9pbnRyZWYmE1srFAdpbmRpY2VzJhRAEvJQC2gAaQAMAAsAaQBqAA0ADABrAGwAEAAPAGwAbQARABAA1gCfABMAEgCfAG4AFAATAG4AbwAVABQAbwBwABYAFQBUAFUATwBQAFYAQQBNAE4AJwApACgAMwA0AB8AHgA0ADUAIgAfADUANgAkACIANgA3ACYAJAAbACcAJgAbAB0AKQAnAB0AHAAoACkAHAAGACUAKAAGAAUAIwAlAAUABAAgACMABAADACEAIAAwADEALAAqADEAMgAuACwAMgCUAZUBLgADAJYBlwEhAAIAAQAtAC8AAQAAACsALQA3ADkAOAAxADAAQAA/ADIAMQA/AD4AMwCUAZMBPQA0ADMAPQA8ADUANAA8ADsANgA1ADsAOgA3ADYAOgA5AEMAQgBBAFYARQBEAFUAVABGAEUAVABTAEcARgBTAFIASABHAFIAUQBJAEgAUQBQAEoASQBQAE8ATABLAE4ATQBXAAgABwBYAFgASQBKAFcAWAAHAB0AWQBZAEgASQBYAFkAHQAbAFoAWgBHAEgAWQBaABsAOABbAFsARgBHAFoAWwA4ABcAXABcAEUARgBbAFwAFwAYAF0AXQBEAEUAXABeABkAGgBfAF8AQgBDAF4ACQB2AHcAdwBLAEwAYABhACIAJABiAGIAJQAjAGEAYwAfACIAYQBhACMAIABjAGQAHgAfAGMAYwAgACEAZABlAC4AlQGYAZgBlwEvAGUAZgAsAC4AZQBlAC8ALQBmAGcAKgAsAGYAZgAtACsAZwAnACgAJQBiAGIAJAAmACcAgwCEAGwAawCEAKgAbQBsAG4AnwDeAAkACgCMAIsAcwBvAG4AcgB2AAkAiwCNAAgAVwCPAI4AiQCKAHQAcQBxAHQAdQB2AHgAdwB2AI0AkAB4AHkASgBPAHoAegBOAEsAeQB6AE8AVQB7AHsAVgBOAHoAewBVAEQAfAB8AEMAVgB7AHwARABdAH0AfQBeAEMAfAB9AF0AGAB+AH4AGQBeAH0AeQBLAHcAeAB4AFcASgB5AJEAkgCAAH8AkgCTAIEAgACTAJkBmgGBAJQAlQCDAIIAlQCWAIQAgwCWAKsA8gDgAK4AjgCGAIcAcABvAG8AcwB1AHEAcgBuAI8AkACKAIkAiAB1AHQAigCLAIwAhwCGAI0AiwCGAIgAjgCPAIkAhQCNAIgAigCQAAAAAQCSAJEAAQACAJMAkgACAJYBmQGTAAMABACVAJQABAAFAJYAlQAFAAYAqwCWAAYAHADpAOoAHQAHAK4A6AAHAAgAjgCuAFcAeACQAI8ApgCYAKAAsQCmAKcAqQCeANQA0wDSADwBPQGgAJgADQEOAaMAoQAWARcBpQCkAB8BIAGpAKcAKAEpAawAqgAxATIBnACtADIBMwGvAJwAOwE8AZgAsADdAN4AnwAMAdUAogDAAKcApgD6APsAqADxAPIAqwDnAOgArgCgAD0BPgGxALEAPgE/AbIAsgA/AUABswCzAEABQQGZAA0BoQC0AEQBRAG0ALUAQwFDAbUAtgBCAUIBtgCZAEEBowAOAQ8BtwC3AA8BEAG4ALgAEAERAbkAuQARARIBmgAWAaQAugAVARUBugC7ABQBFAG7ALwAEwETAbwAmgASAaUAFwEYAb0AvQAYARkBvgC+ABkBGgG/AL8AGgEbAZcAHwGnAMAAHgEeAcAAwQAdAR0BwQDCABwBHAHCAJcAGwGpACABIQHDAMMAIQEiAcQAxAAiASMBxQDFACMBJAGdACgBqgDGACcBJwHGAMcAJgEmAccAyAAlASUByACdACQBrAApASoByQDJACoBKwHKAMoAKwEsAcsAywAsAS0BmwAxAa0AzAAwATABzADNAC8BLwHNAM4ALgEuAc4AmwAtAa8AMwE0Ac8AzwA0ATUB0ADQADUBNgHRANEANgE3AZ4AOwGwANIAOgE6AdIA0wA5ATkB0wDUADgBOAHUAJ4ANwHXANYADQFEAdgA1wBEAUMB2QDYAEMBQgHaANkAQgFBAdsA2gBBAUAB3ADbAEABPwHdANwAPwE+Ad4A3QA+AT0B3wDeAD0BPAHgAN8APAE7AeEA4AA7AToB4gDhADoBOQHjAOIAOQE4AeQA4wA4ATcB5QDkADcBNgHmAOUANgE1AecA5gA1ATQB6ADnADQBMwHpAOgAMwEyAeoA6QAyATEB6wDqADEBMAHsAOsAMAEvAe0A7AAvAS4B7gDtAC4BLQHvAO4ALQEsAfAA7wAsASsB8QDwACsBKgHyAPEAKgEpAfMA8gApASgB9ADzACgBJwH1APQAJwEmAfYA9QAmASUB9wD2ACUBJAH4APcAJAEjAfkA+AAjASIB+gD5ACIBIQH7APoAIQEgAfwA+wAgAR8B/QD8AB8BHgH+AP0AHgEdAf8A/gAdARwBAAH/ABwBGwEBAQABGwEaAQIBAQEaARkBAwECARkBGAEEAQMBGAEXAQUBBAEXARYBBgEFARYBFQEHAQYBFQEUAQgBBwEUARMBCQEIARMBEgEKAQkBEgERAQsBCgERARABDAELARABDwHVAAwBDwEOAdYA1QAOAQ0BSAFFAUYBRwFUAUUBSAGiABIAVQFWARIAEQBkAVUBEQBtAGMBZAFtAKgAYgFjAagA+wBhAWIB+wD8AGABYQH8AP0AXwFgAf0A/gBeAV8B/gD/AF0BXgH/AAABXAFdAQABAQFbAVwBAQECAVoBWwECAQMBWQFaAQMBBAFYAVkBBAEFAVcBWAEFAaIAVgFXAUcBRgFlAWYBSAFHAWYBZwFJAUgBZwFoAUoBSQFoAWkBSwFKAWkBagFMAUsBagFrAU0BTAFrAWwBTgFNAWwBbQFPAU4BbQFuAVABTwFuAW8BUQFQAW8BcAFSAVEBcAFxAVMBUgFxAXIBVAFTAXIBcwFFAVQBcwF0AUYBRQF0AWUBVwFWAXUBdgFYAVcBdgF3AVkBWAF3AXgBWgFZAXgBeQFbAVoBeQF6AVwBWwF6AXsBXQFcAXsBfAFeAV0BfAF9AV8BXgF9AX4BYAFfAX4BfwFhAWABfwGAAWIBYQGAAYEBYwFiAYEBggFkAWMBggGDAVUBZAGDAYQBVgFVAYQBdQFmAWUBhAGDAWcBZgGDAYIBaAFnAYIBgQFpAWgBgQGAAWoBaQGAAX8BawFqAX8BfgFsAWsBfgF9AW0BbAF9AXwBbgFtAXwBewFvAW4BewF6AXABbwF6AXkBcQFwAXkBeAFyAXEBeAF3AXMBcgF3AXYBdAFzAXYBdQFlAXQBdQGEAYUBmwGcAYgBhgGJAYoBhwGLAY0BjgGMAY0BjwGFAY4BjwGdAZsBhQGQAZEBiQGGAQ4AkgGcAYcBDQBqAIUBiAFqAGkAjgGFAWkAaACMAY4BfwCAAI0BiwGAAIEAjwGNAYEAmgGdAY8BggCDAJEBkAGDAGsAiQGRAWsADwCKAYkBDwAOAIcBigGUATMAHgCVAZYBAgAvAJcBlAEyAD4AkwGYAZUBHgBkAGQAIQCXAZgBmQGUAIIAmgGWAQMAlACZAZsBhgGHAZwBnQGQAYYBmwGSAQ0AiAGcAZoBggCQAZ0BngEXADgAOQCfARgAFwCeAaABfgAYAJ8BoQEZAH4AoAGiARoAGQChAaMBkwE+AKQBpAE+AD8ApQGlAT8AQACmAacBPQCTAaMBqAE8AD0ApwGpATsAPACoAaoBOgA7AKkBqwE5ADoAqgGsAZ4BOQCrAa0BnwGeAawBrgGgAZ8BrQGvAaEBoAGuAbABogGhAa8B1wEWAhcC4AHgARcCGALfAd8BGAIZAt4B3gEZAhoC3QHjARsCHALiAeQBHQIbAuMB5QEeAh0C5AHmAR8CHgLlAecBIAIfAuYB6AEhAiAC5wHpASICIQLoAeoBIwIiAukBsQGyAbMBtAG1AbYBsgGxAbcBuAG2AbUBugEkAiUCtAG0AbMBvQG6Ab4BvwHAAcEBwQHAAcIBwwHDAcIBxAHFAcUBxAHGAccBxwHGAcgByQHJAcgBygHLAcsBygHMAc0BzQHMAc4BzwHrAewBzQHPAewB7QHLAc0B7QHuAckBywHuAe8BxwHJAe8B8AHFAccB8AHxAcMBxQHxAfIBwQHDAfIB4QG+AcEB0AGoAacB0QHRAbwBuwHQAdEBpwEEAhQCFAITArwB0QHSAdgB2QHTAdMBsQG0AdIB0wHZAdoB1AHUAbUBsQHTAdQB2gHbAdUB1QG3AbUB1AHVAdsB3AHWAdYBuQG3AdUB4gEcAiYCJgIkAroBvgG/Ab4BugG9AdkB2AHXAeAB2gHZAeAB3wHbAdoB3wHeAdwB2wHeAd0B4wHiAeEB8gHkAeMB8gHxAeUB5AHxAfAB5gHlAfAB7wHnAeYB7wHuAegB5wHuAe0B6QHoAe0B7AHqAekB7AHrAfMB9AH1AfYBuAG3AfYB9QG3AbkB8wH2AfcBEgATAPgB+AETABQA+QH5ARQAFQD6AfoBFQAWAPsB/AERABIA9wH9ARAAEQD8Af4BDwAQAP0B/wEOAA8A/gEAApIBDgD/AQECDQCSAQACAgIMAA0AAQIDAgsADAACAgQCpwGjAQUCBQKjAaQBBgIGAqQBpQEHAgcCpQGmAQgCCQKpAagBCgILAqoBqQEJAgwCqwGqAQsCDQKsAasBDAIOAq0BrAENAg8CrgGtAQ4CEAKvAa4BDwIRArABrwEQAhICuwG8ARMCFAIEAhYCJwInAiUCEwIUAhUCCgKoAdAB0AG7ARICFQIWAgQCBQIXAhcCBQIGAhgCGAIGAgcCGQIZAgcCCAIaAiQCEgITAiUCFQISAiQCJgLXAdgB0gHSAbQBJQInAkcCRAJFAkYCSAJDAkQCRwJJAkICQwJIAkoCQQJCAkkCSwJAAkECSgJMAj8CQAJLAk0CPgI/AkwCKAI9Aj4CTQJRAk4CTwJQAgkCCgI0AjUCCgIVAjMCNAIVAiYCMgIzAiYCHAIxAjICHAIbAjACMQIbAh0CLwIwAh0CHgIuAi8CHgIfAi0CLgIfAiACLAItAiACIQIrAiwCIQIiAioCKwIiAiMCKQIqAhECEAI7AjwCEAIPAjoCOwIPAg4COQI6Ag4CDQI4AjkCDQIMAjcCOAIMAgsCNgI3AgsCCQI1AjYCKgIpAigCTQIrAioCTQJMAiwCKwJMAksCLQIsAksCSgIuAi0CSgJJAi8CLgJJAkgCMAIvAkgCRwIxAjACRwJGAjICMQJOAlECMwIyAlECUAI0AjMCUAJPAjUCNAJFAkQCNgI1AkQCQwI3AjYCQwJCAjgCNwJCAkECOQI4AkECQAI6AjkCQAI/AjsCOgI/Aj4CPAI7Aj4CPQJGAkUCTwJOAjQCTwJFAjECRgJOAicCFgLXAdIBvgHhAeIBJgJJAUoBSAFKAUsBTAFIAUwBTQFOAUgBTgFPAVABSAFQAVEBUgFIAVIBUwFUAUgB4ADhAK4A4QDiAK4A4gDjAK4A4wDkAK4A5ADlAK4A5QDmAK4A5gDnAK4A6gDrAKsA6wDsAKsA7ADtAKsA7QDuAKsA7gDvAKsA7wDwAKsA8ADxAKsA8wD0AKgA9AD1AKgA9QD2AKgA9gD3AKgA9wD4AKgA+AD5AKgA+QD6AKgApQC9AKYAvQC+AKYAvgC/AKYAvwCXAKYAlwDCAKYAwgDBAKYAwQDAAKYABQEGAaIABgEHAaIABwEIAaIACAEJAaIACQEKAaIACgELAaIACwEMAaIA1gDXAJ8A1wDYAJ8A2ADZAJ8A2QDaAJ8A2gDbAJ8A2wDcAJ8A3ADdAJ8AnACvAM8ApgDPANAAmACmANAA0QCwAJgA0QCeANIAsACsAMkAygCqAMoAywDGAKoAywCbAMcAxgCbAM4AyADHAM4AzQCdAMgAzQDMAMUAnQDMAK0AxADFAK0AnADDAMQAnACmAKkAwwClALoApAClAKYAuwC6AKYAmgC8ALsApgC4ALkAmgCmAKMAtwC4AKYAtAChAKMApgC2ALUAtACmALMAmQC2AKYAsQCyALMAHAAdAOgA6QAGAOoAqwCFAIkAcQBuAIgAhgBvAHUA4ACOAIUA3wCWAPIA8wCEAPMAqACEAHMAcgBxAHUA3wCFAG4A3gBgAAoACQB3ADcAOAAbACYAogDVABIA1QDWABIAUABRAFIAUwBUAPUB9AFSArgBvQGzAVMCvwGzAbIBVAJTArIBtgFVAlQCtgG4AVYCVQK4AVICVwJWAlgCWQJnAmYCWQJaAmgCZwJaAlsCaQJoAlsCXAJqAmkCXAJdAmsCagJeAl8CbQJsAl8CYAJuAm0CYAJhAm8CbgJhAmICcAJvAmICYwJxAnACYwJkAnICcQJkAmUCcwJyAmUCWAJmAnMCAwICAnUCdAICAgECdgJ1AgECAAJ3AnYCAAL/AXgCdwL/Af4BeQJ4Av4B/QF6AnkC/QH8AXsCegL8AfcBfAJ7AvcB+AF9AnwC+AH5AX4CfQL5AfoBfwJ+AvoB+wGAAn8CdAJ1AoICgQJ1AnYCgwKCAnYCdwKEAoMCdwJ4AoUChAJ4AnkChgKFAnkCegKHAoYCegJ7AogChwJ7AnwCiQKIAnwCfQKKAokCfQJ+AosCigJ+An8CjAKLAn8CgAKNAowCiwGMAWgAfwBnACsAAABAAGcAQAAwADAAKgBnAPMBuQFSAvQBuQHWAVcCUgJoAAsAjwKOAgsAAwJ0Ao8CfwBoAI4CkAIAAJEAkgKRApEAfwCQApICQAAAAJECkwLdARoClQKUAhoCCAKWApUCCAKmAZcClgKmAUAAkwKXAvsBFgCYAoACFgBwAJkCmAJwAIcAmgKZAocAjACbApoCjAAKAJwCmwIaAKIBngKdAqIBsAGfAp4CsAERAqACnwIjAuoBogKhAkwATQCjApwCTQBBAKQCowJBAEIAnQKkAqUCVgJXAqYCpwJVAlYCpQKoAlQCVQKnAqkCUwJUAqgCqgK/AVMCqQKrAsABvwGqAqwCwgHAAasCrQLEAcIBrAKuAsYBxAGtAq8CyAHGAa4CsALKAcgBrwKxAswBygGwArICzgHMAbEC6wHPAc4BsgKzAqUCpgK0ArQCXQJcArMCtQKnAqUCswKzAlwCWwK1ArYCqAKnArUCtQJbAloCtgK3AqkCqAK2ArYCWgJZArcCuAKqAqkCtwK3AlkCWAK4ArkCqwKqArgCuAJYAmUCuQK6AqwCqwK5ArkCZQJkAroCuwKtAqwCugK6AmQCYwK7ArwCrgKtArsCuwJjAmICvAK9Aq8CrgK8ArwCYgJhAr0CvgKwAq8CvQK9AmECYAK+Ar8CsQKwAr4CvgJgAl8CvwLAArICsQK/Ar8CXwJeAsAC6gHrAbICwALAAl4CogLqAdYB3AGmAlcC3AHdAbQCpgLdAZQCXQK0AjwCPQLBAqACPQIoAsICwQIoAikCoQLCAo0CgALEAsMCgAKYAsUCxAKYApkCxgLFApkCmgLHAsYCmgKbAsgCxwKbApwCyQLIApwCowLKAskCowKkAssCygKkAp0CzALLAp0CngLNAswCngKfAs4CzQKfAqACzwLOAqACwQLQAs8CwQLCAtEC0ALCAqEC0gLRAqECogLTAtICogJeAtQC0wJeAmwC1QLUAmsCXQLXAtYCXQKUAtgC1wKUApUC2QLYApUClgLaAtkClgKXAtsC2gKXApMC3ALbApMCkQLdAtwCkQKSAt4C3QKSApAC3wLeApACjgLgAt8CjgKPAuEC4AKPAnQC4gLhAnQCgQLjAuICXV0rFQphdHRyaWJ1dGVzJhVbKxYQdmVydGV4YXR0cmlidXRlcyYWW1tbKxcFc2NvcGUmFysYBnB1YmxpYyYYKxkEdHlwZSYZKxoHbnVtZXJpYyYaKxsEbmFtZSYbKxwBTiYcKx0Hb3B0aW9ucyYdeyYZeyYZKx4Gc3RyaW5nJh4rHwV2YWx1ZSYfKyAGbm9ybWFsJiB9fV1bKyEEc2l6ZSYhEQMrIgdzdG9yYWdlJiIrIwhmcHJlYWwzMiYjKyQIZGVmYXVsdHMmJFsmIREBJiIrJQhmcHJlYWw2NCYlKyYGdmFsdWVzJiZAGgEAAAAAAAAAAF0mJlsmIREDJiImIysnCHBhZ2VzaXplJicSAAQrKAtyYXdwYWdlZGF0YSYoQBny8CEAAIA/uIkLM1S/wLMAAIA/uImLMgAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAFS/QLMAAIA/uImLMgAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/GefUswAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/SyHWsgAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgKOzQAAIA/AWKGtGlLPzQAAIA/n5+jtFGNWDMAAIA/qrHMsSgKOzQAAIA/gPSgMi8sgTQAAIA/AAAAAGtLPzQAAIA/AWKGtGlLPzQAAIA/gPSgMi8sgTQAAIA/n2mftpp4jzQAAIA/AAAAAGlLPzQAAIA/AAAAAGtLPzQAAIA/n2mftpp4jzQAAIA/cB7vtpNLPzQAAIA/AAAAgAAAAIAAAIA/AAAAAGlLPzQAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgP//fz8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACA7AQ1P/wENT8AAAAA7AQ1P/wENT8AAAAA7AQ1P/oENT8AAACA7AQ1P/oENT8AAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgP//f78AAAAAAAAAgAAAgL8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgP//f78AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAPBTU/eqssM9kENT/0BDU/YqusM/QENT/zBDU/JFbFMvMENT8OBTU/QVZFMtkENT8OBTU/AAAAgNkENT8PBTU/eqssM9kENT8OBTU/QVZFMtkENT8OBTU/AAAAANkENT8OBTU/AAAAgNkENT8OBTU/AAAAgNkENT8OBTU/AAAAANkENT8OBTU/AAAAANkENT8OBTU/AAAAgNkENT8OBTU/AAAAgNkENT8OBTU/AAAAANkENT8OBTU/AAAAANkENT8OBTU/AAAAgNkENT8OBTU/AAAAgNkENT8OBTU/AAAAANkENT8OBTU/AAAAANkENT8PBTU/AAAAgNkENT8OBTU/AAAAgNkENT8OBTU/AAAAANkENT8PBTU/AAAAANkENT8PBTU/AAAAgNkENT8PBTU/AAAAgNkENT8PBTU/AAAAANkENT8PBTU/AAAAANkENT8KBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb8IBTU/AAAAgOAENb8IBTU/AAAAgN4ENb8KBTU/AAAAgN4ENb8KBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb8IBTU/AAAAgN4ENb/zBDU/8wQ1PwAAAADzBDU/8wQ1PwAAAADzBDU/8wQ1PwAAAIDzBDU/8wQ1PwAAAIAMBTU/0///Puj//z76BDU/7P//PgAAAD/6BDU/6v//PgQAAD8MBTU/zv//Puz//z4IBTU/AAAAgN4ENT8HBTU/AAAAgN0ENT8IBTU/AAAAAN0ENT8KBTU/AAAAAN4ENT8KBTU/AAAAgN4ENT8IBTU/AAAAgN4ENT8KBTU/AAAAAN4ENT8KBTU/AAAAAN4ENT8IBTU/AAAAgN4ENT8IBTU/AAAAgOAENT8KBTU/AAAAAN4ENT8IBTU/AAAAAN4ENT8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAA7AQ1P/wENT8AAAAA7AQ1P/wENT8AAACA7AQ1P/wENT8AAACA7AQ1P/wENT8AAACA7AQ1P/wENT8AAACA7AQ1P/oENT8AAAAA7AQ1P/oENT8AAAAA7AQ1P/wENT8AAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAACOv1s/o1MDvwAAAICOv1s/o1MDvwAAAICcv1s/jFMDvwAAAICcv1s/jFMDvwAAAACcv1s/jFMDvwAAAACcv1s/jFMDvwAAAICOv1s/o1MDvwAAAICOv1s/o1MDvwAAAIAAAIA/Xt2/MwAAAAAAAIA/Xt2/MwAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/Xd2/MwAAAIAAAIA/Xt2/MwAAAAAAAIA/Xt0/NAAAAAAAAIA/Xt0/NAAAAAAAAIA/Xt2/MwAAAAAAAIA/Xt2/MwAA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gL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgP//fz8AAACAAAAAgAAAgD8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8OBTU/AAAAgNkENT8OBTU/AAAAgNkENT8OBTU/AAAAANkENT8OBTU/AAAAANkENT+cv1s/jFMDvwAAAACcv1s/jFMDvwAAAICpv1s/dVMDvwAAAICpv1s/dVMDvwAAAICpv1s/dVMDvwAAAICpv1s/dVMDvwAAAICcv1s/jFMDvwAAAICcv1s/jFMDvwAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/yLsUtQAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/uImLMgAAAIAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAIAAAIA/uIkLMwAAAAAAAIA/uIkLMwAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uIkLMwAAAAAAAIA/uIkLMwAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAACAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAAAAAgL8AAAAAAAAAAAAAgL8AAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAiBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8iBTU/AAAAgMYENb8hBTU/AAAAgMYENb8iBTU/AAAAgMYENb8iBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/i6ssM8cENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/VVZFMscENb8TBTU/fausM9QENb8hBTU/i6ssM8cENb8hBTU/VVZFMscENb8SBTU/RVbFMtMENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMcENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMYENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMcENb8hBTU/AAAAgMYENb8hBTU/AAAAgMYENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMYENb8hBTU/AAAAgMcENb8hBTU/AAAAgMcENb8hBTU/AAAAgMYENb8AAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAAAAAAAAAAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAIA/4buetDJNbbIAAIA/n5+jtFGNWDMAAIA/AWKGtGlLPzQAAIA/aFCHtAAAAIAAAIA/aFCHtAAAAIAAAIA/AWKGtGlLPzQAAIA/AAAAAGtLPzQAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAGtLPzQAAIA/AAAAAGlLPzQAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAGlLPzQAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/mfAfswAAAIAAAIA/SyHWsgAAAIAAAIA/n5+jtFGNWDMAAIA/4buetDJNbbIAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/SyHWsgAAAIAAAIA/mfAfswAAAIAAAIA/Uq0ftAAAAIAAAIA/GefUswAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/Uq0ftAAAAIAAAIA/Uq0ftAAAAIAAAIA/GefUswAAAAAAAIA/Uq0ftAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/Uq0ftAAAAIAAAIA/Uq0ftAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAFS/QLMAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uIkLMwAAAAAAAIA/uIkLMwAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uImLMgAAAAAAAIA/uIkLMwAAAAAAAIA/uIkLMwAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAACAAAAAgAAAgD8AAAAAAAAAgAAAgD8AAACAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAACAAAAAAAAAgD9m/3+/AAAAgDWhjLtm/3+/AAAAADWhjLtk/3+/AAAAADShjLtk/3+/AAAAgDShjLsAAAAAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgL8AAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD8AAAAAAAAAAAAAgD/JBDU/AAAAgB4FNb/KBDU/AAAAgB4FNb/KBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/KBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/JBDU/AAAAgB4FNb/KBDU/AAAAgB4FNb/KBDU/AAAAgB4FNb/KBDU/AAAAgB4FNb/KBDU/AAAAgB4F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AAD//38/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAD//38/AAAAAAAAAAAAAIA/AAAAAAAAAAD//38/AAAAAAAAAAD//38/AAAAAAAAAAAAAIA/AAAAAAAAAAD//38/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/W/yeNE9XPjMAAIA/AAAAAAAAAAAAAIA/chF4sFQUzTMAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/chF4sFQUzTMAAIA/AAAAAAAAAAD//38/AAAAAAAAAAAAAIA/chF4sFQUzTP//38/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/chF4sFQUzTMAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/chF4sFQUzTMAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/chF4sFQUzTMAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/chF4sFQUzTMAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAD//38/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgKOzQAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgKOzQAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgKOzQAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgKOzQAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgKOzQAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/qrHMsSgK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gD/CQ0c5AAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD/RchU5AAAAAAAAgD/RchU5AAAAAAAAgD8AAACAAAAAgAAAgD8AAACAAAAAgAAAgD/RchU5AAAAAAAAgD/RchU5AAAAAAAAgD8AAACAAAAAgAAAgD8AAAAAAAAAAAAAgD/RchU5AAAAAAAAgD/RchU5AAAAAAAAgD8AAAAAAAAAAAAAgD8AAACAAAAAgAAAgD/QchU5AAAAgAAAgD/RchU5AAAAAAAAgD8AAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAP/38/nZyvO23thDQAAIA/dDTvtQAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAGbNjDQAAIA/dDTvtQAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAACAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgP//f78AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgP//f78AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgP//f78AAACAAAAAAAAAgL8AAACAAAAAAAAAgL8AAAAAAAAAgP//f78AAAAAAAAAgAAAgL8AAACAAAAAAP//f78AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAAAAgL8AAACAAAAAAP//f78AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAAP//f78AAACAAAAAAAAAgL8AAAAAAAAAgAAAgL8AAAAAAAAAgAAAgL8AAACAAAAAgAAAgL8AAACAAAAAAP//f78AAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAAAAAAAAAAIA/mfAftAAAAIAAAIA/mfAftAAAAIAAAIA/AAAAgAAAAIAAAIA/mfAftAAAAIAAAIA/m3S1tAAAAIAAAIA/m3S1tAAAAIAAAIA/mfAftAAAAIAAAIA/m3S1tAAAAIAAAIA/nfhKtAAAAAAAAIA/nfhKtAAAAIAAAIA/m3S1tAAAAIAAAIA/nfhKtAAAAAAAAIA/AAAAAAAAAAAAAIA/AAAAgAAAAIAAAIA/nfhKtAAAAIAAAIA/AAAAAAAAAAAAAIA/YB5vtQAAAIAAAIA/AAAAgAAAAIAAAIA/AAAAgAAAAIAAAIA/YB5vtQAAAIAP/38/JJivO08durMAAIA/AAAAgE2WC7QAAIA/AAAAgAAAAIAAAACAAACAvwAAAAAAAACAAACAvwAAAIAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAAAA//9/vwAAAAAAAACAAACAvwAAAIAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAA//9/vwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAA//9/vwAAAAAAAACAAACAvwAAAIAAAAAAAACAvwAAAAAAAACAAACAvwAAAIAAAACAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAACAAACAvwAAAIAAAACAAACAvwAAAIAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAACAAACAvwAAAAAAAACAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAACAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAACAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAACAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAACAAACAvwAAAAAAAACAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAACAAACAvwAAAAAAAAAAAACAvwAAAAAAAAAAAACAvwAAAIAAAAAAAACAvwAAAIAAAAAAAACAPwAAAAAAAACAAACAP2lLP7MAAACAAACAP2lLP7MAAACAAACAPwAAAIAAAACAAACAP2lLP7MAAACAAACAP/5hp7MAAACAAACAP/1hp7MAAACAAACAP2lLP7MAAACAAACAP/5hp7MAAACA//9/P5wCsrMAAACAAACAP54CsrMAAACAAACAP/1hp7MAAACA//9/P5wCsrMAAAAAAACAP62MVLMAAACAAACAP6yMVLMAAACAAACAP54CsrMAAAAAAACAP62MVLMAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAP6yMVLMAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAAAAAACAPwAAAAAAAACA//9/PwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAACA//9/PwAAAIAAAAAAAACAPwAAAAAAAAAA//9/PwAAAAAAAACAAACAPwAAAIAAAACA//9/PwAAAIAAAAAA//9/PwAAAAAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAAAAAAAAAACAPwAAAIAAAACAAACAPwAAAIAAAACAAACAPwAAAIAAAAAAAACAPwAAAIAAAACA//9/PwAAAAAAAACAAACAPwAAAIAAAACAAACAPwAAAID9ioY5AAAAAAAAgD/RchU5AAAAAAAAgD/QchU5AAAAgAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAAAAgD/RchU5AAAAAAAAgD/RchU5AAAAAAAAgD/9ioY5AAAAAAAAgD/9ioY5AAAAAP//fz/RchU5AAAAAAAAgD/RchU5AAAAAAAAgD/9ioY5AAAAAAAAgD/9ioY5AAAAAP//fz/RchU5AAAAAAAAgD/RchU5AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz/CQ0c5AAAAAAAAgD/RchU5AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz/ScpU5AAAAgP//fz/CQ0c5AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz/RcpU5AAAAgP//fz/ScpU5AAAAgP//fz/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz/ScpU5AAAAgAAAgD/RcpU5AAAAgP//fz/9ioY5AAAAAP//fz/9ioY5AAAAAAAAgD/RcpU5AAAAgAAAgD/ScpU5AAAAgAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAAAAgD/RcpU5AAAAgAAAgD/RcpU5AAAAgAAAgD/9ioY5AAAAAAAAgD/9ioY5AAAAAAAAgD/RcpU5AAAAgAAAgD/RcpU5AAAAgAAAgD/9ioY5AAAAAAAAgD/9ioY553IVOQAAgD/RcpU5AAAAgAAAgD/RcpU5AAAAgAAAgD/9ioY5AAAAAAAAgD8AiwY56HKVOQAAgD/RchU5AAAAgAAAgD/RcpU5AAAAgAAAgD/9ioY553IVOQAAgD8AAACA//9/PwAAAAAAAAAAAACAPwAAAAAAAACAAACAPwAAAIAAAACA//9/PwAAAIASpy05AAAAAAAAgD/9ioY5AAAAAAAAgD/9ioY5AAAAAP//fz8Tpy05AAAAAAAAgD8Tpy05AAAAAAAAgD+qD9g4AAAAAAAAgD+qD9g4AAAAAAAAgD8Spy05AAAAAAAAgD8Spy05AAAAAAAAgD/9ioY5AAAAAAAAgD/9ioY5AAAAAAAAgD8Spy05AAAAAAAAgD8Spy05AAAAAAAAgD+qD9g4AAAAAAAAgD+oD9g4AAAAAAAAgD8Spy05AAAAAAAAgD8Tpy05AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAAAAgD8Spy05AAAAAAAAgD8Spy05AAAAAAAAgD+oD9g4AAAAAAAAgD+oD9g4AAAAAAAAgD8Tpy05AAAAAAAAgD8Upy05AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz8Tpy05AAAAAAAAgD8Tpy05AAAAAAAAgD+oD9g4AAAAAAAAgD+qD9g4AAAAAAAAgD8Upy05AAAAAAAAgD8Spy05AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz8Upy05AAAAAAAAgD8Upy05AAAAAAAAgD+qD9g4AAAAAAAAgD+oD9g4AAAAAAAAgD8Spy05AAAAAAAAgD8Spy05AAAAAAAAgD/9ioY5AAAAAP//fz/9ioY5AAAAAP//fz8Spy05AAAAAAAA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Sb8S5rlAT3ARwaRsSb+QA7NAT3ARwaRsSb9tJq9AT3ARwaRsSb+Sf5VAT3ARwaRsSb8gE49AT3ARwaRsSb+3Do1AT3ARwaRsSb/jFjNAT3ARwaRsSb+JRe4/T3ARwaRsSb/wtOU/T3ARwaRsSb+Yshc/T3ARwaRsSb9+8wU/T3ARwaZsSb+gpOk+KXARwQDIaDqgpOk+kKntwADIaDqgpOk+VoL2wAAAALQAAAAAAAAAAABocDsAAAAA3b9qvwBocDsAAAAA3lWHvwBocDsAAAAA01AZwABocDsAAAAAtvZuwABocDsAAAAAAgaewABocDsAAAAATk6iwABocDsAAAAAdHKkwABocDsAAAAAGv3KwABocDsAAAAAQCHNwABocDsAAAAAxCPPwABocDsAAAAAsoriwADBhjsAAAAARJfswABOlTsAAAAAXantwABOlTsAAAAAiYL2wADBhjsAAAAAopT3wABocDsAAAAA8ez/wABqcDsAAAAAVHARwQAAgDQAAAAA5/sfwQAAgDQAACBB5/sfwQAAgDQAACBBpHARwQAAgDQAACBB6ez/wAAAgDQAACBBaJT3wAAAgDQAACBBfJfswAAAgDQAACBBuIriwAAAgDQAACBBZkXPwAAAgDQAACBBTk6iwAAAgDQAACBBAgaewAAAgDQAACBB6jxuwAAAQDUAACBBkKsYwAAAQDUAACBB3lWHvwAAQDUAACBB3b9qvwAAQDUAACBBAAAAAF1dXV1dKy4KcHJpbWl0aXZlcyYuW1tbJhkrLwNwX3ImL11bKzADc192JjARACsxA25fcCYxEuYCKzIDcl92JjJAElgEAAoAAwABAAQABAADAAEABAAMAAMAAQAEAB0AAwABAAQAEQADAAEABAAFAAMAAgAEABIAAwACAAQAAQADAAIABAARAAMAAQAEAAkAAwAGAAQAaQADAAEABACbAAMAAQAEADQAAwABAAQAMQADAAIABAACAAMAAQAEAAUAAwAqAAQADQADAAEABAAJAAMAAQAEAAQAAwABAAQABAADAAIABQABAAQALQADAAIABABnAF1dXScFaW5kZXhbJw5pbnRlZ2VyZW50cmllc3t9Jw1zdHJpbmdlbnRyaWVze30nEWludGVnZXJrZXllbnRpcmVze30nEHN0cmluZ2tleWVudHJpZXN7fV0nDWluZGV4cG9zaXRpb24UZgAAAAAAAABd

#### `/WallMod_003/transform6` — `xform`
- inputs: 0 ← `stash1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/WallMod_003/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WallMod_003/edit1` — `edit`
- inputs: 0 ← `transform7`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-599 677-704" · `grouptype` = "points" · `t` = 0 0 0.34344059228897095 · `s` = 1 1 1 · `p` = -2.1457672119140625e-6 0.015941381454467773 -1.1434406042099 · `leadislandhint` = 704 · `distmetric` = "surface"

#### `/WallMod_003/group1` — `groupcreate`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "556-557 568 123 574-577 571-573 569-570 125 558-567 124 136 535-541" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_003/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "371-372 443 452 368-370 416-417" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_003/group3` — `groupcreate`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "312-315 335 310-311 334" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_003/group4` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "60-65 72-73 10" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_003/EdgeConn` — `groupcreate`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p619-605-660-661-662-663-659-657-658-656-654-655-628 p641-628 p620-606-674-673 p672-705-706-673 p669-670-671-672 p668-675-676-669 p640-664-665-666-667-668 p640-653" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_003/color1` — `color`
- inputs: 0 ← `EdgeConn`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallMod_003/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = group1 · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallMod_003/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = group2 · `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallMod_003/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = group3 · `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallMod_003/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = group4 · `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallMod_003/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallMod_003/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `separatoredges` = EdgeConn · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/WallMod_003/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallMod_003/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/WallMod_003/OUT` — `null` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallMod_003/SC_BldTile_001` — `rop_fbx`
- inputs: 0 ← `OUT`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/buildingTiles/$OS/$OS.fbx

### Network `/WallMod_002` (31 nodes, context Sop)

- dots: __dot1 ← polyextrude6 0 1

#### `/WallMod_002/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WallMod_002/knife2` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)-1` 0 0 · `dir` = 1 0 0

#### `/WallMod_002/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)+1` 0 0 · `dir` = 1 0 0

#### `/WallMod_002/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)-1` 0 · `dir` = 0 1 0

#### `/WallMod_002/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife4/originy")` 0 · `dir` = 0 1 0

#### `/WallMod_002/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `ignoregroup` = 1 · `offset` = 4.033176156304698 · `filletshape` = "round" · `divisions` = 12

#### `/WallMod_002/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `rad` = 4 4 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/WallMod_002/edgeExapand` — `groupcreate`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on"

#### `/WallMod_002/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edgeExapand`
- parms [defaults: consensus(n=2149)]: `group` = edgeExapand · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/WallMod_002/delete6` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallMod_002/knife6` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallMod_002/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-(ch("../grid1/sizex")*0.5)` 0 0 · `dir` = 1 0 0

#### `/WallMod_002/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)` 0 · `dir` = 0 1 0

#### `/WallMod_002/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife8/originy")` 0 · `dir` = 0 1 0

#### `/WallMod_002/merge6` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `knife9`

#### `/WallMod_002/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.3 · `inset` = 0.3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WallMod_002/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallMod_002/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallMod_002/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WallMod_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallMod_002/WallMod_01_Walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_002/delete2` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = Glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallMod_002/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallMod_002/WallMod_01_Glass` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `WallMod_01_Glass`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WallMod_002/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 0.1427335888147354 0.14290805160999298 0 · `s` = 0.726 0.726 0.726

#### `/WallMod_002/merge1` — `merge`
- inputs: 0 ← `WallMod_01_Walls`; 1 ← `uvtransform1`

#### `/WallMod_002/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallMod_002/WallMod_01` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallMod_002/name2` — `name`
- inputs: 0 ← `WallMod_01`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = WallMod_01* · `group1` = WallMod_01 · `name1` = WallMod_01

#### `/WallMod_002/output0` — `output` [display, render]
- inputs: 0 ← `name2`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/FT_Style_02/group_if_prim_is_a_square` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
float l2 = distance(p0, p2);
float l3 = distance(p0, p3);

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    w = l2;
    h = l3;
}else if (l2 == diag){
    w = l1;
    h = l3;
    
}else{
    w = l1;
    h = l2;
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}
```

### `/FT_Style_02/asign_instance_id` · `snippet` (attribwrangle)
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

### `/FT_Style_02/group_if_prim_is_a_square1` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
float l2 = distance(p0, p2);
float l3 = distance(p0, p3);

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    w = l2;
    h = l3;
}else if (l2 == diag){
    w = l1;
    h = l3;
    
}else{
    w = l1;
    h = l2;
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}
```

### `/FT_Style_02/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/FT_Style_02/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/FT_Style_02/attribwrangle1` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("Seed_Windows_Lit"));
v@Cd=vector(chramp('Windows_Lit', r));
```

### `/FT_Style_01/CreateBuilding_01/Building_002/attribwrangle1` · `snippet` (attribwrangle)
```c
// Read the primitive color
vector color = prim(0, "Cd", @primnum);

// Manually round the color components to nearest integers (0–255)
int r = int(floor(color.r * 255 + 0.5));
int g = int(floor(color.g * 255 + 0.5));
int b = int(floor(color.b * 255 + 0.5));

// Convert to string
string r_str = itoa(r);
string g_str = itoa(g);
string b_str = itoa(b);

// Create group name from color components
string group_name = sprintf("Cd_%s_%s_%s", r_str, g_str, b_str);

// Assign current primitive to that group
setprimgroup(0, group_name, @primnum, 1);
```
