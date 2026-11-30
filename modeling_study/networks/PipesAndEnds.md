# PipesAndEnds 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.PipesAndEnds.1.0.hda`
- extracted: `C:/abtmp/mx/PipesAndEnds_1.0/AB_8_8Sop_1PipesAndEnds_8_81.0`
- operator: `AB::PipesAndEnds::1.0` label "AB Pipes and Ends"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 214
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `UVLayoutOn` "UV Layout" toggle · default `0`
- `main_rad` "Main Radius" float · default `0.3` · range `0 10`
- `end_style` "Connector Style" integer · default `2` · range `0! 10`
- `base_add` "Base Addition" float · default `0.001` · range `0.0001! 10`

## Node type census

`xform` 28, `merge` 19, `object_merge` 14, `polyextrude::2.0` 12, `null` 11, `convert` 11, `skin` 11, `reverse` 8, `groupcreate` 7, `switch` 6, `normal` 6, `output` 6, `polybevel::2.0` 6, `fuse` 6, `subnet` 5, `resample` 5, `copytopoints` 4, `groupdelete` 4, `circle` 4, `boolean::2.0` 4, `attribwrangle` 3, `grouprange` 3, `attribdelete` 3, `attribcreate::2.0` 2, `uvunwrap` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `uvcoords::2.0` 1, `rampparm` 1, `texture` 1, `uvtransform` 1, `refine` 1, `polyframe` 1, `uvlayout::3.0` 1, `material` 1, `matnet` 1, `sweep::2.0` 1, `ends` 1, `add` 1, `subdivide` 1, `tube` 1, `carve` 1, `delete` 1, `dissolve::2.0` 1, `uvflatten::3.0` 1, `AB::HardwareMaker::2.0` 1, `line` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/Assembly` — `subnet` [display, render]

#### `/CreateEndGeo` — `subnet`

#### `/INPUT_1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 10 · `points` = 2 · `order` = 4

#### `/switch4` — `switch`
- inputs: 0 ← `INPUT_1`; 1 ← `line1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1/") == 0`

#### `/convert1` — `convert`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CURVE_IN` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `Assembly`
- parms: `outputidx` = 0

### Network `/Assembly` (39 nodes, context Sop)

- dots: __dot1 ← end_pts 0 1; __dot2 ← (__dot3) 0 1; __dot3 ← end_pts 0 1

#### `/Assembly/polyframe1` — `polyframe`
- inputs: 0 ← `(__dot1)`

#### `/Assembly/attribwrangle_negate_lst_pt` — `attribwrangle` [display, render]
- inputs: 0 ← `polyframe1`
- parms: `group` = end_pt · `snippet` = "@N = @N*-1;" · `bindings` = 0 · `groupbindings` = 0

#### `/Assembly/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CURVE_IN

#### `/Assembly/object_merge_curve_in` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../../curve1

#### `/Assembly/switch1` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge_curve_in`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Assembly/uvtexture1` — `texture`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/Assembly/uvtransform1` — `uvtransform`
- inputs: 0 ← `uvtexture1`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/Assembly/attribvop_Cd_by_UV` — `attribvop`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp1pos` = 0 · `ramp1c` = 0.90000000000000002 0.90000000000000002 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 0.90000000000000002 0 0 · `ramp2interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_precision`, `st`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/Assembly/switch3` — `switch`
- inputs: 0 ← `uvtransform1`; 1 ← `attribvop_Cd_by_UV`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Assembly/resample1` — `resample` [bypass]
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 50

#### `/Assembly/CURVE_OUT` — `null`
- inputs: 0 ← `resample1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Assembly/end_pt` — `grouprange`
- inputs: 0 ← `CURVE_OUT`
- parms [defaults: consensus(n=378)]: `groupname1` = end_pt · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Assembly/EndGeoIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateEndGeo/END_OUT_MAIN

