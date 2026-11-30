# CrystalGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.CrystalGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/CrystalGenerator_1.0/AB_8_8Sop_1CrystalGenerator_8_81.0`
- operator: `AB::CrystalGenerator::1.0` label "AB Crystal Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 188
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `NumofCrystals` "Number of Crystals" integer · default `10` · range `1 100`
- `sepparm2` "Separator" separator · default ``
- `freq` "Frequency" float size 3 · default `1.7 1.7 1.7` · range `0 10`
- `offset` "Offset" float size 3 · default `1.4 0 0` · range `0 10`
- `amp` "Amplitude" float · default `1` · range `-1 1`
- `rough` "Roughness" float · default `0.715` · range `0 1`
- `maxoctave` "Max Octaves" integer · default `8` · range `1 32`
- `flow` "Flow" float · default `0` · range `0 1`
- `flowrate` "Flow Rate" float · default `1` · range `0 1`
- `advect` "Self-Advection" float · default `0` · range `0 1`
- `copy_attr` "Copy Attributes" label · default ``
- `scale_min` "Scale Min " vector4 size 4 · default `-0.6 -0.6 -0.6 0.3` · range `-1 1`
- `scale_max` "Scale Max" vector4 size 4 · default `4.32 4.32 4.32 2.32` · range `-1 1`
- `sepparm` "Separator" separator · default ``
- `color_ramp` "Color Ramp" ramp_rgb · default `2` · range `1! 10`
- `filePath` "File Path" file · default `$HIP/Crystal_001.glb` · scripted menureplace: `opmenu -l -a rop_gltf1 file`

## Node type census

`edit` 9, `xform` 8, `normal` 6, `divide` 6, `attribrandomize` 6, `attribcreate::2.0` 6, `attribvop` 5, `geometryvopglobal::2.0` 5, `geometryvopoutput` 5, `importpoint` 5, `multiply` 5, `attribdelete` 5, `null` 5, `polybevel::3.0` 5, `parameter` 5, `switch` 4, `scatter::2.0` 4, `polyextrude::2.0` 4, `polysplit::2.0` 4, `block_begin` 4, `delete` 4, `vectofloat` 3, `rampparm` 3, `uvunwrap` 3, `texture` 3, `aanoise` 3, `boolean::2.0` 3, `groupcreate` 3, `uvlayout::3.0` 3, `fuse::2.0` 3, `copytopoints::2.0` 3, `block_end` 3, `object_merge` 2, `groupdelete` 2, `attribwrangle` 2, `sphere` 2, `attribcopy` 2, `attribpromote` 2, `polywire` 2, `vdbfrompolygons` 2, `efit::2.0` 2, `fit` 1, `convertline` 1, `add` 1, `copytopoints` 1, `fuse` 1, `output` 1, `subnet` 1, `tube` 1, `uvproject` 1, `mountain::2.0` 1, `labs::calculate_occlusion::2.0` 1, `platonic` 1, `voronoifracture::2.0` 1, `xformbyattrib` 1, `explodedview::2.0` 1, `sort` 1, `grouprange` 1, `volumevop` 1, `volumevopglobal` 1, `volumevopoutput` 1, `convertvdb` 1, `vdbsmooth` 1, `reverse` 1, `remesh::2.0` 1, `labs::measure_curvature::3.0` 1, `uvcoords::2.0` 1

## Nested HDA types used

- `labs::calculate_occlusion::2.0` ×1
- `labs::measure_curvature::3.0` ×1

## Networks

### Network `/ (asset root)` (126 nodes, context Sop)

- dots: __dot1 ← attribdelete1 0 1; __dot2 ← polybevel3 0 1
- network boxes: `__netbox1`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_TO_BOOL

