# RockMaker 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.RockMaker.2.0.hda`
- extracted: `C:/abtmp/mx/RockMaker_2.0/AB_8_8Sop_1RockMaker_8_82.0`
- operator: `AB:RockMaker::2.0` label "AB Rock Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 150
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `RockStyle` "Rock Style" ordinal · default `0` · menu: 0 `0` Boulder, 1 `1` Agate
- `RockRes` "Rock Res" ordinal · default `0` · menu: 0 `0` High Res, 1 `1` Low Res
- `UVLayoutOn` "UV Layout On" toggle · default `0`
- `RGBColorsOn` "RGB Colors On" toggle · default `0`
- `minsize` "Min Size" float · default `0.5` · range `0! 1`
- `maxsize` "Max Size" float · default `0.02` · range `0! 1`
- `density` "Relative Density" float · default `2` · range `1! 10`
- `gradation` "Gradation" float · default `0.25` · range `0! 1!`
- `sepparm2` "Separator" separator · default `` · hidewhen `{ RockStyle != 0 }`
- `BoulderOptions` "Boulder Options" label · default `Boulder Options` · hidewhen `{ RockStyle != 0 }`
- `BaseNoiseOptions` "Base Noise Options" label · default `` · hidewhen `{ RockStyle != 0 }`
- `BaseNoiseFreq` "Frequency" float size 4 · default `1 1 1 1` · range `0 10` · hidewhen `{ RockStyle != 0 }`
- `flatten` "Flatten" ramp_flt · default `5` · range `1! 10` · hidewhen `{ RockStyle != 0 }`
- `freq` "Frequency" float size 4 · default `1 1 1 1` · range `0 10` · hidewhen `{ RockStyle != 0 }`
- `offset` "Offset" float size 4 · default `1.5 1.5 1.5 1.5` · range `0 10` · hidewhen `{ RockStyle != 0 }`
- `input2` "Amplitude" float · default `0.05` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `ramp` "Stepping" ramp_flt · default `13` · range `1! 10` · hidewhen `{ RockStyle != 0 }`
- `destmin` "Minimum Value In Destination Range" float · default `-0.5` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `destmax` "Maximum Value In Destination Range" float · default `0.5` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `rough` "Roughness" float · default `0.528` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `sepparm3` "Separator" separator · default `` · hidewhen `{ RockStyle != 0 }`
- `SmallNoise` "Small Noise Options" label · default `` · hidewhen `{ RockStyle != 0 }`
- `input3` "Amplitude" float · default `0.106` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `freq5` "Frequency" float size 3 · default `4.1 4.1 4.1` · range `0 10` · hidewhen `{ RockStyle != 0 }`
- `offset5` "Offset" float size 3 · default `0 0 0` · range `0 10` · hidewhen `{ RockStyle != 0 }`
- `amp` "Amplitude" float · default `1` · range `-1 1` · hidewhen `{ RockStyle != 0 }`
- `rough2` "Roughness" float · default `0.5` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `flow` "Flow" float · default `0` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `flowrate` "Flow Rate" float · default `1` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `advect` "Self-Advection" float · default `0` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `destmin2` "Minimum Value In Destination Range" float · default `0` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `destmax2` "Maximum Value In Destination Range" float · default `0.808` · range `0 1` · hidewhen `{ RockStyle != 0 }`
- `sepparm` "Separator" separator · default `` · hidewhen `{ RockStyle != 1 }`
- `AgateOptions` "Agate Options" label · default `Agate Options` · hidewhen `{ RockStyle != 1 }`
- `Noise_One` "Noise One" label · default `` · hidewhen `{ RockStyle != 1 }`
- `Noise1freq` "Frequency" float size 3 · default `1 1 1` · range `0 10` · hidewhen `{ RockStyle != 1 }`
- `Noise1offset` "Offset" float size 3 · default `0 0 0` · range `0 10` · hidewhen `{ RockStyle != 1 }`
- `Noise1amp` "Amplitude" float · default `1` · range `-1 1` · hidewhen `{ RockStyle != 1 }`
- `Noise1rough` "Roughness" float · default `0.5` · range `0 1` · hidewhen `{ RockStyle != 1 }`
- `VectorAdditionOne` "Vector Addition One" float size 3 · default `6.3 0 0` · range `0 10` · hidewhen `{ RockStyle != 1 }`
- `NoiseTwo` "Noise Two" label · default `` · hidewhen `{ RockStyle != 1 }`
- `Noise2freq` "Frequency" float size 3 · default `1 1 1` · range `0 10` · hidewhen `{ RockStyle != 1 }`
- `Noise2offset` "Offset" float size 3 · default `0 0 0` · range `0 10` · hidewhen `{ RockStyle != 1 }`
- `Noise2amp` "Amplitude" float · default `1` · range `-1 1` · hidewhen `{ RockStyle != 1 }`
- `Noise2rough` "Roughness" float · default `0.094` · range `0 1` · hidewhen `{ RockStyle != 1 }`
- `NoiseTwoValues` "Noise Two Values" label · default `` · hidewhen `{ RockStyle != 1 }`
- `Noise2destmin` "Min Value" float · default `1` · range `0 1` · hidewhen `{ RockStyle != 1 }`
- `Noise2destmax` "Max Value" float · default `6` · range `0 1` · hidewhen `{ RockStyle != 1 }`
- `VectorAdditionTwo` "Vector Addition Two" float size 3 · default `25 17.4 4` · range `0 10` · hidewhen `{ RockStyle != 1 }`
- `flatteningAgate` "Flattening" ramp_flt · default `3` · range `1! 10` · hidewhen `{ RockStyle != 1 }`
- `ShortestPathOptons` "Shortest Path Optons" label · default `` · hidewhen `{ RockStyle != 1 }`
- `StartPoints` "Start Points" intlog · default `10` · range `1 100000` · hidewhen `{ RockStyle != 1 }`
- `StartPointSeed` "Start Point Seed" float · default `29` · range `0 100` · hidewhen `{ RockStyle != 1 }`
- `EndPoints` "End Points" intlog · default `100` · range `1 100000` · hidewhen `{ RockStyle != 1 }`
- `EndPointsSeed` "End Points Seed" float · default `2` · range `0 100` · hidewhen `{ RockStyle != 1 }`
- `AgatePscaleMin` "Agate Pscale Min" float · default `0.1` · range `0 1` · hidewhen `{ RockStyle != 1 }`
- `AgatePscaleMax` "Agate Pscale Max" float · default `1` · range `0 1` · hidewhen `{ RockStyle != 1 }`

