# FlowerDesigner 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.FlowerDesigner.1.0.hda`
- extracted: `C:/abtmp/mx/FlowerDesigner_1.0/AB_8_8Sop_1FlowerDesigner_8_81.0`
- operator: `AOD::flower_designer::1.0` label "Flower Designer"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 242
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `DevMode` "Mode" ordinal · default `0` · menu: 0 `0` Petals, 1 `1` Flowers, 2 `2` Sim
- `PetalDesigner` "Petal Designer" label · default `Petal Designer`
- `PetalTopShape` "Petal Top Shape" ramp_flt · default `3` · range `1! 10`
- `Amp` "Amp" float · default `0.3` · range `0 1`
- `PetalDepthX` "Petal Depth X" ramp_flt · default `3` · range `1! 10`
- `PetalDepthZ` "Petal Depth Z" ramp_flt · default `4` · range `1! 10`
- `NoiseOptions` "Noise Options" label · default ``
- `PetalNoiseShape` "Petal Noise Shape" ramp_flt · default `4` · range `1! 10`
- `Amp2` "Amp" float · default `-0.51` · range `0 1`
- `rough` "Roughness" float · default `0.1` · range `0 1`
- `cc_amp` "Final Amplitude" float · default `0.14` · range `0 1`
- `freq` "Frequency" float · default `5.4` · range `0 1`
- `exp` "Falloff" float · default `2` · range `0 1`
- `ColorOptions` "Color Options" label · default `Color Options`
- `URamp` "U Ramp" ramp_rgb · default `3` · range `1! 10`
- `VRamp` "V Ramp" ramp_rgb · default `3` · range `1! 10`

## Node type census

`null` 19, `parameter` 13, `attribwrangle` 11, `add` 8, `object_merge` 8, `attribvop` 7, `geometryvopglobal::2.0` 7, `geometryvopoutput` 7, `rampparm` 7, `attribpromote` 7, `kinefx::rigattribwrangle` 6, `line` 5, `convert` 5, `carve` 5, `orientalongcurve` 5, `bonedeform` 5, `groupcreate` 5, `uvcoords::2.0` 4, `vectofloat` 4, `floattovec` 4, `ramp` 4, `switch` 3, `blend` 3, `texture` 3, `merge` 3, `kinefx::rigdoctor` 3, `captureproximity` 3, `attribdelete` 3, `xform` 3, `normal` 3, `multiply` 2, `vellumconstraints` 2, `blendshapes::2.0` 2, `smooth::2.0` 2, `grouprange` 2, `kinefx::characterpack` 2, `copyxform` 2, `kinefx::characterunpack` 2, `block_end` 2, `block_begin` 2, `captureattribunpack` 2, `captureattribpack` 2, `attribute` 2, `copytopoints::2.0` 2, `resample` 2, `fuse::2.0` 2, `kinefx::rigpose` 2, `negate` 1, `aaflownoise` 1, `abs` 1, `attribnoise::2.0` 1, `copnet` 1, `sopimport` 1, `previewmaterial` 1, `worleynoise` 1, `invert` 1, `fractalnoise` 1, `remap` 1, `heighttonormal` 1, `hsv` 1, `xyzdist` 1, `primuv` 1, `unifiednoise::3.0` 1, `pow` 1, `bind` 1, `random` 1, `fit` 1, `vellumsolver` 1, `kinefx::fullbodyik` 1, `skin` 1, `polyextrude::2.0` 1, `mirror` 1, `sweep::2.0` 1, `groupexpression` 1, `delete` 1, `attribcopy` 1, `timeshift` 1, `output` 1, `feathertemplatefromshape` 1, `feathershapeorg` 1, `curve::2.0` 1

## Nested HDA types used

- `kinefx::rigattribwrangle` ×6
- `kinefx::rigdoctor` ×3
- `kinefx::characterpack` ×2
- `kinefx::characterunpack` ×2
- `kinefx::rigpose` ×2
- `kinefx::fullbodyik` ×1

## Networks

### Network `/ (asset root)` (156 nodes, context Sop)

- dots: __dot1 ← attribvop4 0 1; __dot2 ← mirror1 0 1; __dot3 ← (__dot6) 0 1; __dot4 ← ikctrl 0 1; __dot5 ← uvtexture2 0 1; __dot6 ← resample1 0 1; __dot7 ← resample1 0 1; __dot8 ← CapuredFlower 0 1; __dot9 ← convert3 0 1
- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 0 · `dist` = 1.81 · `points` = 20 · `order` = 4

#### `/uvtexture1` — `texture`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop3` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `XRamp` = 3 · `XRamp1value` = 0.05000000074505806 · `XRamp2pos` = 0.5 · `XRamp2value` = 0.2 · `XRamp3pos` = 1 · `XRamp3value` = 0
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `XRamp`, `st`

#### `/attribvop4` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `XRamp` = 4 · `XRamp1value` = 0.035 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `XRamp2pos` = 0.46599775552749634 · `XRamp2value` = 0.3076923191547394 · `ramp2pos` = 0.4644268751144409 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 0 0 0 · `ramp3interp` = "linear" · `XRamp3pos` = 0.7937569618225098 · `XRamp3value` = 0.2660256326198578
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `XRamp`, `st`, `ramp`, `NegateSwitch`, `freq`, `offset`, `rough`, `flow`, `flowrate`, `advect`

#### `/convert1` — `convert`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/smooth1` — `smooth::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=4)]: `group` = "" · `contrainedboundary` = "groupboundary" · `constrainedpoints` = "" · `attributes` = P · `method` = "uniform" · `strength` = 0.5 · `filterquality` = 2 · `updateaffectednmls` = "on"

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `smooth1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 1 0 0.5 · `ramp1interp` = "linear" · `ramp2pos` = 0.5 · `ramp2c` = 1 0.6899999976158142 0.8450000286102295 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 1 0 0.5 · `ramp3interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`

#### `/transform1` — `xform`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.051 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SepalOut` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/blendshapes1` — `blendshapes::2.0`
- inputs: 0 ← `attribvop4`; 1 ← `attribvop3`
- parms [defaults: consensus(n=2)]: `group` = "" · `grouptype` = "guess" · `selectionidx` = 0 · `diff` = "on" · `cachedeltas` = "off" · `pack` = "off" · `packfirst` = "on" · `weightperpack` = "on" · `attribs` = * · `ptidattr` = "" · `primidattr` = "" · `voxelblend` = "none" · `doslerp` = "on" · `sepparm` =  · `maskmode` = "none" · `maskattrib` = mask · `maskattribmode` = "each" · `sepparm2` =  · `updatechannels` = 0 · `nblends` = 2 · `blend0` = 0 · `blendmask0` = "default" · `blendmaskattrib0` = mask · `blendmaskmode0` = "scalefromattrib" · `blend1` = 0.5 · `blendmask1` = "default" · `blendmaskattrib1` = mask · `blendmaskmode1` = "scalefromattrib"

#### `/mirror1` — `mirror`
- inputs: 0 ← `attribvop4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/blendshapes2` — `blendshapes::2.0`
- inputs: 0 ← `attribvop3`; 1 ← `mirror1`
- parms [defaults: consensus(n=2)]: `group` = "" · `grouptype` = "guess" · `selectionidx` = 0 · `diff` = "on" · `cachedeltas` = "off" · `pack` = "off" · `packfirst` = "on" · `weightperpack` = "on" · `attribs` = * · `ptidattr` = "" · `primidattr` = "" · `voxelblend` = "none" · `doslerp` = "on" · `sepparm` =  · `maskmode` = "none" · `maskattrib` = mask · `maskattribmode` = "each" · `sepparm2` =  · `updatechannels` = 0 · `nblends` = 2 · `blend0` = 0 · `blendmask0` = "default" · `blendmaskattrib0` = mask · `blendmaskmode0` = "scalefromattrib" · `blend1` = 0.5 · `blendmask1` = "default" · `blendmaskattrib1` = mask · `blendmaskmode1` = "scalefromattrib"

#### `/merge1` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `blendshapes1`; 2 ← `attribvop3`; 3 ← `blendshapes2`; 4 ← `(__dot2)`

#### `/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/uvtexture2` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "point" · `s` = -1 1 1 · `angle` = 90

#### `/carve1` — `carve`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/smooth2` — `smooth::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=4)]: `group` = "" · `contrainedboundary` = "groupboundary" · `constrainedpoints` = "" · `attributes` = P · `method` = "uniform" · `strength` = 10 · `filterquality` = 2 · `updateaffectednmls` = "on"

#### `/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `smooth2`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/rigdoctor1` — `kinefx::rigdoctor`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `orientalongcurve1`
- parms: `freezefolder` = 0 · `stash` = "" · `pointnames` = 0 · `nameprefix` = sepal_ · `hierarchy` = 0 · `onfailure` = "warning" · `transformations` = 0 · `visualize` = 0

#### `/sepal_root` — `grouprange`
- inputs: 0 ← `rigdoctor1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/ikctrl` — `grouprange`
- inputs: 0 ← `sepal_root`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/captureproximity1` — `captureproximity`
- inputs: 0 ← `SepalOut`; 1 ← `ikctrl`
- parms [defaults: consensus(n=4)]: `group` = "" · `capturegroup` = "" · `rootpath` = "" · `extraregions` = "" · `captureregionsop` = "capture" · `dosubnets` = "off" · `relativeskel` = "on" · `usecaptpose` = "off" · `cookat` = "captureframe" · `captframe` = 0 · `weightmethod` = "weightClosestRegionObject" · `weightFrom` = "cv" · `dropoff` = 2 · `maxinfluences` = 16 · `normweights` = "on" · `destroyweights` = "on" · `blendfactor` = 1 · `color` = "colDefault" · `zeroweightcolor` = 1 1 1 · `forcecook` = 0