#### `/INPUT_OUT` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/divide1` — `divide`
- inputs: 0 ← `INPUT_OUT`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "on" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `INPUT_OUT`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CHIP_VIS` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/boolean2` — `boolean::2.0`
- inputs: 0 ← `switch2`; 1 ← `CHIP_VIS`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `uniqueseams` = "on" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/switch3` — `switch`
- inputs: 0 ← `switch2`; 1 ← `boolean2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/edgeConn` — `groupcreate`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 6 · `domaxedgeangle` = "on" · `maxedgeangle` = 205

#### `/normal2` — `normal`
- inputs: 0 ← `edgeConn`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `method` = 2 · `origifzero` = "off"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `separatoredges` = edgeConn · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `ptdel` = "modified_pt pscale valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = varmap

#### `/uvtexture1` — `texture`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop_create_color` — `attribvop`
- inputs: 0 ← `(__dot1)`; 1 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../color_ramp")` · `ramp1pos` = ƒ`ch("../color_ramp1pos")` · `ramp1c` = ƒ`ch("../color_ramp1cr")` ƒ`ch("../color_ramp1cg")` ƒ`ch("../color_ramp1cb")` · `ramp1interp` = ƒ`ch("../color_ramp1interp")` · `ramp2pos` = ƒ`ch("../color_ramp2pos")` · `ramp2c` = ƒ`ch("../color_ramp2cr")` ƒ`ch("../color_ramp2cg")` ƒ`ch("../color_ramp2cb")` · `ramp2interp` = ƒ`ch("../color_ramp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribvop_create_color`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `primdel` = name

#### `/transform4` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/switch4` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `transform4`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/FINAL_OUT` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/null1` — `null`
- inputs: 0 ← `INPUT_OUT`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/convertline1` — `convertline`
- inputs: 0 ← `null1`
- parms: `sepparm2` =  · `keeporder` = "off" · `sepparm` = 

#### `/scatter1` — `scatter::2.0`
- inputs: 0 ← `convertline1`
- parms [defaults: consensus(n=36)]: `npts` = 109 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/fuse3` — `fuse`
- inputs: 0 ← `scatter1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off" · `keepunusedpoints` = "on"

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse3`
- parms: `snippet` = "@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/attribrandomize3` — `attribrandomize`
- inputs: 0 ← `attribwrangle1`
- parms: `name` = N · `min` = -1 -1 -1 -1 · `valuetype` = "float" · `values` = 4 · `seed` = 5536 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `attribrandomize3`
- parms: `name` = pscale · `min` = 0.1 0.1 0.1 0.1 · `max` = 3 3 3 2 · `valuetype` = "float" · `values` = 4 · `seed` = 5174 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/sphere1` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 1 1 · `t` = 0 -0.0028986132238060236 0.061815145425498486 · `scale` = 0.01 · `orient` = "y" · `freq` = 3 · `rows` = 10 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/normal7` — `normal`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `method` = 2 · `origifzero` = "off"

#### `/copytopoints1` — `copytopoints`
- inputs: 0 ← `normal7`; 1 ← `attribrandomize1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/platonic1` — `platonic`
- parms: `type` = 4

#### `/transform5` — `xform`
- inputs: 0 ← `platonic1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 3 1 1.4 · `scale` = 1 · `addattrib` = "on"

#### `/vdbfrompolygons2` — `vdbfrompolygons`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.1 · `group` = "" · `builddistance` = "off" · `distancename` = surface · `buildfog` = "on" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/scatter3` — `scatter::2.0`
- inputs: 0 ← `vdbfrompolygons2`
- parms [defaults: consensus(n=36)]: `npts` = 10 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `transform5`; 1 ← `scatter3`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `voronoifracture1`

#### `/explodedview1` — `explodedview::2.0`
- inputs: 0 ← `transformbyattrib1`
- parms: `centroidmethod` = "bbox" · `sepparm` =  · `scale` = 1.571

#### `/sort1` — `sort`
- inputs: 0 ← `explodedview1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/BevPts1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 5

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `BevPts1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/transform6` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = name · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/delete1` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=piece`point("../foreach_begin2", 0, "GeoSwitch", 0)" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/transform7` — `xform`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=385)]: `group` = BevPts1 · `grouptype` = "points" · `offset` = 0.158 · `filletshape` = "round" · `divisions` = 1