#### `/Assembly/copytopoints1` — `copytopoints`
- inputs: 0 ← `EndGeoIn`; 1 ← `attribwrangle_negate_lst_pt`
- parms [defaults: consensus(n=54)]: `targetgroup` = end_pts

#### `/Assembly/end_pts` — `grouprange`
- inputs: 0 ← `end_pt`
- parms [defaults: consensus(n=378)]: `groupname1` = end_pts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Assembly/resample2` — `resample`
- inputs: 0 ← `end_pts`
- parms [defaults: consensus(n=443)]: `lod` = 5 · `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2000 · `treatpolysas` = "subd"

#### `/Assembly/grouprange1` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3 · `selectoffset1` = 1

#### `/Assembly/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = pscale · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 1 0 0 0 · `string1` = ""

#### `/Assembly/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1005)]: `group` = group1 · `numattr` = 2 · `name1` = creaseweight · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 1 0 0 0 · `string1` = "" · `name2` = pscale · `precision2` = "32" · `uselocal2` = "off" · `value2v` = 0.5 0 0 0

#### `/Assembly/switch2` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `attribcreate2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Assembly/refine1` — `refine`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/Assembly/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateEndGeo/CIRCLE_MAIN

#### `/Assembly/ends1` — `ends`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/Assembly/sweep2` — `sweep::2.0`
- inputs: 0 ← `refine1`; 1 ← `ends1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Assembly/reverse1` — `reverse`
- inputs: 0 ← `sweep2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Assembly/convert1` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.54600000000000004 · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/Assembly/normal1` — `normal`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Assembly/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `vtxdel` = creaseweight

#### `/Assembly/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Assembly/Hose` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Assembly/attribdelete2` — `attribdelete`
- inputs: 0 ← `copytopoints1`
- parms: `ptdel` = "tangentu up"

#### `/Assembly/merge1` — `merge`
- inputs: 0 ← `Hose`; 1 ← `attribdelete2`

#### `/Assembly/normal2` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Assembly/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Assembly/switch4` — `switch`
- inputs: 0 ← `normal2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/Assembly/attribdelete3` — `attribdelete`
- inputs: 0 ← `switch4`
- parms: `dtldel` = *

#### `/Assembly/material1` — `material`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/Assembly/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/Assembly/mats` — `matnet`

### Network `/Assembly/attribvop_Cd_by_UV` (4 nodes, context Vop)


#### `/Assembly/attribvop_Cd_by_UV/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Assembly/attribvop_Cd_by_UV/uvcoords1` — `uvcoords::2.0`

#### `/Assembly/attribvop_Cd_by_UV/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/Assembly/attribvop_Cd_by_UV/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/CreateEndGeo` (42 nodes, context Sop)


#### `/CreateEndGeo/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../END_01

#### `/CreateEndGeo/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../END_02

#### `/CreateEndGeo/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../END_03

#### `/CreateEndGeo/switch4` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge5`; 2 ← `object_merge6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../end_style")`

#### `/CreateEndGeo/output0` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

#### `/CreateEndGeo/END_OUT_MAIN` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/CreateEnd_01` — `subnet`

#### `/CreateEndGeo/END_01` — `null`
- inputs: 0 ← `CreateEnd_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../main_rad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateEndGeo/CreateEnd_02` — `subnet`

#### `/CreateEndGeo/END_02` — `null`
- inputs: 0 ← `CreateEnd_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/CIRCLE_MAIN` — `null`
- inputs: 0 ← `circle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.5 · `order` = 4 · `divs` = 27 · `arc` = "closed" · `angle` = 0 360

#### `/CreateEndGeo/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.29799999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateEndGeo/init_inset` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.072999999999999995 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateEndGeo/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `init_inset`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateEndGeo/inset_amt` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/CreateEndGeo/inset_depth` — `polyextrude::2.0`
- inputs: 0 ← `inset_amt`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide1 · `dist` = -0.20999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide2

#### `/CreateEndGeo/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `inset_depth`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = 0 · `inset` = 0.0070000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide3