## Node type census

`parameter` 33, `switch` 12, `output` 6, `null` 6, `normal` 6, `attribvop` 5, `geometryvopglobal::2.0` 5, `geometryvopoutput` 5, `multiply` 4, `convertvdb` 4, `uvunwrap` 4, `uvlayout::3.0` 4, `AB::CreateRGBNoise::1.0` 4, `object_merge` 4, `aanoise` 3, `add` 3, `fit` 3, `vdbfrompolygons` 3, `remesh::2.0` 3, `displacenml` 3, `subnet` 2, `sphere` 2, `vdbsmooth` 2, `attribwrangle` 2, `vdbreshapesdf` 2, `scatter::2.0` 2, `groupcreate` 2, `unifiednoise::3.0` 2, `efit::2.0` 2, `subdivide` 2, `bind` 1, `findshortestpath` 1, `vdbfromparticles` 1, `vdbcombine` 1, `merge` 1, `normalize` 1, `aaflownoise` 1, `rampparm` 1, `xform` 1

## Nested HDA types used

- `AB::CreateRGBNoise::1.0` ×4

## Networks

### Network `/ (asset root)` (16 nodes, context Sop)


#### `/CreateAgate` — `subnet`

#### `/LargeRock_02` — `subnet`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Rock_01_HR

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Rock_01_LR

#### `/switch2` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RockRes")`

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AgateOut_HR

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AgateOut_LR

#### `/switch3` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RockRes")`

#### `/switch1` — `switch`
- inputs: 0 ← `switch2`; 1 ← `switch3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RockStyle")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/AgateOut_HR` — `null`
- inputs: 0 ← `CreateAgate`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Rock_01_HR` — `null`
- inputs: 0 ← `LargeRock_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Rock_01_LR` — `null`
- inputs: 0 ← `LargeRock_02` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/AgateOut_LR` — `null`
- inputs: 0 ← `CreateAgate` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch4` — `switch`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RockStyle")`

#### `/output1` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 1

### Network `/CreateAgate` (35 nodes, context Sop)

- dots: __dot1 ← convertvdb1 0 1; __dot2 ← (__dot1) 0 1

#### `/CreateAgate/sphere1` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 6 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateAgate/NoiseDeform` — `attribvop`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `Noise1freq` = ƒ`ch("../../Noise1freq1")` ƒ`ch("../../Noise1freq2")` ƒ`ch("../../Noise1freq3")` · `Noise1offset` = ƒ`ch("../../Noise1offset1")` ƒ`ch("../../Noise1offset2")` ƒ`ch("../../Noise1offset3")` · `Noise1amp` = ƒ`ch("../../Noise1amp")` · `Noise1rough` = ƒ`ch("../../Noise1rough")` · `VectorAdditionOne` = ƒ`ch("../../VectorAdditionOne1")` ƒ`ch("../../VectorAdditionOne2")` ƒ`ch("../../VectorAdditionOne3")` · `Noise2freq` = ƒ`ch("../../Noise2freq1")` ƒ`ch("../../Noise2freq2")` ƒ`ch("../../Noise2freq3")` · `Noise2offset` = ƒ`ch("../../Noise2offset1")` ƒ`ch("../../Noise2offset2")` ƒ`ch("../../Noise2offset3")` · `Noise2amp` = ƒ`ch("../../Noise2amp")` · `Noise2rough` = ƒ`ch("../../Noise2rough")` · `Noise2destmin` = ƒ`ch("../../Noise2destmin")` · `Noise2destmax` = ƒ`ch("../../Noise2destmax")` · `VectorAdditionTwo` = ƒ`ch("../../VectorAdditionTwo1")` ƒ`ch("../../VectorAdditionTwo2")` ƒ`ch("../../VectorAdditionTwo3")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `Noise1freq`, `Noise1offset`, `Noise1amp`, `Noise1rough`, `VectorAdditionOne`, `Noise2freq`, `Noise2offset`, `Noise2amp`, `Noise2rough`, `Noise2destmin`, `Noise2destmax`, `VectorAdditionTwo`

