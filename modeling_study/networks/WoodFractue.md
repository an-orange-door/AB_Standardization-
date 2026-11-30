# WoodFractue 1.0 — network description

- source: `U:/Git/AssetBashTools/Obj/VFX/AB.WoodFractue.1.0.hda`
- extracted: `C:/abtmp/mx/WoodFractue_1.0/AB_8_8Object_1WoodFractue_8_81.0`
- operator: `AB::WoodFractue::1.0` label "AB Wood Fractue"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 38
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Transform** (`stdswitcher3`)
  - `xOrd` "Transform Order"  · joinnext
  - `rOrd` "Rotate Order" 
  - `t` "Translate" 
  - `r` "Rotate" 
  - `s` "Scale" 
  - `p` "Pivot Translate" 
  - `pr` "Pivot Rotate" 
  - `scale` "Uniform Scale" 
  - `pre_xform` "Modify Pre-Transform" 
  - `keeppos` "Keep Position When Parenting" 
  - `childcomp` "Child Compensation" 
  - `constraints_on` "Enable Constraints" 
  - `constraints_path` "Constraints" 
  - `lookatpath` "Look At"  · invisible `yes`
  - `lookupobjpath` "Look Up Object"  · invisible `yes`
  - `lookup` "Look At Up Vector"  · invisible `yes`
  - `pathobjpath` "Path Object"  · invisible `yes`
  - `roll` "Roll"  · invisible `yes`
  - `pos` "Position"  · invisible `yes`
  - `uparmtype` "Parameterization"  · invisible `yes`
  - `pathorient` "Orient Along Path"  · invisible `yes`
  - `up` "Orient Up Vector"  · invisible `yes`
  - `bank` "Auto-Bank factor"  · invisible `yes`
- **[group] Subnet** (`stdswitcher3_1`)
  - `label1` "Input #1 Label"  · invisible `yes`
  - `label2` "Input #2 Label"  · invisible `yes`
  - `label3` "Input #3 Label"  · invisible `yes`
  - `label4` "Input #4 Label"  · invisible `yes`
  - `tdisplay` "Display"  · joinnext
  - `display` "Display" 
  - `outputobj` "Output Transform" 
  - `visibleobjects` "Visible Children" 
  - `picking` "Viewport Selecting Enabled" 
  - `pickscript` "Select Script" 
  - `caching` "Cache Object Transform" 
  - `use_dcolor` "Set Wireframe Color"  · invisible `yes`
  - `dcolor` "Wireframe Color"  · invisible `yes`

## Node type census

`merge` 4, `geo` 3, `object_merge` 2, `xform` 2, `attribcreate::2.0` 2, `dopnet` 1, `output` 1, `gravity` 1, `groundplane` 1, `staticsolver` 1, `rigidbodysolver` 1, `rbdpackedobject` 1, `glueconrel` 1, `constraintnetwork` 1, `sopsolver::2.0` 1, `delete` 1, `staticobject` 1, `popdrag` 1, `scatter::2.0` 1, `voronoifracture` 1, `attribwrangle` 1, `assemble` 1, `dopimport` 1, `rest` 1, `connectadjacentpieces` 1, `attribstringedit` 1, `null` 1, `tube` 1, `sphere` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (4 nodes, context Sop)


#### `/AutoDopNetwork` — `dopnet` [display]
- parms [defaults: consensus(n=4)]: `isplayer` = "off" · `playfilesname` = $HIP/sim/$HIPNAME.$OS.$SF.sim · `resimulate` = ƒ`ch("../../resimulate")` · `tdisplay` = "off" · `display` = 1 · `initialstate` = "" · `timestep` = ƒ`ch("timescale")/(ch("substep")*$FPS)` · `substep` = 1 · `timeoffset` = ƒ`(ch("startframe")-1)/$FPS` · `startframe` = 1 · `timescale` = 1 · `maxfeedback` = 2 · `autoresim` = "on" · `datahints` = "on" · `interpolate` = "on" · `cacheenabled` = "on" · `compresssims` = "blosc" · `cachemaxsize` = 5000 · `cachetodisk` = "off" · `cachetodisknoninteractive` = "off" · `cachesubsteps` = "off" · `timeless` = "off" · `explicitcache` = "off" · `explicitcachename` = $HIP/cache.$OS.$SF.sim · `explicitcachensteps` = 0 · `explicitcachecheckpointspacing` = 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `displayfilter` = * · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "off"

