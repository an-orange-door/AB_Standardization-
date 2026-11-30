# HayBaleGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/SetDressing/AB.HayBaleGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/HayBaleGenerator_1.0/AB_8_8Sop_1HayBaleGenerator_8_81.0`
- operator: `AB::HayBaleGenerator::1.0` label "AB Hay Bales"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 57
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `HayRamp` "Hay Ramp Color" ramp_rgb · default `2` · range `1! 10`
- `flow` "Flow" float · default `0.598` · range `0 1`
- `freq` "Frequency" float size 3 · default `1.3 1.3 1.3` · range `0 10`
- `offset` "Offset" float size 3 · default `-1.5 -1.5 -1.5` · range `0 10`
- `rough` "Roughness" float · default `0.045` · range `0 1`
- `flowrate` "Flow Rate" float · default `1` · range `0 1`
- `advect` "Self-Advection" float · default `0` · range `0 1`
- `color` "Metal Strap Color" color size 3 · default `0.2 0.2 0.2` · range `0 1`

## Node type census

`parameter` 6, `knife` 5, `color` 3, `groupcreate` 3, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `vectofloat` 2, `rampparm` 2, `merge` 2, `groupdelete` 2, `principledshader::2.0` 2, `attribblur` 1, `box` 1, `subdivide` 1, `aaflownoise` 1, `add` 1, `polybevel::3.0` 1, `importpoint` 1, `multiply` 1, `texture` 1, `polyextrude::2.0` 1, `uvunwrap` 1, `attribpromote` 1, `uvlayout::3.0` 1, `attribcopy` 1, `normal` 1, `attribdelete` 1, `output` 1, `null` 1, `material` 1, `matnet` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (34 nodes, context Sop)


#### `/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 2 0.75 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/subdivide1` — `subdivide`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 4 · `overridecrease` = "on" · `creaseweight` = 5 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/group1` — `groupcreate`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/color1` — `color`
- inputs: 0 ← `group1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color9` — `color`
- inputs: 0 ← `color1`
- parms: `group` = group1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribblur1` — `attribblur`
- inputs: 0 ← `color9`
- parms: `attributes` = Cd · `method` = "uniform" · `iterations` = 7 · `influencetype` = "connectivity"

#### `/uvtexture1` — `texture`
- inputs: 0 ← `attribblur1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `attribblur1`; 1 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 4 · `ramp1pos` = 0.46000000834465027 · `ramp1c` = 1 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 0.4699999988079071 · `ramp2c` = 0 0 0 · `ramp2interp` = "linear" · `ramp3pos` = 0.50999999046325684 · `ramp3c` = 0 0 0 · `ramp3interp` = "linear" · `ramp4pos` = 0.55000001192092896 · `ramp4c` = 1 0 0 · `ramp4interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `rough` = ƒ`ch("../rough")` · `flow` = ƒ`ch("../flow")` · `flowrate` = ƒ`ch("../flowrate")` · `advect` = ƒ`ch("../advect")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `rough`, `flow`, `flowrate`, `advect`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=385)]: `group` = group1 · `grouptype` = "edges" · `offset` = 0.47999999999999998 · `collisionsandlimits` = 1 · `filletshape` = "round" · `divisions` = 3

#### `/knife1` — `knife`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0.029999999999999999 0 0 · `dir` = 1 0 0

#### `/knife2` — `knife`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/knife4` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/knife6` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/knife7` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/merge2` — `merge`
- inputs: 0 ← `knife6`; 1 ← `knife7`

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HayBale` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/attribvop3` — `attribvop`
- inputs: 0 ← `HayBale`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../HayRamp")` · `ramp1pos` = ƒ`ch("../HayRamp1pos")` · `ramp1c` = ƒ`ch("../HayRamp1cr")` ƒ`ch("../HayRamp1cg")` ƒ`ch("../HayRamp1cb")` · `ramp1interp` = ƒ`ch("../HayRamp1interp")` · `ramp2pos` = ƒ`ch("../HayRamp2pos")` · `ramp2c` = ƒ`ch("../HayRamp2cr")` ƒ`ch("../HayRamp2cg")` ƒ`ch("../HayRamp2cb")` · `ramp2interp` = ƒ`ch("../HayRamp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HayBaleStrap` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color2` — `color`
- inputs: 0 ← `HayBaleStrap`
- parms: `color` = ƒ`ch("../colorr")` ƒ`ch("../colorg")` ƒ`ch("../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge1` — `merge`
- inputs: 0 ← `attribvop3`; 1 ← `color2`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `attribpromote1`; 1 ← `attribpromote1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/normal1` — `normal`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = *

#### `/material1` — `material`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = HayBale · `shop_materialpath1` = ../mats/hay · `group2` = HayBaleStrap · `shop_materialpath2` = ../mats/metal

#### `/null1` — `null`
- inputs: 0 ← `material1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `null1`
- parms: `outputidx` = 0

#### `/mats` — `matnet`

### Network `/attribvop2` (6 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = uv

#### `/attribvop2/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop2/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop2/multiply1` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `geometryvopglobal1` (out 6)

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `multiply1`

### Network `/attribvop1` (11 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `vectofloat1`; 4 ← `rough`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aaflownoise1`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/attribvop3` (3 nodes, context Vop)


#### `/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop3/ramp1` — `rampparm`
- inputs: 0 ← `geometryvopglobal1` (out 6)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/mats` (2 nodes, context Vop)


#### `/mats/hay` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/metal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
