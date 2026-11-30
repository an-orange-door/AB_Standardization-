# RockClumps 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.RockClumps.2.0.hda`
- extracted: `C:/abtmp/mx/RockClumps_2.0/AB_8_8Sop_1RockClumps_8_82.0`
- operator: `AB::RockClumps::2.0` label "AB Rock Clumps"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 91
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `scale` "Uniform Scale" float · default `1` · range `0 10`
- `NoiseOptions` "Noise Options" label · default `Noise Options`
- `freq` "Frequency" float size 3 · default `1.6 1.6 1.6` · range `0 10`
- `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
- `rough` "Roughness" float · default `0.326` · range `0 1`
- `maxoctave` "Max Octaves" integer · default `11` · range `1 32`
- `flow` "Flow" float · default `1` · range `0 1`
- `flowrate` "Flow Rate" float · default `1` · range `0 1`
- `advect` "Self-Advection" float · default `1` · range `0 1`
- `WorleyFreq1` "Worley Freq" float size 3 · default `-1.8 -2.2 -2.2` · range `0 10`
- `WorleyOffset` "Worley Offset" float size 3 · default `0.6 0.9 0` · range `0 10`
- `NoiseSwitcher` "Noise Switch" integer · default `2` · range `0 10`
- `FinalNoiseMult` "Final Noise Mult" float · default `4` · range `0 1`
- `ScatterOptions` "Scatter Options" label · default `Scatter Options`
- `seed` "Global Seed" integer · default `998` · range `0 10`
- `coverage` "Coverage" float · default `0.1` · range `0! 1`
- `densityscale` "Density Scale" float · default `1000` · range `0 10`
- `PscaleMult` "Pscale Mult" float · default `10` · range `0 1`

## Node type census

`parameter` 12, `color` 5, `attribvop` 4, `geometryvopglobal::2.0` 4, `geometryvopoutput` 4, `attribwrangle` 4, `vectofloat` 3, `multiply` 3, `constant` 3, `attribdelete` 3, `divide` 3, `bind` 3, `attribblur` 2, `floattovec` 2, `attribtransfer` 2, `normal` 2, `remesh::2.0` 2, `delete` 2, `merge` 2, `displacenml` 1, `normalize` 1, `aaflownoise` 1, `abs` 1, `worleynoise` 1, `switch` 1, `mix` 1, `luminance` 1, `labs::measure_curvature::3.0` 1, `groupexpression` 1, `circle` 1, `texture` 1, `knife` 1, `reverse` 1, `output` 1, `grid` 1, `aanoise` 1, `add` 1, `uvlayout::3.0` 1, `scatteralign` 1, `attribcreate::2.0` 1, `copytopoints::2.0` 1, `block_end` 1, `block_begin` 1, `line` 1

## Nested HDA types used

- `labs::measure_curvature::3.0` ×1

## Networks

### Network `/ (asset root)` (46 nodes, context Sop)


#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../scale")` · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

#### `/divide1` — `divide`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 0.2 0.2 0.2 · `removesh` = "off"

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/reverse3` — `reverse`
- inputs: 0 ← `attribvop2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/divide2` — `divide`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/remesh1` — `remesh::2.0`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hard_points` = "" · `uvseams` = "ignore" · `uvattrib` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.1 · `boundarydeviation` = 0 · `enablebnddevattrib` = "noscaling" · `bnddevattrib` = mask · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "uniform" · `targetsize` = 0.01 · `usemaxsize` = "off" · `maxsize` = 0.1 · `useminsize` = "off" · `minsize` = 0.1 · `density` = 2 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/uvtexture1` — `texture`
- inputs: 0 ← `remesh1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/color1` — `color`
- inputs: 0 ← `uvtexture1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/divide3` — `divide`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/color2` — `color`
- inputs: 0 ← `divide3`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribblur1` — `attribblur`
- parms: `attributes` = Cd · `method` = "uniform" · `iterations` = 100 · `influencetype` = "connectivity"

#### `/attribtransfer1` — `attribtransfer`
- inputs: 0 ← `color1`; 1 ← `color2`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "point" · `dstgroups` = "" · `dstgrouptype` = "point" · `cardswitcher` = 1 1 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = Cd · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 2.18 · `maxsamplecount` = 1 · `threshold` = "on" · `thresholddist` = 0.049 · `blendwidth` = 1.46 · `uniformbias` = 0.5

#### `/normal1` — `normal`
- inputs: 0 ← `attribtransfer1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `rough` = ƒ`ch("../rough")` · `maxoctave` = ƒ`ch("../maxoctave")` · `flow` = ƒ`ch("../flow")` · `flowrate` = ƒ`ch("../flowrate")` · `advect` = ƒ`ch("../advect")` · `WorleyFreq1` = ƒ`ch("../WorleyFreq11")` ƒ`ch("../WorleyFreq12")` ƒ`ch("../WorleyFreq13")` · `WorleyOffset` = ƒ`ch("../WorleyOffset1")` ƒ`ch("../WorleyOffset2")` ƒ`ch("../WorleyOffset3")` · `NoiseSwitcher` = ƒ`ch("../NoiseSwitcher")` · `FinalNoiseMult` = ƒ`ch("../FinalNoiseMult")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `rough`, `maxoctave`, `flow`, `flowrate`, `advect`, `WorleyFreq1`, `WorleyOffset`, `NoiseSwitcher`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`, `FinalNoiseMult`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribvop1`
- parms: `ptdel` = Cd

