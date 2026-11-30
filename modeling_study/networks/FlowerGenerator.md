# FlowerGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.FlowerGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/FlowerGenerator_1.0/AB_8_8Sop_1FlowerGenerator_8_81.0`
- operator: `AB::FlowerGenerator::1.0` label "AB Flower Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 323
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `PetalRes` "Petal Resolution" integer · default `2` · range `0! 5`
- `divv` "V" integer · default `3` · range `0! 5`
- `flower_bud_ramp` "Flower Bud" ramp_rgb · default `3` · range `1! 10`
- `rampColor` "Petal Color Ramp" ramp_rgb · default `2` · range `1! 10`
- `bend` "Bend" angle · default `-90` · range `-90 90`
- `length` "Capture Length" float · default `2.29` · range `0! 10`
- `bend2` "Bend" angle · default `90` · range `-90 90`
- `length2` "Capture Length" float · default `6.1` · range `0! 10`
- **[group] Flower Options** (`folder0`)
- **[group] Leaf Options** (`folder0_1`)
  - `leaf_color` "Leaf Color" ramp_rgb · default `5` · range `1! 10`
- **[group] L-System** (`folder0_2`)
  - `generations` "Generations" float · default `5` · range `0! 15`
  - `stepscale` "Step Size Scale" float · default `0.906` · range `-1 1`
  - `angleinit` "Angle" float · default `61` · range `0 360`
  - `lsys_tropism` "Tropism" float · default `5` · range `0 10`

## Node type census

`null` 24, `xform` 22, `subnet` 15, `delete` 15, `color` 13, `groupcreate` 12, `merge` 12, `object_merge` 11, `attribpromote` 10, `convert` 9, `fuse::2.0` 7, `line` 7, `attribwrangle` 7, `attribvop` 6, `geometryvopglobal::2.0` 6, `geometryvopoutput` 6, `mirror` 6, `skin` 6, `sphere` 6, `copy` 5, `twist` 5, `point` 5, `curve` 5, `polywire` 5, `parameter` 5, `rampparm` 4, `normal` 4, `kinefx::rigattribwrangle` 4, `uvcoords::2.0` 3, `bend` 3, `texture` 3, `add` 3, `lsystem` 3, `uvlayout::3.0` 3, `attribcopy` 3, `resample` 3, `edit` 3, `switch` 3, `orientalongcurve` 3, `bonedeform` 3, `attribdelete` 2, `groupdelete` 2, `vectofloat` 2, `multiply` 2, `floattovec` 2, `vellumconstraints` 2, `copytopoints::2.0` 2, `pack` 1, `name` 1, `AB::CrystalGenerator::1.0` 1, `revolve` 1, `uvflatten::3.0` 1, `uvunwrap` 1, `xyzdist` 1, `primuv` 1, `unifiednoise::3.0` 1, `pow` 1, `bind` 1, `random` 1, `fit` 1, `vellumsolver` 1, `kinefx::fullbodyik` 1, `captureproximity` 1, `kinefx::rigdoctor` 1, `sweep::2.0` 1, `kinefx::characterpack` 1, `copyxform` 1, `kinefx::characterunpack` 1, `block_end` 1, `block_begin` 1, `captureattribunpack` 1, `captureattribpack` 1, `attribute` 1, `groupexpression` 1, `kinefx::rigpose` 1, `timeshift` 1, `output` 1

## Nested HDA types used

- `kinefx::rigattribwrangle` ×4
- `AB::CrystalGenerator::1.0` ×1
- `kinefx::characterpack` ×1
- `kinefx::characterunpack` ×1
- `kinefx::rigpose` ×1
- `kinefx::fullbodyik` ×1
- `kinefx::rigdoctor` ×1

## Networks

### Network `/ (asset root)` (29 nodes, context Sop)


#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PL_01

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PL_02

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge4`; 1 ← `object_merge5`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/name1` — `name`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = flower_leaves · `name1` = flower_leaves

#### `/pack1` — `pack`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "on" · `transfer_attributes` = * · `transfer_groups` = *

#### `/FLOWER_OUT` — `null` [display, render]
- inputs: 0 ← `pack1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/flower_01` — `subnet`

#### `/FL_01` — `null`
- inputs: 0 ← `flower_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/leaf_01` — `subnet`

#### `/LF_01` — `null`
- inputs: 0 ← `leaf_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/plant_create_01` — `subnet`

#### `/flower_02` — `subnet`

#### `/FL_02` — `null`
- inputs: 0 ← `flower_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/plant_create_02` — `subnet`

#### `/PL_01` — `null`
- inputs: 0 ← `plant_create_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PL_02` — `null`
- inputs: 0 ← `plant_create_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/flower_04` — `subnet`

#### `/flower_03` — `subnet`

#### `/FL_03` — `null`
- inputs: 0 ← `flower_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FL_04` — `null`
- inputs: 0 ← `flower_04`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/leaf_02` — `subnet`

#### `/leaf_03` — `subnet`

#### `/LF_02` — `null`
- inputs: 0 ← `leaf_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LF_03` — `null`
- inputs: 0 ← `leaf_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/plant_create_03` — `subnet`

#### `/PL_03` — `null`
- inputs: 0 ← `plant_create_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1` — `subnet`

#### `/transform1` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/FlowerIn` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/flower_01` (5 nodes, context Sop)


#### `/flower_01/create_petals` — `subnet` [display, render]

#### `/flower_01/create_bud` — `subnet`

#### `/flower_01/merge1` — `merge`
- inputs: 0 ← `create_petals`; 1 ← `create_bud`

#### `/flower_01/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5

#### `/flower_01/OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/flower_01/create_petals` (20 nodes, context Sop)


#### `/flower_01/create_petals/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `remove` = "on" · `closedall` = "off" · `usept0` = "on" · `pt0` = 0.19994369894266129 0 0 · `pt1` = 0.35578256845474243 0.38868474811315534 0 · `pt2` = 1.5 1.0720206469297409 0 · `pt3` = 1.899999976158142 1.7995177507400513 0 · `pt4` = 0.5175787806510925 1.8227604627609253 0 · `pt5` = 0.4000000059604645 2.4000000953674316 0 · `pt6` = 0 2.4000000953674316 0

#### `/flower_01/create_petals/convert5` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/flower_01/create_petals/mirror2` — `mirror`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/flower_01/create_petals/skin2` — `skin`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "off" · `orderv` = 4 · `skinops` = "skip" · `inc` = 1 · `prim` = "on" · `polys` = "off"

#### `/flower_01/create_petals/delete4` — `delete`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/flower_01/create_petals/xform7` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_01/create_petals/uvtexture2` — `texture`
- inputs: 0 ← `xform7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1 · `fixseams` = "on"

#### `/flower_01/create_petals/xform6` — `xform`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 0.9 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_01/create_petals/convert3` — `convert`
- inputs: 0 ← `xform6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../PetalRes")` · `divv` = ƒ`ch("../../../divv")` · `orderu` = 4