#### `/characterpack1` — `kinefx::characterpack`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `captureproximity1`; 1 ← `ikctrl`; 2 ← `(__dot4)`

#### `/copy1` — `copyxform`
- inputs: 0 ← `characterpack1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 8 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 ƒ`360/ch("ncy")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copy1`
- parms: `class` = "primitive" · `snippet` = "i@copyid = i@primnum / 3;" · `bindings` = 0 · `groupbindings` = 0

#### `/characterunpack1` — `kinefx::characterunpack`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `attribwrangle1`
- parms: `transfer_attributes` = copyid

#### `/attribpromote3` — `attribpromote`
- inputs: 0 ← `characterunpack1` (out 1)
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/copyid_to_name1` — `attribwrangle`
- inputs: 0 ← `attribpromote3`
- parms: `snippet` = "s@name = "copy_" + itoa(i@copyid) + "_" + s@name;" · `bindings` = 0 · `groupbindings` = 0

#### `/attribute1` — `attribute`
- inputs: 0 ← `copyid_to_name1`
- parms [defaults: consensus(n=3)]: `_label1_` = From To · `ptrenames` = 5 · `ptdel` = "" · `ptkeep` = * · `_label2_` = From To · `vtxrenames` = 5 · `vtxdel` = "" · `vtxkeep` = * · `_label3_` = From To · `primrenames` = 5 · `primdel` = "" · `primkeep` = * · `_label4_` = From To · `detailrenames` = 5 · `dtldel` = "" · `dtlkeep` = * · `_label5_` = RiName RiType Offset "" · `rmanconversions` = 5 · `ridefault` = "off" · `updatevar` = "on" · `overwrite` = "off" · `encodenames` = "off" · `frompt0` = copyid · `topt0` = copynum · `frompt1` = "" · `topt1` = "" · `frompt2` = "" · `topt2` = "" · `frompt3` = "" · `topt3` = "" · `frompt4` = "" · `topt4` = "" · `fromvtx0` = "" · `tovtx0` = "" · `fromvtx1` = "" · `tovtx1` = "" · `fromvtx2` = "" · `tovtx2` = "" · `fromvtx3` = "" · `tovtx3` = "" · `fromvtx4` = "" · `tovtx4` = "" · `frompr0` = "" · `topr0` = "" · `frompr1` = "" · `topr1` = "" · `frompr2` = "" · `topr2` = "" · `frompr3` = "" · `topr3` = "" · `frompr4` = "" · `topr4` = "" · `fromdtl0` = "" · `todtl0` = "" · `fromdtl1` = "" · `todtl1` = "" · `fromdtl2` = "" · `todtl2` = "" · `fromdtl3` = "" · `todtl3` = "" · `fromdtl4` = "" · `todtl4` = "" · `hname0` = "" · `riname0` = "" · `ritype0` = vtx_float · `rioff0` = 0 · `hname1` = "" · `riname1` = "" · `ritype1` = vtx_float · `rioff1` = 0 · `hname2` = "" · `riname2` = "" · `ritype2` = vtx_float · `rioff2` = 0 · `hname3` = "" · `riname3` = "" · `ritype3` = vtx_float · `rioff3` = 0 · `hname4` = "" · `riname4` = "" · `ritype4` = vtx_float · `rioff4` = 0

#### `/id_to_mask1` — `attribwrangle`
- inputs: 0 ← `attribute1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `NumPetals` = ƒ`ch("../copy1/ncy")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `NumPetals`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/Flower_Skeleton` — `null`
- inputs: 0 ← `id_to_mask1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/rigattribwrangle1` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `Flower_Skeleton`
- parms: `group` = sepal_root · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `Distance_Out` = 0.05 · `Distance_Down` = 0.04 · `Rotation` = ƒ`ch("../Control/FlowerJointRot")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Distance_Out`, `Distance_Down`, `Rotation`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/attribnoise1` — `attribnoise::2.0`
- inputs: 0 ← `rigattribwrangle1`
- parms: `attribtype` = "float" · `attribs` = rotnoise · `noiserange` = "zcentered" · `amplitude` = 0.18 · `amplitudetype` = "BUTTONS_decompose_transforms" · `rangemintype` = "BUTTONS_decompose_transforms" · `rangemaxtype` = "BUTTONS_decompose_transforms" · `midvaluetype` = "BUTTONS_decompose_transforms" · `rangevaluetype` = "BUTTONS_decompose_transforms" · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear"

#### `/rigattribwrangle2` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `attribnoise1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `Amount` = 3.8 · `Shape` = 3 · `Shape1pos` = 9.999999974752427e-7 · `Shape1value` = 1 · `Shape1interp` = "bezier" · `Shape2pos` = 0.2172284573316574 · `Shape2value` = 1.0862958431243896 · `Shape2interp` = "bezier" · `Shape3pos` = 0.9887640476226807 · `Shape3value` = 0 · `Shape3interp` = "bezier"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amount`, `Shape`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/cops` — `copnet`
- parms [defaults: consensus(n=4)]: `usecoppath` = "off" · `coppath` = "" · `singleoutput` = "on" · `output` = 0 · `plane` = "xy" · `docompile` = "off" · `outputapexgraph` = "off" · `setres` = "on" · `res` = 4096 4096 · `resmenu` = "none" · `setpixelscale` = "off" · `pixelscale` = 2 · `setborder` = "off" · `border` = "wrap" · `setprecision` = "off" · `precision` = "b32" · `setvistile` = "off" · `vistile` = 3

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateSkeletonBase

#### `/PetalIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PetalGeo

#### `/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `PetalIn`
- parms: `snippet` = "v@P = v@uv;" · `bindings` = 0 · `groupbindings` = 0

#### `/pointvop1` — `attribvop`
- inputs: 0 ← `object_merge1`; 1 ← `attribwrangle7`; 2 ← `PetalIn`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/captureproximity2` — `captureproximity`
- inputs: 0 ← `PetalIn`; 1 ← `pointvop1`
- parms [defaults: consensus(n=4)]: `group` = "" · `capturegroup` = "" · `rootpath` = "" · `extraregions` = "" · `captureregionsop` = "capture" · `dosubnets` = "off" · `relativeskel` = "on" · `usecaptpose` = "off" · `cookat` = "captureframe" · `captframe` = 0 · `weightmethod` = "weightClosestRegionObject" · `weightFrom` = "surface" · `dropoff` = 5 · `maxinfluences` = 16 · `normweights` = "on" · `destroyweights` = "on" · `blendfactor` = 1 · `color` = "colDefault" · `zeroweightcolor` = 1 1 1 · `forcecook` = 0

#### `/CapuredPetal` — `null`
- inputs: 0 ← `captureproximity2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PetalSkeleton` — `null`
- inputs: 0 ← `pointvop1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/characterpack2` — `kinefx::characterpack`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `CapuredPetal`; 1 ← `PetalSkeleton`; 2 ← `PetalSkeleton`

#### `/copyPetals` — `copyxform`
- inputs: 0 ← `characterpack2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 16 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 -0.001 0 · `r` = 0 137.5 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `copyPetals`
- parms: `class` = "primitive" · `snippet` = "i@copyid = i@primnum / 3;" · `bindings` = 0 · `groupbindings` = 0

#### `/characterunpack2` — `kinefx::characterunpack`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `attribwrangle3`
- parms: `transfer_attributes` = copyid

