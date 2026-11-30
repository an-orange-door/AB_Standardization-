# RooftopProcessor 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingHelpers/AB.RooftopProcessor.1.0.hda`
- extracted: `C:/abtmp/mx/RooftopProcessor_1.0/AB_8_8Sop_1RooftopProcessor_8_81.0`
- operator: `AB::RooftopProcessor::1.0` label "RooftopProcessor"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 109
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`delete` 17, `block_end` 9, `block_begin` 9, `null` 8, `object_merge` 6, `output` 5, `groupcreate` 5, `attribwrangle` 4, `merge` 4, `divide` 3, `attribcreate::2.0` 3, `attribdelete` 3, `xform` 2, `fuse::2.0` 2, `blast` 2, `xformbyattrib` 2, `copytopoints::2.0` 2, `attribpromote` 2, `subdivide` 2, `sort` 2, `grouprange` 2, `groupdelete` 2, `polyextrude::2.0` 1, `grouppromote` 1, `groupexpression` 1, `clean` 1, `facet` 1, `color` 1, `subnet` 1, `normal` 1, `measure::2.0` 1, `AB::AntennaGenerator::3.0` 1, `attribrandomize` 1, `AB::WaterTankGenerator::2.0` 1

## Nested HDA types used

- `AB::AntennaGenerator::3.0` ×1
- `AB::WaterTankGenerator::2.0` ×1

## Networks

### Network `/ (asset root)` (53 nodes, context Sop)


#### `/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoofPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/AntennaGenerator1` — `AB::AntennaGenerator::3.0`
- nested HDA instance, locked (matches definition)

#### `/ProcessPoints` — `subnet`

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `ProcessPoints`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 7 · `selectoffset1` = 4

#### `/delete2` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `delete2`
- parms: `name` = pscale · `min` = 0.3 0 0 0 · `valuetype` = "float" · `values` = 4 · `seed` = 2761 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/foreach_begin6` — `block_begin`
- inputs: 0 ← `attribrandomize1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `AntennaGenerator1`; 1 ← `foreach_begin6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end8` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/WaterTankGenerator1` — `AB::WaterTankGenerator::2.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm` = 

#### `/null1` — `null`
- inputs: 0 ← `ProcessPoints` (out 3)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_begin7` — `block_begin`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `WaterTankGenerator1`; 1 ← `foreach_begin7`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end9` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/merge1` — `merge`
- inputs: 0 ← `foreach_end8`; 1 ← `foreach_end9`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = "height width"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/divide1` — `divide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 3 5 ƒ`ch("sizex")` · `removesh` = "off"

#### `/BorderIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Border

#### `/blast48` — `blast`
- inputs: 0 ← `BorderIn2`
- parms [defaults: consensus(n=1024)]: `group` = border · `grouptype` = "guess" · `negate` = "off"

#### `/divide2` — `divide`
- inputs: 0 ← `blast48`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `fixsharededges` = "off" · `removesh` = "on"

#### `/facet2` — `facet`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/divide_DefineLargeSize` — `divide`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/Ngons` — `groupexpression`
- inputs: 0 ← `divide_DefineLargeSize`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = @numvtx>4 · `mergeop1` = "replace"

#### `/LargeSize` — `null`
- inputs: 0 ← `Ngons`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete20` — `delete`
- inputs: 0 ← `LargeSize`
- parms [defaults: consensus(n=3347)]: `group` = Ngons · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.1 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/clean1` — `clean`
- inputs: 0 ← `divide1`
- parms: `fusepts` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/group9` — `groupcreate`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=2338)]: `groupname` = border · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `unshared` = "on"

#### `/grouppromote3` — `grouppromote`
- inputs: 0 ← `group9`
- parms [defaults: consensus(n=4)]: `promotions` = 1 · `enable1` = "on" · `fromtype1` = "auto" · `totype1` = "prims" · `group1` = border · `newname1` = "" · `preserve1` = "off" · `onlyboundary1` = "off" · `includeunshared1` = "on" · `includecurveunshared1` = "on" · `useconnectivityattrib1` = "off" · `connectivityattrib1` = uv · `primsbyattribbndpts1` = "off" · `onlyfull1` = "off" · `onlyprimsedge1` = "off" · `removedegen1` = "off" · `toattrib1` = "off"

#### `/BorderIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Border

#### `/blast49` — `blast`
- inputs: 0 ← `BorderIn1`
- parms [defaults: consensus(n=1024)]: `group` = border · `grouptype` = "guess" · `negate` = "on"

#### `/BorderIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../NgonsOut

#### `/delete23` — `delete`
- inputs: 0 ← `BorderIn3`
- parms [defaults: consensus(n=3347)]: `group` = Ngons · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Square

#### `/delete5` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofForProcessingOut

#### `/merge4` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete23`; 2 ← `blast49`; 3 ← `object_merge2`

#### `/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `deleteallcolorattribs` = "on" · `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `color1`

#### `/Square` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete6` — `delete`
- inputs: 0 ← `Square`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofForProcessingOut` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofRemainsOut` — `null`
- inputs: 0 ← `transformbyattrib2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Border` — `null`
- inputs: 0 ← `grouppromote3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete24` — `delete`
- inputs: 0 ← `Ngons`
- parms [defaults: consensus(n=3347)]: `group` = Ngons · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/NgonsOut` — `null`
- inputs: 0 ← `delete24`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ProcessPoints` (55 nodes, context Sop)

