# CopyWithRotation 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CopyTools/AB.CopyWithRotation.1.0.hda`
- extracted: `C:/abtmp/mx/CopyWithRotation_1.0/AB_8_8Sop_1CopyWithRotation_8_81.0`
- operator: `AB::CopyWithRotation::1.0` label "AB Copy With Rotation"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 25
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`addconst` 3, `parameter` 2, `testgeometry_pighead` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `eulertoquat::2.0` 1, `bind` 1, `random` 1, `multiply` 1, `fit` 1, `add` 1, `degtorad` 1, `geometryvopoutput` 1, `vectofloat` 1, `floattovec` 1, `grid` 1, `copytopoints` 1, `tube` 1, `switch` 1, `sphere` 1, `scatter::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)

- dots: __dot4 ← grid2 0 1

#### `/testgeometry_pighead2` — `testgeometry_pighead`

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 4 4 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 10 · `cols` = 10

#### `/scatter2` — `scatter::2.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=36)]: `npts` = 1000 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/sphere2` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/switch2` — `switch`
- inputs: 0 ← `(__dot4)`; 1 ← `scatter2`; 2 ← `sphere2`; 3 ← `testgeometry_pighead2`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/rotate_in_degrees` — `attribvop`
- inputs: 0 ← `switch2`
- comment: Create orient attribute to orient copies. Quaternions give you rotates and artists like rotate in degrees. On the axis you want no less! Add rand to taste in degrees.
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `rotate` = 1 0.59999999999999998 0 · `random_amount` = 90 90 90
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `rotate`, `random_amount`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "prim" · `orient` = "z" · `cap` = "off" · `t` = 0 0 ƒ`ch("height")/2` · `rad` = 0 0.040000000000000001 · `radscale` = 1 · `height` = 0.10000000000000001 · `cols` = 12

#### `/copy_to_orient` — `copytopoints` [display, render]
- inputs: 0 ← `tube2`; 1 ← `rotate_in_degrees`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

### Network `/rotate_in_degrees` (16 nodes, context Vop)


#### `/rotate_in_degrees/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/rotate_in_degrees/rot` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rotate · `parmlabel` = Rotate · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/rotate_in_degrees/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 12)

#### `/rotate_in_degrees/addconst1` — `addconst`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=5)]: `signature` = f · `addconst` = 1.0009999999999999

#### `/rotate_in_degrees/addconst2` — `addconst`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=5)]: `signature` = f · `addconst` = 100.001

#### `/rotate_in_degrees/addconst3` — `addconst`
- inputs: 0 ← `vectofloat1` (out 2)
- parms [defaults: consensus(n=5)]: `signature` = f · `addconst` = 10000.001

#### `/rotate_in_degrees/floattovec1` — `floattovec`
- inputs: 0 ← `addconst1`; 1 ← `addconst2`; 2 ← `addconst3`

#### `/rotate_in_degrees/random1` — `random`
- inputs: 0 ← `floattovec1`
- parms [defaults: consensus(n=6)]: `signature` = vv · `pos` = 0 · `pos_i` = 0 · `pos_v1d` = 0 0 0 · `pos_p1d` = 0 0 0 · `pos_n1d` = 0 0 0 · `pos_c1d` = 0 0 0 · `pos_v41d` = 0 0 0 0 · `pos_uf1d` = 0 · `pos_uv1d` = 0 0 0 · `pos_up1d` = 0 0 0 · `pos_un1d` = 0 0 0 · `pos_uc1d` = 0 0 0 · `roundtoint` = "on"

#### `/rotate_in_degrees/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = random_amount · `parmlabel` = "Random Amount" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/rotate_in_degrees/multiply1` — `multiply`
- inputs: 0 ← `random1`; 1 ← `input2`

#### `/rotate_in_degrees/add1` — `add`
- inputs: 0 ← `rot`; 1 ← `multiply1`

#### `/rotate_in_degrees/degtorad1` — `degtorad`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=6)]: `signature` = v · `deg` = 1 · `deg_u` = 0 0 · `deg_v` = 1 1 1 · `deg_p` = 1 1 1 · `deg_n` = 1 1 1 · `deg_c` = 1 1 1 · `deg_v4` = 1 1 1 1 · `deg_uf` = 1 · `deg_uv` = 1 1 1 · `deg_up` = 1 1 1 · `deg_un` = 1 1 1 · `deg_uc` = 1 1 1

#### `/rotate_in_degrees/eulertoquat1` — `eulertoquat::2.0`
- inputs: 1 ← `degtorad1`
- parms [defaults: consensus(n=1)]: `xyz` = 0 · `rot` = 0 0 0

#### `/rotate_in_degrees/bind1` — `bind`
- inputs: 0 ← `eulertoquat1`
- parms [defaults: consensus(n=51)]: `parmname` = orient · `parmtype` = "float4" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

#### `/rotate_in_degrees/fit1` — `fit`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `destmin_v` = -1 -1 -1

#### `/rotate_in_degrees/geometryvopoutput1` — `geometryvopoutput`

## Code (wrangles, Python, multi-line strings) in full