#### `/toDestory` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 6 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "off" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `keeppos`, `childcomp`, `pre_xform`, `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `scale`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_computeN`, `vm_overridedetail`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`, `constraints_on`, `constraints_path`, `pr`

#### `/groundplane_object1` — `geo`
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "on" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "off" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"

#### `/theDestroyer` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = KEYFRAMED(2 seg) bezier(); bezier() ƒ`bezier()` ƒ`bezier()` · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "off" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `keeppos`, `childcomp`, `pre_xform`, `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `scale`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_computeN`, `vm_overridedetail`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`, `constraints_on`, `constraints_path`, `pr`

### Network `/AutoDopNetwork` (15 nodes, context Dop)


#### `/AutoDopNetwork/groundplane1` — `groundplane`
- parms: `std_switcher_0` = 0 0 · `objpath` = ../../groundplane_object1

#### `/AutoDopNetwork/sphere` — `staticobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `soppath` = ../../theDestroyer/switch1 · `objpath` = ../../theDestroyer · `usetransform` = "on" · `std_switcher_0_2_1` = 0 0 · `rbd_solver` = 0 0 0 · `collisiondetection` = "volume" · `std_switcher_3` = 0 0 · `mode` = "rayintersect" · `volumefilemode` = "none" · `sepparm` =  · `bullet_shrink_amount` = ƒ`ch("bullet_collision_margin")`

#### `/AutoDopNetwork/merge2` — `merge`
- inputs: 0 ← `groundplane1`; 1 ← `sphere`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/staticsolver1` — `staticsolver`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3)]: `addaffectors` = "on" · `group` = * · `dataname` = Solver · `uniquedataname` = "off" · `solverperobject` = "off"

#### `/AutoDopNetwork/box_object1` — `rbdpackedobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `initialstate` = "active" · `geosource` = "sop" · `soppath` = ../../toDestory/setup_packed_prims · `usetransform` = "on" · `displaygeo` = "simgeo" · `initial_state` = 0 0 0 · `sepparm` =  · `bullet_shrink_amount` = ƒ`ch("bullet_collision_margin")` · `p` = ƒ`obj = hou.node(hou.parm("soppath").eval()) …` ƒ`obj = hou.node(hou.parm("soppath").eval()) …` ƒ`obj = hou.node(hou.parm("soppath").eval()) …`

#### `/AutoDopNetwork/merge3` — `merge`
- inputs: 0 ← `box_object1`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/popdrag1` — `popdrag`
- parms: `airresist` = ƒ`ch("../../../airresist")`

#### `/AutoDopNetwork/rigidbodysolver1` — `rigidbodysolver`
- inputs: 0 ← `merge3`; 1 ← `popdrag1`
- parms: `implicitdrag` = "off" · `constraintsolver` = 0 · `constraintsolvertype` = "gaussseidelisland" · `ensureindependentislands` = "off" · `stickycollisions` = 0

#### `/AutoDopNetwork/merge1` — `merge`
- inputs: 0 ← `staticsolver1`; 1 ← `rigidbodysolver1`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "mutual" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/gravity1` — `gravity`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3)]: `parmop_force` = "default" · `force` = 0 -9.80665 0 · `parmop_handlepos` = "default" · `handlepos` = 0 3 0 · `parmop_samplemode` = "default" · `samplemode` = "def" · `defaultparmop` = "initial" · `sharedata` = "off" · `activation` = ƒ`constant()` · `activationrules` = 0 · `group` = * · `dataname` = Forces/Gravity · `uniquedataname` = "off"