#### `/CreateEndGeo/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide2 · `dist` = 0 · `inset` = 0.063 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateEndGeo/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0 · `inset` = 0.034000000000000002 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide4

#### `/CreateEndGeo/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide4 · `dist` = 0 · `inset` = 0.0050000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateEndGeo/subdivide1` — `subdivide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 2 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/CreateEndGeo/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 0.10000000000000001 0.10000000000000001 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateEndGeo/transform1` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.06369781494140625 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.012380979955196381 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.89000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`; 2 ← `transform3`

#### `/CreateEndGeo/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateEndGeo/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.90000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/transform5` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.039914466440677643 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.90000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`; 2 ← `transform5`

#### `/CreateEndGeo/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateEndGeo/merge3` — `merge`
- inputs: 0 ← `circle3`; 1 ← `transform1`

#### `/CreateEndGeo/skin3` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateEndGeo/merge4` — `merge`
- inputs: 0 ← `skin3`; 1 ← `skin1`; 2 ← `skin2`

#### `/CreateEndGeo/transform6` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateEndGeo/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 1 · `orderu` = 4

#### `/CreateEndGeo/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 1 · `cols` = 12

#### `/CreateEndGeo/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 0.10000000000000001 0.10000000000000001 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateEndGeo/CreateEnd_03` — `subnet`

#### `/CreateEndGeo/END_03` — `null`
- inputs: 0 ← `CreateEnd_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateEndGeo/CreateEnd_01` (18 nodes, context Sop)


#### `/CreateEndGeo/CreateEnd_01/CIRCLE_IN1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CIRCLE_MAIN

#### `/CreateEndGeo/CreateEnd_01/transform2` — `xform`
- inputs: 0 ← `CIRCLE_IN1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3200000000000001

#### `/CreateEndGeo/CreateEnd_01/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_01/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1899999999999999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_01/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_01/merge2` — `merge`
- inputs: 0 ← `CIRCLE_IN1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform4`; 4 ← `transform5`

#### `/CreateEndGeo/CreateEnd_01/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/CreateEndGeo/CreateEnd_01/merge3` — `merge`
- inputs: 0 ← `skin2`; 1 ← `transform5`

#### `/CreateEndGeo/CreateEnd_01/convert2` — `convert`
- inputs: 0 ← `merge3`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../../../Assembly/convert1/group")` · `fromtype` = ƒ`ch("../../../Assembly/convert1/fromtype")` · `totype` = ƒ`ch("../../../Assembly/convert1/totype")` · `surftype` = ƒ`ch("../../../Assembly/convert1/surftype")` · `lodu` = ƒ`ch("../../../Assembly/convert1/lodu")` · `lodv` = ƒ`ch("../../../Assembly/convert1/lodv")` · `lodtrim` = ƒ`ch("../../../Assembly/convert1/lodtrim")` · `divu` = ƒ`ch("../../../Assembly/convert1/divu")` · `divv` = ƒ`ch("../../../Assembly/convert1/divv")` · `divtrim` = ƒ`ch("../../../Assembly/convert1/divtrim")` · `orderu` = ƒ`ch("../../../Assembly/convert1/orderu")` · `orderv` = ƒ`ch("../../../Assembly/convert1/orderv")` · `pastecoord` = ƒ`ch("../../../Assembly/convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../../../Assembly/convert1/pasteattrib")` · `new` = ƒ`ch("../../../Assembly/convert1/new")` · `interphull` = ƒ`ch("../../../Assembly/convert1/interphull")` · `offset` = ƒ`ch("../../../Assembly/convert1/offset")`

#### `/CreateEndGeo/CreateEnd_01/fuse1` — `fuse`
- inputs: 0 ← `convert2`

#### `/CreateEndGeo/CreateEnd_01/normal1` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateEndGeo/CreateEnd_01/reverse1` — `reverse`
- inputs: 0 ← `normal1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_01/group2` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = group2 · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 81 · `maxedgeangle` = 0