#### `/attribpromote7` — `attribpromote`
- inputs: 0 ← `characterunpack2` (out 1)
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/CopyIDToName` — `attribwrangle`
- inputs: 0 ← `attribpromote7`
- parms: `snippet` = "s@name = "copy_" + itoa(i@copyid) + "_" + s@name;" · `bindings` = 0 · `groupbindings` = 0

#### `/attribute2` — `attribute`
- inputs: 0 ← `CopyIDToName`
- parms [defaults: consensus(n=3)]: `_label1_` = From To · `ptrenames` = 5 · `ptdel` = "" · `ptkeep` = * · `_label2_` = From To · `vtxrenames` = 5 · `vtxdel` = "" · `vtxkeep` = * · `_label3_` = From To · `primrenames` = 5 · `primdel` = "" · `primkeep` = * · `_label4_` = From To · `detailrenames` = 5 · `dtldel` = "" · `dtlkeep` = * · `_label5_` = RiName RiType Offset "" · `rmanconversions` = 5 · `ridefault` = "off" · `updatevar` = "on" · `overwrite` = "off" · `encodenames` = "off" · `frompt0` = copyid · `topt0` = copynum · `frompt1` = "" · `topt1` = "" · `frompt2` = "" · `topt2` = "" · `frompt3` = "" · `topt3` = "" · `frompt4` = "" · `topt4` = "" · `fromvtx0` = "" · `tovtx0` = "" · `fromvtx1` = "" · `tovtx1` = "" · `fromvtx2` = "" · `tovtx2` = "" · `fromvtx3` = "" · `tovtx3` = "" · `fromvtx4` = "" · `tovtx4` = "" · `frompr0` = "" · `topr0` = "" · `frompr1` = "" · `topr1` = "" · `frompr2` = "" · `topr2` = "" · `frompr3` = "" · `topr3` = "" · `frompr4` = "" · `topr4` = "" · `fromdtl0` = "" · `todtl0` = "" · `fromdtl1` = "" · `todtl1` = "" · `fromdtl2` = "" · `todtl2` = "" · `fromdtl3` = "" · `todtl3` = "" · `fromdtl4` = "" · `todtl4` = "" · `hname0` = "" · `riname0` = "" · `ritype0` = vtx_float · `rioff0` = 0 · `hname1` = "" · `riname1` = "" · `ritype1` = vtx_float · `rioff1` = 0 · `hname2` = "" · `riname2` = "" · `ritype2` = vtx_float · `rioff2` = 0 · `hname3` = "" · `riname3` = "" · `ritype3` = vtx_float · `rioff3` = 0 · `hname4` = "" · `riname4` = "" · `ritype4` = vtx_float · `rioff4` = 0

#### `/IDToMask` — `attribwrangle`
- inputs: 0 ← `attribute2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `NumPetals` = ƒ`ch("../copyPetals/ncy")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `NumPetals`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/FlowerSkeleton` — `null`
- inputs: 0 ← `IDToMask`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/rigattribwrangle3` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `FlowerSkeleton`
- parms: `group` = petal_root · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `rotate` = ƒ`ch("../Control/FlowerJointRot")` · `scale` = 5 · `scale1pos` = 9.999999974752427e-7 · `scale1value` = 0.5890411138534546 · `scale1interp` = "bspline" · `scale2pos` = 0.1992882490158081 · `scale2value` = 0.6438356041908264 · `scale2interp` = "bspline" · `scale3pos` = 0.5290628671646118 · `scale3value` = 0.8767123222351074 · `scale3interp` = "bspline" · `scale4pos` = 0.7876631021499634 · `scale4value` = 0.6575342416763306 · `scale4interp` = "bspline" · `scale5pos` = 1 · `scale5value` = 0.6438356041908264 · `scale5interp` = "bspline"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `rotate`, `scale`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/rigattribwrangle4` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigattribwrangle3`
- parms: `group` = petal_stem · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `Amount` = 25 · `Shape_Upper` = 4 · `Shape_Upper1pos` = 0.015250544995069504 · `Shape_Upper1value` = 0.31506848335266113 · `Shape_Upper1interp` = "bezier" · `Shape_Lower` = 3 · `Shape_Lower1pos` = 9.999999974752427e-7 · `Shape_Lower1value` = 0.34246575832366943 · `Shape_Lower1interp` = "bezier" · `Shape_Upper2pos` = 0.37690630555152893 · `Shape_Upper2value` = 1 · `Shape_Upper2interp` = "bezier" · `Shape_Lower2pos` = 0.3598484992980957 · `Shape_Lower2value` = 1 · `Shape_Lower2interp` = "bezier" · `Shape_Upper3pos` = 0.7015250325202942 · `Shape_Upper3value` = 0 · `Shape_Upper3interp` = "bezier" · `Shape_Lower3pos` = 1 · `Shape_Lower3value` = 0.8767123222351074 · `Shape_Lower3interp` = "bezier" · `Shape_Upper4pos` = 1 · `Shape_Upper4value` = 0 · `Shape_Upper4interp` = "bezier"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amount`, `Shape_Upper`, `Shape_Lower`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/line6` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 1 · `points` = 32 · `order` = 4

#### `/sweep1` — `sweep::2.0`
- inputs: 0 ← `line6`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 32 · `width` = 0.8 · `endcaptype` = "none" · `applyscale` = "on" · `scaleramp` = 7 · `applyroll` = "on" · `roll` = -90 · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `normalizev` = "on" · `uvscale_folder` = 1 · `attributes_folder` = 1 · `addptrow` = "on" · `addptcol` = "on" · `scaleramp1pos` = 9.999999974752427e-7 · `scaleramp1value` = 0.17777778208255768 · `scaleramp1interp` = "bezier" · `scaleramp2pos` = 0.06545481085777283 · `scaleramp2value` = 0.17777778208255768 · `scaleramp2interp` = "bezier" · `scaleramp3pos` = 0.29479652643203735 · `scaleramp3value` = 0.8814412355422974 · `scaleramp3interp` = "bezier"

#### `/attribpromote4` — `attribpromote`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "vertex" · `outclass` = "point" · `method` = "mean"

#### `/AdjustTop` — `attribwrangle`
- inputs: 0 ← `attribpromote4`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `NumRows` = ƒ`ch("../sweep1/cols")` · `Shape` = ƒ`ch("../PetalTopShape")` · `Shape1pos` = ƒ`ch("../PetalTopShape1pos")` · `Shape1value` = ƒ`ch("../PetalTopShape1value")` · `Shape1interp` = ƒ`ch("../PetalTopShape1interp")` · `Amp` = ƒ`ch("../Amp")` · `Shape2pos` = ƒ`ch("../PetalTopShape2pos")` · `Shape2value` = ƒ`ch("../PetalTopShape2value")` · `Shape2interp` = ƒ`ch("../PetalTopShape2interp")` · `Shape3pos` = ƒ`ch("../PetalTopShape3pos")` · `Shape3value` = ƒ`ch("../PetalTopShape3value")` · `Shape3interp` = ƒ`ch("../PetalTopShape3interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `NumRows`, `Shape`, `Amp`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/AdjustDepth` — `attribwrangle`
- inputs: 0 ← `AdjustTop`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Amp` = ƒ`ch("../Amp2")` · `ShapeX` = ƒ`ch("../PetalDepthX")` · `ShapeX1pos` = ƒ`ch("../PetalDepthX1pos")` · `ShapeX1value` = ƒ`ch("../PetalDepthX1value")` · `ShapeX1interp` = ƒ`ch("../PetalDepthX1interp")` · `ShapeZ` = ƒ`ch("../PetalDepthZ")` · `ShapeZ1pos` = ƒ`ch("../PetalDepthZ1pos")` · `ShapeZ1value` = ƒ`ch("../PetalDepthZ1value")` · `ShapeZ1interp` = ƒ`ch("../PetalDepthZ1interp")` · `ShapeX2pos` = ƒ`ch("../PetalDepthX2pos")` · `ShapeX2value` = ƒ`ch("../PetalDepthX2value")` · `ShapeX2interp` = ƒ`ch("../PetalDepthX2interp")` · `ShapeZ2pos` = ƒ`ch("../PetalDepthZ2pos")` · `ShapeZ2value` = ƒ`ch("../PetalDepthZ2value")` · `ShapeZ2interp` = ƒ`ch("../PetalDepthZ2interp")` · `ShapeX3pos` = ƒ`ch("../PetalDepthX3pos")` · `ShapeX3value` = ƒ`ch("../PetalDepthX3value")` · `ShapeX3interp` = ƒ`ch("../PetalDepthX3interp")` · `ShapeZ3pos` = ƒ`ch("../PetalDepthZ3pos")` · `ShapeZ3value` = ƒ`ch("../PetalDepthZ3value")` · `ShapeZ3interp` = ƒ`ch("../PetalDepthZ3interp")` · `ShapeZ4pos` = ƒ`ch("../PetalDepthZ4pos")` · `ShapeZ4value` = ƒ`ch("../PetalDepthZ4value")` · `ShapeZ4interp` = ƒ`ch("../PetalDepthZ4interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amp`, `ShapeX`, `ShapeZ`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/NoiseUniform` — `attribvop`
- inputs: 0 ← `AdjustDepth`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `rough` = ƒ`ch("../rough")` · `cc_amp` = ƒ`ch("../cc_amp")` · `freq` = ƒ`ch("../freq")` · `exp` = ƒ`ch("../exp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `rough`, `cc_amp`, `freq`, `exp`

#### `/attribvop5` — `attribvop`
- inputs: 0 ← `NoiseUniform`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `Amp` = 0.01 · `ramp` = ƒ`ch("../PetalNoiseShape")` · `ramp1pos` = ƒ`ch("../PetalNoiseShape1pos")` · `ramp1value` = ƒ`ch("../PetalNoiseShape1value")` · `ramp1interp` = ƒ`ch("../PetalNoiseShape1interp")` · `ramp2pos` = ƒ`ch("../PetalNoiseShape2pos")` · `ramp2value` = ƒ`ch("../PetalNoiseShape2value")` · `ramp2interp` = ƒ`ch("../PetalNoiseShape2interp")` · `ramp3pos` = ƒ`ch("../PetalNoiseShape3pos")` · `ramp3value` = ƒ`ch("../PetalNoiseShape3value")` · `ramp3interp` = ƒ`ch("../PetalNoiseShape3interp")` · `ramp4pos` = ƒ`ch("../PetalNoiseShape4pos")` · `ramp4value` = ƒ`ch("../PetalNoiseShape4value")` · `ramp4interp` = ƒ`ch("../PetalNoiseShape4interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `Amp`, `ramp`

#### `/rigattribwrangle5` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigattribwrangle4`
- parms: `group` = petal_branch · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0 · `Amount` = 25.2 · `Shape_Upper` = 1 · `Shape_Upper1pos` = 0.16788321733474731 · `Shape_Upper1value` = 0.4444444477558136 · `Shape_Upper1interp` = "linear" · `Shape_Lower` = 3 · `Shape_Lower1pos` = 9.999999974752427e-7 · `Shape_Lower1value` = 0.34246575832366943 · `Shape_Lower1interp` = "bezier" · `Shape_Lower2pos` = 0.35606059432029724 · `Shape_Lower2value` = 1 · `Shape_Lower2interp` = "bezier" · `Shape_Lower3pos` = 1 · `Shape_Lower3value` = 0.8767123222351074 · `Shape_Lower3interp` = "bezier"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Amount`, `Shape_Upper`, `Shape_Lower`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/delete1` — `delete`
- inputs: 0 ← `rigattribwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = ikctrl · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/rigpose1` — `kinefx::rigpose`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`
- parms: `commands` = 0 · `transformations` = 1 · `outputtrs_folder` = 0 · `outputinternal_folder` = 0 · `configurations` = 0 · `viewerrigs` = 0 · `enable0` = "on" · `group0` = @name=copy_6_petal_15 · `mode0` = "pre" · `bake0` = 0 · `xOrd0` = "srt" · `rOrd0` = "xyz" · `t0` = 0 0 0 · `r0` = 0 0 0 · `s0` = 1 1 1 · `pivot0` = 0 · `p0` = 0 0 0 · `pivot_r0` = 0 0 0

#### `/fullbodyik1` — `kinefx::fullbodyik`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigattribwrangle5`; 1 ← `rigpose1`
- parms: `solver` = "solvephysfbik" · `target_display` = 0 · `src_display` = 0 · `sepparm2` =  · `sepparm4` =  · `mapusing` = "matchattrib" · `sepparm3` =  · `configure` = 0 · `offsets` = 0 · `sepparm` =  · `comconfig` = 0 · `configurations` = 0

#### `/rigattribwrangle6` — `kinefx::rigattribwrangle`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `fullbodyik1`
- parms: `group` = petal_root · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `viewerstate` = kinefx__rigattribvop · `compute` = "on" · `compute1` = "on" · `compute2` = "on" · `compute3` = "on" · `compute4` = "on" · `folder_generatedparms_snippet` = 0
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Distance`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `viewerstate`, `compute`, `compute1`, `compute2`, `compute3`, `compute4`

#### `/FlowerPetalsToVellumIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FlowerPetalsToVellumOut

#### `/vellumcloth1` — `vellumconstraints`
- inputs: 0 ← `FlowerPetalsToVellumIn`
- parms: `constrainttype` = "cloth" · `bendtype` = "angle" · `grouptype` = "prims" · `sepparm` =  · `domass` = "calcvarying" · `scaledensitymode` = "none" · `dothickness` = "calcuniform" · `scalethicknessmode` = "none" · `sepparm2` =  · `targetgrouptype` = "prims" · `pintype` = "hard" · `slidingscalemode` = "none" · `docompress` = "on" · `stretchvelblendscalemode` = "none" · `dostretchgrp` = "on" · `bendstiffnessexp` = "-4" · `dobendgrp` = "on"

#### `/vellumconstraints1` — `vellumconstraints`
- inputs: 0 ← `vellumcloth1`; 1 ← `vellumcloth1` (out 1); 2 ← `vellumcloth1` (out 2)
- parms: `constrainttype` = "pin" · `bendtype` = "angle" · `grouptype` = "prims" · `sepparm` =  · `scaledensitymode` = "none" · `scalethicknessmode` = "none" · `sepparm2` =  · `targetgrouptype` = "prims" · `pintype` = "soft" · `matchanimation` = "on" · `slidingscalemode` = "none" · `stretchvelblendscalemode` = "none"

#### `/vellumsolver1` — `vellumsolver`
- inputs: 0 ← `vellumconstraints1`; 1 ← `vellumconstraints1` (out 1); 2 ← `vellumconstraints1` (out 2)
- parms: `solvermode` = "full" · `gravity` = 0 0 0 · `veldamping` = 0.1 · `windshadow_type` = "none" · `sepparm` =  · `targetmethod` = "first" · `showguide` = "on" · `guide_showthickness` = "off" · `guide_thicknesscolor` = 0 0.9 0 · `guide_showthicknessextrude` = "off" · `guide_showfailedself` = "off" · `guide_failedself` = 0.9 0 0 · `guide_showfailedexternal` = "off" · `guide_failedexternal` = 0.9 0.45 0 · `guide_showwelds` = "off" · `guide_weldcolor` = 0 0.9 0.45 · `guide_colvisscale` = 1 · `guide_usegroup` = "off" · `guide_constraintgroup` = "" · `guide_showpin` = "off" · `guide_pincolor` = 0.25 0 0.5 · `guide_showstitch` = "off" · `guide_stitchcolor` = 0.9 0.9 0 · `guide_showattach` = "off" · `guide_attachcolor` = 0 0.45 0.9 · `guide_constraintvisradius` = 0.01 · `vis_mode` = "none" · `vis_displaygeo` = "on" · `vis_maxstretchstress` = 0.01 · `vis_maxbendstress` = 0.001 · `vis_maxstretchdistance` = 0.01 · `vis_maxstretchratio` = 0.1 · `vis_maxbendangle` = 5 · `vis_maxstretchplasticflow` = 1 · `vis_maxbendplasticflow` = 10 · `vis_maxvolumestress` = 0.01 · `vis_maxvolumedistance` = 0.0001 · `vis_maxvolumeratio` = 0.1 · `windshadow_maskfalloff1pos` = 0.8500000238418579 · `windshadow_maskfalloff1value` = 1 · `windshadow_maskfalloff1interp` = "linear" · `windshadow_maskfalloff2pos` = 0.9973856210708618 · `windshadow_maskfalloff2value` = 0 · `windshadow_maskfalloff2interp` = "linear"

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `characterunpack1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "primitive" · `outclass` = "detail" · `method` = "mean"

#### `/copyid_to_pCaptPath1` — `captureattribunpack`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=3)]: `class` = "point" · `attrib` = boneCapture · `prefix` = "" · `secondaryprefix` = secondary · `unpackproperties` = "on" · `unpackdata` = "on" · `deletecapture` = "on"

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `copyid_to_pCaptPath1`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/captureattribpack1` — `captureattribpack`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3)]: `class` = "point" · `attrib` = boneCapture · `prefix` = "" · `secondaryprefix` = secondary · `packproperties` = "on" · `packdata` = "on" · `deletecapture` = "on"

#### `/attribpromote2` — `attribpromote`
- inputs: 0 ← `captureattribpack1`
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "detail" · `outclass` = "primitive" · `method` = "mean"

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = copyid · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Captured_Flower` — `null`
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `rigattribwrangle2`
- parms: `ptdel` = rotnoise

#### `/bonedeform1` — `bonedeform`
- inputs: 0 ← `Captured_Flower`; 1 ← `Flower_Skeleton`; 2 ← `attribdelete1`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "on" · `deletepointtcolors` = "off"

#### `/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `FlowerJointRot` = -80
- spare parms: `copyinput`, `cacheinput`, `FlowerJointRot`

#### `/normal1` — `normal`
- inputs: 0 ← `bonedeform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/FlowerPetalsOut` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FlowerPetalsOut1` — `null`
- inputs: 0 ← `cops`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/orientalongcurve3` — `orientalongcurve`
- inputs: 0 ← `(__dot7)`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 1 · `roll` = 180 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/petal_stem` — `groupcreate`
- inputs: 0 ← `orientalongcurve3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 0.48 · `points` = 8 · `order` = 4

#### `/orientalongcurve2` — `orientalongcurve`
- inputs: 0 ← `line4`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 1 · `applyroll` = "on" · `roll` = 180 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `orientalongcurve2`; 1 ← `(__dot3)`
- parms [defaults: consensus(n=335)]: `targetgroup` = 4-13 · `idattrib` = name

#### `/petal_branch` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/line5` — `line`
- comment: Referenced from line4
- parms [defaults: consensus(n=191)]: `type` = ƒ`ch("../line4/type")` · `origin` = ƒ`ch("../line4/originx")` ƒ`ch("../line4/originy")` ƒ`ch("../line4/originz")` · `dir` = ƒ`-ch("../line4/dirx")` ƒ`ch("../line4/diry")` ƒ`ch("../line4/dirz")` · `dist` = ƒ`ch("../line4/dist")` · `points` = ƒ`ch("../line4/points")` · `order` = ƒ`ch("../line4/order")`

#### `/orientalongcurve4` — `orientalongcurve`
- inputs: 0 ← `line5`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 1 · `roll` = 180 · `scales_folder` = 1 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `orientalongcurve4`; 1 ← `(__dot3)`
- parms [defaults: consensus(n=335)]: `targetgroup` = 4-13 · `idattrib` = name

#### `/groupcreate` — `groupcreate`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = petal_branch · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge3` — `merge`
- inputs: 0 ← `petal_stem`; 1 ← `petal_branch`; 2 ← `groupcreate`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/rigdoctor2` — `kinefx::rigdoctor`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `fuse1`
- parms: `freezefolder` = 0 · `stash` = "" · `pointnames` = 0 · `nameprefix` = petal_ · `hierarchy` = 0 · `onfailure` = "warning" · `transformations` = 0 · `visualize` = 1 · `jointscale` = 0.001

#### `/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0.5 0.02 0 · `dir` = 0 1 0 · `dist` = 0.96 · `points` = 16 · `order` = 4

#### `/petal_root` — `groupcreate`
- inputs: 0 ← `rigdoctor2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/group1` — `groupcreate`
- inputs: 0 ← `petal_root`
- parms [defaults: consensus(n=2338)]: `groupname` = ikctrl · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = `chs("../line3/points")-1` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/resample1` — `resample`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10 · `docurveuattr` = "on"

#### `/attribvop6` — `attribvop`
- inputs: 0 ← `attribvop5`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `URamp` = ƒ`ch("../URamp")` · `URamp1pos` = ƒ`ch("../URamp1pos")` · `URamp1c` = ƒ`ch("../URamp1cr")` ƒ`ch("../URamp1cg")` ƒ`ch("../URamp1cb")` · `URamp1interp` = ƒ`ch("../URamp1interp")` · `VRamp` = ƒ`ch("../VRamp")` · `VRamp1pos` = ƒ`ch("../VRamp1pos")` · `VRamp1c` = ƒ`ch("../VRamp1cr")` ƒ`ch("../VRamp1cg")` ƒ`ch("../VRamp1cb")` · `VRamp1interp` = ƒ`ch("../VRamp1interp")` · `URamp2pos` = ƒ`ch("../URamp2pos")` · `URamp2c` = ƒ`ch("../URamp2cr")` ƒ`ch("../URamp2cg")` ƒ`ch("../URamp2cb")` · `URamp2interp` = ƒ`ch("../URamp2interp")` · `VRamp2pos` = ƒ`ch("../VRamp2pos")` · `VRamp2c` = ƒ`ch("../VRamp2cr")` ƒ`ch("../VRamp2cg")` ƒ`ch("../VRamp2cb")` · `VRamp2interp` = ƒ`ch("../VRamp2interp")` · `URamp3pos` = ƒ`ch("../URamp3pos")` · `URamp3c` = ƒ`ch("../URamp3cr")` ƒ`ch("../URamp3cg")` ƒ`ch("../URamp3cb")` · `URamp3interp` = ƒ`ch("../URamp3interp")` · `VRamp3pos` = ƒ`ch("../VRamp3pos")` · `VRamp3c` = ƒ`ch("../VRamp3cr")` ƒ`ch("../VRamp3cg")` ƒ`ch("../VRamp3cb")` · `VRamp3interp` = ƒ`ch("../VRamp3interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `URamp`, `RampStyleSwitch`, `VRamp`

#### `/normal2` — `normal`
- inputs: 0 ← `attribvop6`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/groupexpression1` — `groupexpression`
- inputs: 0 ← `normal2`
- parms: `grouptype` = "point" · `expressions` = 1 · `vex_cwdpath` = . · `vex_matchattrib` = id · `updatecode` = 0 · `generatedcode` = "" · `enable1` = "on" · `groupname1` = vellumpin · `snippet1` = "i@ptrow < chi("PinArea")" · `mergeop1` = "replace" · `folder_generatedparms` = 0 · `PinArea` = 3
- spare parms: `PinArea`, `grouptype`, `expressions`, `enable#`, `groupname#`, `snippet#`, `mergeop#`, `vex_cwdpath`, `vex_matchattrib`, `updatecode`, `generatedcode`

#### `/PetalGeo` — `null`
- inputs: 0 ← `groupexpression1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSkeletonBase` — `null`
- inputs: 0 ← `group1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `characterunpack2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/attribpromote5` — `attribpromote`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "primitive" · `outclass` = "detail" · `method` = "mean"

#### `/captureattribunpack1` — `captureattribunpack`
- inputs: 0 ← `attribpromote5`
- parms [defaults: consensus(n=3)]: `class` = "point" · `attrib` = boneCapture · `prefix` = "" · `secondaryprefix` = secondary · `unpackproperties` = "on" · `unpackdata` = "on" · `deletecapture` = "on"

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `captureattribunpack1`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/captureattribpack2` — `captureattribpack`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=3)]: `class` = "point" · `attrib` = boneCapture · `prefix` = "" · `secondaryprefix` = secondary · `packproperties` = "on" · `packdata` = "on" · `deletecapture` = "on"