#### `/AutoDopNetwork/glue_constraint` — `glueconrel`
- parms [defaults: consensus(n=2)]: `guideswitcher` = 0 0 · `parmop_strength` = "default" · `strength` = 80000 · `parmop_impulse_halflife` = "default" · `impulse_halflife` = 0.5 · `parmop_propagate_rate` = "default" · `propagate_rate` = 10 · `parmop_propagationiterations` = "default" · `propagationiterations` = -1 · `color` = 1 0 0 · `defaultparmop` = "initial" · `sharedata` = "off" · `activation` = ƒ`constant()` · `activationrules` = 0 · `group` = * · `dataname` = Glue · `uniquedataname` = "off"

#### `/AutoDopNetwork/constraints_to_create` — `merge`
- inputs: 0 ← `glue_constraint`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/remove_broken` — `sopsolver::2.0`
- parms [defaults: consensus(n=3)]: `parmop_usesoppath` = "default" · `usesoppath` = "off" · `parmop_soppath` = "default" · `soppath` = "" · `parmop_datapath` = "default" · `datapath` = Geometry · `parmop_doinvoke` = "default" · `doinvoke` = "off" · `parmop_primaryinputname` = "default" · `primaryinputname` = data · `parmop_numinputs` = "default" · `numinputs` = 0 · `parmop_numoutputs` = "default" · `numoutputs` = 0 · `parmop_transformsopoutput` = "default" · `transformsopoutput` = "on" · `parmop_solveinitframe` = "default" · `solveinitframe` = "off" · `parmop_numstamps` = "default" · `numstamps` = 0 · `parmop_usetimestep` = "default" · `usetimestep` = "on" · `parmop_timescale` = "default" · `timescale` = 1 · `defaultparmop` = "initial" · `addaffectors` = "on" · `group` = * · `dataname` = $OS · `uniquedataname` = "on" · `solverperobject` = "off"

#### `/AutoDopNetwork/glue_box_object1` — `constraintnetwork`
- inputs: 0 ← `gravity1`; 1 ← `constraints_to_create`; 2 ← `remove_broken`
- parms: `geosource` = "sop" · `soppath` = ../../toDestory/CONSTRAINTS · `usetransform` = "on" · `reloadfromsops` = ƒ`# The default behaviour is to just import the geometry on …`

#### `/AutoDopNetwork/output` — `output` [display]
- inputs: 0 ← `glue_box_object1`
- parms: `f` = ƒ`$FSTART` ƒ`$FEND` 1

### Network `/AutoDopNetwork/remove_broken` (2 nodes, context Dop)


#### `/AutoDopNetwork/remove_broken/relationship_geometry` — `object_merge`
- parms [defaults: consensus(n=3)]: `numobj` = 1 · `xformtype` = "object" · `xformpath` = "" · `invertxform` = "off" · `createptgroups` = "off" · `ptgroupprefix` = _ptgrp_ · `createprimgroups` = "off" · `primgroupprefix` = _primgrp_ · `verbosegroups` = "off" · `suffixfirstgroup` = "on" · `createptstring` = "off" · `createprimstring` = "off" · `pathattrib` = objname · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `addpath` = "on" · `enable1` = "on" · `objpath1` = "`stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")`" · `group1` = "" · `expand1` = "off" · `relnode` = ƒ`import toolutils …`
- spare parms: `xformtype`, `xformpath`, `invertxform`, `createptgroups`, `ptgroupprefix`, `createprimgroups`, `primgroupprefix`, `verbosegroups`, `createptstring`, `createprimstring`, `pathattrib`, `pack`, `pivot`, `viewportlod`, `addpath`, `_separator`, `numobj`, `enable#`, `objpath#`, `group#`, `expand#`, `relnode`, `suffixfirstgroup`