#### `/flower_01/create_petals/bend2` — `bend`
- inputs: 0 ← `convert3`
- parms: `maskmode` = "maskoff" · `bendfolder` = 0 · `bendmode` = "angle" · `bend` = ƒ`ch("../../../bend")` · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `twistfolder` = 0 · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `taperfolder` = 0 · `tapermode` = "linear" · `taperscalemode` = "none" · `squishscalemode` = "none" · `upvectorcontrol` = "zaxis" · `upangle` = 1 · `dir` = 1 0 1 · `length` = ƒ`ch("../../../length")` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/flower_01/create_petals/bend3` — `bend`
- inputs: 0 ← `bend2`
- parms: `maskmode` = "maskoff" · `bendfolder` = 0 · `bendmode` = "angle" · `bend` = ƒ`ch("../bend2/bend")` · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `twistfolder` = 0 · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `taperfolder` = 0 · `tapermode` = "linear" · `taperscalemode` = "none" · `squishscalemode` = "none" · `upvectorcontrol` = "zaxis" · `upangle` = 1 · `dir` = -1 0 1 · `length` = ƒ`ch("../bend2/length")` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/flower_01/create_petals/bend1` — `bend` [display, render]
- inputs: 0 ← `bend3`
- parms: `maskmode` = "maskoff" · `bendfolder` = 1 · `bendmode` = "angle" · `bend` = ƒ`ch("../../../bend2")` · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `twistfolder` = 0 · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `taperfolder` = 0 · `tapermode` = "linear" · `taperscalemode` = "none" · `squishscalemode` = "none" · `upvectorcontrol` = "yaxis" · `upangle` = 1 · `dir` = 0 1 1 · `length` = ƒ`ch("../../../length2")` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/flower_01/create_petals/create_color` — `attribvop`
- inputs: 0 ← `bend1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `rampColor` = ƒ`ch("../../../rampColor")` · `rampColor1pos` = ƒ`ch("../../../rampColor1pos")` · `rampColor1c` = ƒ`ch("../../../rampColor1cr")` ƒ`ch("../../../rampColor1cg")` ƒ`ch("../../../rampColor1cb")` · `rampColor1interp` = ƒ`ch("../../../rampColor1interp")` · `rampColor2pos` = ƒ`ch("../../rampColor2pos")` · `rampColor2c` = ƒ`ch("../../rampColor2cr")` ƒ`ch("../../rampColor2cg")` ƒ`ch("../../rampColor2cb")` · `rampColor2interp` = ƒ`ch("../../rampColor2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `rampColor`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/flower_01/create_petals/transform1` — `xform`
- inputs: 0 ← `create_color`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.193514 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/flower_01/create_petals/copy1` — `copy`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=38)]: `ncy` = 5 · `r` = 0 0 ƒ`360/$NCY` · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/flower_01/create_petals/xform2` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 2 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_01/create_petals/VIS_PETAL` — `null`
- inputs: 0 ← `create_color`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/flower_01/create_petals/flower_petal` — `groupcreate`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/flower_01/create_petals/OUT_FLOWER` — `null`
- inputs: 0 ← `flower_petal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/flower_01/create_petals/CrystalGenerator1` — `AB::CrystalGenerator::1.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm2` =  · `sepparm` =  · `color_ramp1pos` = 0 · `color_ramp1c` = 0 0.45 0.9 · `color_ramp1interp` = "linear" · `color_ramp2pos` = 1 · `color_ramp2c` = 0.9 0 0.45 · `color_ramp2interp` = "linear"

### Network `/flower_01/create_petals/create_color` (4 nodes, context Vop)


#### `/flower_01/create_petals/create_color/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/flower_01/create_petals/create_color/uvcoords1` — `uvcoords::2.0`

#### `/flower_01/create_petals/create_color/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = rampColor · `parmlabel` = "Petal Color Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/flower_01/create_petals/create_color/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/flower_01/create_bud` (4 nodes, context Sop)


#### `/flower_01/create_bud/sphere1` — `sphere`
- parms: `type` = "nurbs" · `surftype` = "quads" · `rad` = 0.2 0.12301719750183221 0.2 · `scale` = 2.76 · `orient` = "y" · `freq` = 1 · `rows` = 6 · `cols` = 6 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "off" · `triangularpoles` = "off"

#### `/flower_01/create_bud/uvtexture3` — `texture`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/flower_01/create_bud/attribvop3` — `attribvop`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0.5 1 · `ramp1interp` = "linear" · `ramp2pos` = 0.5056926012039185 · `ramp2c` = 0 1 1 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 0 0.5 1 · `ramp3interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/flower_01/create_bud/convert4` — `convert` [display, render]
- inputs: 0 ← `attribvop3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

### Network `/flower_01/create_bud/attribvop3` (4 nodes, context Vop)


#### `/flower_01/create_bud/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/flower_01/create_bud/attribvop3/uvcoords1` — `uvcoords::2.0`

#### `/flower_01/create_bud/attribvop3/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/flower_01/create_bud/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/leaf_01` (13 nodes, context Sop)


#### `/leaf_01/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.0953905,1.2881,-0.0770805 0.2789,1.10166,-0.053129 0.595777,0.198917,-0.0549502 0.546337,-0.274974,0.0225203 -0.0472969,-1.02871,0 " · `close` = "off"

#### `/leaf_01/point1` — `point`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`constant()` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/leaf_01/mirror1` — `mirror`
- inputs: 0 ← `point1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -0.0992284 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/leaf_01/skin1` — `skin`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "skip" · `inc` = 1 · `prim` = "on" · `polys` = "on"

#### `/leaf_01/delete3` — `delete`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/leaf_01/xform4` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_01/uvtexture1` — `texture`
- inputs: 0 ← `xform4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/leaf_01/twist1` — `twist`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=5)]: `group` = "" · `op` = "bend" · `paxis` = "z" · `saxis` = "y" · `p` = 0 0 0 · `strength` = 32.5 · `roll` = 0

#### `/leaf_01/xform1` — `xform`
- inputs: 0 ← `twist1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 0.9 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_01/xform5` — `xform`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_01/convert1` — `convert`
- inputs: 0 ← `xform5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.382 · `lodv` = 0.281 · `divu` = 2 · `divv` = 3 · `orderu` = 4

#### `/leaf_01/attribvop1` — `attribvop`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../../leaf_color")` · `ramp1pos` = ƒ`ch("../../leaf_color1pos")` · `ramp1c` = ƒ`ch("../../leaf_color1cr")` ƒ`ch("../../leaf_color1cg")` ƒ`ch("../../leaf_color1cb")` · `ramp1interp` = ƒ`ch("../../leaf_color1interp")` · `ramp2pos` = ƒ`ch("../leaf_color2pos")` · `ramp2c` = ƒ`ch("../leaf_color2cr")` ƒ`ch("../leaf_color2cg")` ƒ`ch("../leaf_color2cb")` · `ramp2interp` = ƒ`ch("../leaf_color2interp")` · `ramp3pos` = ƒ`ch("../leaf_color3pos")` · `ramp3c` = ƒ`ch("../leaf_color3cr")` ƒ`ch("../leaf_color3cg")` ƒ`ch("../leaf_color3cb")` · `ramp3interp` = ƒ`ch("../leaf_color3interp")` · `ramp4pos` = ƒ`ch("../leaf_color4pos")` · `ramp4c` = ƒ`ch("../leaf_color4cr")` ƒ`ch("../leaf_color4cg")` ƒ`ch("../leaf_color4cb")` · `ramp4interp` = ƒ`ch("../leaf_color4interp")` · `ramp5pos` = ƒ`ch("../leaf_color5pos")` · `ramp5c` = ƒ`ch("../leaf_color5cr")` ƒ`ch("../leaf_color5cg")` ƒ`ch("../leaf_color5cb")` · `ramp5interp` = ƒ`ch("../leaf_color5interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/leaf_01/transform1` — `xform` [display, render]
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/leaf_01/attribvop1` (4 nodes, context Vop)


#### `/leaf_01/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/leaf_01/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/leaf_01/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/leaf_01/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/plant_create_01` (26 nodes, context Sop)


#### `/plant_create_01/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FlowerIn

#### `/plant_create_01/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FlowerIn

#### `/plant_create_01/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../LF_01

#### `/plant_create_01/lsystem1` — `lsystem`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge1`; 2 ← `object_merge2`
- parms [defaults: consensus(n=3)]: `type` = "skel" · `generations` = ƒ`ch("../../generations")` · `t` = 0 0 0 · `randscale` = 0 · `randseed` = 0 · `contAngl` = "on" · `contLength` = "on" · `contWidth` = "on" · `doColor` = "off" · `colorMap` = "" · `inc` = 0.1 0.1 · `pointwidth` = "on" · `rows` = 3 · `cols` = 3 · `tension` = 3 · `smooth` = 0 · `thickinit` = 0.1 · `thickscale` = 0.716 · `doTexture` = "off" · `vertinc` = 0.1 · `stepinit` = 0.1 · `stepscale` = ƒ`ch("../../stepscale")` · `angleinit` = ƒ`ch("../../angleinit")` · `anglescale` = 1 · `varb` = 1 · `varc` = 1 · `vard` = 1 · `gravity` = 0 · `numvars` = 0 · `picfile` = circle.pic · `grpprefix` = lsys · `chanprefix` = lsys · `stampA` = lsys · `stampB` = "" · `stampC` = "" · `rules` = 0 0 0 · `usefile` = "off" · `writerules` = 0 · `rulefile` = ./ruled.txt · `context` = F+- · `contextincludessiblings` = "off" · `premise` = X · `userule1` = "on" · `rule1` = X=!F/(137.5)[&A]X · `userule2` = "on" · `rule2` = "A: t<5=!"FT(-10)F[&M]T(-20)F[^M]T(-12)F/(90)[+A][C][-A]" · `userule3` = "on" · `rule3` = "C:g=1 ="FJ(0.051)" · `userule4` = "on" · `rule4` = "J(h):g>1 ="FK(h)" · `userule5` = "on" · `rule5` = "A: t=5=C" · `userule6` = "on" · `rule6` = F="(1.01)F · `userule7` = "on" · `rule7` = "" · `userule8` = "on" · `rule8` = "" · `userule9` = "on" · `rule9` = "" · `userule10` = "on" · `rule10` = "" · `userule11` = "on" · `rule11` = "" · `userule12` = "on" · `rule12` = "" · `userule13` = "on" · `rule13` = "" · `userule14` = "on" · `rule14` = "" · `userule15` = "on" · `rule15` = "" · `userule16` = "on" · `rule16` = "" · `userule17` = "on" · `rule17` = "" · `userule18` = "on" · `rule18` = "" · `userule19` = "on" · `rule19` = "" · `userule20` = "on" · `rule20` = "" · `userule21` = "on" · `rule21` = "" · `userule22` = "on" · `rule22` = "" · `userule23` = "on" · `rule23` = "" · `userule24` = "on" · `rule24` = "" · `userule25` = "on" · `rule25` = ""