#### `/group2` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polywire2` — `polywire`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=68)]: `radius` = 0.001 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/normal6` — `normal`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/attribvop5` — `attribvop`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_strictvariables`

#### `/scatter4` — `scatter::2.0`
- inputs: 0 ← `attribvop5`
- parms [defaults: consensus(n=36)]: `npts` = 10 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `scatter4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = GeoSwitch · `class1` = "point" · `type1` = "int" · `value1v` = ƒ`int(rand($PT) * 100)` 0 0 0 · `string1` = ""

#### `/attribrandomize5` — `attribrandomize`
- inputs: 0 ← `attribcreate1`
- parms: `name` = pscale · `dimensions` = 1 · `min` = 0.01 0 0 0 · `max` = 0.3 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 4200 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `delete1`; 1 ← `attribrandomize5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/boolean3` — `boolean::2.0`
- inputs: 0 ← `(__dot2)`; 1 ← `copytopoints3`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/attribdelete7` — `attribdelete`
- inputs: 0 ← `boolean3`

#### `/ToDivide` — `null`
- inputs: 0 ← `attribdelete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/divide6` — `divide`
- inputs: 0 ← `ToDivide`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = ƒ`bbox("../ToDivide", D_YSIZE)*0.1` ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/divide7` — `divide`
- inputs: 0 ← `divide6`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/normal8` — `normal`
- inputs: 0 ← `divide7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/fuse5` — `fuse::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "chamfer" · `divisions` = 1

#### `/vdbfrompolygons3` — `vdbfrompolygons`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.01 · `group` = "" · `builddistance` = "off" · `distancename` = surface · `buildfog` = "on" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `preserveholes` = "off" · `numattrib` = 0

#### `/volumevop1` — `volumevop`
- inputs: 0 ← `vdbfrompolygons3`
- parms [defaults: consensus(n=2)]: `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vexsnippet` = "" · `vex_exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `prunevdbblocks` = "on" · `vex_geometrygenerator` = "off" · `vdb_signedflood` = "on" · `autobind` = "on" · `bindeach` = "off" · `bindings` = 0 · `vex_precision` = auto · `input2` = 100 · `freq` = 4 4 4
- spare parms: `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vexsnippet`, `vex_exportlist`, `vex_strict`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `prunevdbblocks`, `vex_geometrygenerator`, `vdb_signedflood`, `autobind`, `bindeach`, `bindings`, `bindprimname#`, `bindprim#`, `bindname#`, `vex_precision`, `P`, `ix`, `iy`, `iz`, `resx`, `resy`, `resz`, `dPdx`, `dPdy`, `dPdz`, `center`, `Time`, `Timeinc`, `Frame`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `density`, `input2`, `freq`, `offset`, `amp`, `rough`, `vex_strictvariables`

#### `/vdbsmooth1` — `vdbsmooth` [bypass]
- inputs: 0 ← `volumevop1`
- parms [defaults: consensus(n=4)]: `group` = "" · `mask` = "on" · `maskname` = "" · `operation` = mean · `worldunits` = "off" · `radius` = 1 · `worldradius` = 0.1 · `iterations` = 4 · `invert` = "off" · `minmask` = 0 · `maxmask` = 1