#### `/AutoDopNetwork/remove_broken/delete_broken` — `delete` [display, render]
- inputs: 0 ← `relationship_geometry`
- parms [defaults: consensus(n=2)]: `group` = broken · `label0` = "Warning: Group Is NOT Filtered by Geometry Type" · `negate` = "dele" · `entity` = "primitive" · `geotype` = "all" · `affectnumber` = "on" · `groupop` = "pattern" · `filter` = 1 · `pattern` = !* · `range` = 0 ƒ`$N` · `select` = 1 2 · `affectvolume` = "off" · `boundtype` = "usebbox" · `size` = 1 1 1 · `t` = 0 0 0 · `affectnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `camerapath` = "" · `affectdegenerate` = "off" · `degenerate` = "off" · `zaf` = "off" · `doopen` = "off" · `tol` = 0.001 · `userandom` = "off" · `globalseed` = 1 · `useseedattrib` = "off" · `seedattrib` = id · `percent` = 50 · `removegrp` = "on" · `keeppoints` = "off"

### Network `/toDestory` (13 nodes, context Sop)


#### `/toDestory/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 12 · `cols` = 12

#### `/toDestory/scale` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 4 0.5 4 · `scale` = 1

#### `/toDestory/scatter1` — `scatter::2.0`
- inputs: 0 ← `scale`
- parms [defaults: consensus(n=36)]: `npts` = 500 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/toDestory/pointwrangle2` — `attribwrangle`
- inputs: 0 ← `scatter1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `keepPer` = 0.514
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `keepPer`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/toDestory/voronoifracture1` — `voronoifracture`
- inputs: 0 ← `scale`; 1 ← `pointwrangle2`
- parms: `settings` = 0 0 0 0 0 · `intnoisetype` = pnoise · `depthnoisescaleramp1pos` = 0 · `depthnoisescaleramp1value` = 0 · `depthnoisescaleramp1interp` = "catmull-rom" · `depthnoisescaleramp2pos` = 1 · `depthnoisescaleramp2value` = 1 · `depthnoisescaleramp2interp` = "catmull-rom"

#### `/toDestory/invert_scale` — `xform` [display, render]
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/ch("../scale/sx")` ƒ`1/ch("../scale/sy")` ƒ`1/ch("../scale/sz")` · `scale` = 1

#### `/toDestory/rest1` — `rest`
- inputs: 0 ← `invert_scale`
- parms [defaults: consensus(n=2)]: `mode` = "store" · `restattribname` = rest · `file` = "" · `nml` = "off" · `normalattribname` = rnml · `xform` = "off" · `xformattribname` = restxform · `quadric` = "poly" · `quadricattribname` = Pref · `precision` = "auto"

#### `/toDestory/setup_packed_prims` — `assemble`
- inputs: 0 ← `rest1`
- parms: `newname` = "off" · `connect` = "off" · `pack_geo` = "on" · `createpath` = "on" · `path` = op:`opfullpath('.')/pack · `viewportlod` = "full"

#### `/toDestory/dopimport1` — `dopimport`
- inputs: 0 ← `setup_packed_prims`
- parms [defaults: consensus(n=2)]: `doppath` = ../../AutoDopNetwork · `objpattern` = `dopobjscreatedby("../../AutoDopNetwork/box_object1")` · `singleobject` = "off" · `importstyle` = "fetch" · `pivot` = "centroid" · `viewportlod` = "full" · `importbyname` = "on" · `objectnames` = "dopobject" · `geodatapath` = "" · `transferattributes` = "" · `transfergroups` = "" · `inverseop` = "off" · `doposxform` = "on" · `doxform` = "on" · `keepworldspacepos` = "on" · `centeratpivot` = "on" · `addname` = "off" · `adddopobjectname` = "on" · `adddopobjectid` = "off" · `addtoexistingvel` = "off" · `deleteabandoned` = "on" · `pointvels` = "none" · `integrateovertime` = ƒ`1/$FPS` · `donotsim` = "off"

#### `/toDestory/connectadjacentpieces1` — `connectadjacentpieces`
- inputs: 0 ← `rest1`
- parms: `connecttype` = "pieces" · `centroidmethod` = "bbox" · `createlengthattrib` = "on"

#### `/toDestory/constraint_attribs` — `attribcreate::2.0`
- inputs: 0 ← `connectadjacentpieces1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 3 · `name1` = constraint_name · `type1` = "index" · `precision1` = "32" · `string1` = Glue · `name2` = constraint_type · `class2` = "primitive" · `type2` = "index" · `precision2` = "32" · `string2` = all · `precision3` = "32"