#### `/CreateEndGeo/CreateEnd_01/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=259)]: `group` = group2 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateEndGeo/CreateEnd_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateEndGeo/CreateEnd_01/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateEndGeo/CreateEnd_01/HoseEnd` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateEndGeo/CreateEnd_01/output0` — `output`
- inputs: 0 ← `HoseEnd`
- parms: `outputidx` = 0

### Network `/CreateEndGeo/CreateEnd_02` (61 nodes, context Sop)


#### `/CreateEndGeo/CreateEnd_02/CIRCLE_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CIRCLE_MAIN

#### `/CreateEndGeo/CreateEnd_02/transform6` — `xform`
- inputs: 0 ← `CIRCLE_IN`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3200000000000001

#### `/CreateEndGeo/CreateEnd_02/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1899999999999999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/merge4` — `merge`
- inputs: 0 ← `CIRCLE_IN`; 1 ← `transform6`; 2 ← `transform7`; 3 ← `transform8`; 4 ← `transform9`

#### `/CreateEndGeo/CreateEnd_02/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/CreateEndGeo/CreateEnd_02/convert3` — `convert`
- inputs: 0 ← `skin3`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../../../Assembly/convert1/group")` · `fromtype` = ƒ`ch("../../../Assembly/convert1/fromtype")` · `totype` = ƒ`ch("../../../Assembly/convert1/totype")` · `surftype` = ƒ`ch("../../../Assembly/convert1/surftype")` · `lodu` = ƒ`ch("../../../Assembly/convert1/lodu")` · `lodv` = ƒ`ch("../../../Assembly/convert1/lodv")` · `lodtrim` = ƒ`ch("../../../Assembly/convert1/lodtrim")` · `divu` = ƒ`ch("../../../Assembly/convert1/divu")` · `divv` = ƒ`ch("../../../Assembly/convert1/divv")` · `divtrim` = ƒ`ch("../../../Assembly/convert1/divtrim")` · `orderu` = ƒ`ch("../../../Assembly/convert1/orderu")` · `orderv` = ƒ`ch("../../../Assembly/convert1/orderv")` · `pastecoord` = ƒ`ch("../../../Assembly/convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../../../Assembly/convert1/pasteattrib")` · `new` = ƒ`ch("../../../Assembly/convert1/new")` · `interphull` = ƒ`ch("../../../Assembly/convert1/interphull")` · `offset` = ƒ`ch("../../../Assembly/convert1/offset")`

#### `/CreateEndGeo/CreateEnd_02/st_01` — `null`
- inputs: 0 ← `transform9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/CreateEnd_02/transform1` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/st_02` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/CreateEnd_02/merge1` — `merge`
- inputs: 0 ← `st_01`; 1 ← `st_02`

#### `/CreateEndGeo/CreateEnd_02/skin4` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/CreateEndGeo/CreateEnd_02/merge7` — `merge`
- inputs: 0 ← `skin4`; 1 ← `st_02`

#### `/CreateEndGeo/CreateEnd_02/convert5` — `convert`
- inputs: 0 ← `merge7`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/CreateEndGeo/CreateEnd_02/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../st_01

#### `/CreateEndGeo/CreateEnd_02/transform11` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.21 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`centroid("../st_01", D_X)` ƒ`centroid("../st_01", D_Y)` ƒ`centroid("../st_01", D_Z)` · `pt1` = ƒ`centroid("../st_02", D_X)` ƒ`centroid("../st_02", D_Y)` ƒ`centroid("../st_02", D_Z)`

#### `/CreateEndGeo/CreateEnd_02/transform10` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.56000000000000005 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/resample1` — `resample`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 3

#### `/CreateEndGeo/CreateEnd_02/copytopoints1` — `copytopoints`
- inputs: 0 ← `transform11`; 1 ← `resample1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateEndGeo/CreateEnd_02/convert4` — `convert`
- inputs: 0 ← `copytopoints1`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/CreateEndGeo/CreateEnd_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.062 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateEndGeo/CreateEnd_02/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CIRCLE_MAIN