#### `/attribpromote6` — `attribpromote`
- inputs: 0 ← `captureattribpack2`
- parms [defaults: consensus(n=179)]: `inname` = copyid · `inclass` = "detail" · `outclass` = "primitive" · `method` = "mean"

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribpromote6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = copyid · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CapuredFlower` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/bonedeform2` — `bonedeform`
- inputs: 0 ← `(__dot8)`; 1 ← `FlowerSkeleton`; 2 ← `rigattribwrangle5`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "off" · `deletepointtcolors` = "off"

#### `/bonedeform3` — `bonedeform`
- inputs: 0 ← `bonedeform2`; 1 ← `rigattribwrangle5`; 2 ← `fullbodyik1`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "off" · `deletepointtcolors` = "off"

#### `/bonedeform4` — `bonedeform`
- inputs: 0 ← `bonedeform3`; 1 ← `fullbodyik1`; 2 ← `rigattribwrangle6`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "on" · `deletepointtcolors` = "off"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `FlowerPetalsToVellumIn`; 1 ← `vellumsolver1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = P · `usenewname` = "off" · `newname` = ""

#### `/normal3` — `normal`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 90 · `origifzero` = "on"

#### `/timeshift1` — `timeshift`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = 80 · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND`

#### `/FlowerPetalsToVellumOut` — `null`
- inputs: 0 ← `bonedeform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PetalGeoIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PetalGeo

#### `/transform2` — `xform`
- inputs: 0 ← `PetalGeoIn`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FlowerPreVeluumIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FlowerPetalsToVellumOut

#### `/FlowerPreVeluumIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FlowerVellumOut

