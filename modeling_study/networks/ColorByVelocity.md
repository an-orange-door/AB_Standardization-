# ColorByVelocity 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.ColorByVelocity.1.0.hda`
- extracted: `C:/abtmp/mx/ColorByVelocity_1.0/AB_8_8Sop_1ColorByVelocity_8_81.0`
- operator: `AB::ColorByVelocity::1.0` label "AB Color By Vel"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 22
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ramp2` "ramp2" ramp_rgb · default `3` · range `1! 10`
- `ramp1` "ramp1" ramp_rgb · default `2` · range `1! 10`
- `ramp3` "ramp3" ramp_rgb · default `2` · range `1! 10`
- `VorticityRamp` "Vorticity Ramp" ramp_rgb · default `3` · range `1! 10`
- `srcmin` "Minimum Value In Source Range" float size 3 · default `-0.1 -0.1 -0.1` · range `0 10`
- `srcmax` "Maximum Value In Source Range" float size 3 · default `0.1 0.1 0.1` · range `0 10`
- `destmin` "Minimum Value In Destination Range" float size 3 · default `0 0 0` · range `0 10`
- `destmax` "Maximum Value In Destination Range" float size 3 · default `1 1 1` · range `0 10`
- `exp` "el Fit Power" float · default `2` · range `0 1`

## Node type census

`parameter` 6, `rampparm` 4, `fit` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `normalize` 1, `vectofloat` 1, `add` 1, `importpoint` 1, `switch` 1, `pow` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (1 nodes, context Sop)


#### `/attribvop1` — `attribvop` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp1` = ƒ`ch("../ramp1")` · `ramp1_1pos` = ƒ`ch("../ramp1_1pos")` · `ramp1_1c` = ƒ`ch("../ramp1_1cr")` ƒ`ch("../ramp1_1cg")` ƒ`ch("../ramp1_1cb")` · `ramp1_1interp` = ƒ`ch("../ramp1_1interp")` · `ramp2` = ƒ`ch("../ramp2")` · `ramp2_1pos` = ƒ`ch("../ramp2_1pos")` · `ramp2_1c` = ƒ`ch("../ramp2_1cr")` ƒ`ch("../ramp2_1cg")` ƒ`ch("../ramp2_1cb")` · `ramp2_1interp` = ƒ`ch("../ramp2_1interp")` · `ramp3` = ƒ`ch("../ramp3")` · `ramp3_1pos` = ƒ`ch("../ramp3_1pos")` · `ramp3_1c` = ƒ`ch("../ramp3_1cr")` ƒ`ch("../ramp3_1cg")` ƒ`ch("../ramp3_1cb")` · `ramp3_1interp` = ƒ`ch("../ramp3_1interp")` · `VorticityRamp` = ƒ`ch("../VorticityRamp")` · `VorticityRamp1pos` = ƒ`ch("../VorticityRamp1pos")` · `VorticityRamp1c` = ƒ`ch("../VorticityRamp1cr")` ƒ`ch("../VorticityRamp1cg")` ƒ`ch("../VorticityRamp1cb")` · `VorticityRamp1interp` = ƒ`ch("../VorticityRamp1interp")` · `srcmin` = ƒ`ch("../srcmin1")` ƒ`ch("../srcmin2")` ƒ`ch("../srcmin3")` · `srcmax` = ƒ`ch("../srcmax1")` ƒ`ch("../srcmax2")` ƒ`ch("../srcmax3")` · `destmin` = ƒ`ch("../destmin1")` ƒ`ch("../destmin2")` ƒ`ch("../destmin3")` · `destmax` = ƒ`ch("../destmax1")` ƒ`ch("../destmax2")` ƒ`ch("../destmax3")` · `exp` = ƒ`ch("../exp")` · `ramp1_2pos` = ƒ`ch("../ramp1_2pos")` · `ramp1_2c` = ƒ`ch("../ramp1_2cr")` ƒ`ch("../ramp1_2cg")` ƒ`ch("../ramp1_2cb")` · `ramp1_2interp` = ƒ`ch("../ramp1_2interp")` · `ramp2_2pos` = ƒ`ch("../ramp2_2pos")` · `ramp2_2c` = ƒ`ch("../ramp2_2cr")` ƒ`ch("../ramp2_2cg")` ƒ`ch("../ramp2_2cb")` · `ramp2_2interp` = ƒ`ch("../ramp2_2interp")` · `ramp3_2pos` = ƒ`ch("../ramp3_2pos")` · `ramp3_2c` = ƒ`ch("../ramp3_2cr")` ƒ`ch("../ramp3_2cg")` ƒ`ch("../ramp3_2cb")` · `ramp3_2interp` = ƒ`ch("../ramp3_2interp")` · `VorticityRamp2pos` = ƒ`ch("../VorticityRamp2pos")` · `VorticityRamp2c` = ƒ`ch("../VorticityRamp2cr")` ƒ`ch("../VorticityRamp2cg")` ƒ`ch("../VorticityRamp2cb")` · `VorticityRamp2interp` = ƒ`ch("../VorticityRamp2interp")` · `ramp2_3pos` = ƒ`ch("../ramp2_3pos")` · `ramp2_3c` = ƒ`ch("../ramp2_3cr")` ƒ`ch("../ramp2_3cg")` ƒ`ch("../ramp2_3cb")` · `ramp2_3interp` = ƒ`ch("../ramp2_3interp")` · `VorticityRamp3pos` = ƒ`ch("../VorticityRamp3pos")` · `VorticityRamp3c` = ƒ`ch("../VorticityRamp3cr")` ƒ`ch("../VorticityRamp3cg")` ƒ`ch("../VorticityRamp3cb")` · `VorticityRamp3interp` = ƒ`ch("../VorticityRamp3interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp1`, `ramp2`, `ramp3`, `VorticityRamp`, `switcher`, `srcmin`, `srcmax`, `destmin`, `destmax`, `exp`