#### `/plant_create_01/delete1` — `delete`
- inputs: 0 ← `lsystem1`
- parms [defaults: consensus(n=3347)]: `group` = "lsysK lsysM lsysJ" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/plant_create_01/convert1` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/plant_create_01/resample1` — `resample`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.05 · `dosegs` = "off" · `segs` = 10

#### `/plant_create_01/polywire1` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = 0.01 · `jointcorrect` = "on" · `maxscale` = 100 · `smooth` = 2 · `maxvalence` = 35 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/plant_create_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/plant_create_01/color1` — `color`
- inputs: 0 ← `fuse2`
- parms: `color` = 0 0.162 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/plant_create_01/delete2` — `delete`
- inputs: 0 ← `lsystem1`
- parms [defaults: consensus(n=3347)]: `group` = "lsysK lsysJ" · `negate` = "keep" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_01/flower_stem` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/plant_create_01/flower_petals` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/plant_create_01/attribpromote2` — `attribpromote`
- inputs: 0 ← `flower_petals`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/plant_create_01/delete5` — `delete`
- inputs: 0 ← `lsystem1`
- parms [defaults: consensus(n=3347)]: `group` = lsysM · `negate` = "keep" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_01/flower_leaves` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/plant_create_01/attribpromote3` — `attribpromote`
- inputs: 0 ← `flower_leaves`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/plant_create_01/merge4` — `merge`
- inputs: 0 ← `flower_stem`; 1 ← `attribpromote2`; 2 ← `attribpromote3`

#### `/plant_create_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge4`
- parms: `ptdel` = "arc div gen lage segs up width"

#### `/plant_create_01/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/plant_create_01/attribpromote1` — `attribpromote`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/plant_create_01/attribcopy1` — `attribcopy`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = " uv" · `usenewname` = "on" · `newname` = uv2

#### `/plant_create_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv2 · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/plant_create_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = "lsysK lsysM"

#### `/plant_create_01/FLOWER_PRE_PACK_OUT` — `null` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/flower_02` (13 nodes, context Sop)


#### `/flower_02/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 ƒ`stamp("../../plant_create_02/lsystem7","lsys",0)` · `dist` = 1 · `points` = 3 · `order` = 3

#### `/flower_02/edit2` — `edit`
- inputs: 0 ← `line2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1 " · `grouptype` = "points" · `t` = 0 0 0.370837 · `s` = 1 1 1 · `p` = 0 0.5 0 · `leadislandhint` = "" · `distmetric` = "globalconnected" · `fd` = 0.1 · `bd` = -0.1 · `sculptrad` = 0.1 · `uvradius` = 0.1

#### `/flower_02/revolve2` — `revolve`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 1 0 · `polys` = "on" · `imperfect` = "on" · `type` = "openarc" · `angle` = 0 80 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/flower_02/convert1` — `convert`
- inputs: 0 ← `revolve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 1 · `orderu` = 4

#### `/flower_02/copy2` — `copy`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=38)]: `ncy` = 4 · `r` = 0 90 0 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/flower_02/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/flower_02/color1` — `color`
- inputs: 0 ← `uvflatten1`
- parms: `class` = 1 · `color` = 1 ƒ`stamp("../../plant_create_02/lsystem7","color",0)` 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_02/sphere3` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 0.03 0.03 0.03 · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = 10 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "off" · `triangularpoles` = "off"

#### `/flower_02/color3` — `color`
- inputs: 0 ← `sphere3`
- parms: `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/flower_02/xform8` — `xform` [template]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.25 0.25 0.25 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_02/merge5` — `merge` [display, render]
- inputs: 0 ← `uvunwrap1`; 1 ← `xform8`

#### `/flower_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

### Network `/plant_create_02` (11 nodes, context Sop)


#### `/plant_create_02/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FL_01

#### `/plant_create_02/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FL_02

#### `/plant_create_02/switch1` — `switch`
- inputs: 0 ← `object_merge6`; 1 ← `object_merge5`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/plant_create_02/lsystem7` — `lsystem`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3)]: `type` = "skel" · `generations` = ƒ`$F` · `t` = 0 0 0 · `randscale` = 0 · `randseed` = 0 · `contAngl` = "on" · `contLength` = "on" · `contWidth` = "on" · `doColor` = "off" · `colorMap` = "" · `inc` = 0.1 0.1 · `pointwidth` = "off" · `rows` = 3 · `cols` = 3 · `tension` = 3 · `smooth` = 0 · `thickinit` = 0.144 · `thickscale` = 0.9 · `doTexture` = "off" · `vertinc` = 0.1 · `stepinit` = 0.2 · `stepscale` = 0.098 · `angleinit` = 30 · `anglescale` = -0.003 · `varb` = 1 · `varc` = 1 · `vard` = 1 · `gravity` = 9.3 · `numvars` = 1 · `picfile` = circle.pic · `grpprefix` = lsys · `chanprefix` = lsys · `stampA` = lsys · `stampB` = color · `stampC` = "" · `rules` = 0 0 0 · `usefile` = "off" · `writerules` = 0 · `rulefile` = ./rules.txt · `context` = F+- · `contextincludessiblings` = "off" · `premise` = A(20) · `userule1` = "on" · `rule1` = X(h,l):(h>0)&(t<15)=/(137.5)!T(10)F[&FB(h,l)]X(h-1,l) · `userule2` = "on" · `rule2` = "J(m,0,r,q): (m>=0.5)&(r<2) =J(m,0,r+0.5,q+0.2)" · `userule3` = "on" · `rule3` = "J(m,0,r,q): (m<0.5) =J(m+0.01,0,r,q)" · `userule4` = "on" · `rule4` = A(e,0):(e>5)=/(137.5)!F(0.3)[&FX(e,e)]A(e-1,0) · `userule5` = "on" · `rule5` = "" · `userule6` = "on" · `rule6` = "B(v,u): (t>15)&(u>10)=B(v,u-0.5)" · `userule7` = "on" · `rule7` = "B(v,u): (t>15)&(u<=10)&(v>0)=B(v-1,u)" · `userule8` = "on" · `rule8` = "B(v,u): (t>15)&(u<=10)&(v=0)=J(0.05,0,0,0)" · `userule9` = "on" · `rule9` = "" · `userule10` = "on" · `rule10` = "" · `userule11` = "on" · `rule11` = "" · `userule12` = "on" · `rule12` = "" · `userule13` = "on" · `rule13` = "" · `userule14` = "on" · `rule14` = "" · `userule15` = "on" · `rule15` = "" · `userule16` = "on" · `rule16` = "" · `userule17` = "on" · `rule17` = "" · `userule18` = "on" · `rule18` = "" · `userule19` = "on" · `rule19` = "" · `userule20` = "on" · `rule20` = "" · `userule21` = "on" · `rule21` = "" · `userule22` = "on" · `rule22` = "" · `userule23` = "on" · `rule23` = "" · `userule24` = "on" · `rule24` = "" · `userule25` = "on" · `rule25` = "" · `varname0` = e · `varvalue0` = 15

#### `/plant_create_02/delete1` — `delete`
- inputs: 0 ← `lsystem7`
- parms [defaults: consensus(n=3347)]: `group` = lsysJ · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_02/polywire1` — `polywire`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`constant()` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/plant_create_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/plant_create_02/color2` — `color`
- inputs: 0 ← `fuse1`
- parms: `class` = 1 · `color` = 0 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/plant_create_02/delete2` — `delete`
- inputs: 0 ← `lsystem7`
- parms [defaults: consensus(n=3347)]: `group` = lsysJ · `negate` = "keep" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_02/merge1` — `merge`
- inputs: 0 ← `color2`; 1 ← `delete2`

#### `/plant_create_02/fuse2` — `fuse::2.0` [display, render, template]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/flower_04` (15 nodes, context Sop)