#### `/switch1` — `switch`
- inputs: 0 ← `transform2`; 1 ← `FlowerPreVeluumIn`; 2 ← `FlowerPreVeluumIn1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../DevMode")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/FlowerVellumOut` — `null`
- inputs: 0 ← `timeshift1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuNTUwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEMKwQLdmVydGV4Y291bnQmBBEMKwUOcHJpbWl0aXZlY291bnQmBREDKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjUtMTItMjQgMDc6MzQ6MDQmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuNTUwJg4rDwZib3VuZHMmD0AZBj4KV74+Clc+Lr07swAAAACuR4G/AAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnGiAgICAgICAgICAzIEJlemllciBDdXJ2ZXMKKxERYXR0cmlidXRlX3N1bW1hcnkmESdIICAgICAxIHBvaW50IGF0dHJpYnV0ZXM6CVAKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOglfX3JvdW5kZWRjb3JuZXJwdHMKKxINZ3JvdXBfc3VtbWFyeSYSJzUgICAgIDIgcG9pbnQgZ3JvdXBzOgkJX19hdXRvX3B0cwoJX19yb3VuZF9jb3JuZXJfcHRzCn0rEwh0b3BvbG9neSYTWysUCHBvaW50cmVmJhRbKxUHaW5kaWNlcyYVQBIMAAABAAIAAwAEAAUABgAHAAgACQAKAAsAXV0rFgphdHRyaWJ1dGVzJhZbKxcPcG9pbnRhdHRyaWJ1dGVzJhdbW1srGAVzY29wZSYYKxkGcHVibGljJhkrGgR0eXBlJhorGwdudW1lcmljJhsrHARuYW1lJhwrHQFQJh0rHgdvcHRpb25zJh57Jhp7JhorHwZzdHJpbmcmHysgBXZhbHVlJiArIQVwb2ludCYhfX1dWysiBHNpemUmIhEDKyMHc3RvcmFnZSYjKyQIZnByZWFsMzImJCslCGRlZmF1bHRzJiVbJiIRASYjKyYIZnByZWFsNjQmJisnBnZhbHVlcyYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQrKAhwYWdlc2l6ZSYoEgAEKykLcmF3cGFnZWRhdGEmKUAZJAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAO2tCacuvTuzAACAv+2tCacuvTuzAACAvwrXI7zwMBayzcxMvj4KV77wMBayzczMvj4KV75qSeGyKFxPvwrXI7wuvTuzrkeBvwrXIzz0MBayzcxMvj4KVz5sSeGyzczMvj4KVz4tvTuzKFxPvwrXIzwuvTuzrkeBv11dXV0rKhBnbG9iYWxhdHRyaWJ1dGVzJipbW1smGCYZJhomHyYcKysSX19yb3VuZGVkY29ybmVycHRzJismHnt9XVsmIhEBJiMrLAVpbnQzMiYsKy0Hc3RyaW5ncyYtW10mFVsmIhEBJiMmLCYoEgAEKy4RY29uc3RhbnRwYWdlZmxhZ3MmLltAEAEBAAAAXSYpQBMB/////11dXV1dKy8KcHJpbWl0aXZlcyYvW1tbJhorMAtCZXppZXJDdXJ2ZSYwXVsrMQZ2ZXJ0ZXgmMUASBAAAAQACAAMAKzIGY2xvc2VkJjIwKzMFYmFzaXMmM1smGis0BkJlemllciY0KzUFb3JkZXImNREEKzYFa25vdHMmNkAaAgAAAAAAAAAAAAAAAAAA8D9dXV1bWyYaJjBdWyYxQBIEBAAFAAYABwAmMjAmM1smGiY0JjURBCY2QBoCAAAAAAAAAAAAAAAAAADwP11dXVtbJhomMF1bJjFAEgQIAAkACgALACYyMCYzWyYaJjQmNREEJjZAGgIAAAAAAAAAAAAAAAAAAPA/XV1dXSs3C3BvaW50Z3JvdXBzJjdbW1smHCs4Cl9fYXV0b19wdHMmOF1bKzkJc2VsZWN0aW9uJjlbKzoJdW5vcmRlcmVkJjpbKzsCaTgmO0ARDAAAAAAAAAAAAAAAAF1dXV1bWyYcKzwSX19yb3VuZF9jb3JuZXJfcHRzJjxdWyY5WyY6WyY7QBEMAAAAAAAAAAAAAAAAXV1dXV0nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `parmpoints` = "" · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "balance" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/feathershapeorg1` — `feathershapeorg`
- inputs: 0 ← `curve1`

