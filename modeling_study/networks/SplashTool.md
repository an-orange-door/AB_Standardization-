# SplashTool 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/VFX/AB.SplashTool.1.0.hda`
- extracted: `C:/abtmp/mx/SplashTool_1.0/AB_8_8Sop_1SplashTool_8_81.0`
- operator: `AB::SplashTool::1.0` label "AB Splash Tool"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 49
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `particlesep` "Particle Separation" float · default `0.03` · range `0 10`
- `radiusscale` "Particle Radius Scale" float · default `1.2` · range `0 10`
- `gridscale` "Grid Scale" float · default `1.5` · range `0! 10`
- `initvel` "Initialize Velocity" toggle · default `on` · range `0 1`
- `velocity` "Initial Velocity" vector size 3 · default `0 10 5` · range `-1 1`
- `minimumsubsteps` "Min Substeps" integer · default `1` · range `1! 10`
- `substeps` "Max Substeps" integer · default `2` · range `1! 10`

## Node type census

`parameter` 3, `output` 2, `merge` 2, `dopimportrecords` 2, `pciterate` 2, `block_begin_if` 2, `sphere` 2, `groupcreate` 2, `dopnet` 1, `flipsolver::2.0` 1, `flipobject` 1, `groundplane` 1, `staticsolver` 1, `gravity` 1, `sopsolver::2.0` 1, `dopimport` 1, `object_merge` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `pcopen` 1, `block_end_while` 1, `constant` 1, `addconst` 1, `pcimport` 1, `add` 1, `mulconst` 1, `addpoint` 1, `block_end` 1, `compare` 1, `length` 1, `subtract` 1, `setattrib` 1, `staticobject` 1, `gassurfacetension` 1, `particlefluidsurface::2.0` 1, `mountain` 1, `relax` 1, `delete` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (10 nodes, context Sop)


#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `t` = 0 1 0 · `scale` = 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/sphere2` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `t` = 0 2.3338286876678467 0 · `scale` = 0.6 · `orient` = "y" · `freq` = 2 · `rows` = 50 · `cols` = 50 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/mountain1` — `mountain`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=1)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vex_edit` = 0 · `vex_reload` = 0 · `frac_depth` = 3 · `rough` = 0.6 · `height` = 0.494 · `freq` = 1 1 1 · `offset` = 0 0 0 · `ntype` = perlin · `do_color` = "off" · `clr_off` = 0.4 · `clr_scale` = 1

#### `/group1` — `groupcreate`
- inputs: 0 ← `mountain1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/dopnet1` — `dopnet`
- inputs: 0 ← `sphere1`; 1 ← `group1`
- parms [defaults: consensus(n=4)]: `isplayer` = "off" · `playfilesname` = $HIP/sim/$HIPNAME.$OS.$SF.sim · `numobj` = 1 · `resimulate` = 0 · `initialstate` = "" · `timestep` = ƒ`ch("timescale")/(ch("substep")*$FPS)` · `substep` = 1 · `timeoffset` = ƒ`(ch("startframe")-1)/$FPS` · `startframe` = 1 · `timescale` = 1 · `maxfeedback` = 2 · `autoresim` = "on" · `datahints` = "on" · `interpolate` = "on" · `cacheenabled` = "on" · `compresssims` = "blosc" · `cachetodisk` = "off" · `cachetodisknoninteractive` = "off" · `cachesubsteps` = "off" · `cachemaxsize` = 5000 · `timeless` = "off" · `continuouscook` = "off" · `continuouscook_tick` = 0 · `explicitcache` = "off" · `explicitcachename` = $HIP/cache.$OS.$SF.sim · `explicitcachensteps` = 0 · `explicitcachecheckpointspacing` = 1 · `enable1` = "on" · `objname1` = * · `dataname1` = ""

#### `/relax1` — `relax`
- inputs: 0 ← `dopnet1`
- parms [defaults: consensus(n=1)]: `group` = "" · `influencegroup` = "" · `surfacegroup` = "" · `maxiterations` = 3 · `radius` = 0.5 · `useradiusattrib` = "on" · `radiusattrib` = pscale · `relaxin3d` = "on" · `usenormals` = "on" · `usegeometricnormals` = "off" · `normal` = 0 1 0 · `usemaxstepattrib` = "off" · `maxstepattrib` = maxstep · `useprimnumattrib` = "off" · `primnumattrib` = sourceprim · `useprimuvwattrib` = "off" · `primuvwattrib` = sourceprimuv