#### `/CreateAgate/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `NoiseDeform`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `flatten` = ƒ`ch("../../flatteningAgate")` · `flatten1pos` = ƒ`ch("../../flatteningAgate1pos")` · `flatten1value` = ƒ`ch("../../flatteningAgate1value")` · `flatten1interp` = ƒ`ch("../../flatteningAgate1interp")` · `flatten2pos` = ƒ`ch("../../flatteningAgate2pos")` · `flatten2value` = ƒ`ch("../../flatteningAgate2value")` · `flatten2interp` = ƒ`ch("../../flatteningAgate2interp")` · `flatten3pos` = ƒ`ch("../../flatteningAgate3pos")` · `flatten3value` = ƒ`ch("../../flatteningAgate3value")` · `flatten3interp` = ƒ`ch("../../flatteningAgate3interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `clamp_point`, `flatten`

#### `/CreateAgate/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.005 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "on" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/CreateAgate/vdbsmooth1` — `vdbsmooth`
- inputs: 0 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=4)]: `group` = "" · `mask` = "on" · `maskname` = "" · `operation` = mean · `worldunits` = "off" · `radius` = 1 · `worldradius` = 0.1 · `iterations` = 4 · `invert` = "off" · `minmask` = 0 · `maxmask` = 1

#### `/CreateAgate/convertvdb1` — `convertvdb`
- inputs: 0 ← `vdbsmooth1`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/CreateAgate/scatter1` — `scatter::2.0`
- inputs: 0 ← `convertvdb1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../StartPoints")` · `usedensityattrib` = "off" · `seed` = ƒ`ch("../../StartPointSeed")` · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreateAgate/StartPoints` — `groupcreate`
- inputs: 0 ← `scatter1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateAgate/scatter2` — `scatter::2.0`
- inputs: 0 ← `convertvdb1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../EndPoints")` · `usedensityattrib` = "off" · `seed` = ƒ`ch("../../EndPointsSeed")` · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreateAgate/EndPoints` — `groupcreate`
- inputs: 0 ← `scatter2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateAgate/merge1` — `merge`
- inputs: 0 ← `StartPoints`; 1 ← `EndPoints`

#### `/CreateAgate/findshortestpath1` — `findshortestpath`
- inputs: 0 ← `(__dot2)`; 1 ← `merge1`
- parms [defaults: consensus(n=2)]: `startpts` = StartPoints · `endpts` = EndPoints · `enableadjattrib` = "off" · `adjattrib` = neighbours · `outputpaths` = "on" · `multiplicity` = "anytoeach" · `keep` = "off" · `enableoutputcost` = "on" · `outputcost` = cost · `enableoutputprevptnum` = "off" · `outputprevptnum` = prevpt · `enableoutputptnum` = "on" · `outputptnum` = origpt · `enablepathsgroup` = "off" · `pathsgroup` = paths · `enableoutputstartpt` = "off" · `outputstartpt` = startpt · `enableoutputendpt` = "off" · `outputendpt` = endpt · `enableoutputpathcost` = "off" · `outputpathcost` = pathcost · `enablemaxcost` = "off" · `maxcost` = 10 · `enablecost` = "off" · `cost` = "" · `enableprimcost` = "off" · `primcost` = "" · `omitdistance` = "off" · `considerturning` = "off" · `enableangularcost` = "off" · `angularcost` = "" · `enablecustomcost` = "off" · `customcost` = 0 · `enableprimcustomcost` = "off" · `overrideheuristic` = "off" · `heuristic` = 0 · `enableprimgroup` = "off" · `primgroup` = "" · `enabledirectedprims` = "off" · `directedprims` = "" · `enableavoidedges` = "off" · `avoidedges` = ""

#### `/CreateAgate/SetPscale` — `attribvop`
- inputs: 0 ← `findshortestpath1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `destmin` = ƒ`ch("../../AgatePscaleMin")` · `destmax` = ƒ`ch("../../AgatePscaleMax")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `destmin`, `destmax`

#### `/CreateAgate/vdbfromparticles1` — `vdbfromparticles`
- inputs: 0 ← `SetPscale`
- parms [defaults: consensus(n=1)]: `voxelsize` = 0.01 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `buildmask` = "off" · `maskname` = mask · `radiusscale` = 0.5 · `minvoxelradius` = 1.5 · `prune` = "off" · `maskwidth` = 0.25 · `useworldspaceunits` = "off" · `bandwidthvoxels` = 3 · `bandwidth` = 1 · `writeintoref` = "off" · `footprint` = "sphere" · `velscale` = 1 · `velspace` = 1 · `numattrib` = 0

#### `/CreateAgate/vdbsdfsubtract1` — `vdbcombine`
- inputs: 0 ← `vdbsmooth1`; 1 ← `vdbfromparticles1`
- parms [defaults: consensus(n=2)]: `agroup` = "" · `bgroup` = "" · `collation` = pairs · `operation` = "sdfdifference" · `amult` = 1 · `bmult` = 1 · `resample` = "btoa" · `resampleinterp` = "linear" · `deactivate` = "off" · `bgtolerance` = 0 · `prunedegenerate` = "off" · `prune` = "on" · `tolerance` = 0 · `flood` = "off"

#### `/CreateAgate/vdbreshapesdf1` — `vdbreshapesdf`
- inputs: 0 ← `vdbsdfsubtract1`
- parms [defaults: consensus(n=2)]: `group` = "" · `mask` = "on" · `maskname` = "" · `operation` = dilate · `useworldspaceunits` = "off" · `radius` = 1 · `radiusworld` = 0.1 · `iterations` = 4 · `halfwidth` = 3 · `halfwidthworld` = 0.1 · `voxeloffset` = 1 · `accuracy` = "upwind first" · `invert` = "off" · `minmask` = 0 · `maxmask` = 1 · `trim` = all

#### `/CreateAgate/vdbsmooth2` — `vdbsmooth`
- inputs: 0 ← `vdbreshapesdf1`
- parms [defaults: consensus(n=4)]: `group` = "" · `mask` = "on" · `maskname` = "" · `operation` = mean · `worldunits` = "off" · `radius` = 1 · `worldradius` = 0.1 · `iterations` = 2 · `invert` = "off" · `minmask` = 0 · `maxmask` = 1

#### `/CreateAgate/vdbreshapesdf2` — `vdbreshapesdf`
- inputs: 0 ← `vdbsmooth2`
- parms [defaults: consensus(n=2)]: `group` = "" · `mask` = "on" · `maskname` = "" · `operation` = erode · `useworldspaceunits` = "off" · `radius` = 1 · `radiusworld` = 0.1 · `iterations` = 4 · `halfwidth` = 3 · `halfwidthworld` = 0.1 · `voxeloffset` = 1 · `accuracy` = "upwind first" · `invert` = "off" · `minmask` = 0 · `maxmask` = 1 · `trim` = all

#### `/CreateAgate/convertvdb2` — `convertvdb` [display, render]
- inputs: 0 ← `vdbreshapesdf2`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/CreateAgate/null1` — `null`
- inputs: 0 ← `convertvdb2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateAgate/CreateRGBNoise3` — `AB::CreateRGBNoise::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `null1`
- parms: `sepparm` =  · `sepparm2` = 

#### `/CreateAgate/switch1` — `switch`
- inputs: 0 ← `null1`; 1 ← `CreateRGBNoise3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RGBColorsOn")`