#### `/feathertemplatefromshape1` — `feathertemplatefromshape`
- inputs: 0 ← `feathershapeorg1`
- parms: `folder_normalize` = 0 · `folder_shaft` = 0 · `rachiswidthroot` = 0.005 · `rachiswidthtip` = 0.005 · `folder_barbs` = 0 · `folder_resolution` = 0 · `shaftdensity` = 1 · `barbdensity` = 100

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PetalGeo

#### `/convert3` — `convert`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/carve2` — `carve`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve3` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 20 · `allubreakpoints` = "off"

#### `/uvtexture3` — `texture`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/carve4` — `carve`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/add1` — `add`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `add1`
- parms: `ptdel` = "Cd uv ptcol ptrow N"

#### `/carve5` — `carve`
- inputs: 0 ← `(__dot9)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 20 · `allubreakpoints` = "off"

#### `/convert5` — `convert`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `convert5`
- parms: `ptdel` = "Cd uv ptcol ptrow N"

#### `/merge4` — `merge`
- inputs: 0 ← `attribdelete3`; 1 ← `attribdelete2`

#### `/add2` — `add`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/orientalongcurve5` — `orientalongcurve`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=24)]: `upvectortype` = "y" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "off" · `outputzaxis` = "off" · `outputtransform3` = "on"

#### `/convert4` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/resample2` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 22

#### `/transform3` — `xform`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/PetalGeo1` — `null`
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/rigdoctor3` — `kinefx::rigdoctor`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `orientalongcurve5`
- parms: `freezefolder` = 0 · `stash` = "" · `pointnames` = 0 · `hierarchy` = 0 · `onfailure` = "warning" · `transformations` = 0 · `visualize` = 0

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PetalGeo1

#### `/captureproximity3` — `captureproximity`
- inputs: 0 ← `object_merge3`; 1 ← `rigdoctor3`
- parms [defaults: consensus(n=4)]: `group` = "" · `capturegroup` = "" · `rootpath` = "" · `extraregions` = "" · `captureregionsop` = "capture" · `dosubnets` = "off" · `relativeskel` = "on" · `usecaptpose` = "off" · `cookat` = "captureframe" · `captframe` = 0 · `weightmethod` = "weightClosestRegionObject" · `weightFrom` = "cv" · `dropoff` = 1 · `maxinfluences` = 2 · `normweights` = "on" · `destroyweights` = "on" · `blendfactor` = 1 · `color` = "colDefault" · `zeroweightcolor` = 1 1 1 · `forcecook` = 0

#### `/rigpose2` — `kinefx::rigpose`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `rigdoctor3`
- parms: `commands` = 0 · `transformations` = 2 · `outputtrs_folder` = 0 · `outputinternal_folder` = 0 · `configurations` = 0 · `viewerrigs` = 0 · `enable0` = "on" · `group0` = @name=point_0 · `mode0` = "pre" · `bake0` = 0 · `xOrd0` = "srt" · `rOrd0` = "xyz" · `t0` = 0 0 0 · `r0` = 0 0 0 · `s0` = 1 1 1 · `pivot0` = 0 · `p0` = 0 0 0 · `pivot_r0` = 0 0 0 · `enable1` = "on" · `group1` = !* · `mode1` = "pre" · `bake1` = 0 · `xOrd1` = "srt" · `rOrd1` = "xyz" · `t1` = 0 0 0 · `r1` = 0 0 0 · `s1` = 1 1 1 · `pivot1` = 0 · `p1` = 0 0 0 · `pivot_r1` = 0 0 0

#### `/bonedeform5` — `bonedeform` [template]
- inputs: 0 ← `captureproximity3`; 1 ← `rigdoctor3`; 2 ← `rigpose2`
- parms [defaults: consensus(n=8)]: `group` = "" · `skelrootpath` = "" · `method` = "linear" · `dqblendattrib` = "" · `bonetransformpath` = "" · `bonetransformtargetpath` = "" · `bonetransformregionpath` = "" · `otherattribs` = * · `donormal` = "on" · `deletecaptureattrib` = "on" · `deletepointtcolors` = "off"

### Network `/attribvop3` (7 nodes, context Vop)


#### `/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop3/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop3/uvcoords1` — `uvcoords::2.0`

#### `/attribvop3/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = XRamp · `parmlabel` = "" · `ramptype` = "flt" · `rampbasisdefault` = catmull-rom · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1 · `rampfloatdefault1interp` = "catmull-rom" · `rampfloatdefault2interp` = "catmull-rom"

#### `/attribvop3/add1` — `add`
- inputs: 0 ← `ramp1`; 1 ← `vectofloat1`

#### `/attribvop3/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat1` (out 1); 2 ← `add1`

#### `/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/attribvop4` (20 nodes, context Vop)