### Network `/attribvop1` (20 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = switcher · `parmlabel` = "Switcher Index" · `parmtype` = "int" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/srcmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = srcmin · `parmlabel` = "Minimum Value In Source Range" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = -0.10000000000000001 -0.10000000000000001 -0.10000000000000001 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/srcmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = srcmax · `parmlabel` = "Maximum Value In Source Range" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0.10000000000000001 0.10000000000000001 0.10000000000000001 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin · `parmlabel` = "Minimum Value In Destination Range" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Maximum Value In Destination Range" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/fit1` — `fit`
- inputs: 0 ← `geometryvopglobal1` (out 1); 1 ← `srcmin`; 2 ← `srcmax`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `srcmin_v` = -0.10000000000000001 -0.10000000000000001 -0.10000000000000001 · `srcmax_v` = 0.10000000000000001 0.10000000000000001 0.10000000000000001

#### `/attribvop1/exp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = exp · `parmlabel` = Exponent · `parmtype` = "float" · `floatdef` = 2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/pow1` — `pow`
- inputs: 0 ← `fit1`; 1 ← `exp`
- parms [defaults: consensus(n=46)]: `signature` = v · `exp` = 2

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `pow1`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp1 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/ramp2` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp2 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/ramp3` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp3 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `ramp1`; 1 ← `ramp2`; 2 ← `ramp3`

#### `/attribvop1/normalize1` — `normalize`
- inputs: 0 ← `add1`

#### `/attribvop1/importpoint1` — `importpoint`
- parms: `signature` = default · `opinput` = opinput:0 · `attribute` = vorticity

#### `/attribvop1/fit2` — `fit`
- inputs: 0 ← `importpoint1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 20 · `destmin` = 0 · `destmax` = 1

#### `/attribvop1/ramp4` — `rampparm`
- inputs: 0 ← `fit2`
- parms [defaults: consensus(n=86)]: `parmname` = VorticityRamp · `parmlabel` = "Vorticity Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `normalize1`; 2 ← `ramp4`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `switch1`

## Code (wrangles, Python, multi-line strings) in full