#### `/normal2` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/knife2` — `knife`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/color3` — `color`
- inputs: 0 ← `knife2`
- parms: `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `color3`
- parms: `fd_curvaturevalues` = 0 · `fd_convexadjustment` = 0 · `convexintensity` = 9.09 · `convexblur` = 48.9 · `fd_concaveadjustment` = 0 · `concaveintensity` = 0 · `concaveramp` = 4 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 0.15130023658275604 · `concaveramp2value` = 0 · `concaveramp2interp` = "linear" · `concaveramp3pos` = 0.5687500238418579 · `concaveramp3value` = 0 · `concaveramp3interp` = "linear" · `concaveramp4pos` = 1 · `concaveramp4value` = 1 · `concaveramp4interp` = "linear"

#### `/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure_curvature1`
- parms: `grouptype` = "point" · `expressions` = 1 · `enable1` = "on" · `groupname1` = KeepPts · `snippet1` = "@Cd.r < 0.02" · `mergeop1` = "replace"

#### `/remesh2` — `remesh::2.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hard_points` = "" · `uvseams` = "ignore" · `uvattrib` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.1 · `boundarydeviation` = 0 · `enablebnddevattrib` = "noscaling" · `bnddevattrib` = mask · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "adaptive" · `targetsize` = 0.2 · `usemaxsize` = "on" · `maxsize` = 0.04 · `useminsize` = "on" · `minsize` = 0.01 · `density` = 2 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `remesh2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.Material'/Game/Prop/Kit_Dirt_A/Material/Kit_Dirt_A.Kit_Dirt_A'

#### `/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = KeepPts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/color4` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/delete2` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = KeepPts · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/color5` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge1` — `merge`
- inputs: 0 ← `color4`; 1 ← `color5`

#### `/attribtransfer2` — `attribtransfer`
- inputs: 0 ← `color3`; 1 ← `merge1`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "primitive" · `dstgroups` = "" · `dstgrouptype` = "primitive" · `cardswitcher` = 1 1 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = "" · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 10 · `maxsamplecount` = 1 · `threshold` = "on" · `thresholddist` = 10 · `blendwidth` = 0 · `uniformbias` = 0.5

#### `/attribblur2` — `attribblur`
- inputs: 0 ← `attribtransfer2`
- parms: `attributes` = Cd · `method` = "uniform" · `iterations` = 5 · `stepsize` = 1 · `influencetype` = "connectivity"

#### `/attribvop3` — `attribvop`
- inputs: 0 ← `attribblur2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribvop3`
- parms: `ptdel` = "Cd concavity convexity"

#### `/scatteralign1` — `scatteralign`
- inputs: 0 ← `attribdelete2`
- parms: `mode` = "scatter" · `seed` = ƒ`ch("../seed")` · `sepparm5` =  · `coverage` = ƒ`ch("../coverage")` · `coveragescalemode` = "none" · `pointcountmethod` = "density" · `density` = 0 · `densityscale` = ƒ`ch("../densityscale")` · `usedensityattrib` = "on" · `densityattrib` = density · `sapcing` = 0 · `spacingscalemode` = "none" · `scalefolder` = 0 · `minradius` = 0.01 · `maxradius` = 0.03 · `sepparm` =  · `orientation` = 2 2 2 · `alignmentfolder` = 1 · `initialgeomappingfolder` = 0 · `initup` = "y" · `upbias` = "nobias" · `scaleblendbyattrib` = "noscaling" · `rotationfolder` = 0 · `scaleconebyattrib` = "noscaling" · `sepparm4` =  · `rotationaroundnormalfolder` = 0 · `scalebasenmlbyattrib` = "noscaling" · `noise` = 0 · `relax` = 0 · `relaxiterations` = 4 · `removeoverlapping` = "on" · `sepparm7` =  · `outputorientattrib` = "off" · `sepparm2` =  · `perprotramp1pos` = 0 · `perprotramp1value` = 0 · `perprotramp1interp` = "bspline" · `perprotramp2pos` = 0.04741379991173744 · `perprotramp2value` = 0.5333330035209656 · `perprotramp2interp` = "bspline" · `perprotramp3pos` = 0.9612069725990295 · `perprotramp3value` = 0.5333333015441895 · `perprotramp3interp` = "bspline" · `perprotramp4pos` = 1 · `perprotramp4value` = 1 · `perprotramp4interp` = "bspline"