#### `/convertvdb2` — `convertvdb`
- inputs: 0 ← `vdbsmooth1`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 2 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/reverse1` — `reverse`
- inputs: 0 ← `convertvdb2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/remesh1` — `remesh::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hard_points` = "" · `uvseams` = "ignore" · `uvattrib` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.1 · `boundarydeviation` = 0 · `enablebnddevattrib` = "noscaling" · `bnddevattrib` = mask · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "adaptive" · `targetsize` = 0.2 · `usemaxsize` = "on" · `maxsize` = 0.4 · `useminsize` = "on" · `minsize` = 0.005 · `density` = 2 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

#### `/normal9` — `normal`
- inputs: 0 ← `remesh1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `normal9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/uvtexture3` — `texture`
- inputs: 0 ← `normal9`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop6` — `attribvop`
- inputs: 0 ← `uvunwrap5`; 1 ← `uvtexture3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 0.5 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 0.3212903141975403 · `ramp2c` = 0.699999988079071 0.3499999940395355 0 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 1 0 0.5 · `ramp3interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `vex_strictvariables`

#### `/switch1` — `switch`
- inputs: 0 ← `normal8`; 1 ← `attribvop6`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/attribdelete8` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `ptdel` = "GeoSwitch uv" · `primdel` = name

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `groupdelete2`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = crystal`@id

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = name · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/delete4` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = @name=crystal2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/attribcopy2` — `attribcopy`
- inputs: 0 ← `uvlayout4`; 1 ← `uvlayout4`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/uvtexture4` — `texture`
- inputs: 0 ← `attribcopy2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/attribdelete9` — `attribdelete`
- inputs: 0 ← `uvtexture4`
- parms: `ptdel` = id · `dtldel` = "coverage numnonpacked"

#### `/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_nanite_enabled · `class1` = "point" · `type1` = "int" · `value1v` = 1 0 0 0 · `string1` = ""

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_nanite_position_precision · `class1` = "point" · `type1` = "int" · `value1v` = 1 0 0 0 · `string1` = ""

#### `/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_nanite_percent_triangles · `class1` = "point" · `type1` = "float" · `value1v` = 0.5 0 0 0 · `string1` = ""

#### `/attribpromote3` — `attribpromote`
- inputs: 0 ← `attribcreate6`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/transform10` — `xform`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/output0` — `output` [display, render]
- inputs: 0 ← `transform10`
- parms: `outputidx` = 0

#### `/subnet11` — `subnet`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `subnet11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.03 · `limit` = "never" · `filletshape` = "round" · `divisions` = 3 · `ptfilletgroup` = pointfilletgroup · `edgeprims` = edgefilletgroup

#### `/divide5` — `divide`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `usemaxsides` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 1 1 1 · `offset` = 0 -3.4 0 · `removesh` = "off"

#### `/divide2` — `divide`
- inputs: 0 ← `divide5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `planar` = "off" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/sphere2` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 2 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/mountain1` — `mountain::2.0`
- inputs: 0 ← `sphere2`
- parms: `height` = 2.62 · `elementscale` = 0.3 0.3 0.3 · `oct` = 7 · `rough` = 0.039

#### `/polywire1` — `polywire`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=68)]: `radius` = 0.01 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/scatter2` — `scatter::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=36)]: `npts` = 20 · `usedensityattrib` = "off" · `seed` = 1 · `relaxiterations` = 71 · `scaleradiiby` = 2 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/attribrandomize4` — `attribrandomize`
- inputs: 0 ← `scatter2`
- parms: `name` = pscale · `min` = 0.1 0 0 0 · `max` = 0.23 0.1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 8276 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/attribrandomize2` — `attribrandomize`
- inputs: 0 ← `attribrandomize4`
- parms: `name` = N · `distribution` = normal · `valuetype` = "float" · `values` = 4 · `seed` = 8276 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `mountain1`; 1 ← `attribrandomize2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/boolean1` — `boolean::2.0`
- inputs: 0 ← `divide2`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/uvproject1` — `uvproject`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv2 · `group` = "" · `grouptype` = "points" · `projtype` = "texture" · `torrad` = 0.2 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = -0.22309225797653198 -0.8491727113723755 -0.11226660013198853 · `r` = 0 0 0 · `s` = 2.620582103729248 8.12122631072998 2.235353469848633 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.01

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `uvproject1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/divide3` — `divide`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `planar` = "off" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/sop_calculate_occlusion1` — `labs::calculate_occlusion::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `divide3`
- parms: `occ_settings` = 0 · `raycount` = 128 · `occ_output` = 0 · `colorout` = "on" · `blur` = 2 · `sepparm` =  · `sepparm2` =  · `sepparm3` =  · `outputramp1pos` = 0 · `outputramp1value` = 0 · `outputramp1interp` = "linear" · `outputramp2pos` = 1 · `outputramp2value` = 1 · `outputramp2interp` = "linear"