#### `/CreateEndGeo/CreateEnd_02/transform12` — `xform`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3

#### `/CreateEndGeo/CreateEnd_02/convert6` — `convert`
- inputs: 0 ← `transform12`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/CreateEndGeo/CreateEnd_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../transform1/tz")*4` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateEndGeo/CreateEnd_02/boolean2` — `boolean::2.0`
- inputs: 0 ← `polyextrude1`; 1 ← `polyextrude2`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateEndGeo/CreateEnd_02/fuse3` — `fuse`
- inputs: 0 ← `boolean2`

#### `/CreateEndGeo/CreateEnd_02/boolean1` — `boolean::2.0`
- inputs: 0 ← `convert5`; 1 ← `fuse3`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateEndGeo/CreateEnd_02/merge6` — `merge`
- inputs: 0 ← `convert3`; 1 ← `boolean1`

#### `/CreateEndGeo/CreateEnd_02/fuse2` — `fuse`
- inputs: 0 ← `merge6`

#### `/CreateEndGeo/CreateEnd_02/normal2` — `normal`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateEndGeo/CreateEnd_02/reverse2` — `reverse`
- inputs: 0 ← `normal2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_02/group3` — `groupcreate`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2338)]: `groupname` = group2 · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 81 · `maxedgeangle` = 0

#### `/CreateEndGeo/CreateEnd_02/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=259)]: `group` = group2 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateEndGeo/CreateEnd_02/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../st_01

#### `/CreateEndGeo/CreateEnd_02/transform13` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.29999999999999999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform10`
- parms: `snippet` = "@N = {1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateEndGeo/CreateEnd_02/resample2` — `resample`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 14

#### `/CreateEndGeo/CreateEnd_02/copytopoints2` — `copytopoints`
- inputs: 0 ← `transform13`; 1 ← `resample2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateEndGeo/CreateEnd_02/convert7` — `convert`
- inputs: 0 ← `copytopoints2`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/CreateEndGeo/CreateEnd_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.062 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateEndGeo/CreateEnd_02/transform2` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 10 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_02/reverse5` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_02/reverse4` — `reverse`
- inputs: 0 ← `st_02`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_02/merge8` — `merge`
- inputs: 0 ← `st_01`; 1 ← `reverse5`; 2 ← `reverse4`

#### `/CreateEndGeo/CreateEnd_02/convert8` — `convert`
- inputs: 0 ← `merge8`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert3/group")` · `fromtype` = ƒ`ch("../convert3/fromtype")` · `totype` = ƒ`ch("../convert3/totype")` · `surftype` = ƒ`ch("../convert3/surftype")` · `lodu` = ƒ`ch("../convert3/lodu")` · `lodv` = ƒ`ch("../convert3/lodv")` · `lodtrim` = ƒ`ch("../convert3/lodtrim")` · `divu` = ƒ`ch("../convert3/divu")` · `divv` = ƒ`ch("../convert3/divv")` · `divtrim` = ƒ`ch("../convert3/divtrim")` · `orderu` = ƒ`ch("../convert3/orderu")` · `orderv` = ƒ`ch("../convert3/orderv")` · `pastecoord` = ƒ`ch("../convert3/pastecoord")` · `pasteattrib` = ƒ`ch("../convert3/pasteattrib")` · `new` = ƒ`ch("../convert3/new")` · `interphull` = ƒ`ch("../convert3/interphull")` · `offset` = ƒ`ch("../convert3/offset")`

#### `/CreateEndGeo/CreateEnd_02/fuse1` — `fuse`
- inputs: 0 ← `convert8`