#### `/flower_04/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.0953905,1.2881,-0.0770805 0.383133,1.29788,-0.0823004 0.68323,1.07519,-0.0209072 1.10239,0.852972,-0.0897884 1.36758,-0.563436,-0.265114 0.11233,-0.543914,0 -0.0472969,-1.02871,0 " · `close` = "off"

#### `/flower_04/point1` — `point`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`constant()` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/flower_04/mirror1` — `mirror`
- inputs: 0 ← `point1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -0.126334 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/flower_04/skin1` — `skin`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "skip" · `inc` = 1 · `prim` = "on" · `polys` = "on"

#### `/flower_04/delete1` — `delete`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/flower_04/xform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("/obj/flower_models/flower_02/mirror1/originx")` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`ch("/obj/flower_models/flower_02/mirror1/originx")` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_04/twist1` — `twist`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=5)]: `group` = "" · `op` = "bend" · `paxis` = "z" · `saxis` = "y" · `p` = 0 0 0 · `strength` = -59.5 · `roll` = 0

#### `/flower_04/xform1` — `xform`
- inputs: 0 ← `twist1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 0.9 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_04/color1` — `color`
- inputs: 0 ← `xform1`
- parms: `class` = 1 · `color` = 0.88674 0.9 0.1044 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_04/subnet1` — `subnet`

#### `/flower_04/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `subnet1`

#### `/flower_04/copy1` — `copy`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=38)]: `ncy` = 5 · `r` = 0 0 ƒ`360/5` · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/flower_04/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 0.2 0.2 0.2 · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = 10 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "off" · `triangularpoles` = "off"

#### `/flower_04/merge1` — `merge`
- inputs: 0 ← `copy1`; 1 ← `sphere1`

#### `/flower_04/xform3` — `xform` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

### Network `/flower_04/subnet1` (8 nodes, context Sop)


#### `/flower_04/subnet1/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0.1 1 · `dist` = 1 · `points` = 3 · `order` = 3

#### `/flower_04/subnet1/edit1` — `edit`
- inputs: 0 ← `line1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "2 " · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 1 · `leadislandhint` = "" · `distmetric` = "globalconnected" · `rad` = 0.578 · `fd` = 0.1 · `bd` = -0.1 · `sculptrad` = 0.1 · `uvradius` = 0.1

#### `/flower_04/subnet1/sphere2` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 0.02 0.12 0.12 · `t` = ƒ`point("../edit1",2,"P",0)` ƒ`point("../edit1",2,"P",1)` ƒ`point("../edit1",2,"P",2)` · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = 10 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "off" · `triangularpoles` = "off"

#### `/flower_04/subnet1/color2` — `color`
- inputs: 0 ← `sphere2`
- parms: `class` = 1 · `color` = 0.5 0.25 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_04/subnet1/convert1` — `convert`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/flower_04/subnet1/polywire1` — `polywire`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=68)]: `radius` = 0.026 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/flower_04/subnet1/color3` — `color`
- inputs: 0 ← `polywire1`
- parms: `class` = 1 · `color` = 0 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_04/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `polywire1`; 1 ← `color3`; 2 ← `color2`

### Network `/flower_03` (15 nodes, context Sop)


#### `/flower_03/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.115325,3.17784,-0.0770807 0.553223,2.52247,0.504429 1.13606,0.504816,-0.0897884 0.11233,-0.543914,0 -0.0472969,-1.02871,0 " · `close` = "off"

#### `/flower_03/point1` — `point`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`constant()` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/flower_03/mirror1` — `mirror`
- inputs: 0 ← `point1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -0.126334 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/flower_03/skin1` — `skin`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "skip" · `inc` = 1 · `prim` = "on" · `polys` = "on"

#### `/flower_03/delete1` — `delete`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/flower_03/xform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("/obj/flower_models/flower_03/mirror1/originx")` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`ch("/obj/flower_models/flower_03/mirror1/originx")` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_03/twist1` — `twist`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=5)]: `group` = "" · `op` = "bend" · `paxis` = "z" · `saxis` = "y" · `p` = 0 0 0 · `strength` = 59 · `roll` = 0

#### `/flower_03/xform1` — `xform`
- inputs: 0 ← `twist1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 0.9 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/flower_03/color1` — `color`
- inputs: 0 ← `xform1`
- parms: `class` = 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_03/subnet1` — `subnet`

#### `/flower_03/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `subnet1`

#### `/flower_03/copy1` — `copy`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=38)]: `ncy` = 5 · `r` = 0 0 ƒ`360/5` · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/flower_03/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 0.2 0.2 0.2 · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = 10 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "off" · `triangularpoles` = "off"

#### `/flower_03/merge1` — `merge`
- inputs: 0 ← `copy1`; 1 ← `sphere1`

#### `/flower_03/xform3` — `xform` [display, render]
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

### Network `/flower_03/subnet1` (8 nodes, context Sop)


#### `/flower_03/subnet1/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0.1 1 · `dist` = 1 · `points` = 3 · `order` = 3

#### `/flower_03/subnet1/edit1` — `edit`
- inputs: 0 ← `line1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "2 " · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 1 · `leadislandhint` = "" · `distmetric` = "globalconnected" · `rad` = 0.578 · `fd` = 0.1 · `bd` = -0.1 · `sculptrad` = 0.1 · `uvradius` = 0.1

#### `/flower_03/subnet1/sphere2` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 0.02 0.12 0.12 · `t` = ƒ`point("../edit1",2,"P",0)` ƒ`point("../edit1",2,"P",1)` ƒ`point("../edit1",2,"P",2)` · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = 10 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "off" · `triangularpoles` = "off"

#### `/flower_03/subnet1/color2` — `color`
- inputs: 0 ← `sphere2`
- parms: `class` = 1 · `color` = 0.5 0.25 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_03/subnet1/convert1` — `convert`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/flower_03/subnet1/polywire1` — `polywire`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=68)]: `radius` = 0.026 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/flower_03/subnet1/color3` — `color`
- inputs: 0 ← `polywire1`
- parms: `class` = 1 · `color` = 0 0.5 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/flower_03/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `polywire1`; 1 ← `color3`; 2 ← `color2`

### Network `/leaf_02` (10 nodes, context Sop)


#### `/leaf_02/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.0953905,1.2881,-0.0770805 0.2789,1.10166,-0.053129 0.595777,0.198917,-0.0549502 0.546337,-0.274974,0.0225203 -0.0472969,-1.02871,0 " · `close` = "off"

#### `/leaf_02/point1` — `point`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`constant()` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/leaf_02/mirror1` — `mirror`
- inputs: 0 ← `point1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -0.0992284 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/leaf_02/skin1` — `skin`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "skip" · `inc` = 1 · `prim` = "on" · `polys` = "on"

#### `/leaf_02/delete1` — `delete`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/leaf_02/xform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("/obj/flower_models/leaf1/mirror1/originx")` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`ch("/obj/flower_models/leaf1/mirror1/originx")` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_02/twist1` — `twist`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=5)]: `group` = "" · `op` = "bend" · `paxis` = "z" · `saxis` = "y" · `p` = 0 0 0 · `strength` = 32.5 · `roll` = 0

#### `/leaf_02/xform1` — `xform`
- inputs: 0 ← `twist1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 0.9 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_02/color1` — `color`
- inputs: 0 ← `xform1`
- parms: `class` = 1 · `color` = 0 0.562 0.26 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/leaf_02/xform3` — `xform` [display, render]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

### Network `/leaf_03` (10 nodes, context Sop)


#### `/leaf_03/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.0953905,1.2881,-0.0770805 0.673623,1.09598,-0.053129 1.01081,-0.000696182,-0.0549502 0.546337,-0.274974,0.0225203 -0.0472969,-1.02871,0 " · `close` = "off"

#### `/leaf_03/point1` — `point`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`constant()` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/leaf_03/mirror1` — `mirror`
- inputs: 0 ← `point1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -0.0992284 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/leaf_03/skin1` — `skin`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "skip" · `inc` = 1 · `prim` = "on" · `polys` = "on"

#### `/leaf_03/delete1` — `delete`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/leaf_03/xform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("/obj/flower_models/leaf2/mirror1/originx")` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`ch("/obj/flower_models/leaf2/mirror1/originx")` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_03/twist1` — `twist`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=5)]: `group` = "" · `op` = "bend" · `paxis` = "z" · `saxis` = "y" · `p` = 0 0 0 · `strength` = 12.6 · `roll` = 0