#### `/CreateAgate/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateAgate/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateAgate/switch2` — `switch`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/CreateAgate/normal2` — `normal`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateAgate/output0` — `output`
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

#### `/CreateAgate/remesh2` — `remesh::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hard_points` = "" · `hardenuvseams` = "off" · `uvattriv` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.1 · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "adaptive" · `targetsize` = 0.2 · `usemaxsize` = "on" · `maxsize` = 0.02 · `useminsize` = "on" · `minsize` = 0.5 · `density` = 2 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/CreateAgate/CreateRGBNoise4` — `AB::CreateRGBNoise::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `remesh2`
- comment: Referenced from CreateRGBNoise3
- parms: `freq1` = ƒ`ch("../CreateRGBNoise3/freq11")` ƒ`ch("../CreateRGBNoise3/freq12")` ƒ`ch("../CreateRGBNoise3/freq13")` · `offset1` = ƒ`ch("../CreateRGBNoise3/offset11")` ƒ`ch("../CreateRGBNoise3/offset12")` ƒ`ch("../CreateRGBNoise3/offset13")` · `amp` = ƒ`ch("../CreateRGBNoise3/amp")` · `maxoctave` = ƒ`ch("../CreateRGBNoise3/maxoctave")` · `flow` = ƒ`ch("../CreateRGBNoise3/flow")` · `flowrate` = ƒ`ch("../CreateRGBNoise3/flowrate")` · `advect` = ƒ`ch("../CreateRGBNoise3/advect")` · `sepparm` =  · `labelparm` = ƒ`chs("../CreateRGBNoise3/labelparm")` · `freq` = ƒ`ch("../CreateRGBNoise3/freq1")` ƒ`ch("../CreateRGBNoise3/freq2")` ƒ`ch("../CreateRGBNoise3/freq3")` · `offset` = ƒ`ch("../CreateRGBNoise3/offset1")` ƒ`ch("../CreateRGBNoise3/offset2")` ƒ`ch("../CreateRGBNoise3/offset3")` · `amp2` = ƒ`ch("../CreateRGBNoise3/amp2")` · `rough` = ƒ`ch("../CreateRGBNoise3/rough")` · `maxoctave2` = ƒ`ch("../CreateRGBNoise3/maxoctave2")` · `flow2` = ƒ`ch("../CreateRGBNoise3/flow2")` · `flowrate2` = ƒ`ch("../CreateRGBNoise3/flowrate2")` · `advect2` = ƒ`ch("../CreateRGBNoise3/advect2")` · `sepparm2` =  · `labelparm2` = ƒ`chs("../CreateRGBNoise3/labelparm2")` · `method` = ƒ`ch("../CreateRGBNoise3/method")` · `iterations` = ƒ`ch("../CreateRGBNoise3/iterations")` · `mode` = ƒ`ch("../CreateRGBNoise3/mode")` · `stepsize` = ƒ`ch("../CreateRGBNoise3/stepsize")` · `pinborder` = ƒ`ch("../CreateRGBNoise3/pinborder")` · `influencetype` = ƒ`ch("../CreateRGBNoise3/influencetype")`

#### `/CreateAgate/switch4` — `switch`
- inputs: 0 ← `remesh2`; 1 ← `CreateRGBNoise4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RGBColorsOn")`

#### `/CreateAgate/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateAgate/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateAgate/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/CreateAgate/normal1` — `normal`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateAgate/output1` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 1

### Network `/CreateAgate/NoiseDeform` (21 nodes, context Vop)


#### `/CreateAgate/NoiseDeform/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateAgate/NoiseDeform/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = VectorAdditionOne · `parmlabel` = "Vector Addition One" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/add2` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `input2`