#### `/attribvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop4/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = NegateSwitch · `parmlabel` = Negate · `parmtype` = "int" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/uvcoords1` — `uvcoords::2.0`

#### `/attribvop4/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = XRamp · `parmlabel` = "" · `ramptype` = "flt" · `rampbasisdefault` = catmull-rom · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1 · `rampfloatdefault1interp` = "catmull-rom" · `rampfloatdefault2interp` = "catmull-rom"

#### `/attribvop4/negate1` — `negate`
- inputs: 0 ← `ramp1`
- parms [defaults: consensus(n=8)]: `signature` = f

#### `/attribvop4/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `ramp1`; 2 ← `negate1`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/attribvop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop4/add1` — `add`
- inputs: 0 ← `switch1`; 1 ← `vectofloat1`

#### `/attribvop4/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 14.9 14.9 14.9 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault` = 3 · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2pos` = 0.5049786567687988 · `rampcolordefault2c` = 1 1 1

#### `/attribvop4/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `ramp2`; 4 ← `rough`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = ƒ`ch('../freq/float3def1')` ƒ`ch('../freq/float3def2')` ƒ`ch('../freq/float3def3')` · `freq_fp` = 1 1 1 1 · `offset` = ƒ`ch('../offset/pointdef1')` ƒ`ch('../offset/pointdef2')` ƒ`ch('../offset/pointdef3')` · `amp` = 1 · `rough` = ƒ`ch('../rough/floatdef')` · `flow` = ƒ`ch('../flow/floatdef')` · `flowrate` = ƒ`ch('../flowrate/floatdef')` · `advect` = ƒ`ch('../advect/floatdef')`

#### `/attribvop4/abs1` — `abs`
- inputs: 0 ← `aaflownoise1`
- parms [defaults: consensus(n=7)]: `signature` = default · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/attribvop4/add3` — `add`
- inputs: 0 ← `vectofloat1` (out 2); 1 ← `abs1`

#### `/attribvop4/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `add3`

#### `/attribvop4/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/attribvop1` (4 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/cops` (19 nodes, context Cop)


#### `/cops/sopimport1` — `sopimport` [render]
- parms [defaults: consensus(n=3)]: `usesoppath` = "on" · `soppath` = ../../FlowerPetalsOut

#### `/cops/ramp1` — `ramp`
- parms [defaults: consensus(n=4)]: `signature` = f3 · `rampType` = "horizontal" · `cycles` = 1 · `phase` = 0 · `method` = "clamp" · `center` = 0 0 · `rotation` = 0 · `ramp` = 4 · `rampmono` = 2 · `ramp1pos` = 0 · `ramp1c` = 1 0 1 · `ramp1interp` = "linear" · `ramp2pos` = 0.26696330308914185 · `ramp2c` = 1 0.32499998807907104 0.10000000149011612 · `ramp2interp` = "linear" · `rampmono1pos` = 0 · `rampmono1value` = 0 · `rampmono1interp` = "linear" · `rampmono2pos` = 1 · `rampmono2value` = 1 · `rampmono2interp` = "linear" · `ramp3pos` = 0.7630701065063477 · `ramp3c` = 1 0.310698002576828 0.13960546255111694 · `ramp3interp` = "linear" · `ramp4pos` = 1 · `ramp4c` = 1 0 1 · `ramp4interp` = "linear"

#### `/cops/worleynoise1` — `worleynoise`
- parms: `elementsize` = 0.07 · `elementsizetype` = "BUTTONS_decompose_transforms" · `jitter` = 1 · `jittertype` = "BUTTONS_decompose_transforms" · `lattice` = "hex" · `metric` = "euclidean" · `tilesize` = 1 9.6

#### `/cops/invert1` — `invert`
- inputs: 0 ← `worleynoise1`
- parms: `mask` = 1 · `scopergba` = 15 · `method` = "complement"

#### `/cops/ramp3` — `ramp`
- inputs: 1 ← `invert1`
- parms [defaults: consensus(n=4)]: `signature` = f3 · `rampType` = "horizontal" · `cycles` = 1 · `phase` = 0 · `method` = "clamp" · `center` = 0 0 · `rotation` = 0 · `ramp` = 4 · `rampmono` = 2 · `ramp1pos` = 0.7152391672134399 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 0.8020022511482239 · `ramp2c` = 1 0.5 0 · `ramp2interp` = "linear" · `rampmono1pos` = 0 · `rampmono1value` = 0 · `rampmono1interp` = "linear" · `rampmono2pos` = 1 · `rampmono2value` = 1 · `rampmono2interp` = "linear" · `ramp3pos` = 0.8598442673683167 · `ramp3c` = 1 0.6525000333786011 0.3050000071525574 · `ramp3interp` = "linear" · `ramp4pos` = 0.9199110269546509 · `ramp4c` = 0.07500000298023224 0.07500000298023224 0.30000001192092896 · `ramp4interp` = "linear"

#### `/cops/ramp2` — `ramp`
- parms [defaults: consensus(n=4)]: `signature` = f1 · `rampType` = "horizontal" · `cycles` = 1 · `phase` = 0 · `method` = "clamp" · `center` = 0 0 · `rotation` = 90 · `ramp` = 2 · `rampmono` = 2 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 0 0 0 · `ramp2interp` = "linear" · `rampmono1pos` = 0.4871794879436493 · `rampmono1value` = 0 · `rampmono1interp` = "catmull-rom" · `rampmono2pos` = 1 · `rampmono2value` = 1 · `rampmono2interp` = "catmull-rom"

#### `/cops/multiply2` — `blend`
- inputs: 0 ← `invert1`; 1 ← `ramp2`
- parms [defaults: consensus(n=3)]: `signature` = auto · `mask` = 1 · `scopergba` = 15 · `mode` = "multiply" · `alpha` = "off" · `swap` = "off"

#### `/cops/over1` — `blend`
- inputs: 0 ← `ramp1`; 1 ← `ramp3`; 2 ← `multiply2`
- parms [defaults: consensus(n=3)]: `signature` = auto · `mask` = 1 · `scopergba` = 15 · `mode` = "over" · `alpha` = "on" · `swap` = "off"

#### `/cops/ramp4` — `ramp`
- parms [defaults: consensus(n=4)]: `signature` = f3 · `rampType` = "horizontal" · `cycles` = 1 · `phase` = 0 · `method` = "clamp" · `center` = 0 0 · `rotation` = 90 · `ramp` = 2 · `rampmono` = 2 · `ramp1pos` = 0 · `ramp1c` = 1 1 1 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp2interp` = "linear" · `rampmono1pos` = 0 · `rampmono1value` = 0 · `rampmono1interp` = "linear" · `rampmono2pos` = 1 · `rampmono2value` = 1 · `rampmono2interp` = "linear"

#### `/cops/multiply3` — `blend`
- inputs: 0 ← `over1`; 1 ← `ramp4`
- parms [defaults: consensus(n=3)]: `signature` = auto · `mask` = 1 · `scopergba` = 15 · `mode` = "multiply" · `alpha` = "off" · `swap` = "off"

#### `/cops/hsv1` — `hsv`
- inputs: 0 ← `multiply3`
- parms [defaults: consensus(n=1)]: `signature` = auto · `mask` = 1 · `op` = "adjust" · `hueshift` = 24.3 · `keepluma` = "on" · `satscale` = 1.212 · `satshift` = 0.161 · `valscale` = 1 · `valshift` = 0.36 · `ispremult` = "on"

#### `/cops/fractalnoise2` — `fractalnoise`
- parms: `signature` = default · `contrast` = -0.707 · `noisetype` = "torus" · `metric` = "euclidean" · `elementsizetype` = "BUTTONS_decompose_transforms" · `tilesize` = 2 36.4 · `lac` = 3 · `rough` = 1

#### `/cops/remap1` — `remap`
- inputs: 0 ← `fractalnoise2`
- parms [defaults: consensus(n=1)]: `signature` = auto · `mask` = 1 · `scopergba` = 15 · `op` = "remap" · `side` = "greater" · `threshold` = 0.5 · `width` = 0 · `inputmin` = 0 · `inputmax` = 1 · `outputmin` = 0 · `outputmax` = 1 · `method` = "clamp" · `ramp` = 2 · `ramp1pos` = 9.999999974752427e-7 · `ramp1value` = 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2value` = 1 · `ramp2interp` = "linear"

#### `/cops/OutRoughness` — `null`
- inputs: 0 ← `remap1`
- parms: `outputs` = 1 · `outputname1` = ""

#### `/cops/heighttonormal1` — `heighttonormal`
- inputs: 0 ← `remap1`
- parms: `scale` = 0.1

#### `/cops/OutNormals` — `null`
- inputs: 0 ← `heighttonormal1`
- parms: `outputs` = 1 · `outputname1` = ""