#### `/group2` — `groupcreate`
- inputs: 0 ← `relax1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 1.4 3.4 1.5 · `t` = 0 1.4 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/delete1` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/particlefluidsurface2` — `particlefluidsurface::2.0`
- inputs: 0 ← `delete1`
- parms: `surfmethod` = "particlefluid" · `particlesep` = ƒ`ch("../dopnet1/flipobject1/particlesep")` · `voxelsize` = 0.5 · `adaptivity` = 0.5 · `dodilate` = "on" · `dosmooth` = "on" · `doerode` = ƒ`ch("dodilate")` · `erodeoffset` = ƒ`ch("dilateoffset")` · `erodemask` = ƒ`ch("dilatemask")` · `dofinalsmooth` = "on" · `flattenshape` = "rectangle" · `flattendoextrude` = "none" · `velvisramp1pos` = 0 · `velvisramp1c` = 0 0 0.8999999761581421 · `velvisramp1interp` = "linear" · `velvisramp2pos` = 0.5057914853096008 · `velvisramp2c` = 0 0.9 0.9 · `velvisramp2interp` = "linear" · `velvisramp3pos` = 1 · `velvisramp3c` = 1 1 1 · `velvisramp3interp` = "linear" · `vorticityvisramp1pos` = 0 · `vorticityvisramp1c` = 0 0 0.8999999761581421 · `vorticityvisramp1interp` = "linear" · `vorticityvisramp2pos` = 0.5 · `vorticityvisramp2c` = 0 0.8999999761581421 0.8999999761581421 · `vorticityvisramp2interp` = "linear" · `vorticityvisramp3pos` = 1 · `vorticityvisramp3c` = 1 1 1 · `vorticityvisramp3interp` = "linear" · `maskvisramp1pos` = 0 · `maskvisramp1c` = 0.2 0 1 · `maskvisramp1interp` = "linear" · `maskvisramp2pos` = 0.25 · `maskvisramp2c` = 0 0.85 1 · `maskvisramp2interp` = "linear" · `maskvisramp3pos` = 0.5 · `maskvisramp3c` = 0 1 0.10000000149011612 · `maskvisramp3interp` = "linear" · `maskvisramp4pos` = 0.75 · `maskvisramp4c` = 0.95 1 0 · `maskvisramp4interp` = "linear" · `maskvisramp5pos` = 1 · `maskvisramp5c` = 1 0 0 · `maskvisramp5interp` = "linear"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `particlefluidsurface2`
- parms: `outputidx` = 0

### Network `/dopnet1` (11 nodes, context Dop)


#### `/dopnet1/staticobject1` — `staticobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `object_name` = "" · `soppath` = `opinputpath("..",1)` · `animategeo` = "on" · `display` = "off" · `std_switcher_0_2_1` = 1 1 · `rbd_solver` = 0 0 0 · `collisiondetection` = "volume" · `std_switcher_3` = 0 0 · `mode` = "rayintersect" · `uniformdiv` = 20 · `volumefilemode` = "none" · `sepparm` =  · `bullet_shrink_amount` = ƒ`ch("bullet_collision_margin")`

#### `/dopnet1/merge2` — `merge`
- inputs: 0 ← `staticobject1`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/dopnet1/staticsolver1` — `staticsolver`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3)]: `addaffectors` = "on" · `group` = * · `dataname` = Solver · `uniquedataname` = "off" · `solverperobject` = "off"

#### `/dopnet1/flipobject1` — `flipobject`
- parms: `particlesep` = ƒ`ch("../../particlesep")` · `radiusscale` = ƒ`ch("../../radiusscale")` · `gridscale` = ƒ`ch("../../gridscale")` · `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `initialdata` = 3 3 3 3 · `soppath` = `opinputpath("..",0)` · `initvel` = ƒ`ch("../../initvel")` · `velocity` = ƒ`ch("../../velocityx")` ƒ`ch("../../velocityy")` ƒ`ch("../../velocityz")` · `addviscosity` = "on" · `visprim` = "part" · `viscosity` = 10 · `guidevisramp1pos` = 0 · `guidevisramp1c` = 0 0 0.8999999761581421 · `guidevisramp1interp` = "linear" · `guidevisramp2pos` = 0.5 · `guidevisramp2c` = 0 0.8999999761581421 0.8999999761581421 · `guidevisramp2interp` = "linear" · `guidevisramp3pos` = 1 · `guidevisramp3c` = 1 1 1 · `guidevisramp3interp` = "linear"