- dots: __dot2 ← attribwrangle2 0 1

#### `/ProcessPoints/RoofForProcessingIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../RoofForProcessingOut

#### `/ProcessPoints/delete4` — `delete`
- inputs: 0 ← `RoofForProcessingIn`
- parms [defaults: consensus(n=3347)]: `group` = square · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `delete4`

#### `/ProcessPoints/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = SubDiv · `type1` = "int" · `value1v` = ƒ`int(rand($PT)*3)` 0 0 0 · `string1` = ""

#### `/ProcessPoints/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessPoints/subdivide1` — `subdivide`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = ƒ`prim("../foreach_begin3", 0, "SubDiv", 0)` · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/ProcessPoints/foreach_end4` — `block_end`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/ProcessPoints/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/ProcessPoints/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_begin2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`

#### `/ProcessPoints/foreach_end2` — `block_end`
- inputs: 0 ← `magic1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessPoints/attribpromote1` — `attribpromote`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/ProcessPoints/normal1` — `normal`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ProcessPoints/foreach_begin4` — `block_begin`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/ProcessPoints/IN1` — `null`
- inputs: 0 ← `foreach_begin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessPoints/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Width · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN1", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessPoints/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Depth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN1", D_ZSIZE)` 0 0 0 · `string1` = ""

#### `/ProcessPoints/foreach_end5` — `block_end`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessPoints/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/ProcessPoints/measure1` — `measure::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/ProcessPoints/foreach_end6` — `block_end`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/ProcessPoints/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end6`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `small_min` = 1 · `small_max` = 9 · `med_min` = 9 · `med_max` = 39 · `large_min` = 40
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `small_min`, `small_max`, `med_min`, `med_max`, `large_min`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/ProcessPoints/delete24` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=small · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/delete25` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=medium · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/delete26` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = @name=large · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/sort1` — `sort`
- inputs: 0 ← `delete24`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/ProcessPoints/SmallGrps` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3 · `selectoffset1` = 3

#### `/ProcessPoints/delete6` — `delete`
- inputs: 0 ← `SmallGrps`
- parms [defaults: consensus(n=3347)]: `group` = SmallGrps · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/subdivide2` — `subdivide`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/ProcessPoints/ExtraSmall` — `groupcreate`
- inputs: 0 ← `subdivide2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPoints/delete7` — `delete`
- inputs: 0 ← `SmallGrps`
- parms [defaults: consensus(n=3347)]: `group` = SmallGrps · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/Small` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPoints/merge1` — `merge`
- inputs: 0 ← `ExtraSmall`; 1 ← `Small`

#### `/ProcessPoints/Medium` — `groupcreate`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPoints/Large` — `groupcreate`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPoints/merge6` — `merge`
- inputs: 0 ← `merge1`; 1 ← `Medium`; 2 ← `Large`

#### `/ProcessPoints/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge6`
- parms: `ptdel` = "Depth Width N height width"

#### `/ProcessPoints/foreach_begin11` — `block_begin`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/ProcessPoints/magic2` — `attribwrangle`
- inputs: 0 ← `foreach_begin11`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`

#### `/ProcessPoints/foreach_end7` — `block_end`
- inputs: 0 ← `magic2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin11 · `templatepath` = ../foreach_begin11

#### `/ProcessPoints/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/ProcessPoints/foreach_begin10` — `block_begin`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end14

#### `/ProcessPoints/transform11` — `xform`
- inputs: 0 ← `foreach_begin10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessPoints/fuse10` — `fuse::2.0`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/ProcessPoints/foreach_end14` — `block_end`
- inputs: 0 ← `fuse10`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin10 · `templatepath` = ../foreach_begin10

#### `/ProcessPoints/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end14`
- parms: `vtxdel` = "Cd uv" · `primdel` = "Cd SubDiv area name"

#### `/ProcessPoints/sort2` — `sort`
- inputs: 0 ← `attribdelete2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/ProcessPoints/groupdelete1` — `groupdelete`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=1061)]: `group1` = "SmallGrps horizontal square vertical"

#### `/ProcessPoints/delete1` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = ExtraSmall · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/output0` — `output`
- inputs: 0 ← `delete1`
- parms: `outputidx` = 0

#### `/ProcessPoints/delete8` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = Small · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/output1` — `output`
- inputs: 0 ← `delete8`
- parms: `outputidx` = 1

#### `/ProcessPoints/delete9` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = Medium · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/output2` — `output`
- inputs: 0 ← `delete9`
- parms: `outputidx` = 2

#### `/ProcessPoints/delete10` — `delete` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = Large · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ProcessPoints/output3` — `output`
- inputs: 0 ← `delete10`
- parms: `outputidx` = 3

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

### `/ProcessPoints/magic1` · `snippet` (attribwrangle)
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

### `/ProcessPoints/attribwrangle2` · `snippet` (attribwrangle)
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

### `/ProcessPoints/magic2` · `snippet` (attribwrangle)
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
