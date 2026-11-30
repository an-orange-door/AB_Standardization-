# WoodenPierGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/SetDressing/AB.WoodenPierGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/WoodenPierGenerator_1.0/AB_8_8Sop_1WoodenPierGenerator_8_81.0`
- operator: `AB::WoodenPierGenerator::1.0` label "AB Wooden Piers"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 75
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `PostColor` "Post Color" color size 3 · default `0.377 0.2262 0.0754` · range `0 1`
- `BandColor` "Band Color" color size 3 · default `0.075 0.3 0.3` · range `0 1`
- `Pier_Clor` "Pier Color" color size 3 · default `0.435 0.281995 0.08787` · range `0 1`

## Node type census

`parameter` 10, `xform` 5, `groupcreate` 4, `knife` 4, `polyextrude::2.0` 3, `color` 3, `merge` 3, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `aanoise` 2, `vectofloat` 2, `add` 2, `texture` 2, `block_begin` 2, `polybevel::3.0` 2, `copyxform` 2, `floattovec` 1, `uvcoords::2.0` 1, `rampparm` 1, `luminance` 1, `line` 1, `convert` 1, `primitive` 1, `carve` 1, `fuse::2.0` 1, `connectivity` 1, `block_end` 1, `divide` 1, `maskbyfeature` 1, `normal` 1, `blast` 1, `edit` 1, `tube` 1, `uvunwrap` 1, `attribpromote` 1, `attribdelete` 1, `output` 1, `delete` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (50 nodes, context Sop)


#### `/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = 100 · `points` = 100 · `order` = 4

#### `/uvtexture3` — `texture`
- inputs: 0 ← `line5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/convert4` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/attribvop8` — `attribvop`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = -2 -2 -2 · `amp` = 3.2999999999999998 · `rough` = 0
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`

#### `/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = 1 · `height` = 6 · `rows` = 16 · `cols` = 24

#### `/BottomDelete` — `groupcreate`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/delete1` — `delete`
- inputs: 0 ← `BottomDelete`
- parms [defaults: consensus(n=3347)]: `group` = BottomDelete · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.0320724306761919 · `filletshape` = "round" · `divisions` = 1

#### `/transform2` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/knife1` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../tube1/height")-.3` 0 · `dir` = 0 1 0

#### `/knife2` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../tube1/height")-.3` 0 · `dir` = 0 1 0

#### `/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../tube1/height")-.6` 0 · `dir` = 0 1 0

#### `/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `knife4`