#### `/leaf_03/xform1` — `xform`
- inputs: 0 ← `twist1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6 0.9 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/leaf_03/copy1` — `copy`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=38)]: `ncy` = 5 · `r` = 0 0 ƒ`360/5` · `p` = ƒ`$CEX` ƒ`$YMIN` 0 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/leaf_03/color1` — `color` [display, render]
- inputs: 0 ← `xform1`
- parms: `class` = 1 · `color` = 0 0.562 0.26 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

### Network `/plant_create_03` (26 nodes, context Sop)


#### `/plant_create_03/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FL_01

#### `/plant_create_03/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FL_01

#### `/plant_create_03/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../LF_01

#### `/plant_create_03/lsystem1` — `lsystem`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge1`; 2 ← `object_merge2`
- parms [defaults: consensus(n=3)]: `type` = "skel" · `generations` = 5 · `t` = 0 0 0 · `randscale` = 0 · `randseed` = 0 · `contAngl` = "on" · `contLength` = "on" · `contWidth` = "on" · `doColor` = "off" · `colorMap` = "" · `inc` = 0.1 0.1 · `pointwidth` = "on" · `rows` = 5 · `cols` = 5 · `tension` = 3 · `smooth` = 0 · `thickinit` = 0.1 · `thickscale` = 0.716 · `doTexture` = "off" · `vertinc` = 0 · `stepinit` = 0.1 · `stepscale` = 0.717 · `angleinit` = 76.4 · `anglescale` = -1 · `varb` = 0 · `varc` = 0 · `vard` = 0 · `gravity` = -50 · `numvars` = 0 · `picfile` = circle.pic · `grpprefix` = lsys · `chanprefix` = lsys · `stampA` = lsys · `stampB` = "" · `stampC` = "" · `rules` = 0 0 0 · `usefile` = "off" · `writerules` = 0 · `rulefile` = ./ruled.txt · `context` = F+- · `contextincludessiblings` = "off" · `premise` = X · `userule1` = "on" · `rule1` = X=!F/(137.5)[&A]X · `userule2` = "on" · `rule2` = "A: t<5=!"FT(-10)F[&M]T(-20)F[^M]T(-12)F/(90)[+A][C][-A]" · `userule3` = "on" · `rule3` = "C:g=1 ="FJ(0.051)" · `userule4` = "on" · `rule4` = "J(h):g>1 ="FK(h)" · `userule5` = "on" · `rule5` = "A: t=5=C" · `userule6` = "on" · `rule6` = "" · `userule7` = "on" · `rule7` = "" · `userule8` = "on" · `rule8` = "" · `userule9` = "on" · `rule9` = "" · `userule10` = "on" · `rule10` = "" · `userule11` = "on" · `rule11` = "" · `userule12` = "on" · `rule12` = "" · `userule13` = "on" · `rule13` = "" · `userule14` = "on" · `rule14` = "" · `userule15` = "on" · `rule15` = "" · `userule16` = "on" · `rule16` = "" · `userule17` = "on" · `rule17` = "" · `userule18` = "on" · `rule18` = "" · `userule19` = "on" · `rule19` = "" · `userule20` = "on" · `rule20` = "" · `userule21` = "on" · `rule21` = "" · `userule22` = "on" · `rule22` = "" · `userule23` = "on" · `rule23` = "" · `userule24` = "on" · `rule24` = "" · `userule25` = "on" · `rule25` = ""

#### `/plant_create_03/delete1` — `delete`
- inputs: 0 ← `lsystem1`
- parms [defaults: consensus(n=3347)]: `group` = "lsysK lsysM lsysJ" · `negate` = "dele" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_03/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/plant_create_03/convert1` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/plant_create_03/resample1` — `resample`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.01 · `dosegs` = "off" · `segs` = 10 · `docurveuattr` = "on"

#### `/plant_create_03/polywire1` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = 0.01 · `jointcorrect` = "on" · `maxscale` = 100 · `smooth` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/plant_create_03/fuse2` — `fuse::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/plant_create_03/color1` — `color`
- inputs: 0 ← `fuse2`
- parms: `color` = 0 0.162 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/plant_create_03/delete2` — `delete`
- inputs: 0 ← `lsystem1`
- parms [defaults: consensus(n=3347)]: `group` = "lsysK lsysJ" · `negate` = "keep" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_03/flower_stem` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/plant_create_03/flower_petals` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/plant_create_03/attribpromote2` — `attribpromote`
- inputs: 0 ← `flower_petals`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/plant_create_03/delete5` — `delete`
- inputs: 0 ← `lsystem1`
- parms [defaults: consensus(n=3347)]: `group` = lsysM · `negate` = "keep" · `affectnumber` = "off" · `pattern` = "" · `range` = 0 ƒ`$N`

#### `/plant_create_03/flower_leaves` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/plant_create_03/attribpromote3` — `attribpromote`
- inputs: 0 ← `flower_leaves`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/plant_create_03/merge4` — `merge`
- inputs: 0 ← `flower_stem`; 1 ← `attribpromote2`; 2 ← `attribpromote3`

#### `/plant_create_03/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge4`
- parms: `ptdel` = "arc div gen lage segs up width"

#### `/plant_create_03/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/plant_create_03/attribpromote1` — `attribpromote`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/plant_create_03/attribcopy1` — `attribcopy`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = " uv" · `usenewname` = "on" · `newname` = uv2

#### `/plant_create_03/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv2 · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/plant_create_03/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = "lsysK lsysM"

#### `/plant_create_03/FLOWER_PRE_PACK_OUT` — `null` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/subnet1` (70 nodes, context Sop)

- dots: __dot3 ← (__dot6) 0 1; __dot6 ← resample1 0 1; __dot7 ← resample1 0 1; __dot8 ← CapuredFlower 0 1

#### `/subnet1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateSkeletonBase

#### `/subnet1/line6` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0.05 0 0 · `dir` = 0 1 0 · `dist` = 2 · `points` = 32 · `order` = 4

#### `/subnet1/sweep1` — `sweep::2.0`
- inputs: 0 ← `line6`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 32 · `width` = 0.8 · `endcaptype` = "none" · `applyscale` = "on" · `scaleramp` = 7 · `applyroll` = "on" · `roll` = -90 · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `normalizev` = "on" · `uvscale_folder` = 1 · `attributes_folder` = 1 · `addptrow` = "on" · `addptcol` = "on" · `scaleramp1pos` = 9.999999974752427e-7 · `scaleramp1value` = 0.17777778208255768 · `scaleramp1interp` = "bezier" · `scaleramp2pos` = 0.06545481085777283 · `scaleramp2value` = 0.17777778208255768 · `scaleramp2interp` = "bezier" · `scaleramp3pos` = 0.29479652643203735 · `scaleramp3value` = 0.8814412355422974 · `scaleramp3interp` = "bezier"

#### `/subnet1/attribpromote4` — `attribpromote`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "vertex" · `outclass` = "point" · `method` = "mean"

#### `/subnet1/AdjustTop` — `attribwrangle`
- inputs: 0 ← `attribpromote4`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `NumRows` = ƒ`ch("../sweep1/cols")` · `Shape` = 3 · `Shape1pos` = 0 · `Shape1value` = 0 · `Shape1interp` = "bezier" · `Amp` = 0.3 · `Shape2pos` = 0.4968394339084625 · `Shape2value` = 0.30136987566947937 · `Shape2interp` = "bezier" · `Shape3pos` = 1 · `Shape3value` = 0 · `Shape3interp` = "bezier"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `NumRows`, `Shape`, `Amp`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/subnet1/AdjustDepth` — `attribwrangle`
- inputs: 0 ← `AdjustTop`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Amp` = -0.51 · `ShapeX` = 3 · `ShapeX1pos` = 0 · `ShapeX1value` = 0 · `ShapeX1interp` = "bezier" · `ShapeZ` = 4 · `ShapeZ1pos` = 0 · `ShapeZ1value` = 0 · `ShapeZ1interp` = "bezier" · `ShapeX2pos` = 0.501896321773529 · `ShapeX2value` = 1 · `ShapeX2interp` = "bezier" · `ShapeZ2pos` = 0.22503159940242767 · `ShapeZ2value` = 0 · `ShapeZ2interp` = "bezier" · `ShapeX3pos` = 1 · `ShapeX3value` = 0 · `ShapeX3interp` = "bezier" · `ShapeZ3pos` = 0.6877370476722717 · `ShapeZ3value` = 1 · `ShapeZ3interp` = "bezier" · `ShapeZ4pos` = 1 · `ShapeZ4value` = 0 · `ShapeZ4interp` = "bezier"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amp`, `ShapeX`, `ShapeZ`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/subnet1/NoiseUniform` — `attribvop`
- inputs: 0 ← `AdjustDepth`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `rough` = 0.1 · `cc_amp` = 0.14 · `freq` = 5.4 · `exp` = 2
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `rough`, `cc_amp`, `freq`, `exp`