#### `/attribvop4` — `attribvop`
- inputs: 0 ← `divide3`; 1 ← `sop_calculate_occlusion1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp1pos` = 0 · `ramp1c` = 1 0.5 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 0 0.5 · `ramp2interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribvop4`
- parms [defaults: consensus(n=179)]: `inname` = uv2 · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1 · `class` = "vertices"

#### `/edit1` — `edit`
- inputs: 0 ← `attribcopy1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 605 · `grouptype` = "points" · `t` = 0.020356595516204834 0 0 · `s` = 1 1 1 · `p` = 0.46661677956581116 2.270296096801758 -0.2299433946609497 · `leadislandhint` = 605 · `distmetric` = "surface"

#### `/normal1` — `normal`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 38.3 · `origifzero` = "on"

#### `/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.0609533786773682 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.67

#### `/group1` — `groupcreate`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/delete2` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/delete3` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=crystal`point("../foreach_begin3", 0, "GeoSwitch", 0)" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ScatterPointsOut

#### `/transform9` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribrandomize6` — `attribrandomize`
- inputs: 0 ← `object_merge2`
- parms: `name` = pscale · `min` = 0.4 0 0 0 · `max` = 2 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 5956 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribrandomize6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = GeoSwitch · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT) * 199)` 0 0 0 · `string1` = ""

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform9`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `normal9`
- parms: `fd_curvaturevalues` = 0 · `fd_convexadjustment` = 0 · `fd_concaveadjustment` = 0 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

### Network `/attribvop_create_color` (8 nodes, context Vop)


#### `/attribvop_create_color/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop_create_color/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = uv

#### `/attribvop_create_color/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop_create_color/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop_create_color/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

#### `/attribvop_create_color/importpoint2` — `importpoint` [bypass]
- parms: `signature` = v · `opinput` = opinput:2 · `attribute` = Cd

#### `/attribvop_create_color/fit1` — `fit` [bypass]
- inputs: 0 ← `importpoint2`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/attribvop_create_color/multiply1` — `multiply` [bypass]
- inputs: 0 ← `fit1`; 1 ← `ramp1`

### Network `/attribvop1` (4 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `offset` = 1 0 0 · `amp` = 0.013 · `rough` = 0.96

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/attribvop5` (4 nodes, context Vop)


#### `/attribvop5/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop5/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/attribvop5/multiply1` — `multiply`
- inputs: 0 ← `geometryvopglobal1` (out 8); 1 ← `aanoise1`

#### `/attribvop5/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `multiply1`

### Network `/volumevop1` (12 nodes, context Vop)


#### `/volumevop1/volumevopglobal1` — `volumevopglobal` [display, render]

#### `/volumevop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Input Number 2" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/volumevop1/multiply1` — `multiply`
- inputs: 0 ← `volumevopglobal1` (out 1); 1 ← `input2`