#### `/cops/OutDiffuse` — `null`
- inputs: 0 ← `multiply3`
- parms: `outputs` = 1 · `outputname1` = ""

#### `/cops/previewmaterial1` — `previewmaterial` [display]
- inputs: 0 ← `sopimport1`; 1 ← `hsv1`; 3 ← `remap1`; 5 ← `OutRoughness`; 15 ← `OutNormals`; 20 ← `OutDiffuse`
- parms: `geotype` = "grid" · `sepparm` = 

#### `/cops/null1` — `null`
- parms: `outputs` = 0

### Network `/pointvop1` (4 nodes, context Vop)


#### `/pointvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop1/xyzdist1` — `xyzdist`
- inputs: 0 ← `geometryvopglobal1` (out 19); 2 ← `geometryvopglobal1`
- parms [defaults: consensus(n=2)]: `input` = $HH/geo/defgeo.bgeo · `group` = "" · `maxdist` = 1e10

#### `/pointvop1/primuv1` — `primuv`
- inputs: 0 ← `geometryvopglobal1` (out 20); 2 ← `xyzdist1` (out 1); 3 ← `xyzdist1` (out 2)
- parms [defaults: consensus(n=2)]: `signature` = default · `file` = $HH/geo/defgeo.bgeo · `attrib` = P · `prim` = 0 · `uv` = 0 0 0 · `u` = 0 · `v` = 0 · `w` = 0

#### `/pointvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `primuv1`

### Network `/NoiseUniform` (12 nodes, context Vop)


#### `/NoiseUniform/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/NoiseUniform/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 1 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/NoiseUniform/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ fractal == none }" · `tags` = ""

#### `/NoiseUniform/cc_amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = cc_amp · `parmlabel` = "Final Amplitude" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/NoiseUniform/unifiednoise1` — `unifiednoise::3.0`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `freq`; 16 ← `rough`; 27 ← `cc_amp`
- parms: `signature` = default · `basis` = perlin · `freq` = ƒ`ch('../freq/float4def1')` ƒ`ch('../freq/float4def2')` ƒ`ch('../freq/float4def3')` ƒ`ch('../freq/float4def4')` · `fractal` = fBm · `rough` = ƒ`ch('../rough/floatdef')` · `cc_amp` = ƒ`ch('../cc_amp/float3def1')` ƒ`ch('../cc_amp/float3def2')` ƒ`ch('../cc_amp/float3def3')`

#### `/NoiseUniform/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 7)

#### `/NoiseUniform/exp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = exp · `parmlabel` = Falloff · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/NoiseUniform/pow1` — `pow`
- inputs: 0 ← `vectofloat1` (out 1); 1 ← `exp`
- parms [defaults: consensus(n=46)]: `exp` = ƒ`ch('../exp/floatdef')`

#### `/NoiseUniform/multiply1` — `multiply`
- inputs: 0 ← `unifiednoise1`; 1 ← `pow1`

#### `/NoiseUniform/floattovec1` — `floattovec`
- inputs: 2 ← `multiply1`

#### `/NoiseUniform/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/NoiseUniform/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/attribvop5` (11 nodes, context Vop)


#### `/attribvop5/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop5/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = ptcol · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/attribvop5/random1` — `random`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=6)]: `signature` = default · `pos` = 0 · `pos_i` = 0 · `pos_v1d` = 0 0 0 · `pos_p1d` = 0 0 0 · `pos_n1d` = 0 0 0 · `pos_c1d` = 0 0 0 · `pos_v41d` = 0 0 0 0 · `pos_uf1d` = 0 · `pos_uv1d` = 0 0 0 · `pos_up1d` = 0 0 0 · `pos_un1d` = 0 0 0 · `pos_uc1d` = 0 0 0 · `roundtoint` = "on"

#### `/attribvop5/fit1` — `fit`
- inputs: 0 ← `random1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = -1 · `destmax` = 1

#### `/attribvop5/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Amp · `parmlabel` = Amp · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop5/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 7)

#### `/attribvop5/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop5/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `input2`; 2 ← `ramp1`

#### `/attribvop5/floattovec1` — `floattovec`
- inputs: 2 ← `multiply1`

#### `/attribvop5/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/attribvop5/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/attribvop6` (8 nodes, context Vop)


#### `/attribvop6/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop6/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = RampStyleSwitch · `parmlabel` = "Ramp Style" · `parmtype` = "int" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop6/uvcoords1` — `uvcoords::2.0`

#### `/attribvop6/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = URamp · `parmlabel` = "U Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop6/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = VRamp · `parmlabel` = "V Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop6/add1` — `add`
- inputs: 0 ← `ramp1`; 1 ← `ramp2`

#### `/attribvop6/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `ramp1`; 2 ← `ramp2`; 3 ← `add1`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/attribvop6/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `switch1`

## Code (wrangles, Python, multi-line strings) in full

### `/id_to_mask1` · `snippet` (attribwrangle)
```c
int numPetals = chi("NumPetals");
f@petal_mask = fit(i@copynum, 0, numPetals-1, 0.0, 1.0);
```

### `/rigattribwrangle1` · `snippet` (kinefx::rigattribwrangle)
```c
float distout = chf("Distance_Out");
float distdown = chf("Distance_Down");
float rot = chf("Rotation");

pretranslate(4@localtransform, set(-distout, 0, 0));
translate(4@localtransform, set(0, -distdown, 0));
prerotate(4@localtransform, radians(rot), {0,1,0});
```

### `/attribnoise1` · `noiseexpression` (attribnoise::2.0)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/rigattribwrangle2` · `snippet` (kinefx::rigattribwrangle)
```c
float amp = chf("Amount");
float rotShape = fit01(chramp("Shape", f@curveu), -1, 1);

vector axis = {0,1,0};
float angle = radians(amp) * rotShape + f@rotnoise * f@curveu;

prerotate(4@localtransform, angle, axis);
```

### `/IDToMask` · `snippet` (attribwrangle)
```c
int numPetals = chi("NumPetals");
f@petal_mask = fit(i@copynum, 0, numPetals-1, 0.0, 1.0);
```

### `/rigattribwrangle3` · `snippet` (kinefx::rigattribwrangle)
```c
float rot = chf("rotate");
float scale = chramp("scale", f@petal_mask);

prerotate(4@localtransform, radians(rot), {0,1,0});
prescale(4@localtransform, set(scale, scale, scale));
```

### `/rigattribwrangle4` · `snippet` (kinefx::rigattribwrangle)
```c
float amp = chf("Amount");
float rotShapeUpper = fit01(chramp("Shape_Upper", f@curveu), -1, 1);
float rotShapeLower = fit01(chramp("Shape_Lower", f@curveu), -1, 1);

vector axis = {0,1,0};
float angle = radians(amp) * lerp(rotShapeUpper, rotShapeLower, f@petal_mask);

prerotate(4@localtransform, angle, axis);
```

### `/AdjustTop` · `snippet` (attribwrangle)
```c
int lastrow = chi("NumRows")-1;

float mask = fit(i@ptrow, lastrow-10, lastrow, 0.0, 1.0);

v@P += set(0, chramp("Shape", @uv.x) * chf("Amp") * mask, 0);
```

### `/AdjustDepth` · `snippet` (attribwrangle)
```c
float amp = chf("Amp");
v@P += set(0, 0, chramp("ShapeX", @uv.x) * chramp("ShapeZ", @uv.y) * amp);
```

### `/rigattribwrangle5` · `snippet` (kinefx::rigattribwrangle)
```c
float amp = chf("Amount");
float rotShapeUpper = fit01(chramp("Shape_Upper", f@curveu), -1, 1);
float rotShapeLower = fit01(chramp("Shape_Lower", f@curveu), -1, 1);

vector axis = {0,1,0};
float angle = radians(amp) * lerp(rotShapeUpper, rotShapeLower, f@petal_mask);

prerotate(4@localtransform, angle, axis);
```

### `/rigattribwrangle6` · `snippet` (kinefx::rigattribwrangle)
```c
float dist = chf("Distance") * f@petal_mask;

translate(4@localtransform, set(0, -dist, 0));
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
string oldnames[] = s[]@boneCapture_pCaptPath;
string newnames[];

foreach(string name; oldnames){
    name = "copy_" + itoa(i@copyid) + "_" + name;
    append(newnames, name);
}

s[]@boneCapture_pCaptPath = newnames;
```

### `/attribwrangle4` · `snippet` (attribwrangle)
```c
string oldnames[] = s[]@boneCapture_pCaptPath;
string newnames[];

foreach(string name; oldnames){
    name = "copy_" + itoa(i@copyid) + "_" + name;
    append(newnames, name);
}

s[]@boneCapture_pCaptPath = newnames;
```