#### `/subnet1/attribvop5` — `attribvop`
- inputs: 0 ← `NoiseUniform`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `Amp` = 0.01 · `ramp` = 4 · `ramp1pos` = 0.3006536066532135 · `ramp1interp` = "bezier" · `ramp2pos` = 0.6492374539375305 · `ramp2value` = 1.0000001192092896 · `ramp2interp` = "bezier" · `ramp3pos` = 0.6906318068504333 · `ramp3value` = 1.0000001192092896 · `ramp3interp` = "bezier" · `ramp4pos` = 1 · `ramp4value` = 0 · `ramp4interp` = "bezier"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `Amp`, `ramp`

#### `/subnet1/normal2` — `normal`
- inputs: 0 ← `attribvop5`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/subnet1/groupexpression1` — `groupexpression`
- inputs: 0 ← `normal2`
- parms: `grouptype` = "point" · `expressions` = 1 · `vex_cwdpath` = . · `vex_matchattrib` = id · `updatecode` = 0 · `generatedcode` = "" · `enable1` = "on" · `groupname1` = vellumpin · `snippet1` = "i@ptrow < chi("PinArea")" · `mergeop1` = "replace" · `folder_generatedparms` = 0 · `PinArea` = 3
- spare parms: `PinArea`, `grouptype`, `expressions`, `enable#`, `groupname#`, `snippet#`, `mergeop#`, `vex_cwdpath`, `vex_matchattrib`, `updatecode`, `generatedcode`

#### `/subnet1/PetalGeo` — `null`
- inputs: 0 ← `groupexpression1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `PetalGeo`
- parms: `snippet` = "v@P = v@uv;" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet1/pointvop1` — `attribvop`
- inputs: 0 ← `object_merge1`; 1 ← `attribwrangle7`; 2 ← `PetalGeo`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/subnet1/captureproximity2` — `captureproximity`
- inputs: 0 ← `PetalGeo`; 1 ← `pointvop1`
- parms [defaults: consensus(n=4)]: `group` = "" · `capturegroup` = "" · `rootpath` = "" · `extraregions` = "" · `captureregionsop` = "capture" · `dosubnets` = "off" · `relativeskel` = "on" · `usecaptpose` = "off" · `cookat` = "captureframe" · `captframe` = 0 · `weightmethod` = "weightClosestRegionObject" · `weightFrom` = "surface" · `dropoff` = 5 · `maxinfluences` = 16 · `normweights` = "on" · `destroyweights` = "on" · `blendfactor` = 1 · `color` = "colDefault" · `zeroweightcolor` = 1 1 1 · `forcecook` = 0

#### `/subnet1/CapuredPetal` — `null`
- inputs: 0 ← `captureproximity2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/PetalSkeleton` — `null`
- inputs: 0 ← `pointvop1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/characterpack2` — `kinefx::characterpack`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `CapuredPetal`; 1 ← `PetalSkeleton`; 2 ← `PetalSkeleton`

#### `/subnet1/copyPetals` — `copyxform`
- inputs: 0 ← `characterpack2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 16 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 -0.001 0 · `r` = 0 137.5 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/subnet1/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `copyPetals`
- parms: `class` = "primitive" · `snippet` = "i@copyid = i@primnum / 3;" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet1/characterunpack2` — `kinefx::characterunpack`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `attribwrangle3`
- parms: `transfer_attributes` = copyid

#### `/subnet1/attribpromote7` — `attribpromote`
- inputs: 0 ← `characterunpack2` (out 1)
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/subnet1/CopyIDToName` — `attribwrangle`
- inputs: 0 ← `attribpromote7`
- parms: `snippet` = "s@name = "copy_" + itoa(i@copyid) + "_" + s@name;" · `bindings` = 0 · `groupbindings` = 0

#### `/subnet1/attribute2` — `attribute`
- inputs: 0 ← `CopyIDToName`
- parms [defaults: consensus(n=3)]: `_label1_` = From To · `ptrenames` = 5 · `ptdel` = "" · `ptkeep` = * · `_label2_` = From To · `vtxrenames` = 5 · `vtxdel` = "" · `vtxkeep` = * · `_label3_` = From To · `primrenames` = 5 · `primdel` = "" · `primkeep` = * · `_label4_` = From To · `detailrenames` = 5 · `dtldel` = "" · `dtlkeep` = * · `_label5_` = RiName RiType Offset "" · `rmanconversions` = 5 · `ridefault` = "off" · `updatevar` = "on" · `overwrite` = "off" · `encodenames` = "off" · `frompt0` = copyid · `topt0` = copynum · `frompt1` = "" · `topt1` = "" · `frompt2` = "" · `topt2` = "" · `frompt3` = "" · `topt3` = "" · `frompt4` = "" · `topt4` = "" · `fromvtx0` = "" · `tovtx0` = "" · `fromvtx1` = "" · `tovtx1` = "" · `fromvtx2` = "" · `tovtx2` = "" · `fromvtx3` = "" · `tovtx3` = "" · `fromvtx4` = "" · `tovtx4` = "" · `frompr0` = "" · `topr0` = "" · `frompr1` = "" · `topr1` = "" · `frompr2` = "" · `topr2` = "" · `frompr3` = "" · `topr3` = "" · `frompr4` = "" · `topr4` = "" · `fromdtl0` = "" · `todtl0` = "" · `fromdtl1` = "" · `todtl1` = "" · `fromdtl2` = "" · `todtl2` = "" · `fromdtl3` = "" · `todtl3` = "" · `fromdtl4` = "" · `todtl4` = "" · `hname0` = "" · `riname0` = "" · `ritype0` = vtx_float · `rioff0` = 0 · `hname1` = "" · `riname1` = "" · `ritype1` = vtx_float · `rioff1` = 0 · `hname2` = "" · `riname2` = "" · `ritype2` = vtx_float · `rioff2` = 0 · `hname3` = "" · `riname3` = "" · `ritype3` = vtx_float · `rioff3` = 0 · `hname4` = "" · `riname4` = "" · `ritype4` = vtx_float · `rioff4` = 0

#### `/subnet1/IDToMask` — `attribwrangle`
- inputs: 0 ← `attribute2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `NumPetals` = ƒ`ch("../copyPetals/ncy")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `NumPetals`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/subnet1/FlowerSkeleton` — `null`
- inputs: 0 ← `IDToMask`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/rigattribwrangle3` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `FlowerSkeleton`
- parms: `group` = petal_root · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `rotate` = -68.1 · `scale` = 5 · `scale1pos` = 9.999999974752427e-7 · `scale1value` = 0.5890411138534546 · `scale1interp` = "bspline" · `scale2pos` = 0.1992882490158081 · `scale2value` = 0.6438356041908264 · `scale2interp` = "bspline" · `scale3pos` = 0.5290628671646118 · `scale3value` = 0.8767123222351074 · `scale3interp` = "bspline" · `scale4pos` = 0.7876631021499634 · `scale4value` = 0.6575342416763306 · `scale4interp` = "bspline" · `scale5pos` = 1 · `scale5value` = 0.6438356041908264 · `scale5interp` = "bspline"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `rotate`, `scale`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/subnet1/rigattribwrangle4` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigattribwrangle3`
- parms: `group` = petal_stem · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `Amount` = 25 · `Shape_Upper` = 4 · `Shape_Upper1pos` = 0.015250544995069504 · `Shape_Upper1value` = 0.31506848335266113 · `Shape_Upper1interp` = "bezier" · `Shape_Lower` = 3 · `Shape_Lower1pos` = 9.999999974752427e-7 · `Shape_Lower1value` = 0.34246575832366943 · `Shape_Lower1interp` = "bezier" · `Shape_Upper2pos` = 0.37690630555152893 · `Shape_Upper2value` = 1 · `Shape_Upper2interp` = "bezier" · `Shape_Lower2pos` = 0.35511982440948486 · `Shape_Lower2value` = 1 · `Shape_Lower2interp` = "bezier" · `Shape_Upper3pos` = 0.7015250325202942 · `Shape_Upper3value` = 0 · `Shape_Upper3interp` = "bezier" · `Shape_Lower3pos` = 1 · `Shape_Lower3value` = 0.8767123222351074 · `Shape_Lower3interp` = "bezier" · `Shape_Upper4pos` = 1 · `Shape_Upper4value` = 0 · `Shape_Upper4interp` = "bezier"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amount`, `Shape_Upper`, `Shape_Lower`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/subnet1/rigattribwrangle5` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigattribwrangle4`
- parms: `group` = petal_branch · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `Amount` = 25.2 · `Shape_Upper` = 1 · `Shape_Upper1pos` = 0.16788321733474731 · `Shape_Upper1value` = 0.4444444477558136 · `Shape_Upper1interp` = "linear" · `Shape_Lower` = 1 · `Shape_Lower1pos` = 0.36739659309387207 · `Shape_Lower1value` = 0.5111111402511597 · `Shape_Lower1interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amount`, `Shape_Upper`, `Shape_Lower`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/subnet1/delete1` — `delete`
- inputs: 0 ← `rigattribwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = ikctrl · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/subnet1/rigpose1` — `kinefx::rigpose`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`
- parms: `commands` = 0 · `transformations` = 1 · `outputtrs_folder` = 0 · `outputinternal_folder` = 0 · `configurations` = 0 · `viewerrigs` = 0 · `enable0` = "on" · `group0` = @name=copy_6_petal_15 · `mode0` = "pre" · `bake0` = 0 · `xOrd0` = "srt" · `rOrd0` = "xyz" · `t0` = 0 0 0 · `r0` = 0 0 0 · `s0` = 1 1 1 · `pivot0` = 0 · `p0` = 0 0 0 · `pivot_r0` = 0 0 0

#### `/subnet1/fullbodyik1` — `kinefx::fullbodyik`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigattribwrangle5`; 1 ← `rigpose1`
- parms: `solver` = "solvephysfbik" · `target_display` = 0 · `src_display` = 0 · `sepparm2` =  · `sepparm4` =  · `mapusing` = "matchattrib" · `sepparm3` =  · `configure` = 0 · `offsets` = 0 · `sepparm` =  · `comconfig` = 0 · `configurations` = 0