#### `/toDestory/add_dop_object_name_prefix` — `attribstringedit`
- inputs: 0 ← `constraint_attribs`
- parms [defaults: consensus(n=2)]: `cardswitcher` = 0 0 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "off" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = name · `vertexattribs` = "off" · `vertexattriblist` = "" · `filters` = 1 · `filter0` = "on" · `regex0` = "off" · `global0` = "off" · `from0` = * · `to0` = `chs("../../AutoDopNetwork/box_object1/object_name")`/*

#### `/toDestory/CONSTRAINTS` — `null`
- inputs: 0 ← `add_dop_object_name_prefix`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/groundplane_object1` (1 nodes, context Sop)


#### `/groundplane_object1/import_groundplane` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../AutoDopNetwork/groundplane1/display

### Network `/theDestroyer` (2 nodes, context Sop)


#### `/theDestroyer/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/theDestroyer/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = doppath · `class1` = "detail" · `type1` = "index" · `precision1` = "32" · `string1` = ../../AutoDopNetwork/sphere

## Code (wrangles, Python, multi-line strings) in full

### `/AutoDopNetwork/box_object1` · `p (expression)` (rbdpackedobject)
```python
obj = hou.node(hou.parm("soppath").eval())
dopnet = hou.pwd().creator()
if dopnet and dopnet.type().category() != hou.objNodeTypeCategory():
    dopnet = None
if obj is None:
    return 0
if obj.type().category() != hou.objNodeTypeCategory():
    obj = obj.creator()
p = hou.Vector3(obj.parm("px").eval(),
                obj.parm("py").eval(),
                obj.parm("pz").eval())
tp = p * obj.worldTransform()
if dopnet is not None:
    tp = tp * dopnet.worldTransform().inverted()
return tp[0]
```

### `/AutoDopNetwork/box_object1` · `p (expression)` (rbdpackedobject)
```python
obj = hou.node(hou.parm("soppath").eval())
dopnet = hou.pwd().creator()
if dopnet and dopnet.type().category() != hou.objNodeTypeCategory():
    dopnet = None
if obj is None:
    return 0
if obj.type().category() != hou.objNodeTypeCategory():
    obj = obj.creator()
p = hou.Vector3(obj.parm("px").eval(),
                obj.parm("py").eval(),
                obj.parm("pz").eval())
tp = p * obj.worldTransform()
if dopnet is not None:
    tp = tp * dopnet.worldTransform().inverted()
return tp[1]
```

### `/AutoDopNetwork/box_object1` · `p (expression)` (rbdpackedobject)
```python
obj = hou.node(hou.parm("soppath").eval())
dopnet = hou.pwd().creator()
if dopnet and dopnet.type().category() != hou.objNodeTypeCategory():
    dopnet = None
if obj is None:
    return 0
if obj.type().category() != hou.objNodeTypeCategory():
    obj = obj.creator()
p = hou.Vector3(obj.parm("px").eval(),
                obj.parm("py").eval(),
                obj.parm("pz").eval())
tp = p * obj.worldTransform()
if dopnet is not None:
    tp = tp * dopnet.worldTransform().inverted()
return tp[2]
```

### `/AutoDopNetwork/glue_box_object1` · `reloadfromsops (expression)` (constraintnetwork)
```python
# The default behaviour is to just import the geometry on
# the first frame. If the SOP is time dependent, import it
# on every frame.
if hou.hscriptExpression("$SF") == 1:
    return 1
else:
    node = hou.node(ch("soppath"))
    return node.isTimeDependent() if node else 0
```

### `/AutoDopNetwork/remove_broken/relationship_geometry` · `relnode (expression)` (object_merge)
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

### `/toDestory/pointwrangle2` · `snippet` (attribwrangle)
```c
if (rand(@ptnum) < ch("keepPer",1)){
    removepoint(0,@ptnum);
}
```