#### `/dopnet1/gassurfacetension1` — `gassurfacetension`
- parms [defaults: consensus(n=1)]: `parmop_velocity` = "default" · `velocity` = vel · `parmop_surface` = "default" · `surface` = surface · `parmop_mask` = "default" · `mask` = "" · `parmop_surfacetension` = "default" · `surfacetension` = 1 · `parmop_usetimestep` = "default" · `usetimestep` = "on" · `parmop_timescale` = "default" · `timescale` = 1 · `defaultparmop` = "initial" · `addaffectors` = "on" · `group` = * · `dataname` = $OS · `uniquedataname` = "on" · `solverperobject` = "off"

#### `/dopnet1/fill_holes` — `sopsolver::2.0`
- parms [defaults: consensus(n=3)]: `parmop_usesoppath` = "default" · `usesoppath` = "off" · `parmop_soppath` = "default" · `soppath` = "" · `parmop_datapath` = "default" · `datapath` = Geometry · `parmop_doinvoke` = "default" · `doinvoke` = "off" · `parmop_primaryinputname` = "default" · `primaryinputname` = data · `parmop_numinputs` = "default" · `numinputs` = 0 · `parmop_numoutputs` = "default" · `numoutputs` = 0 · `parmop_transformsopoutput` = "default" · `transformsopoutput` = "on" · `parmop_solveinitframe` = "default" · `solveinitframe` = "on" · `parmop_numstamps` = "default" · `numstamps` = 0 · `parmop_usetimestep` = "default" · `usetimestep` = "on" · `parmop_timescale` = "default" · `timescale` = 1 · `defaultparmop` = "initial" · `addaffectors` = "on" · `group` = * · `dataname` = $OS · `uniquedataname` = "on" · `solverperobject` = "off"

#### `/dopnet1/flipsolver1` — `flipsolver::2.0`
- inputs: 0 ← `flipobject1`; 2 ← `gassurfacetension1`; 3 ← `fill_holes`
- parms: `minimumsubsteps` = ƒ`ch("../../minimumsubsteps")` · `substeps` = ƒ`ch("../../substeps")` · `reseed` = "off" · `partsep` = "on" · `partsepscale` = 1.1 · `folder2_2_4` = 0 0 0 0 0 0 0 0 · `limit_size` = 20 20 20 · `limit_t` = 0 10 0 · `stickoncollisionfolder` = 0 · `enablestick` = "off" · `stickscale` = 0.5 · `viscosity` = "on" · `viscositymix` = "copy" · `densitymix` = "copy" · `divergencemix` = "copy" · `usepreconditioner` = "on" · `usemgpreconditioner` = "off" · `collisionfieldsfolder` = 0 · `surfacefieldsfolder` = 0 · `guidingfield` = 0 · `attributefieldpairs` = 0