#### `/subnet1/rigattribwrangle6` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `fullbodyik1`
- parms: `group` = petal_root · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Distance`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/subnet1/bonedeform2` — `bonedeform`
- inputs: 0 ← `(__dot8)`; 1 ← `FlowerSkeleton`; 2 ← `rigattribwrangle5`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "off" · `deletepointtcolors` = "off"

#### `/subnet1/bonedeform3` — `bonedeform`
- inputs: 0 ← `bonedeform2`; 1 ← `rigattribwrangle5`; 2 ← `fullbodyik1`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "off" · `deletepointtcolors` = "off"

#### `/subnet1/bonedeform4` — `bonedeform`
- inputs: 0 ← `bonedeform3`; 1 ← `fullbodyik1`; 2 ← `rigattribwrangle6`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "on" · `deletepointtcolors` = "off"

#### `/subnet1/vellumcloth1` — `vellumconstraints`
- inputs: 0 ← `bonedeform4`
- parms: `constrainttype` = "cloth" · `bendtype` = "angle" · `grouptype` = "prims" · `sepparm` =  · `domass` = "calcvarying" · `scaledensitymode` = "none" · `dothickness` = "calcuniform" · `scalethicknessmode` = "none" · `sepparm2` =  · `targetgrouptype` = "prims" · `pintype` = "hard" · `slidingscalemode` = "none" · `docompress` = "on" · `stretchvelblendscalemode` = "none" · `dostretchgrp` = "on" · `bendstiffnessexp` = "-4" · `dobendgrp` = "on"

#### `/subnet1/vellumconstraints1` — `vellumconstraints`
- inputs: 0 ← `vellumcloth1`; 1 ← `vellumcloth1` (out 1); 2 ← `vellumcloth1` (out 2)
- parms: `constrainttype` = "pin" · `bendtype` = "angle" · `grouptype` = "prims" · `sepparm` =  · `scaledensitymode` = "none" · `scalethicknessmode` = "none" · `sepparm2` =  · `targetgrouptype` = "prims" · `pintype` = "soft" · `matchanimation` = "on" · `slidingscalemode` = "none" · `stretchvelblendscalemode` = "none"

#### `/subnet1/vellumsolver1` — `vellumsolver`
- inputs: 0 ← `vellumconstraints1`; 1 ← `vellumconstraints1` (out 1); 2 ← `vellumconstraints1` (out 2)
- parms: `solvermode` = "full" · `gravity` = 0 0 0 · `veldamping` = 0.1 · `windshadow_type` = "none" · `sepparm` =  · `targetmethod` = "first" · `showguide` = "on" · `guide_showthickness` = "off" · `guide_thicknesscolor` = 0 0.9 0 · `guide_showthicknessextrude` = "off" · `guide_showfailedself` = "off" · `guide_failedself` = 0.9 0 0 · `guide_showfailedexternal` = "off" · `guide_failedexternal` = 0.9 0.45 0 · `guide_showwelds` = "off" · `guide_weldcolor` = 0 0.9 0.45 · `guide_colvisscale` = 1 · `guide_usegroup` = "off" · `guide_constraintgroup` = "" · `guide_showpin` = "off" · `guide_pincolor` = 0.25 0 0.5 · `guide_showstitch` = "off" · `guide_stitchcolor` = 0.9 0.9 0 · `guide_showattach` = "off" · `guide_attachcolor` = 0 0.45 0.9 · `guide_constraintvisradius` = 0.01 · `vis_mode` = "none" · `vis_displaygeo` = "on" · `vis_maxstretchstress` = 0.01 · `vis_maxbendstress` = 0.001 · `vis_maxstretchdistance` = 0.01 · `vis_maxstretchratio` = 0.1 · `vis_maxbendangle` = 5 · `vis_maxstretchplasticflow` = 1 · `vis_maxbendplasticflow` = 10 · `vis_maxvolumestress` = 0.01 · `vis_maxvolumedistance` = 0.0001 · `vis_maxvolumeratio` = 0.1 · `windshadow_maskfalloff1pos` = 0.8500000238418579 · `windshadow_maskfalloff1value` = 1 · `windshadow_maskfalloff1interp` = "linear" · `windshadow_maskfalloff2pos` = 0.9973856210708618 · `windshadow_maskfalloff2value` = 0 · `windshadow_maskfalloff2interp` = "linear"

#### `/subnet1/orientalongcurve3` — `orientalongcurve`
- inputs: 0 ← `(__dot7)`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 1 · `roll` = 180 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/subnet1/petal_stem` — `groupcreate`
- inputs: 0 ← `orientalongcurve3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 0.48 · `points` = 8 · `order` = 4

#### `/subnet1/orientalongcurve2` — `orientalongcurve`
- inputs: 0 ← `line4`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 1 · `applyroll` = "on" · `roll` = 180 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/subnet1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `orientalongcurve2`; 1 ← `(__dot3)`
- parms [defaults: consensus(n=335)]: `targetgroup` = 4-13 · `idattrib` = name

#### `/subnet1/petal_branch` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/line5` — `line`
- comment: Referenced from line4
- parms [defaults: consensus(n=191)]: `type` = ƒ`ch("../line4/type")` · `origin` = ƒ`ch("../line4/originx")` ƒ`ch("../line4/originy")` ƒ`ch("../line4/originz")` · `dir` = ƒ`-ch("../line4/dirx")` ƒ`ch("../line4/diry")` ƒ`ch("../line4/dirz")` · `dist` = ƒ`ch("../line4/dist")` · `points` = ƒ`ch("../line4/points")` · `order` = ƒ`ch("../line4/order")`

#### `/subnet1/orientalongcurve4` — `orientalongcurve`
- inputs: 0 ← `line5`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 1 · `roll` = 180 · `scales_folder` = 1 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/subnet1/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `orientalongcurve4`; 1 ← `(__dot3)`
- parms [defaults: consensus(n=335)]: `targetgroup` = 4-13 · `idattrib` = name

#### `/subnet1/groupcreate` — `groupcreate`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = petal_branch · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/merge3` — `merge`
- inputs: 0 ← `petal_stem`; 1 ← `petal_branch`; 2 ← `groupcreate`

#### `/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/subnet1/rigdoctor2` — `kinefx::rigdoctor`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `fuse1`
- parms: `freezefolder` = 0 · `stash` = "" · `pointnames` = 0 · `nameprefix` = petal_ · `hierarchy` = 0 · `onfailure` = "warning" · `transformations` = 0 · `visualize` = 1 · `jointscale` = 0.001

#### `/subnet1/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0.5 0.02 0 · `dir` = 0 1 0 · `dist` = 0.96 · `points` = 16 · `order` = 4

