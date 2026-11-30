# CreateRGBNoise 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.CreateRGBNoise.1.0.hda`
- extracted: `C:/abtmp/mx/CreateRGBNoise_1.0/AB_8_8Sop_1CreateRGBNoise_8_81.0`
- operator: `AB::CreateRGBNoise::1.0` label "AB Create RGB Noise"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 35
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `freq1` "Frequency" float size 3 · default `1.1 1.1 1.1` · range `0 10`
- `offset1` "Offset" float size 3 · default `0 0.8 0` · range `0 10`
- `amp` "Amplitude" float · default `2.5` · range `-1 1`
- `maxoctave` "Max Octaves" integer · default `10` · range `1 32`
- `flow` "Flow" float · default `1` · range `0 1`
- `flowrate` "Flow Rate" float · default `1` · range `0 1`
- `advect` "Self-Advection" float · default `1` · range `0 1`
- `sepparm` "Separator" separator · default ``
- `labelparm` "Blue Noise Options" label · default ``
- `freq` "Frequency" float size 3 · default `1.2 1.2 1.2` · range `0 10`
- `offset` "Offset" float size 3 · default `1.1 0 0` · range `0 10`
- `amp2` "Amplitude" float · default `1` · range `-1 1`
- `rough` "Roughness" float · default `0.5` · range `0 1`
- `maxoctave2` "Max Octaves" integer · default `8` · range `1 32`
- `flow2` "Flow" float · default `0` · range `0 1`
- `flowrate2` "Flow Rate" float · default `1` · range `0 1`
- `advect2` "Self-Advection" float · default `0` · range `0 1`
- `sepparm2` "Separator" separator · default ``
- `labelparm2` "Blur Options" label · default ``
- `method` "Method" ordinal · default `uniform` · menu: 0 `uniform` Uniform, 1 `edgelength` Edge Length
- `iterations` "Blurring Iterations" integer · default `12` · range `0 100`
- `mode` "Mode" ordinal · default `laplacian` · menu: 0 `laplacian` Laplacian, 1 `volpreserving` Volume Preserving, 2 `custom` Custom
- `stepsize` "Step Size" float · default `0.472` · range `0 1` · hidewhen `{ mode != laplacian }`
- `pinborder` "Pin Border Points" toggle · default `on`
- `influencetype` "Influence Type" ordinal · default `connectivity` · menu: 0 `connectivity` Connectivity, 1 `proximity` Proximity

## Node type census

`parameter` 15, `constant` 3, `mix` 2, `aaflownoise` 2, `fit` 2, `color` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `importpoint` 1, `colormix` 1, `attribblur` 1, `null` 1, `groupcreate` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (6 nodes, context Sop)


#### `/AddDTopMoss` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 58.5

#### `/color1` — `color`
- inputs: 0 ← `AddDTopMoss`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = AddDTopMoss · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `(0)`; 1 ← `color2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq1` = ƒ`ch("../freq11")` ƒ`ch("../freq12")` ƒ`ch("../freq13")` · `offset1` = ƒ`ch("../offset11")` ƒ`ch("../offset12")` ƒ`ch("../offset13")` · `amp` = ƒ`ch("../amp")` · `maxoctave` = ƒ`ch("../maxoctave")` · `flow` = ƒ`ch("../flow")` · `flowrate` = ƒ`ch("../flowrate")` · `advect` = ƒ`ch("../advect")` · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `amp2` = ƒ`ch("../amp2")` · `rough` = ƒ`ch("../rough")` · `maxoctave2` = ƒ`ch("../maxoctave2")` · `flow2` = ƒ`ch("../flow2")` · `flowrate2` = ƒ`ch("../flowrate2")` · `advect2` = ƒ`ch("../advect2")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq1`, `offset1`, `amp`, `maxoctave`, `flow`, `flowrate`, `advect`, `freq`, `offset`, `amp2`, `rough`, `maxoctave2`, `flow2`, `flowrate2`, `advect2`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/attribblur1` — `attribblur` [display, render]
- inputs: 0 ← `attribvop1`
- parms: `attributes` = Cd · `method` = ƒ`ch("../method")` · `iterations` = ƒ`ch("../iterations")` · `mode` = ƒ`ch("../mode")` · `stepsize` = ƒ`ch("../stepsize")` · `pinborder` = ƒ`ch("../pinborder")` · `influencetype` = ƒ`ch("../influencetype")`

#### `/OUT` — `null`
- inputs: 0 ← `attribblur1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (28 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/const3` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "color" · `floatdef` = 0 · `intdef` = 0 · `colordef` = 0 0 1 · `constname` = constant · `constlabel` = Constant

#### `/attribvop1/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "color" · `floatdef` = 0 · `intdef` = 0 · `colordef` = 1 0 0 · `constname` = constant · `constlabel` = Constant

#### `/attribvop1/const2` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "color" · `floatdef` = 0 · `intdef` = 0 · `colordef` = 0 1 0 · `constname` = constant · `constlabel` = Constant

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq1 · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset1 · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `pointdef` = 0 0.80000000000000004 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aaflownoise3` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 5 ← `maxoctave`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `offset` = 0 0.80000000000000004 0 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop1/fit2` — `fit`
- inputs: 0 ← `aaflownoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.035999999999999997 · `destmin` = 0 · `destmax` = 1

#### `/attribvop1/mix1` — `mix`
- inputs: 0 ← `const1`; 1 ← `const2`; 2 ← `fit2`
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.5 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/attribvop1/freq1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `pointdef` = 1.1000000000000001 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp2 · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/maxoctave2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave2 · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flow2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow2 · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flowrate2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate2 · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/advect2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect2 · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aaflownoise2` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq1`; 2 ← `offset1`; 3 ← `amp2`; 4 ← `rough`; 5 ← `maxoctave2`; 6 ← `flow2`; 7 ← `flowrate2`; 8 ← `advect2`
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `offset` = 1.1000000000000001 0 0 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop1/fit1` — `fit`
- inputs: 0 ← `aaflownoise2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.027 · `destmin` = 0 · `destmax` = 1

#### `/attribvop1/mix2` — `mix`
- inputs: 0 ← `const3`; 1 ← `mix1`; 2 ← `fit1`
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.5 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/attribvop1/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = Cd

#### `/attribvop1/colormix1` — `colormix`
- inputs: 0 ← `mix2`; 2 ← `importpoint1`
- parms [defaults: consensus(n=42)]: `primary` = 0 1 0 · `secondary` = 0 1 0

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `colormix1`

## Code (wrangles, Python, multi-line strings) in full