#### `/CreateAgate/NoiseDeform/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise1freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise1offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise1amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise1rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/aanoise1` — `aanoise`
- inputs: 0 ← `add2`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = ƒ`ch('../freq/float3def1')` ƒ`ch('../freq/float3def2')` ƒ`ch('../freq/float3def3')` · `offset` = ƒ`ch('../offset/pointdef1')` ƒ`ch('../offset/pointdef2')` ƒ`ch('../offset/pointdef3')` · `amp` = ƒ`ch('../amp/floatdef')` · `rough` = ƒ`ch('../rough/floatdef')`

#### `/CreateAgate/NoiseDeform/input3` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = VectorAdditionTwo · `parmlabel` = "Vector Addition Two" · `parmtype` = "vector" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/add3` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `input3`

#### `/CreateAgate/NoiseDeform/freq1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise2freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/offset1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise2offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/amp1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise2amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/rough1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise2rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.094 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/aanoise2` — `aanoise`
- inputs: 0 ← `add3`; 1 ← `freq1`; 2 ← `offset1`; 3 ← `amp1`; 4 ← `rough1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = ƒ`ch('../freq1/float3def1')` ƒ`ch('../freq1/float3def2')` ƒ`ch('../freq1/float3def3')` · `offset` = ƒ`ch('../offset1/pointdef1')` ƒ`ch('../offset1/pointdef2')` ƒ`ch('../offset1/pointdef3')` · `amp` = ƒ`ch('../amp1/floatdef')` · `rough` = ƒ`ch('../rough1/floatdef')`

#### `/CreateAgate/NoiseDeform/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise2destmin · `parmlabel` = "Min Value" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = Noise2destmax · `parmlabel` = "Max Value" · `parmtype` = "float" · `floatdef` = 6 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/NoiseDeform/fit1` — `fit`
- inputs: 0 ← `aanoise2`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = ƒ`ch('../destmin/floatdef')` · `destmax` = ƒ`ch('../destmax/floatdef')`

#### `/CreateAgate/NoiseDeform/multiply1` — `multiply`
- inputs: 0 ← `aanoise1`; 1 ← `fit1`

#### `/CreateAgate/NoiseDeform/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply1`

#### `/CreateAgate/NoiseDeform/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/CreateAgate/SetPscale` (7 nodes, context Vop)


#### `/CreateAgate/SetPscale/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateAgate/SetPscale/geometryvopoutput1` — `geometryvopoutput`

#### `/CreateAgate/SetPscale/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/CreateAgate/SetPscale/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin · `parmlabel` = "Minimum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 0.1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/SetPscale/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Maximum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateAgate/SetPscale/fit1` — `fit`
- inputs: 0 ← `aanoise1`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = ƒ`ch('../destmin/floatdef')` · `destmax` = ƒ`ch('../destmax/floatdef')`

#### `/CreateAgate/SetPscale/bind1` — `bind`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/LargeRock_02` (31 nodes, context Sop)

- dots: __dot1 ← switch1 0 1; __dot2 ← null1 0 1

