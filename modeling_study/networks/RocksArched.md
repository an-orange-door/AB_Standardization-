# RocksArched 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.RocksArched.2.0.hda`
- extracted: `C:/abtmp/mx/RocksArched_2.0/AB_8_8Sop_1RocksArched_8_82.0`
- operator: `AB::RocksArched::2.0` label "AB Rocks Arched"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 101
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `WorkMode` "Work Mode" ordinal · default `1` · menu: 0 `0` Arch Curve, 1 `1` High Res, 2 `2` LOD 0, 3 `3` Final Output
- `NoiseMult` "Noise Mult" ramp_flt · default `2` · range `1! 10`
- `freq` "Frequency" float size 3 · default `1 1 1` · range `0 10`
- `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
- `rough` "Roughness" float · default `0.5` · range `0 1`
- `InstanceScaleRange` "Instanced Scale Range" vector2 size 2 · default `1 5` · range `-1 1`
- `sepparm` "Separator" separator · default ``
- `MasterNoiseOptions` "Master Noise Option" label · default ``
- `freq4` "Worley Frequency" float size 3 · default `0.8 0.8 0.8` · range `0 10`
- `offset4` "Worley Offset" float size 3 · default `0 0 0` · range `0 10`
- `input2` "Worley Noise Mult" float · default `0.4` · range `0 1`
- `oct` "Max Octaves" float · default `8` · range `0 16`
- `freq5` "FBM Frequency" float size 4 · default `4 4 1 1` · range `0 10`
- `offset5` "FBM Offset" float size 4 · default `0 0 0 0` · range `0 10`
- `MasterOutputName` "Master Output Name" string · default `Rock_Arch`
- `execute` "Save to Disk" button · default `0`

## Node type census

`parameter` 15, `object_merge` 15, `groupcreate` 10, `rop_fbx` 6, `polyreduce::2.0` 5, `xform` 4, `add` 3, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `floattovec` 2, `vdbfrompolygons` 2, `convertvdb` 2, `null` 2, `output` 2, `aanoise` 1, `vectofloat` 1, `uvcoords::2.0` 1, `rampparm` 1, `attribrandomize` 1, `unifiednoise::3.0` 1, `worleynoise` 1, `multiply` 1, `circle` 1, `texture` 1, `convert` 1, `sphere` 1, `copytopoints::2.0` 1, `normal` 1, `uvunwrap` 1, `uvlayout::3.0` 1, `attribdelete` 1, `attribcopy` 1, `file` 1, `switch` 1, `subnet` 1, `material` 1, `merge` 1, `attribblur` 1, `fuse::2.0` 1, `attribwrangle` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (61 nodes, context Sop)


#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 45 · `arc` = "openarc" · `angle` = 0 180

#### `/uvtexture1` — `texture`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ArchedSplineNoise` — `attribvop` [display, render]
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `NoiseMult` = ƒ`ch("../NoiseMult")` · `NoiseMult1pos` = ƒ`ch("../NoiseMult1pos")` · `NoiseMult1value` = ƒ`ch("../NoiseMult1value")` · `NoiseMult1interp` = ƒ`ch("../NoiseMult1interp")` · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `rough` = ƒ`ch("../rough")` · `NoiseMult2pos` = ƒ`ch("../NoiseMult2pos")` · `NoiseMult2value` = ƒ`ch("../NoiseMult2value")` · `NoiseMult2interp` = ƒ`ch("../NoiseMult2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `NoiseMult`, `freq`, `offset`, `rough`, `noisetype`, `maxoctave`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `ArchedSplineNoise`
- parms: `name` = pscale · `min` = ƒ`ch("../InstanceScaleRangex")` 0 0 0 · `max` = ƒ`ch("../InstanceScaleRangey")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 7769 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = 0.04 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ARCH_CURVE_OUT` — `null`
- inputs: 0 ← `attribrandomize1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `ARCH_CURVE_OUT`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.005 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/convertvdb1` — `convertvdb`
- inputs: 0 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/BaseNoisePass` — `attribvop`
- inputs: 0 ← `convertvdb1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../freq41")` ƒ`ch("../freq42")` ƒ`ch("../freq43")` · `offset` = ƒ`ch("../offset41")` ƒ`ch("../offset42")` ƒ`ch("../offset43")` · `input2` = ƒ`ch("../input2")` · `oct` = ƒ`ch("../oct")` · `freq2` = ƒ`ch("../freq51")` ƒ`ch("../freq52")` ƒ`ch("../freq53")` ƒ`ch("../freq54")` · `offset2` = ƒ`ch("../offset51")` ƒ`ch("../offset52")` ƒ`ch("../offset53")` ƒ`ch("../offset54")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `input2`, `oct`, `freq2`, `offset2`, `period`, `fscale`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/vdbfrompolygons2` — `vdbfrompolygons`
- inputs: 0 ← `BaseNoisePass`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.005 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/convertvdb2` — `convertvdb`
- inputs: 0 ← `vdbfrompolygons2`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/transform1` — `xform`
- inputs: 0 ← `convertvdb2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.4577680975198746 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `flatten1pos` = 0 · `flatten1value` = 0.7260273694992065 · `flatten1interp` = "linear" · `flatten2pos` = 0.4838709533214569 · `flatten2value` = 0 · `flatten2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `clamp_point`, `flatten`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/transform3` — `xform`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1

#### `/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 10