#### `/post` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color9` — `color`
- inputs: 0 ← `post`
- parms: `color` = ƒ`ch("../PostColorr")` ƒ`ch("../PostColorg")` ƒ`ch("../PostColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../tube1/height")-.6` 0 · `dir` = 0 1 0

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.029999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/color8` — `color`
- inputs: 0 ← `polyextrude3`
- parms: `color` = ƒ`ch("../BandColorr")` ƒ`ch("../BandColorg")` ƒ`ch("../BandColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/band` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge6` — `merge`
- inputs: 0 ← `color9`; 1 ← `band`

#### `/transform3` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform7` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -2.1000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/uvtexture4` — `texture`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop9` — `attribvop`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 0.29999999999999999 0.29999999999999999 0.29999999999999999 · `ramp2interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `freq`, `offset`, `rough`, `noisetype`

#### `/carve1` — `carve`
- inputs: 0 ← `attribvop8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/primitive1` — `primitive`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=73)]: `s` = 0.93400000000000005 0.93400000000000005 0.93400000000000005 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 11.038284301757812 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 6 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/blast2` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = 65 · `negate` = "off"

#### `/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 64 · `grouptype` = "prims" · `t` = -0.03264617919921875 0 0 · `s` = 0.97384855163819739 1 1 · `p` = 66.521469116210938 0 -3 · `leadislandhint` = 64 · `distmetric` = "surface"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/connectivity3` — `connectivity`
- inputs: 0 ← `polyextrude2`

#### `/foreach_begin8` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `foreach_begin8`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.017999999999999999 · `filletshape` = "round" · `divisions` = 1

#### `/foreach_end9` — `block_end`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin8 · `templatepath` = ../foreach_begin8

#### `/divide1` — `divide`
- inputs: 0 ← `foreach_end9`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 1 1 1 · `removesh` = "off"

#### `/normal4` — `normal`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/maskbyfeature1` — `maskbyfeature`
- inputs: 0 ← `normal4`
- parms: `outputfolder` = 0 · `combinedmaskattrib` = Cd · `directionfolder` = 0 · `enabledirection` = "off" · `shadows` = 0 · `castshadows` = "off" · `shadowsamplefolder` = 0 · `ambientocclusion` = 0 · `enableao` = "on" · `aosamples` = 100 · `aobias` = 0.71799999999999997 · `aobluriterations` = 40 · `aoadvancedfolder` = 0 · `remapfolder` = 0 · `distfallofframp1pos` = 0 · `distfallofframp1value` = 1 · `distfallofframp1interp` = "bezier" · `distfallofframp2pos` = 0.5 · `distfallofframp2value` = 0 · `distfallofframp2interp` = "bezier" · `distfallofframp3pos` = 1 · `distfallofframp3value` = 0 · `distfallofframp3interp` = "bezier" · `combinedramp1pos` = 0 · `combinedramp1value` = 0 · `combinedramp1interp` = "linear" · `combinedramp2pos` = 1 · `combinedramp2value` = 1 · `combinedramp2interp` = "linear" · `directionramp1pos` = 0 · `directionramp1value` = 0 · `directionramp1interp` = "linear" · `directionramp2pos` = 1 · `directionramp2value` = 1 · `directionramp2interp` = "linear" · `shadowramp1pos` = 0 · `shadowramp1value` = 0 · `shadowramp1interp` = "linear" · `shadowramp2pos` = 1 · `shadowramp2value` = 1 · `shadowramp2interp` = "linear" · `aoramp1pos` = 0 · `aoramp1value` = 0 · `aoramp1interp` = "linear" · `aoramp2pos` = 1 · `aoramp2value` = 1 · `aoramp2interp` = "linear"

#### `/color7` — `color`
- inputs: 0 ← `maskbyfeature1`
- parms: `color` = ƒ`ch("../Pier_Clorr")` ƒ`ch("../Pier_Clorg")` ƒ`ch("../Pier_Clorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/foreach_begin8_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end9

#### `/copy1` — `copyxform`
- inputs: 0 ← `attribvop9`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 8 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 14.281000000000001 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/copy2` — `copyxform`
- inputs: 0 ← `copy1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 -6.0999999999999996 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/merge4` — `merge`
- inputs: 0 ← `color7`; 1 ← `copy2`

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.20000000000000001

#### `/transform10` — `xform`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=3618)]: `t` = 3.5499577522277828 -0.19751602411270142 9.8886489868164062 · `r` = 0 89.891152779274776 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0.084148536794383944 0.1999999582767486 -1.0000000171591026 · `prexform_t` = -1.0839868889977513 0 0.91395189093839946

#### `/attribpromote3` — `attribpromote`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/attribdelete8` — `attribdelete`
- inputs: 0 ← `attribpromote3`
- parms: `primdel` = class

#### `/transform1` — `xform`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=3618)]: `t` = -0.61817902326583862 0 72.986961364746094 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/attribvop8` (13 nodes, context Vop)


#### `/attribvop8/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop8/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop8/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 119 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/attribvop8/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 119 · `rough` = 0.5

#### `/attribvop8/vectofloat2` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/attribvop8/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat2`

#### `/attribvop8/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/attribvop8/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/attribvop9` (11 nodes, context Vop)


#### `/attribvop9/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop9/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop9/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop9/uvcoords1` — `uvcoords::2.0`

#### `/attribvop9/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 3)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop9/luminance1` — `luminance`
- inputs: 0 ← `ramp1`

#### `/attribvop9/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.083000000000000004 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop9/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/attribvop9/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `luminance1`; 4 ← `rough`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.083000000000000004

#### `/attribvop9/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/attribvop9/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

## Code (wrangles, Python, multi-line strings) in full