#### `/LargeRock_02/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/LargeRock_02/subdivide1` — `subdivide`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 5 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/LargeRock_02/remesh1` — `remesh::2.0`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hard_points` = "" · `hardenuvseams` = "off" · `uvattriv` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.1 · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "uniform" · `targetsize` = 0.01 · `usemaxsize` = "off" · `maxsize` = 0.1 · `useminsize` = "off" · `minsize` = 0.1 · `density` = 2 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/LargeRock_02/LargeNoise` — `attribvop`
- inputs: 0 ← `remesh1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../BaseNoiseFreq1")` ƒ`ch("../../BaseNoiseFreq2")` ƒ`ch("../../BaseNoiseFreq3")` ƒ`ch("../../BaseNoiseFreq4")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `NoiseMult`

#### `/LargeRock_02/transform1` — `xform`
- inputs: 0 ← `LargeNoise`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/LargeRock_02/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `flatten` = ƒ`ch("../../flatten")` · `flatten1pos` = ƒ`ch("../../flatten1pos")` · `flatten1value` = ƒ`ch("../../flatten1value")` · `flatten1interp` = ƒ`ch("../../flatten1interp")` · `flatten2pos` = ƒ`ch("../../flatten2pos")` · `flatten2value` = ƒ`ch("../../flatten2value")` · `flatten2interp` = ƒ`ch("../../flatten2interp")` · `flatten3pos` = ƒ`ch("../../flatten3pos")` · `flatten3value` = ƒ`ch("../../flatten3value")` · `flatten3interp` = ƒ`ch("../../flatten3interp")` · `flatten4pos` = ƒ`ch("../../flatten4pos")` · `flatten4value` = ƒ`ch("../../flatten4value")` · `flatten4interp` = ƒ`ch("../../flatten4interp")` · `flatten5pos` = ƒ`ch("../../flatten5pos")` · `flatten5value` = ƒ`ch("../../flatten5value")` · `flatten5interp` = ƒ`ch("../../flatten5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `clamp_point`, `flatten`

#### `/LargeRock_02/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.01 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/LargeRock_02/convertvdb1` — `convertvdb`
- inputs: 0 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/LargeRock_02/normal1` — `normal`
- inputs: 0 ← `convertvdb1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/LargeRock_02/subdivide2` — `subdivide`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/LargeRock_02/LargeStepping` — `attribvop`
- inputs: 0 ← `subdivide2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../freq1")` ƒ`ch("../../freq2")` ƒ`ch("../../freq3")` ƒ`ch("../../freq4")` · `offset` = ƒ`ch("../../offset1")` ƒ`ch("../../offset2")` ƒ`ch("../../offset3")` ƒ`ch("../../offset4")` · `input2` = ƒ`ch("../../input2")` · `ramp` = ƒ`ch("../../ramp")` · `ramp1pos` = ƒ`ch("../../ramp1pos")` · `ramp1value` = ƒ`ch("../../ramp1value")` · `ramp1interp` = ƒ`ch("../../ramp1interp")` · `ramp2pos` = ƒ`ch("../../ramp2pos")` · `ramp2value` = ƒ`ch("../../ramp2value")` · `ramp2interp` = ƒ`ch("../../ramp2interp")` · `ramp3pos` = ƒ`ch("../../ramp3pos")` · `ramp3value` = ƒ`ch("../../ramp3value")` · `ramp3interp` = ƒ`ch("../../ramp3interp")` · `ramp4pos` = ƒ`ch("../../ramp4pos")` · `ramp4value` = ƒ`ch("../../ramp4value")` · `ramp4interp` = ƒ`ch("../../ramp4interp")` · `ramp5pos` = ƒ`ch("../../ramp5pos")` · `ramp5value` = ƒ`ch("../../ramp5value")` · `ramp5interp` = ƒ`ch("../../ramp5interp")` · `ramp6pos` = ƒ`ch("../../ramp6pos")` · `ramp6value` = ƒ`ch("../../ramp6value")` · `ramp6interp` = ƒ`ch("../../ramp6interp")` · `ramp7pos` = ƒ`ch("../../ramp7pos")` · `ramp7value` = ƒ`ch("../../ramp7value")` · `ramp7interp` = ƒ`ch("../../ramp7interp")` · `ramp8pos` = ƒ`ch("../../ramp8pos")` · `ramp8value` = ƒ`ch("../../ramp8value")` · `ramp8interp` = ƒ`ch("../../ramp8interp")` · `ramp9pos` = ƒ`ch("../../ramp9pos")` · `ramp9value` = ƒ`ch("../../ramp9value")` · `ramp9interp` = ƒ`ch("../../ramp9interp")` · `ramp10pos` = ƒ`ch("../../ramp10pos")` · `ramp10value` = ƒ`ch("../../ramp10value")` · `ramp10interp` = ƒ`ch("../../ramp10interp")` · `ramp11pos` = ƒ`ch("../../ramp11pos")` · `ramp11value` = ƒ`ch("../../ramp11value")` · `ramp11interp` = ƒ`ch("../../ramp11interp")` · `ramp12pos` = ƒ`ch("../../ramp12pos")` · `ramp12value` = ƒ`ch("../../ramp12value")` · `ramp12interp` = ƒ`ch("../../ramp12interp")` · `ramp13pos` = ƒ`ch("../../ramp13pos")` · `ramp13value` = ƒ`ch("../../ramp13value")` · `ramp13interp` = ƒ`ch("../../ramp13interp")` · `destmin` = ƒ`ch("../../destmin")` · `destmax` = ƒ`ch("../../destmax")` · `rough` = ƒ`ch("../../rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `input2`, `ramp`, `destmin`, `destmax`, `rough`

#### `/LargeRock_02/normal2` — `normal`
- inputs: 0 ← `LargeStepping`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/LargeRock_02/SmallNoise` — `attribvop`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `input2` = ƒ`ch("../../input3")` · `destmin` = ƒ`ch("../../destmin2")` · `destmax` = ƒ`ch("../../destmax2")` · `freq` = ƒ`ch("../../freq51")` ƒ`ch("../../freq52")` ƒ`ch("../../freq53")` · `offset` = ƒ`ch("../../offset51")` ƒ`ch("../../offset52")` ƒ`ch("../../offset53")` · `amp` = ƒ`ch("../../amp")` · `rough` = ƒ`ch("../../rough2")` · `flow` = ƒ`ch("../../flow")` · `flowrate` = ƒ`ch("../../flowrate")` · `advect` = ƒ`ch("../../advect")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `input2`, `destmin`, `destmax`, `freq`, `offset`, `amp`, `rough`, `flow`, `flowrate`, `advect`

#### `/LargeRock_02/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/LargeRock_02/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/LargeRock_02/switch2` — `switch`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/LargeRock_02/normal4` — `normal`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/LargeRock_02/output0` — `output` [display, render]
- inputs: 0 ← `normal4`
- parms: `outputidx` = 0

#### `/LargeRock_02/vdbfrompolygons2` — `vdbfrompolygons`
- inputs: 0 ← `SmallNoise`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.005 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/LargeRock_02/convertvdb2` — `convertvdb`
- inputs: 0 ← `vdbfrompolygons2`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/LargeRock_02/null1` — `null`
- inputs: 0 ← `convertvdb2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LargeRock_02/CreateRGBNoise3` — `AB::CreateRGBNoise::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `null1`
- parms: `sepparm` =  · `sepparm2` = 

#### `/LargeRock_02/switch1` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `CreateRGBNoise3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RGBColorsOn")`

#### `/LargeRock_02/remesh2` — `remesh::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hard_points` = "" · `hardenuvseams` = "off" · `uvattriv` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.1 · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "adaptive" · `targetsize` = 0.2 · `usemaxsize` = "on" · `maxsize` = ƒ`ch("../../maxsize")` · `useminsize` = "on" · `minsize` = ƒ`ch("../../minsize")` · `density` = ƒ`ch("../../density")` · `gradation` = ƒ`ch("../../gradation")` · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/LargeRock_02/CreateRGBNoise4` — `AB::CreateRGBNoise::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `remesh2`
- comment: Referenced from CreateRGBNoise3
- parms: `freq1` = ƒ`ch("../CreateRGBNoise3/freq11")` ƒ`ch("../CreateRGBNoise3/freq12")` ƒ`ch("../CreateRGBNoise3/freq13")` · `offset1` = ƒ`ch("../CreateRGBNoise3/offset11")` ƒ`ch("../CreateRGBNoise3/offset12")` ƒ`ch("../CreateRGBNoise3/offset13")` · `amp` = ƒ`ch("../CreateRGBNoise3/amp")` · `maxoctave` = ƒ`ch("../CreateRGBNoise3/maxoctave")` · `flow` = ƒ`ch("../CreateRGBNoise3/flow")` · `flowrate` = ƒ`ch("../CreateRGBNoise3/flowrate")` · `advect` = ƒ`ch("../CreateRGBNoise3/advect")` · `sepparm` =  · `labelparm` = ƒ`chs("../CreateRGBNoise3/labelparm")` · `freq` = ƒ`ch("../CreateRGBNoise3/freq1")` ƒ`ch("../CreateRGBNoise3/freq2")` ƒ`ch("../CreateRGBNoise3/freq3")` · `offset` = ƒ`ch("../CreateRGBNoise3/offset1")` ƒ`ch("../CreateRGBNoise3/offset2")` ƒ`ch("../CreateRGBNoise3/offset3")` · `amp2` = ƒ`ch("../CreateRGBNoise3/amp2")` · `rough` = ƒ`ch("../CreateRGBNoise3/rough")` · `maxoctave2` = ƒ`ch("../CreateRGBNoise3/maxoctave2")` · `flow2` = ƒ`ch("../CreateRGBNoise3/flow2")` · `flowrate2` = ƒ`ch("../CreateRGBNoise3/flowrate2")` · `advect2` = ƒ`ch("../CreateRGBNoise3/advect2")` · `sepparm2` =  · `labelparm2` = ƒ`chs("../CreateRGBNoise3/labelparm2")` · `method` = ƒ`ch("../CreateRGBNoise3/method")` · `iterations` = ƒ`ch("../CreateRGBNoise3/iterations")` · `mode` = ƒ`ch("../CreateRGBNoise3/mode")` · `stepsize` = ƒ`ch("../CreateRGBNoise3/stepsize")` · `pinborder` = ƒ`ch("../CreateRGBNoise3/pinborder")` · `influencetype` = ƒ`ch("../CreateRGBNoise3/influencetype")`

#### `/LargeRock_02/switch4` — `switch`
- inputs: 0 ← `remesh2`; 1 ← `CreateRGBNoise4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RGBColorsOn")`

#### `/LargeRock_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/LargeRock_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/LargeRock_02/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/LargeRock_02/normal3` — `normal`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/LargeRock_02/output1` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 1

### Network `/LargeRock_02/LargeNoise` (9 nodes, context Vop)


#### `/LargeRock_02/LargeNoise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/LargeRock_02/LargeNoise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 1 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeNoise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeNoise/unifiednoise1` — `unifiednoise::3.0`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `freq`; 3 ← `offset`
- parms: `signature` = default · `basis` = worleyFA · `fractal` = mfT

#### `/LargeRock_02/LargeNoise/efit1` — `efit::2.0`
- inputs: 0 ← `unifiednoise1`
- parms [defaults: consensus(n=4)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `srcmin_v2` = 0 0 · `srcmax_v2` = 1 1 · `destmin_v2` = 0 0 · `destmax_v2` = 1 1 · `srcmin_v` = 0 0 0 · `srcmax_v` = 1 1 1 · `destmin_v` = 0 0 0 · `destmax_v` = 1 1 1 · `srcmin_p` = 0 0 0 · `srcmax_p` = 1 1 1 · `destmin_p` = 0 0 0 · `destmax_p` = 1 1 1 · `srcmin_n` = 0 0 0 · `srcmax_n` = 1 1 1 · `destmin_n` = 0 0 0 · `destmax_n` = 1 1 1 · `srcmin_c` = 0 0 0 · `srcmax_c` = 1 1 1 · `destmin_c` = 0 0 0 · `destmax_c` = 1 1 1 · `srcmin_v4` = 0 0 0 0 · `srcmax_v4` = 1 1 1 1 · `destmin_v4` = 0 0 0 0 · `destmax_v4` = 1 1 1 1 · `srcmin_uf` = 0 · `srcmax_uf` = 1 · `destmin_uf` = 0 · `destmax_uf` = 1 · `srcmin_uv` = 0 0 0 · `srcmax_uv` = 1 1 1 · `destmin_uv` = 0 0 0 · `destmax_uv` = 1 1 1 · `srcmin_up` = 0 0 0 · `srcmax_up` = 1 1 1 · `destmin_up` = 0 0 0 · `destmax_up` = 1 1 1 · `srcmin_un` = 0 0 0 · `srcmax_un` = 1 1 1 · `destmin_un` = 0 0 0 · `destmax_un` = 1 1 1 · `srcmin_uc` = 0 0 0 · `srcmax_uc` = 1 1 1 · `destmin_uc` = 0 0 0 · `destmax_uc` = 1 1 1

#### `/LargeRock_02/LargeNoise/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = NoiseMult · `parmlabel` = "Noise Mult" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeNoise/multiply1` — `multiply`
- inputs: 0 ← `efit1`; 1 ← `input2`

#### `/LargeRock_02/LargeNoise/displacenml1` — `displacenml`
- inputs: 2 ← `multiply1`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/LargeRock_02/LargeNoise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`

### Network `/LargeRock_02/LargeStepping` (13 nodes, context Vop)


#### `/LargeRock_02/LargeStepping/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/LargeRock_02/LargeStepping/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 1 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeStepping/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeStepping/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ fractal == none }" · `tags` = ""

#### `/LargeRock_02/LargeStepping/unifiednoise1` — `unifiednoise::3.0`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `freq`; 3 ← `offset`; 16 ← `rough`
- parms: `signature` = default · `basis` = worleyFA · `fractal` = fBm

#### `/LargeRock_02/LargeStepping/ramp1` — `rampparm`
- inputs: 0 ← `unifiednoise1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Stepping · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/LargeRock_02/LargeStepping/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin · `parmlabel` = "Minimum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeStepping/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Maximum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeStepping/efit1` — `efit::2.0`
- inputs: 0 ← `ramp1`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=4)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `srcmin_v2` = 0 0 · `srcmax_v2` = 1 1 · `destmin_v2` = 0 0 · `destmax_v2` = 1 1 · `srcmin_v` = 0 0 0 · `srcmax_v` = 1 1 1 · `destmin_v` = 0 0 0 · `destmax_v` = 1 1 1 · `srcmin_p` = 0 0 0 · `srcmax_p` = 1 1 1 · `destmin_p` = 0 0 0 · `destmax_p` = 1 1 1 · `srcmin_n` = 0 0 0 · `srcmax_n` = 1 1 1 · `destmin_n` = 0 0 0 · `destmax_n` = 1 1 1 · `srcmin_c` = 0 0 0 · `srcmax_c` = 1 1 1 · `destmin_c` = 0 0 0 · `destmax_c` = 1 1 1 · `srcmin_v4` = 0 0 0 0 · `srcmax_v4` = 1 1 1 1 · `destmin_v4` = 0 0 0 0 · `destmax_v4` = 1 1 1 1 · `srcmin_uf` = 0 · `srcmax_uf` = 1 · `destmin_uf` = 0 · `destmax_uf` = 1 · `srcmin_uv` = 0 0 0 · `srcmax_uv` = 1 1 1 · `destmin_uv` = 0 0 0 · `destmax_uv` = 1 1 1 · `srcmin_up` = 0 0 0 · `srcmax_up` = 1 1 1 · `destmin_up` = 0 0 0 · `destmax_up` = 1 1 1 · `srcmin_un` = 0 0 0 · `srcmax_un` = 1 1 1 · `destmin_un` = 0 0 0 · `destmax_un` = 1 1 1 · `srcmin_uc` = 0 0 0 · `srcmax_uc` = 1 1 1 · `destmin_uc` = 0 0 0 · `destmax_uc` = 1 1 1