#### `/attribblur1` — `attribblur`
- inputs: 0 ← `transform4`
- parms: `method` = "uniform" · `iterations` = 10 · `influencetype` = "connectivity"

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `attribblur1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/normal1` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HR_OUT

#### `/polyreduce1` — `polyreduce::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_count" · `percentage` = 100 · `finalcount` = 20000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyreduce1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `ptdel` = P · `primdel` = name · `dtldel` = *

#### `/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HR_OUT

#### `/_HR` — `rop_fbx`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx

#### `/in_lod0` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LOD0

#### `/_LOD0` — `rop_fbx`
- inputs: 0 ← `in_lod0`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../_HR/execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx

#### `/HR_OUT` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `attribdelete1`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/LOD0` — `groupcreate`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polyreduce2` — `polyreduce::2.0`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 50 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `outputgeo` = 0 · `originalpoints` = "on" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/LOD1` — `groupcreate`
- inputs: 0 ← `polyreduce2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polyreduce3` — `polyreduce::2.0`
- inputs: 0 ← `polyreduce2`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 50 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `outputgeo` = 0 · `originalpoints` = "on" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/LOD2` — `groupcreate`
- inputs: 0 ← `polyreduce3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polyreduce4` — `polyreduce::2.0`
- inputs: 0 ← `polyreduce3`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 50 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `outputgeo` = 0 · `originalpoints` = "on" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/LOD3` — `groupcreate`
- inputs: 0 ← `polyreduce4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/lod0` — `groupcreate`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/lod1` — `groupcreate`
- inputs: 0 ← `polyreduce2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/lod2` — `groupcreate`
- inputs: 0 ← `polyreduce3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/lod3` — `groupcreate`
- inputs: 0 ← `polyreduce4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polyreduce5` — `polyreduce::2.0`
- inputs: 0 ← `polyreduce4`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 50 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `outputgeo` = 0 · `originalpoints` = "on" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/LOD4` — `groupcreate`
- inputs: 0 ← `polyreduce5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/lod4` — `groupcreate`
- inputs: 0 ← `polyreduce5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ARCH_CURVE_OUT

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HR_OUT

#### `/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LOD0

#### `/subnet1` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge10`; 1 ← `object_merge8`; 2 ← `object_merge9`; 3 ← `subnet1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../WorkMode")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/in_lod2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LOD2

#### `/in_lod3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LOD3

#### `/in_lod4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LOD4

#### `/in_lod1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LOD1

#### `/_LOD1` — `rop_fbx`
- inputs: 0 ← `in_lod1`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../_HR/execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx

#### `/_LOD2` — `rop_fbx`
- inputs: 0 ← `in_lod2`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../_HR/execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx

#### `/_LOD3` — `rop_fbx`
- inputs: 0 ← `in_lod3`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../_HR/execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx

#### `/_LOD4` — `rop_fbx`
- inputs: 0 ← `in_lod4`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../_HR/execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx

#### `/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = `chs("../MasterOutputName")` · `index` = ƒ`$FF-ch("f1")`

### Network `/ArchedSplineNoise` (13 nodes, context Vop)


#### `/ArchedSplineNoise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/ArchedSplineNoise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/ArchedSplineNoise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/ArchedSplineNoise/uvcoords1` — `uvcoords::2.0`

#### `/ArchedSplineNoise/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = NoiseMult · `parmlabel` = "Noise Mult" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/ArchedSplineNoise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/ArchedSplineNoise/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/ArchedSplineNoise/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/ArchedSplineNoise/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `ramp1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/ArchedSplineNoise/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/ArchedSplineNoise/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat1` (out 1)

#### `/ArchedSplineNoise/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/ArchedSplineNoise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/BaseNoisePass` (18 nodes, context Vop)


#### `/BaseNoisePass/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/BaseNoisePass/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0.8 0.8 0.8 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/BaseNoisePass/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/BaseNoisePass/worleynoise1` — `worleynoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`
- parms: `signature` = v · `four` = 1 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 0.8 0.8 0.8 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

#### `/BaseNoisePass/floattovec1` — `floattovec`
- inputs: 0 ← `worleynoise1`; 1 ← `worleynoise1` (out 1); 2 ← `worleynoise1` (out 2)

#### `/BaseNoisePass/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Input Number 2" · `parmtype` = "float" · `floatdef` = 0.4 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/BaseNoisePass/multiply1` — `multiply`
- inputs: 0 ← `floattovec1`; 1 ← `input2`

#### `/BaseNoisePass/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply1`

#### `/BaseNoisePass/freq2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq2 · `parmlabel` = Frequency · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 4 4 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/BaseNoisePass/offset2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset2 · `parmlabel` = Offset · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/BaseNoisePass/period` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = period · `parmlabel` = Period · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 1 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `disablewhen` = "{ periodic == 0 }" · `tags` = ""

#### `/BaseNoisePass/oct` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = oct · `parmlabel` = "Max Octaves" · `parmtype` = "float" · `floatdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 16 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ fractal == none } { fractal == none }" · `tags` = ""

#### `/BaseNoisePass/lac` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = subnet · `parmname` = lac · `parmlabel` = Lacunarity · `parmtype` = "float" · `floatdef` = 2.01234 · `float3def` = 0 0 0 · `rangeflt` = 0 4 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ fractal == none }" · `tags` = ""

#### `/BaseNoisePass/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = subnet · `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.3 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ fractal == none }" · `tags` = ""

#### `/BaseNoisePass/fscale` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = fscale · `parmlabel` = "Filter Scale" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 2 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/BaseNoisePass/unifiednoise1` — `unifiednoise::3.0`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `freq2`; 3 ← `offset2`; 4 ← `period`; 6 ← `oct`; 7 ← `lac`; 16 ← `rough`; 29 ← `fscale`
- parms: `signature` = v3 · `freq` = 4 4 1 1 · `fractal` = mfT · `rough` = 0.3 · `dolwarp` = "on" · `accuml` = "on" · `disp` = 0.3 · `cc_dorng` = "on" · `cc_amp` = 0.1 0.1 0.1

#### `/BaseNoisePass/add2` — `add`
- inputs: 0 ← `add1`; 1 ← `unifiednoise1`

#### `/BaseNoisePass/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add2`

### Network `/subnet1` (8 nodes, context Sop)


#### `/subnet1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LOD0

#### `/subnet1/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LOD1

#### `/subnet1/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LOD2

#### `/subnet1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LOD3

#### `/subnet1/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../LOD4

#### `/subnet1/merge1` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`; 3 ← `object_merge5`; 4 ← `object_merge6`

#### `/subnet1/material1` — `material` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = /mat/DS_RockArch_01

#### `/subnet1/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
vector box = relpointbbox(0, @P);
float bottom = chf("clamp_point");
@P.y = lerp(@P.y, bottom, chramp("flatten", box.y));
```