#### `/dopnet1/merge1` — `merge`
- inputs: 0 ← `staticsolver1`; 1 ← `flipsolver1`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/dopnet1/gravity1` — `gravity`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3)]: `parmop_force` = "default" · `force` = 0 -5 0 · `parmop_handlepos` = "default" · `handlepos` = 0 3 0 · `parmop_samplemode` = "default" · `samplemode` = "def" · `defaultparmop` = "initial" · `sharedata` = "off" · `activation` = ƒ`constant()` · `activationrules` = 0 · `group` = * · `dataname` = Forces/Gravity · `uniquedataname` = "on"

#### `/dopnet1/output` — `output` [display]
- inputs: 0 ← `gravity1`
- parms: `f` = ƒ`$FSTART` ƒ`$FEND` 1

#### `/dopnet1/groundplane1` — `groundplane`
- parms: `display` = "off" · `std_switcher_0` = 0 0

### Network `/dopnet1/fill_holes` (5 nodes, context Dop)


#### `/dopnet1/fill_holes/dop_geometry` — `dopimport`
- parms [defaults: consensus(n=1)]: `doppath` = "`stamps("..", "DOPNET", "../..")`" · `objpattern` = "`stamps("..", "OBJID", arg(dopnodeobjs(".."),0))`" · `singleobject` = "off" · `importstyle` = "fetch" · `pivot` = "centroid" · `viewportlod` = "full" · `importbyname` = "on" · `objectnames` = "dopobject" · `geodatapath` = "`stamps("..", "DATANAME", chs("../datapath"))`" · `transferattributes` = "" · `transfergroups` = "" · `inverseop` = "off" · `doposxform` = ƒ`ch("../transformsopoutput")` · `doxform` = ƒ`ch("../transformsopoutput")` · `keepworldspacepos` = "on" · `centeratpivot` = "on" · `addname` = "off" · `adddopobjectname` = "off" · `adddopobjectid` = "off" · `addtoexistingvel` = "on" · `deleteabandoned` = "on" · `pointvels` = "none" · `integrateovertime` = ƒ`1/$FPS` · `donotsim` = "on"

#### `/dopnet1/fill_holes/impacts` — `dopimportrecords`
- parms [defaults: consensus(n=2)]: `doppath` = "`stamps("..", "DOPNET", "../..")`" · `objpattern` = "`stamps("..", "OBJID", arg(dopnodeobjs(".."),0))`" · `datapath` = Impacts · `record` = Impacts · `field` = * · `posfield` = "t position"

#### `/dopnet1/fill_holes/feedbacks` — `dopimportrecords`
- parms [defaults: consensus(n=2)]: `doppath` = "`stamps("..", "DOPNET", "../..")`" · `objpattern` = "`stamps("..", "OBJID", arg(dopnodeobjs(".."),0))`" · `datapath` = Feedback · `record` = Impacts · `field` = * · `posfield` = "t position"

#### `/dopnet1/fill_holes/relationship_geometry` — `object_merge`
- parms [defaults: consensus(n=3)]: `numobj` = 1 · `xformtype` = "object" · `xformpath` = "" · `invertxform` = "off" · `createptgroups` = "off" · `ptgroupprefix` = _ptgrp_ · `createprimgroups` = "off" · `primgroupprefix` = _primgrp_ · `verbosegroups` = "off" · `suffixfirstgroup` = "on" · `createptstring` = "off" · `createprimstring` = "off" · `pathattrib` = objname · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `addpath` = "on" · `enable1` = "on" · `objpath1` = "`stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")`" · `group1` = "" · `expand1` = "off" · `relnode` = ƒ`import toolutils …`
- spare parms: `xformtype`, `xformpath`, `invertxform`, `createptgroups`, `ptgroupprefix`, `createprimgroups`, `primgroupprefix`, `verbosegroups`, `createptstring`, `createprimstring`, `pathattrib`, `pack`, `pivot`, `viewportlod`, `addpath`, `_separator`, `numobj`, `enable#`, `objpath#`, `group#`, `expand#`, `relnode`, `suffixfirstgroup`