#### `/CreateEndGeo/CreateEnd_02/boolean3` — `boolean::2.0`
- inputs: 0 ← `fuse1`; 1 ← `transform2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/CreateEndGeo/CreateEnd_02/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `boolean3`
- parms [defaults: consensus(n=259)]: `group` = " abseams" · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateEndGeo/CreateEnd_02/reverse6` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_02/boolean4` — `boolean::2.0`
- inputs: 0 ← `polybevel3`; 1 ← `reverse6`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "on" · `abseamedges` = abseams1

#### `/CreateEndGeo/CreateEnd_02/fuse4` — `fuse`
- inputs: 0 ← `boolean4`
- parms [defaults: consensus(n=215)]: `dist` = 0.0001

#### `/CreateEndGeo/CreateEnd_02/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = " abseams1" · `grouptype` = 4 · `offset` = 0.0264 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateEndGeo/CreateEnd_02/normal3` — `normal`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateEndGeo/CreateEnd_02/reverse3` — `reverse`
- inputs: 0 ← `normal3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateEndGeo/CreateEnd_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateEndGeo/CreateEnd_02/HoseEnd` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateEndGeo/CreateEnd_02/output0` — `output` [display, render]
- inputs: 0 ← `HoseEnd`
- parms: `outputidx` = 0

### Network `/CreateEndGeo/CreateEnd_03` (41 nodes, context Sop)


#### `/CreateEndGeo/CreateEnd_03/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BOLT_CURVE_OUT

#### `/CreateEndGeo/CreateEnd_03/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "on" · `domainv2` = 0.5 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateEndGeo/CreateEnd_03/delete1` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateEndGeo/CreateEnd_03/resample1` — `resample`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 10

#### `/CreateEndGeo/CreateEnd_03/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateEndGeo/CreateEnd_03/circle_in` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CIRCLE_MAIN

#### `/CreateEndGeo/CreateEnd_03/bev_ctr_line` — `xform`
- inputs: 0 ← `circle_in`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.0077411483973264666 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.0900000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/end_bev` — `xform`
- inputs: 0 ← `bev_ctr_line`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.010436341166496277 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.0600000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/merge5` — `merge`
- inputs: 0 ← `circle_in`; 1 ← `bev_ctr_line`; 2 ← `end_bev`

#### `/CreateEndGeo/CreateEnd_03/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/CreateEndGeo/CreateEnd_03/transform10` — `xform`
- inputs: 0 ← `end_bev`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.12468705512583256 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/merge6` — `merge`
- inputs: 0 ← `end_bev`; 1 ← `transform10`

#### `/CreateEndGeo/CreateEnd_03/skin5` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateEndGeo/CreateEnd_03/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.016373284161090851 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.020060604870319354 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/merge8` — `merge`
- inputs: 0 ← `transform10`; 1 ← `transform11`; 2 ← `transform12`

#### `/CreateEndGeo/CreateEnd_03/skin6` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/CreateEndGeo/CreateEnd_03/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3400000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/merge9` — `merge`
- inputs: 0 ← `transform12`; 1 ← `transform13`

#### `/CreateEndGeo/CreateEnd_03/skin7` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateEndGeo/CreateEnd_03/transform1` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ+ch("../../../base_add")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateEndGeo/CreateEnd_03/merge1` — `merge`
- inputs: 0 ← `transform13`; 1 ← `transform1`

#### `/CreateEndGeo/CreateEnd_03/skin8` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateEndGeo/CreateEnd_03/merge7` — `merge`
- inputs: 0 ← `skin4`; 1 ← `skin5`; 2 ← `skin6`; 3 ← `skin7`; 4 ← `skin8`

#### `/CreateEndGeo/CreateEnd_03/reverse1` — `reverse`
- inputs: 0 ← `merge7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateEndGeo/CreateEnd_03/convert5` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 4 · `divv` = 3 · `orderu` = 4

