# RadialSmoothNoise 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.RadialSmoothNoise.1.0.hda`
- extracted: `C:/abtmp/mx/RadialSmoothNoise_1.0/AB_8_8Sop_1RadialSmoothNoise_8_81.0`
- operator: `AB::RadialSmoothNoise::1.0` label "AB Radial Smooth Noise"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 32
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`block_end` 4, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `importpoint` 2, `add` 2, `divide` 2, `aaflownoise` 1, `vectohvec` 1, `length` 1, `compare` 1, `block_begin_if` 1, `multiply` 1, `constant` 1, `block_begin_for` 1, `neighbourcountfile` 1, `neighbourfile` 1, `block_begin_foreach` 1, `neighbours` 1, `len` 1, `grid` 1, `block_begin` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 1 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 100 · `cols` = 100

#### `/if_block_noise` — `attribvop`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `if_block_noise`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end1

#### `/smooth1` — `attribvop`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `smooth1`
- parms [defaults: consensus(n=527)]: `method` = "feedback" · `class` = "primitive" · `useattrib` = "off" · `attrib` = name · `usemaxiter` = "on" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/if_block_noise` (10 nodes, context Vop)


#### `/if_block_noise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/if_block_noise/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 0.10000000000000001 · `intdef` = 0 · `constname` = constant · `constlabel` = Constant

#### `/if_block_noise/multiply1` — `multiply`
- inputs: 0 ← `geometryvopglobal1` (out 9); 1 ← `const1`

#### `/if_block_noise/vectohvec1` — `vectohvec`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply1`
- parms [defaults: consensus(n=4)]: `vec` = 0 0 0 · `fval4` = 0

#### `/if_block_noise/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `vectohvec1`
- parms [defaults: consensus(n=26)]: `signature` = vp · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 10 10 10 10 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/if_block_noise/end_if1` — `block_end`
- inputs: 0 ← `aaflownoise1`
- parms [defaults: consensus(n=7)]: `blockpath` = ../if_begin1 · `encloseinputs` = "on" · `outputnum` = 1 · `outputname1` = "" · `outputtype1` = bywire

#### `/if_block_noise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `end_if1`

#### `/if_block_noise/length1` — `length`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=4)]: `signature` = default · `vec` = 1 1 1 · `vec_u` = 1 1 · `vec_p` = 1 1 1 · `vec_n` = 1 1 1 · `vec_v4` = 1 1 1 1 · `vec_uv` = 1 1 1 · `vec_up` = 1 1 1 · `vec_un` = 1 1 1

#### `/if_block_noise/compare1` — `compare`
- inputs: 0 ← `length1`
- parms: `cmp` = lte · `input2` = 0.36899999999999999 · `input2_i` = 0 · `input2_s` = ""

#### `/if_block_noise/if_begin1` — `block_begin_if`
- inputs: 0 ← `compare1`; 1 ← `geometryvopglobal1` (out 6)
- parms [defaults: consensus(n=4)]: `blockpath` = ../end_if1 · `outputnum` = 1 · `outputname1` = "" · `outputtype1` = bywire

### Network `/smooth1` (16 nodes, context Vop)


#### `/smooth1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/smooth1/neighbours1` — `neighbours`
- inputs: 1 ← `geometryvopglobal1` (out 12)
- parms [defaults: consensus(n=2)]: `opinput` = opinput:0 · `filename` = $HH/geo/defgeo.bgeo · `ptnum` = 0

#### `/smooth1/foreach_begin1` — `block_begin_foreach`
- inputs: 0 ← `neighbours1`
- parms [defaults: consensus(n=2)]: `blockpath` = ../end_foreach1 · `outputnum` = 1 · `outputname1` = "" · `outputtype1` = vector

#### `/smooth1/importpoint2` — `importpoint`
- inputs: 3 ← `foreach_begin1` (out 1)
- parms: `signature` = v · `opinput` = opinput:0 · `attribute` = Cd

#### `/smooth1/add2` — `add`
- inputs: 0 ← `importpoint2`; 1 ← `foreach_begin1` (out 3)

#### `/smooth1/end_foreach1` — `block_end`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=7)]: `blockpath` = ../foreach_begin1 · `encloseinputs` = "off" · `outputnum` = 1 · `outputname1` = "" · `outputtype1` = bywire

#### `/smooth1/len1` — `len`
- inputs: 0 ← `neighbours1`
- parms: `signature` = s1

#### `/smooth1/divide2` — `divide`
- inputs: 0 ← `end_foreach1`; 1 ← `len1`

#### `/smooth1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `divide2`

#### `/smooth1/neighbourcountfile1` — `neighbourcountfile`
- inputs: 1 ← `geometryvopglobal1` (out 12)
- parms [defaults: consensus(n=2)]: `opinput` = opinput:0 · `filename` = $HH/geo/defgeo.bgeo · `ptnum` = 0

#### `/smooth1/for_begin1` — `block_begin_for`
- inputs: 0 ← `neighbourcountfile1`
- parms [defaults: consensus(n=2)]: `blockpath` = ../end_for1 · `outputnum` = 1 · `outputname1` = total · `outputtype1` = vector

#### `/smooth1/neighbourfile1` — `neighbourfile`
- inputs: 1 ← `geometryvopglobal1` (out 12); 2 ← `for_begin1` (out 1)
- parms [defaults: consensus(n=2)]: `opinput` = opinput:0 · `filename` = $HH/geo/defgeo.bgeo · `ptnum` = 0 · `neighnum` = 0

#### `/smooth1/importpoint1` — `importpoint`
- inputs: 3 ← `neighbourfile1`
- parms: `signature` = v · `opinput` = opinput:0 · `attribute` = Cd

#### `/smooth1/add1` — `add`
- inputs: 0 ← `importpoint1`; 1 ← `for_begin1` (out 2)

#### `/smooth1/end_for1` — `block_end`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=7)]: `blockpath` = ../for_begin1 · `encloseinputs` = "off" · `outputnum` = 1 · `outputname1` = total · `outputtype1` = bywire

#### `/smooth1/divide1` — `divide`
- inputs: 0 ← `end_for1`; 1 ← `neighbourcountfile1`

## Code (wrangles, Python, multi-line strings) in full