#### `/dopnet1/fill_holes/pointvop1` — `attribvop` [display, render]
- inputs: 0 ← `dop_geometry`
- parms [defaults: consensus(n=1)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `input2` = 0.075 · `radius` = 0.2
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `input2`, `radius`, `maxpoints`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

### Network `/dopnet1/fill_holes/pointvop1` (22 nodes, context Vop)


#### `/dopnet1/fill_holes/pointvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/dopnet1/fill_holes/pointvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/dopnet1/fill_holes/pointvop1/radius` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = radius · `parmlabel` = "Search radius" · `parmtype` = "float" · `floatdef` = 0.4 · `float3def` = 0 0 0 · `rangeflt` = 0 5 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/dopnet1/fill_holes/pointvop1/maxpoints` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxpoints · `parmlabel` = "Number of points" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 50 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/dopnet1/fill_holes/pointvop1/pcopen1` — `pcopen`
- inputs: 0 ← `geometryvopglobal1` (out 18); 2 ← `geometryvopglobal1`; 5 ← `radius`; 6 ← `maxpoints`
- parms [defaults: consensus(n=1)]: `file` = defgeo.bgeo · `pchannel` = P · `P` = 0 0 0 · `nchannel` = "" · `N` = 0 0 0 · `radius` = 0.4 · `maxpoints` = 8 · `cone` = 1 · `preload` = "on"

#### `/dopnet1/fill_holes/pointvop1/pciterate1` — `pciterate`
- inputs: 0 ← `pcopen1`
- parms [defaults: consensus(n=2)]: `handle` = -1

#### `/dopnet1/fill_holes/pointvop1/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 0 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/dopnet1/fill_holes/pointvop1/while_begin1` — `block_begin_if`
- inputs: 0 ← `pciterate1`; 1 ← `pcopen1`; 2 ← `const1`; 3 ← `geometryvopglobal1`
- parms [defaults: consensus(n=4)]: `blockpath` = ../end_while1 · `outputnum` = 3 · `outputname1` = "" · `outputtype1` = bywire · `outputname2` = "" · `outputtype2` = bywire · `outputname3` = "" · `outputtype3` = bywire

#### `/dopnet1/fill_holes/pointvop1/pciterate2` — `pciterate`
- inputs: 0 ← `while_begin1` (out 1)
- parms [defaults: consensus(n=2)]: `handle` = -1

#### `/dopnet1/fill_holes/pointvop1/addconst1` — `addconst`
- inputs: 0 ← `while_begin1` (out 2)
- parms [defaults: consensus(n=5)]: `signature` = f · `addconst` = 1

#### `/dopnet1/fill_holes/pointvop1/end_while1` — `block_end_while`
- inputs: 0 ← `pciterate2`; 2 ← `addconst1`
- parms [defaults: consensus(n=1)]: `blockpath` = ../while_begin1 · `encloseinputs` = "off" · `outputnum` = 3 · `outputname1` = "" · `outputtype1` = int · `outputname2` = "" · `outputtype2` = bywire · `outputname3` = "" · `outputtype3` = vector

#### `/dopnet1/fill_holes/pointvop1/pcimport1` — `pcimport`
- inputs: 0 ← `while_begin1` (out 1)
- parms [defaults: consensus(n=1)]: `signature` = default · `handle` = -1 · `channel` = P

#### `/dopnet1/fill_holes/pointvop1/add1` — `add`
- inputs: 0 ← `while_begin1` (out 3); 1 ← `pcimport1` (out 1)

#### `/dopnet1/fill_holes/pointvop1/mulconst2` — `mulconst`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=7)]: `signature` = v · `mulconst` = 0.5

#### `/dopnet1/fill_holes/pointvop1/subtract1` — `subtract`
- inputs: 0 ← `while_begin1` (out 3); 1 ← `pcimport1` (out 1)

#### `/dopnet1/fill_holes/pointvop1/length1` — `length`
- inputs: 0 ← `subtract1`
- parms [defaults: consensus(n=4)]: `signature` = default · `vec` = 1 1 1 · `vec_u` = 1 1 · `vec_p` = 1 1 1 · `vec_n` = 1 1 1 · `vec_v4` = 1 1 1 1 · `vec_uv` = 1 1 1 · `vec_up` = 1 1 1 · `vec_un` = 1 1 1

#### `/dopnet1/fill_holes/pointvop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = greater_than · `parmtype` = "float" · `floatdef` = 0.2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/dopnet1/fill_holes/pointvop1/compare1` — `compare`
- inputs: 0 ← `length1`; 1 ← `input2`
- parms: `cmp` = gt · `input2` = 0.2 · `input2_i` = 0 · `input2_s` = ""

#### `/dopnet1/fill_holes/pointvop1/if_begin1` — `block_begin_if`
- inputs: 0 ← `compare1`; 1 ← `mulconst2`
- parms [defaults: consensus(n=4)]: `blockpath` = ../end_if1 · `outputnum` = 1 · `outputname1` = "" · `outputtype1` = bywire

#### `/dopnet1/fill_holes/pointvop1/addpoint1` — `addpoint`
- inputs: 1 ← `if_begin1` (out 1)
- parms [defaults: consensus(n=1)]: `signature` = default · `handle` = 0 · `ptvalue` = 0 0 0 · `ptvalue_i` = -1

#### `/dopnet1/fill_holes/pointvop1/end_if1` — `block_end`
- parms [defaults: consensus(n=7)]: `blockpath` = ../if_begin1 · `encloseinputs` = "on" · `outputnum` = 0

#### `/dopnet1/fill_holes/pointvop1/setattrib1` — `setattrib`
- inputs: 4 ← `addpoint1`; 6 ← `geometryvopglobal1` (out 1)
- parms [defaults: consensus(n=1)]: `signature` = default · `handle` = 0 · `atype` = point · `mode` = set · `attrib` = v · `i1` = -1 · `i2` = -1

## Code (wrangles, Python, multi-line strings) in full

### `/dopnet1/fill_holes/relationship_geometry` · `relnode (expression)` (object_merge)
```python
import toolutils

node = hou.node(".")
sopsolver = hou.node("..")

# Attempt to discover a constraint network that we're wired to.
nodetypes = ["constraintnetwork", "gluenetworkconstraint", "springnetworkconstraint"]
for nodetype in nodetypes:
    network = toolutils.findOutputNodeOfBaseType(sopsolver, nodetype)
    if network:
        return node.relativePathTo(network)

return "../.."
```