#### `/CreateEndGeo/CreateEnd_03/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=160)]: `group` = "p1436-1437-1438-1439-1380-1381-1382-1383-1384-1385-1386-1387-1388-1389-1390-1391-1392-1393-1394-1395-1396-1397-1398-1399-1400-1401-1402-1403-1404-1405-1406-1407-1408-1409-1410-1411-1412-1413-1414-1415-1416-1417-1418-1419-1420-1421-1422-1423-1424-1425-1426-1427-1428-1429-1430-1431-1432-1433-1434-1435-1436 p1376-1377-1378-1379-1320-1321-1322-1323-1324-1325-1326-1327-1328-1329-1330-1331-1332-1333-1334-1335-1336-1337-1338-1339-1340-1341-1342-1343-1344-1345-1346-1347-1348-1349-1350-1351-1352-1353-1354-1355-1356-1357-1358-1359-1360-1361-1362-1363-1364-1365-1366-1367-1368-1369-1370-1371-1372-1373-1374-1375-1376 p1316-1317-1318-1319-1260-1261-1262-1263-1264-1265-1266-1267-1268-1269-1270-1271-1272-1273-1274-1275-1276-1277-1278-1279-1280-1281-1282-1283-1284-1285-1286-1287-1288-1289-1290-1291-1292-1293-1294-1295-1296-1297-1298-1299-1300-1301-1302-1303-1304-1305-1306-1307-1308-1309-1310-1311-1312-1313-1314-1315-1316 p1136-1137-1138-1139-1080-1081-1082-1083-1084-1085-1086-1087-1088-1089-1090-1091-1092-1093-1094-1095-1096-1097-1098-1099-1100-1101-1102-1103-1104-1105-1106-1107-1108-1109-1110-1111-1112-1113-1114-1115-1116-1117-1118-1119-1120-1121-1122-1123-1124-1125-1126-1127-1128-1129-1130-1131-1132-1133-1134-1135-1136 p1076-1077-1078-1079-1020-1021-1022-1023-1024-1025-1026-1027-1028-1029-1030-1031-1032-1033-1034-1035-1036-1037-1038-1039-1040-1041-1042-1043-1044-1045-1046-1047-1048-1049-1050-1051-1052-1053-1054-1055-1056-1057-1058-1059-1060-1061-1062-1063-1064-1065-1066-1067-1068-1069-1070-1071-1072-1073-1074-1075-1076 p1016-1017-1018-1019-960-961-962-963-964-965-966-967-968-969-970-971-972-973-974-975-976-977-978-979-980-981-982-983-984-985-986-987-988-989-990-991-992-993-994-995-996-997-998-999-1000-1001-1002-1003-1004-1005-1006-1007-1008-1009-1010-1011-1012-1013-1014-1015-1016 p482-483-484-485-486-487-488-489-490-491-492-493-494-495-496-497-498-499-500-501-502-503-504-505-506-507-508-509-510-511-512-513-514-515-516-517-518-519-520-521-522-523-524-525-526-527-528-529-530-531-532-533-534-535-536-537-538-539-480-481-482 p422-423-424-425-426-427-428-429-430-431-432-433-434-435-436-437-438-439-440-441-442-443-444-445-446-447-448-449-450-451-452-453-454-455-456-457-458-459-460-461-462-463-464-465-466-467-468-469-470-471-472-473-474-475-476-477-478-479-420-421-422 p362-363-364-365-366-367-368-369-370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391-392-393-394-395-396-397-398-399-400-401-402-403-404-405-406-407-408-409-410-411-412-413-414-415-416-417-418-419-360-361-362"

#### `/CreateEndGeo/CreateEnd_03/fuse1` — `fuse`
- inputs: 0 ← `dissolve1`