#### `/LargeRock_02/LargeStepping/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/LargeStepping/multiply1` — `multiply`
- inputs: 0 ← `efit1`; 1 ← `input2`

#### `/LargeRock_02/LargeStepping/displacenml1` — `displacenml`
- inputs: 2 ← `multiply1`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/LargeRock_02/LargeStepping/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`

### Network `/LargeRock_02/SmallNoise` (17 nodes, context Vop)


#### `/LargeRock_02/SmallNoise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/LargeRock_02/SmallNoise/normalize1` — `normalize`
- inputs: 0 ← `geometryvopglobal1` (out 8)

#### `/LargeRock_02/SmallNoise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 4.1 4.1 4.1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = default · `freq_ff` = 1 · `freq` = ƒ`ch('../freq/float3def1')` ƒ`ch('../freq/float3def2')` ƒ`ch('../freq/float3def3')` · `freq_fp` = 1 1 1 1 · `offset` = ƒ`ch('../offset/pointdef1')` ƒ`ch('../offset/pointdef2')` ƒ`ch('../offset/pointdef3')` · `amp` = ƒ`ch('../amp/floatdef')` · `rough` = ƒ`ch('../rough/floatdef')` · `flow` = ƒ`ch('../flow/floatdef')` · `flowrate` = ƒ`ch('../flowrate/floatdef')` · `advect` = ƒ`ch('../advect/floatdef')`

#### `/LargeRock_02/SmallNoise/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin · `parmlabel` = "Minimum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Maximum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/fit1` — `fit`
- inputs: 0 ← `aaflownoise1`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/LargeRock_02/SmallNoise/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/LargeRock_02/SmallNoise/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `input2`

#### `/LargeRock_02/SmallNoise/displacenml1` — `displacenml`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `normalize1`; 2 ← `multiply1`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/LargeRock_02/SmallNoise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`; 4 ← `displacenml1` (out 1)

## Code (wrangles, Python, multi-line strings) in full

### `/CreateAgate/attribwrangle1` · `snippet` (attribwrangle)
```c
vector box = relpointbbox(0, @P);
float bottom = chf("clamp_point");
@P.y = lerp(@P.y, bottom, chramp("flatten", box.y));
```

### `/LargeRock_02/attribwrangle1` · `snippet` (attribwrangle)
```c
vector box = relpointbbox(0, @P);
float bottom = chf("clamp_point");
@P.y = lerp(@P.y, bottom, chramp("flatten", box.y));
```
