# NoisyGrid 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.NoisyGrid.1.0.hda`
- extracted: `C:/abtmp/mx/NoisyGrid_1.0/AB_8_8Sop_1NoisyGrid_8_81.0`
- operator: `AB::NoisyGrid::1.0` label "AB Noisy Grid"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `Version`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 38
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `size` "Size" vector2 size 2 · default `10 [ ch("sizex") hscript-expr ]` · range `-1 1`
- `rows` "Rows" integer · default `200` · range `1! 100`
- `cols` "Columns" integer · default `200` · range `1! 50`
- `freq` "Frequency" float size 3 · default `0.5 0.5 0.5` · range `0 10`
- `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
- `rough` "Roughness" float · default `0.5` · range `0 1`
- `maxoctave` "Max Octaves" integer · default `8` · range `0 32`
- `noisetype` "Noise Type" string · default `noise` · menu: 0 `noise` Perlin, 1 `xnoise` Simplex
- `amp_mult` "Scale Noise" float · default `2` · range `0 10`
- `type` "Add Normals to" ordinal · default `typevertex` · menu: 0 `typepoint` Points, 1 `typevertex` Vertices, 2 `typeprim` Primitives, 3 `typedetail` Detail
- `cuspangle` "Cusp Angle" float · default `60` · range `0! 180!`
- `sepparm` "Separator" separator · default ``
- `edge_fall_off` "Use Edge Falloff" toggle · default `1`
- `use_abs` "Use ABS Values" toggle · default `1`
- `use_fit` "Use Fit Range" toggle · default `1`
- `iterations` "Blurring Iterations" integer · default `100` · range `0 100` · disablewhen `{ edge_fall_off == 0 }` · hidewhen `{ edge_fall_off == 0 }`
- `stepsize` "Step Size" float · default `0.495` · range `0 1` · disablewhen `{ edge_fall_off == 0 }` · hidewhen `{ edge_fall_off == 0 }`
- `old_min` "Old Min" float · default `-0.5` · range `-1 1` · disablewhen `{ use_fit == 0 }` · hidewhen `{ use_fit == 0 }`
- `old_max` "Old Max" float · default `0.5` · range `-1 1` · disablewhen `{ use_fit == 0 }` · hidewhen `{ use_fit == 0 }`
- `new_min` "New Min" float · default `0` · range `-1 1` · disablewhen `{ use_fit == 0 }` · hidewhen `{ use_fit == 0 }`
- `new_max` "New Max" float · default `1` · range `-1 1` · disablewhen `{ use_fit == 0 }` · hidewhen `{ use_fit == 0 }`
- `mat_path` "Material Path" string · default `../Materials/ground.mat`

## Node type census

`parameter` 5, `constant` 3, `twoway` 2, `color` 2, `normal` 2, `groupcreate` 2, `attribcreate::2.0` 2, `attribdelete` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aanoise` 1, `importpoint` 1, `multiply` 1, `abs` 1, `switch` 1, `fit` 1, `displacenml` 1, `normalize` 1, `attribblur` 1, `grid` 1, `texture` 1, `groupdelete` 1, `xform` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (17 nodes, context Sop)


#### `/main_grid` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../sizex")` ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../rows")` · `cols` = ƒ`ch("../cols")`