#### `/CreateEndGeo/CreateEnd_03/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = p605-606-607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-630-631-632-633-634-635-636-637-638-639-640-641-642-643-644-645-646-647-648-649-650-651-652-653-654-655-656-657-658-659-600-601-602-603-604-605 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CreateEndGeo/CreateEnd_03/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = p303-302-301-300-359-358-357-356-355-354-353-352-351-350-349-348-347-346-345-344-343-342-341-340-339-338-337-336-335-334-333-332-331-330-329-328-327-326-325-324-323-322-321-320-319-318-317-316-315-314-313-312-311-310-309-308-307-306-305-304-303 · `grouptype` = "edges" · `offset` = 0.0074999999999999997 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CreateEndGeo/CreateEnd_03/group1` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p705-760-920-921-645-1003-1002-801-585-525-465-405-1123-1286-1287-345-1357-1356-1158-285-225-165-105-45 p690-745-890-891-630-1033-1032-816-570-510-450-390-1108-1256-1257-330-1387-1386-1173-270-210-150-90-30 p0-60-120-180-240-1143-1326-1327-300-1317-1316-1138-360-420-480-540-786-972-973-600-951-950-775-660 p675-730-860-861-615-1063-1062-831-555-495-435-375-1093-1226-1227-315-1417-1416-1188-255-195-135-75-15 p772-773-774-775-776-777-778-779-720-721-722-723-724-725-726-727-728-729-730-731-732-733-734-735-736-737-738-739-740-741-742-743-744-745-746-747-748-749-750-751-752-753-754-755-756-757-758-759-760-761-762-763-764-765-766-767-768-769-770-771-772 p788-789-790-791-792-793-794-795-796-797-798-799-800-801-802-803-804-805-806-807-808-809-810-811-812-813-814-815-816-817-818-819-820-821-822-823-824-825-826-827-828-829-830-831-832-833-834-835-836-837-838-839-780-781-782-783-784-785-786-787-788 p597-598-599-540-541-542-543-544-545-546-547-548-549-550-551-552-553-554-555-556-557-558-559-560-561-562-563-564-565-566-567-568-569-570-571-572-573-574-575-576-577-578-579-580-581-582-583-584-585-586-587-588-589-590-591-592-593-594-595-596-597 p1136-1137-1138-1139-1080-1081-1082-1083-1084-1085-1086-1087-1088-1089-1090-1091-1092-1093-1094-1095-1096-1097-1098-1099-1100-1101-1102-1103-1104-1105-1106-1107-1108-1109-1110-1111-1112-1113-1114-1115-1116-1117-1118-1119-1120-1121-1122-1123-1124-1125-1126-1127-1128-1129-1130-1131-1132-1133-1134-1135-1136 p1144-1145-1146-1147-1148-1149-1150-1151-1152-1153-1154-1155-1156-1157-1158-1159-1160-1161-1162-1163-1164-1165-1166-1167-1168-1169-1170-1171-1172-1173-1174-1175-1176-1177-1178-1179-1180-1181-1182-1183-1184-1185-1186-1187-1188-1189-1190-1191-1192-1193-1194-1195-1196-1197-1198-1199-1140-1141-1142-1143-1144 p298-299-240-241-242-243-244-245-246-247-248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-280-281-282-283-284-285-286-287-288-289-290-291-292-293-294-295-296-297-298" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateEndGeo/CreateEnd_03/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateEndGeo/CreateEnd_03/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.23999999999999999 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CreateEndGeo/CreateEnd_03/transform2` — `xform`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.96499999999999997 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateEndGeo/CreateEnd_03/copytopoints2` — `copytopoints`
- inputs: 0 ← `HardwareMaker2`; 1 ← `transform2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateEndGeo/CreateEnd_03/merge10` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `copytopoints2`

#### `/CreateEndGeo/CreateEnd_03/normal1` — `normal`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateEndGeo/CreateEnd_03/BOLT_CURVE_OUT` — `null`
- inputs: 0 ← `skin7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEndGeo/CreateEnd_03/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateEndGeo/CreateEnd_03/HoseEnd` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateEndGeo/CreateEnd_03/output0` — `output` [display, render]
- inputs: 0 ← `HoseEnd`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/CreateEndGeo/CreateEnd_03/attribwrangle1` · `snippet` (attribwrangle)
```c
@N = {0,0,-1};
@up = {0,1,0};
```