#### `/attribvop4` — `attribvop`
- inputs: 0 ← `scatteralign1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `PscaleMult` = ƒ`ch("../PscaleMult")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `PscaleMult`

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `attribvop4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `attribwrangle4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribwrangle10` — `attribwrangle`
- inputs: 0 ← `attribwrangle9`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribdelete7` — `attribdelete`
- inputs: 0 ← `attribwrangle10`
- parms: `ptdel` = "Cd tag density N orient up"

#### `/merge2` — `merge`
- inputs: 0 ← `unreal_material`; 1 ← `attribdelete7`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 10 · `cols` = 10

#### `/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `attribwrangle4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `line1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/attribvop2` (6 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/attribvop2/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/attribvop2/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 2 ← `vectofloat1` (out 2)

#### `/attribvop2/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/attribvop1` (27 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/normalize1` — `normalize`
- inputs: 0 ← `geometryvopglobal1` (out 8)

#### `/attribvop1/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = NoiseSwitcher · `parmlabel` = "Noise Switch" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `vectofloat1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop1/freq2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = WorleyFreq1 · `parmlabel` = "Worley Freq" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = -1.8 -2.2 -2.2 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = WorleyOffset · `parmlabel` = "Worley Offset" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0.6 0.9 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/worleynoise1` — `worleynoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq2`; 2 ← `offset2`
- parms: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = -1.8 -2.2 -2.2 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0.6 0.9 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `worleynoise1`; 1 ← `worleynoise1` (out 1); 2 ← `worleynoise1` (out 2)

#### `/attribvop1/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 1.2 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `floattovec1`; 1 ← `vectofloat1`; 2 ← `const1`

#### `/attribvop1/const2` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 0.396 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/attribvop1/mix1` — `mix`
- inputs: 0 ← `aaflownoise1`; 1 ← `multiply1`; 2 ← `const2`
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.5 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/attribvop1/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `aaflownoise1`; 2 ← `multiply1`; 3 ← `mix1`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/attribvop1/luminance1` — `luminance`
- inputs: 0 ← `switch1`

#### `/attribvop1/abs1` — `abs`
- inputs: 0 ← `luminance1`
- parms [defaults: consensus(n=7)]: `signature` = default · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/attribvop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = FinalNoiseMult · `parmlabel` = "Final Noise Mult" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/multiply2` — `multiply`
- inputs: 0 ← `abs1`; 1 ← `input2`

#### `/attribvop1/displacenml1` — `displacenml`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `normalize1`; 2 ← `multiply2`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`; 4 ← `displacenml1` (out 1)

### Network `/attribvop3` (5 nodes, context Vop)


#### `/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop3/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop3/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 0 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/attribvop3/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/attribvop3/bind1` — `bind`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/attribvop4` (6 nodes, context Vop)


#### `/attribvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop4/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop4/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/attribvop4/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = PscaleMult · `parmlabel` = "Pscale Mult" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop4/multiply1` — `multiply`
- inputs: 0 ← `bind1`; 1 ← `input2`

#### `/attribvop4/bind2` — `bind`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle4` · `snippet` (attribwrangle)
```c
v@scale = @pscale;
```

### `/attribwrangle9` · `snippet` (attribwrangle)
```c
@orient = quaternion(lookat(@N, {0,0,0}, {0,1,0}));
v@up = {0.0, 1.0, 0.0};
```

### `/attribwrangle10` · `snippet` (attribwrangle)
```c
string assets[] = {
      "StaticMesh'/Game/Megascans/3D_Plants/Basket_Grass_00/Var1_LOD0_1.Var1_LOD0_1'",
      "StaticMesh'/Game/Megascans/3D_Plants/Basket_Grass_01/Var1_LOD0_1.Var1_LOD0_1'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var11_vdknbbuha_11.Deadshrub_02_LOD0_Var11_vdknbbuha_11'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var12_vdknbbuha_12.Deadshrub_02_LOD0_Var12_vdknbbuha_12'",
      "StaticMesh'/Game/Megascans/3D_Plants/Toad_Rush_vdtmcbeia/Toad_Rush_LOD0_Var10_vdtmcbeia_10.Toad_Rush_LOD0_Var10_vdtmcbeia_10'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var3_vdknbbuha_3.Deadshrub_02_LOD0_Var3_vdknbbuha_3'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var5_vdknbbuha_5.Deadshrub_02_LOD0_Var5_vdknbbuha_5'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var6_vdknbbuha_6.Deadshrub_02_LOD0_Var6_vdknbbuha_6'",
      "StaticMesh'/Game/Megascans/3D_Plants/Dry_Grass_tbbqejqr/Dry_Grass_LOD0_Var1_tbbqejqr_1.Dry_Grass_LOD0_Var1_tbbqejqr_1'"
  };

  i@index = floor(@rand * len(assets));
  s@unreal_instance = assets[@index];
  s@sub_type = "StreetWeeds";
```

### `/attribwrangle11` · `snippet` (attribwrangle)
```c

```