#### `/uvtexture1` — `texture`
- inputs: 0 ← `main_grid`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/color1` — `color`
- inputs: 0 ← `uvtexture1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/floor_int` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../main_grid/sizex")-ch("../main_grid/sizex")/ch("../main_grid/rows")-.1` 5.6470588235294121 ƒ`ch("sizex")` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color2` — `color`
- inputs: 0 ← `floor_int`
- parms: `group` = floor_int · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribblur1` — `attribblur`
- inputs: 0 ← `color2`
- parms: `attributes` = Cd · `method` = "uniform" · `iterations` = ƒ`ch("../iterations")` · `stepsize` = ƒ`ch("../stepsize")` · `influencetype` = "connectivity"

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribblur1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = noise_mult · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = ƒ`$CR` 0 0 0 · `string1` = ""

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribcreate1`
- parms: `ptdel` = Cd

#### `/normal2` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateNoise` — `attribvop`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `rough` = ƒ`ch("../rough")` · `maxoctave` = ƒ`ch("../maxoctave")` · `noisetype` = ƒ`chs("../noisetype")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `rough`, `maxoctave`, `noisetype`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `CreateNoise`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "noise_mult N"

#### `/normal1` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = ƒ`ch("../type")` · `cuspangle` = ƒ`ch("../cuspangle")` · `origifzero` = "off"

#### `/transform1` — `xform`
- inputs: 0 ← `normal1`
- comment: Created from Gallery Entry: Center World YMIN
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/ground` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/unity_material` — `attribcreate::2.0`
- inputs: 0 ← `ground`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = ground_mat · `type1` = "index" · `precision1` = "32" · `string1` = ƒ`chs("../mat_path")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CreateNoise` (20 nodes, context Vop)


#### `/CreateNoise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateNoise/normalize1` — `normalize`
- inputs: 0 ← `geometryvopglobal1` (out 8)

#### `/CreateNoise/const2` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = ƒ`ch("../../use_fit")` · `intdef` = 0 · `constname` = constant · `constlabel` = Constant

#### `/CreateNoise/const3` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = ƒ`ch("../../use_abs")` · `intdef` = 0 · `constname` = constant · `constlabel` = Constant

#### `/CreateNoise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateNoise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateNoise/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = ƒ`ch("../../amp_mult")` · `intdef` = 0 · `constname` = constant · `constlabel` = Constant

#### `/CreateNoise/importpoint1` — `importpoint`
- parms: `signature` = default · `opinput` = opinput:0 · `attribute` = noise_mult

#### `/CreateNoise/multiply1` — `multiply`
- inputs: 0 ← `importpoint1`; 1 ← `const1`

#### `/CreateNoise/switch2` — `switch`
- inputs: 1 ← `const1`; 2 ← `multiply1`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/CreateNoise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateNoise/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateNoise/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/CreateNoise/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `switch2`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/CreateNoise/abs1` — `abs`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=7)]: `signature` = default · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/CreateNoise/twoway2` — `twoway`
- inputs: 0 ← `const3`; 1 ← `abs1`; 2 ← `aanoise1`
- parms [defaults: consensus(n=7)]: `signature` = uf · `condtype` = 0 · `input2` = 0 · `input2_i` = 0 · `input2_s` = "" · `input2_u` = 0 0 · `input2_v` = 0 0 0 · `input2_p` = 0 0 0 · `input2_n` = 0 0 0 · `input2_c` = 1 1 1 · `input2_v4` = 0 0 0 0 · `input2_m2` = 1 0 0 1 · `input2_m3` = 1 0 0 0 1 0 0 0 1 · `input2_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `input2_uf` = 0 · `input2_uv` = 0 0 0 · `input2_up` = 0 0 0 · `input2_un` = 0 0 0 · `input2_uc` = 0 0 0 · `input2_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1

#### `/CreateNoise/fit1` — `fit`
- inputs: 0 ← `twoway2`
- parms [defaults: consensus(n=86)]: `signature` = uf · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `srcmin_v` = ƒ`ch("../../old_min")` ƒ`ch("../../old_min")` ƒ`ch("../../old_min")` · `srcmax_v` = ƒ`ch("../../old_max")` ƒ`ch("../../old_max")` ƒ`ch("../../old_max")`

#### `/CreateNoise/twoway1` — `twoway`
- inputs: 0 ← `const2`; 1 ← `fit1`; 2 ← `twoway2`
- parms [defaults: consensus(n=7)]: `signature` = uf · `condtype` = 0 · `input2` = 0 · `input2_i` = 0 · `input2_s` = "" · `input2_u` = 0 0 · `input2_v` = 0 0 0 · `input2_p` = 0 0 0 · `input2_n` = 0 0 0 · `input2_c` = 1 1 1 · `input2_v4` = 0 0 0 0 · `input2_m2` = 1 0 0 1 · `input2_m3` = 1 0 0 0 1 0 0 0 1 · `input2_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `input2_uf` = 0 · `input2_uv` = 0 0 0 · `input2_up` = 0 0 0 · `input2_un` = 0 0 0 · `input2_uc` = 0 0 0 · `input2_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1

#### `/CreateNoise/displacenml1` — `displacenml`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `normalize1`; 2 ← `twoway1`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/CreateNoise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`; 4 ← `displacenml1` (out 1)

## Code (wrangles, Python, multi-line strings) in full