#### `/volumevop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/volumevop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/volumevop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/volumevop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/volumevop1/aanoise1` — `aanoise`
- inputs: 0 ← `volumevopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/volumevop1/efit1` — `efit::2.0`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=4)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = -10 · `destmax` = 100 · `srcmin_v2` = 0 0 · `srcmax_v2` = 1 1 · `destmin_v2` = 0 0 · `destmax_v2` = 1 1 · `srcmin_v` = 0 0 0 · `srcmax_v` = 1 1 1 · `destmin_v` = 0 0 0 · `destmax_v` = 1 1 1 · `srcmin_p` = 0 0 0 · `srcmax_p` = 1 1 1 · `destmin_p` = 0 0 0 · `destmax_p` = 1 1 1 · `srcmin_n` = 0 0 0 · `srcmax_n` = 1 1 1 · `destmin_n` = 0 0 0 · `destmax_n` = 1 1 1 · `srcmin_c` = 0 0 0 · `srcmax_c` = 1 1 1 · `destmin_c` = 0 0 0 · `destmax_c` = 1 1 1 · `srcmin_v4` = 0 0 0 0 · `srcmax_v4` = 1 1 1 1 · `destmin_v4` = 0 0 0 0 · `destmax_v4` = 1 1 1 1 · `srcmin_uf` = 0 · `srcmax_uf` = 1 · `destmin_uf` = 0 · `destmax_uf` = 1 · `srcmin_uv` = 0 0 0 · `srcmax_uv` = 1 1 1 · `destmin_uv` = 0 0 0 · `destmax_uv` = 1 1 1 · `srcmin_up` = 0 0 0 · `srcmax_up` = 1 1 1 · `destmin_up` = 0 0 0 · `destmax_up` = 1 1 1 · `srcmin_un` = 0 0 0 · `srcmax_un` = 1 1 1 · `destmin_un` = 0 0 0 · `destmax_un` = 1 1 1 · `srcmin_uc` = 0 0 0 · `srcmax_uc` = 1 1 1 · `destmin_uc` = 0 0 0 · `destmax_uc` = 1 1 1

#### `/volumevop1/multiply2` — `multiply`
- inputs: 0 ← `multiply1`; 1 ← `efit1`

#### `/volumevop1/volumevopoutput1` — `volumevopoutput`
- inputs: 0 ← `multiply2`

#### `/volumevop1/efit2` — `efit::2.0`
- inputs: 0 ← `multiply2`
- parms [defaults: consensus(n=4)]: `signature` = default · `srcmin` = 0.125 · `srcmax` = 1 · `destmin` = 0.51 · `destmax` = 100 · `srcmin_v2` = 0 0 · `srcmax_v2` = 1 1 · `destmin_v2` = 0 0 · `destmax_v2` = 1 1 · `srcmin_v` = 0 0 0 · `srcmax_v` = 1 1 1 · `destmin_v` = 0 0 0 · `destmax_v` = 1 1 1 · `srcmin_p` = 0 0 0 · `srcmax_p` = 1 1 1 · `destmin_p` = 0 0 0 · `destmax_p` = 1 1 1 · `srcmin_n` = 0 0 0 · `srcmax_n` = 1 1 1 · `destmin_n` = 0 0 0 · `destmax_n` = 1 1 1 · `srcmin_c` = 0 0 0 · `srcmax_c` = 1 1 1 · `destmin_c` = 0 0 0 · `destmax_c` = 1 1 1 · `srcmin_v4` = 0 0 0 0 · `srcmax_v4` = 1 1 1 1 · `destmin_v4` = 0 0 0 0 · `destmax_v4` = 1 1 1 1 · `srcmin_uf` = 0 · `srcmax_uf` = 1 · `destmin_uf` = 0 · `destmax_uf` = 1 · `srcmin_uv` = 0 0 0 · `srcmax_uv` = 1 1 1 · `destmin_uv` = 0 0 0 · `destmax_uv` = 1 1 1 · `srcmin_up` = 0 0 0 · `srcmax_up` = 1 1 1 · `destmin_up` = 0 0 0 · `destmax_up` = 1 1 1 · `srcmin_un` = 0 0 0 · `srcmax_un` = 1 1 1 · `destmin_un` = 0 0 0 · `destmax_un` = 1 1 1 · `srcmin_uc` = 0 0 0 · `srcmax_uc` = 1 1 1 · `destmin_uc` = 0 0 0 · `destmax_uc` = 1 1 1

### Network `/attribvop6` (6 nodes, context Vop)


#### `/attribvop6/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop6/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = uv

#### `/attribvop6/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop6/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop6/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

