# VexBrancher 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.VexBrancher.1.0.hda`
- extracted: `C:/abtmp/mx/VexBrancher_1.0/AB_8_8Sop_1VexBrancher_8_81.0`
- operator: `AB::VexBrancher::1.0` label "AB Vex Brancher"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 30
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`parameter` 11, `attribwrangle` 3, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `curlnoise` 1, `twoway` 1, `vectofloat` 1, `floattovec` 1, `solver` 1, `clean` 1, `testgeometry_pighead` 1, `grid` 1, `null` 1, `attribpromote` 1, `switch` 1, `scatter::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (12 nodes, context Sop)


#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/testgeometry_pighead1` — `testgeometry_pighead`

#### `/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `testgeometry_pighead1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/scatter2` — `scatter::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=36)]: `npts` = 10000 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `scatter2`
- parms: `group` = "200 7900 4000" · `snippet` = "@active = 1;" · `bindings` = 0 · `groupbindings` = 0

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = 0.40000000000000002 0.40000000000000002 0.40000000000000002
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `condition`, `freq`, `offset`, `amp`, `rough`, `atten`, `turb`, `h`, `radius`, `dist`, `normal`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/solver1` — `solver`
- inputs: 0 ← `attribvop1`
- parms: `substep` = 2

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `solver1`
- parms [defaults: consensus(n=179)]: `inname` = age · `inclass` = "point" · `outclass` = "detail" · `method` = "max" · `useoutname` = "on" · `outname` = maxage · `deletein` = "off"

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribpromote1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = "@age /= detail(0,'maxage');" · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `age`, `vex_precision`

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribwrangle2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = "@Cd = chramp('ramp',1-@age);" · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `ramp1pos` = 0 · `ramp1c` = 1 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 0 1 0 · `ramp2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ramp`, `vex_precision`

#### `/clean1` — `clean`
- inputs: 0 ← `attribwrangle3`

#### `/BRANCH_OUT` — `null` [display, render]
- inputs: 0 ← `clean1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (17 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/condition` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = condition · `parmlabel` = "vis noise" · `parmtype` = "toggle" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/atten` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = atten · `parmlabel` = Attenuation · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/turb` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = turb · `parmlabel` = Turbulence · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 3 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 12 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/h` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = h · `parmlabel` = "Step Size" · `parmtype` = "float" · `floatdef` = 0.0001 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `disablewhen` = "{ type == exact_pnoise } { type == exact_xnoise }" · `tags` = ""

#### `/attribvop1/radius` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = radius · `parmlabel` = "Surface Effect Radius" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 10 · `exportcontext` = cvex · `invisible` = "off" · `disablewhen` = "{ type == exact_pnoise } { type == exact_xnoise }" · `tags` = ""

#### `/attribvop1/dist` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = dist · `parmlabel` = "Distance to Surface" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `disablewhen` = "{ type == exact_pnoise } { type == exact_xnoise }" · `tags` = ""

#### `/attribvop1/normal` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = normal · `parmlabel` = "Surface Normal" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `disablewhen` = "{ type == exact_pnoise } { type == exact_xnoise }" · `tags` = ""

#### `/attribvop1/curlnoise1` — `curlnoise`
- inputs: 1 ← `geometryvopglobal1`; 2 ← `freq`; 3 ← `offset`; 4 ← `amp`; 5 ← `rough`; 6 ← `atten`; 7 ← `turb`; 8 ← `h`; 9 ← `radius`; 10 ← `dist`; 11 ← `normal`
- parms: `signature` = default · `type` = pnoise · `pos` = 0 0 0 · `pos_vp` = 0 0 0 0 · `freq` = 1 1 1 · `freq_vp` = 1 1 1 1 · `offset` = 0 0 0 · `offset_vp` = 0 0 0 0 · `amp` = 1 · `rough` = 0.5 · `atten` = 1 · `turb` = 3 · `h` = 0.0001 · `radius` = 1 · `dist` = 1 · `normal` = 0 0 0 · `sdf` = "" · `bounce` = "off"

#### `/attribvop1/twoway1` — `twoway`
- inputs: 0 ← `condition`; 1 ← `curlnoise1`
- parms [defaults: consensus(n=7)]: `signature` = v · `condtype` = 0 · `input2` = 0 · `input2_i` = 0 · `input2_s` = "" · `input2_u` = 0 0 · `input2_v` = 1 1 1 · `input2_p` = 0 0 0 · `input2_n` = 0 0 0 · `input2_c` = 1 1 1 · `input2_v4` = 0 0 0 0 · `input2_m2` = 1 0 0 1 · `input2_m3` = 1 0 0 0 1 0 0 0 1 · `input2_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `input2_uf` = 0 · `input2_uv` = 0 0 0 · `input2_up` = 0 0 0 · `input2_un` = 0 0 0 · `input2_uc` = 0 0 0 · `input2_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `curlnoise1`

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 2 ← `vectofloat1` (out 1)

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `twoway1`; 4 ← `floattovec1`

## Code (wrangles, Python, multi-line strings) in full