#### `/subnet1/petal_root` — `groupcreate`
- inputs: 0 ← `rigdoctor2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/group1` — `groupcreate`
- inputs: 0 ← `petal_root`
- parms [defaults: consensus(n=2338)]: `groupname` = ikctrl · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = `chs("../line3/points")-1` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/resample1` — `resample`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10 · `docurveuattr` = "on"

#### `/subnet1/CreateSkeletonBase` — `null`
- inputs: 0 ← `group1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/foreach_begin1` — `block_begin`
- inputs: 0 ← `characterunpack2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/subnet1/attribpromote5` — `attribpromote`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "primitive" · `outclass` = "detail" · `method` = "mean"

#### `/subnet1/captureattribunpack1` — `captureattribunpack`
- inputs: 0 ← `attribpromote5`
- parms [defaults: consensus(n=3)]: `class` = "point" · `attrib` = boneCapture · `prefix` = "" · `secondaryprefix` = secondary · `unpackproperties` = "on" · `unpackdata` = "on" · `deletecapture` = "on"

#### `/subnet1/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `captureattribunpack1`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/subnet1/captureattribpack2` — `captureattribpack`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=3)]: `class` = "point" · `attrib` = boneCapture · `prefix` = "" · `secondaryprefix` = secondary · `packproperties` = "on" · `packdata` = "on" · `deletecapture` = "on"

#### `/subnet1/attribpromote6` — `attribpromote`
- inputs: 0 ← `captureattribpack2`
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "detail" · `outclass` = "primitive" · `method` = "mean"

#### `/subnet1/foreach_end1` — `block_end`
- inputs: 0 ← `attribpromote6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = copyid · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/subnet1/CapuredFlower` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/attribcopy1` — `attribcopy`
- inputs: 0 ← `bonedeform4`; 1 ← `vellumsolver1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = P · `usenewname` = "off" · `newname` = ""

#### `/subnet1/normal3` — `normal`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 90 · `origifzero` = "on"

#### `/subnet1/timeshift1` — `timeshift`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = 80 · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND`

#### `/subnet1/switch2` — `switch`
- inputs: 0 ← `normal3`; 1 ← `timeshift1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/subnet1/null1` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `null1`
- parms: `outputidx` = 0

### Network `/subnet1/NoiseUniform` (12 nodes, context Vop)


#### `/subnet1/NoiseUniform/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/subnet1/NoiseUniform/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 1 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/subnet1/NoiseUniform/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ fractal == none }" · `tags` = ""

#### `/subnet1/NoiseUniform/cc_amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = cc_amp · `parmlabel` = "Final Amplitude" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/subnet1/NoiseUniform/unifiednoise1` — `unifiednoise::3.0`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `freq`; 16 ← `rough`; 27 ← `cc_amp`
- parms: `signature` = default · `basis` = perlin · `freq` = ƒ`ch('../freq/float4def1')` ƒ`ch('../freq/float4def2')` ƒ`ch('../freq/float4def3')` ƒ`ch('../freq/float4def4')` · `fractal` = fBm · `rough` = ƒ`ch('../rough/floatdef')` · `cc_amp` = ƒ`ch('../cc_amp/float3def1')` ƒ`ch('../cc_amp/float3def2')` ƒ`ch('../cc_amp/float3def3')`

#### `/subnet1/NoiseUniform/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 7)

#### `/subnet1/NoiseUniform/exp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = exp · `parmlabel` = Falloff · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/subnet1/NoiseUniform/pow1` — `pow`
- inputs: 0 ← `vectofloat1` (out 1); 1 ← `exp`
- parms [defaults: consensus(n=46)]: `exp` = ƒ`ch('../exp/floatdef')`

#### `/subnet1/NoiseUniform/multiply1` — `multiply`
- inputs: 0 ← `unifiednoise1`; 1 ← `pow1`

#### `/subnet1/NoiseUniform/floattovec1` — `floattovec`
- inputs: 2 ← `multiply1`

#### `/subnet1/NoiseUniform/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/subnet1/NoiseUniform/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/subnet1/attribvop5` (11 nodes, context Vop)


#### `/subnet1/attribvop5/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/subnet1/attribvop5/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = ptcol · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/subnet1/attribvop5/random1` — `random`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=6)]: `signature` = default · `pos` = 0 · `pos_i` = 0 · `pos_v1d` = 0 0 0 · `pos_p1d` = 0 0 0 · `pos_n1d` = 0 0 0 · `pos_c1d` = 0 0 0 · `pos_v41d` = 0 0 0 0 · `pos_uf1d` = 0 · `pos_uv1d` = 0 0 0 · `pos_up1d` = 0 0 0 · `pos_un1d` = 0 0 0 · `pos_uc1d` = 0 0 0 · `roundtoint` = "on"

#### `/subnet1/attribvop5/fit1` — `fit`
- inputs: 0 ← `random1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = -1 · `destmax` = 1

#### `/subnet1/attribvop5/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Amp · `parmlabel` = Amp · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/subnet1/attribvop5/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 7)

#### `/subnet1/attribvop5/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/subnet1/attribvop5/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `input2`; 2 ← `ramp1`

#### `/subnet1/attribvop5/floattovec1` — `floattovec`
- inputs: 2 ← `multiply1`

#### `/subnet1/attribvop5/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/subnet1/attribvop5/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/subnet1/pointvop1` (4 nodes, context Vop)


#### `/subnet1/pointvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/subnet1/pointvop1/xyzdist1` — `xyzdist`
- inputs: 0 ← `geometryvopglobal1` (out 19); 2 ← `geometryvopglobal1`
- parms [defaults: consensus(n=2)]: `input` = $HH/geo/defgeo.bgeo · `group` = "" · `maxdist` = 1e10

#### `/subnet1/pointvop1/primuv1` — `primuv`
- inputs: 0 ← `geometryvopglobal1` (out 20); 2 ← `xyzdist1` (out 1); 3 ← `xyzdist1` (out 2)
- parms [defaults: consensus(n=2)]: `signature` = default · `file` = $HH/geo/defgeo.bgeo · `attrib` = P · `prim` = 0 · `uv` = 0 0 0 · `u` = 0 · `v` = 0 · `w` = 0

#### `/subnet1/pointvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `primuv1`

## Code (wrangles, Python, multi-line strings) in full

### `/subnet1/AdjustTop` · `snippet` (attribwrangle)
```c
int lastrow = chi("NumRows")-1;

float mask = fit(i@ptrow, lastrow-10, lastrow, 0.0, 1.0);

v@P += set(0, chramp("Shape", @uv.x) * chf("Amp") * mask, 0);
```

### `/subnet1/AdjustDepth` · `snippet` (attribwrangle)
```c
float amp = chf("Amp");
v@P += set(0, 0, chramp("ShapeX", @uv.x) * chramp("ShapeZ", @uv.y) * amp);
```

### `/subnet1/IDToMask` · `snippet` (attribwrangle)
```c
int numPetals = chi("NumPetals");
f@petal_mask = fit(i@copynum, 0, numPetals-1, 0.0, 1.0);
```

### `/subnet1/rigattribwrangle3` · `snippet` (kinefx::rigattribwrangle)
```c
float rot = chf("rotate");
float scale = chramp("scale", f@petal_mask);

prerotate(4@localtransform, radians(rot), {0,1,0});
prescale(4@localtransform, set(scale, scale, scale));
```

### `/subnet1/rigattribwrangle4` · `snippet` (kinefx::rigattribwrangle)
```c
float amp = chf("Amount");
float rotShapeUpper = fit01(chramp("Shape_Upper", f@curveu), -1, 1);
float rotShapeLower = fit01(chramp("Shape_Lower", f@curveu), -1, 1);

vector axis = {0,1,0};
float angle = radians(amp) * lerp(rotShapeUpper, rotShapeLower, f@petal_mask);

prerotate(4@localtransform, angle, axis);
```

### `/subnet1/rigattribwrangle5` · `snippet` (kinefx::rigattribwrangle)
```c
float amp = chf("Amount");
float rotShapeUpper = fit01(chramp("Shape_Upper", f@curveu), -1, 1);
float rotShapeLower = fit01(chramp("Shape_Lower", f@curveu), -1, 1);

vector axis = {0,1,0};
float angle = radians(amp) * lerp(rotShapeUpper, rotShapeLower, f@petal_mask);

prerotate(4@localtransform, angle, axis);
```

### `/subnet1/rigattribwrangle6` · `snippet` (kinefx::rigattribwrangle)
```c
float dist = chf("Distance") * f@petal_mask;

translate(4@localtransform, set(0, -dist, 0));
```

### `/subnet1/attribwrangle4` · `snippet` (attribwrangle)
```c
string oldnames[] = s[]@boneCapture_pCaptPath;
string newnames[];

foreach(string name; oldnames){
    name = "copy_" + itoa(i@copyid) + "_" + name;
    append(newnames, name);
}

s[]@boneCapture_pCaptPath = newnames;
```