#### `/attribvop6/uvcoords1` — `uvcoords::2.0`

### Network `/subnet11` (20 nodes, context Sop)


#### `/subnet11/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 3.6570111788715054 · `cols` = 6

#### `/subnet11/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=2149)]: `group` = p0-1-2-3-4-5-0 · `dist` = 1.39622163772583 · `inset` = -0.502 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1.9223392954615885 0 · `scale` = 0.4038754097126615 0.4038754097126615 0.4038754097126615 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet11/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=385)]: `group` = 5 · `grouptype` = "points" · `offset` = 0.38 · `limit` = "never" · `filletshape` = "round" · `divisions` = 1 · `ptfilletgroup` = pointfilletgroup · `edgeprims` = edgefilletgroup

#### `/subnet11/edit1` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.4999999701976776 1.8285056352615356 -0.866025447845459 · `leadislandhint` = 1 · `distmetric` = "surface"

#### `/subnet11/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = 1 · `grouptype` = "points" · `offset` = 0.63 · `limit` = "never" · `filletshape` = "round" · `divisions` = 1 · `ptfilletgroup` = pointfilletgroup · `edgeprims` = edgefilletgroup

#### `/subnet11/edit2` — `edit`
- inputs: 0 ← `polybevel2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "9 16-17" · `grouptype` = "points" · `t` = 0.11828804016113281 0 0 · `s` = 1 1 1 · `p` = 0.49999991059303284 -0.1899999976158142 0.866025447845459 · `leadislandhint` = 17 · `distmetric` = "surface"

#### `/subnet11/transform1` — `xform`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/subnet11/edit3` — `edit`
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 4 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1 -4.926579475402832 0 · `leadislandhint` = 4 · `distmetric` = "surface"

#### `/subnet11/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "13v1 1e3:0.534494" · `pathtype` = "shortest"

#### `/subnet11/edit4` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "21 24" · `grouptype` = "points" · `t` = 0 0 -0.3720383644104004 · `s` = 1 1 1 · `p` = -0.08274462819099426 -0.8325645923614502 -0.866025447845459 · `leadislandhint` = 24 · `distmetric` = "surface"

#### `/subnet11/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = p5-4 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.7 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet11/edit5` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5 · `grouptype` = "points" · `t` = 0 -0.4087038040161133 0 · `s` = 1 1 1 · `p` = 0.5788586139678955 -3.7057719230651855 -0.866025447845459 · `leadislandhint` = 5 · `distmetric` = "surface"

#### `/subnet11/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/subnet11/edit6` — `edit`
- inputs: 0 ← `polysplit2`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5 · `grouptype` = "points" · `t` = 0 0.1373281478881836 0 · `s` = 1 1 1 · `p` = 0.5788586139678955 -4.114475727081299 -0.866025447845459 · `leadislandhint` = 5 · `distmetric` = "surface"

#### `/subnet11/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/subnet11/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=2149)]: `group` = p25-4 · `dist` = 0.6728173786083801 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet11/edit7` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "6 25" · `grouptype` = "points" · `t` = 0 -0.22104835510253906 0 · `s` = 1 1 1 · `p` = -0.8152409195899963 -2.8076376914978027 -0.8660253882408142 · `leadislandhint` = 25 · `distmetric` = "surface"

#### `/subnet11/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/subnet11/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=2149)]: `group` = p28-27 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.3 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet11/edit8` — `edit` [display, render]
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = "6 25" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -0.8152409195899963 -3.028686046600342 -0.8660253882408142 · `leadislandhint` = 25 · `distmetric` = "surface"

### Network `/attribvop4` (7 nodes, context Vop)


#### `/attribvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop4/importpoint2` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = Cd

#### `/attribvop4/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:0 · `attribute` = uv2

#### `/attribvop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop4/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop4/multiply1` — `multiply`
- inputs: 0 ← `importpoint2`; 1 ← `ramp1`

#### `/attribvop4/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `multiply1`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```
