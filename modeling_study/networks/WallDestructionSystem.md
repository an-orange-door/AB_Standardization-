# WallDestructionSystem 1.0 — network description

- source: `U:/Git/AssetBashTools/Obj/VFX/AB.WallDestructionSystem.1.0.hda`
- extracted: `C:/abtmp/mx/WallDestructionSystem_1.0/AB_8_8Object_1WallDestructionSystem_8_81.0`
- operator: `AB::WallDestructionSystem::1.0` label "AB Walls & Gates"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 96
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

`null` 12, `object_merge` 8, `geo` 7, `merge` 6, `groupcreate` 4, `attribcreate::2.0` 4, `groupdelete` 3, `delete` 3, `xform` 3, `groundplane` 3, `uvlayout::3.0` 2, `normal` 2, `attribpromote` 2, `attribdelete` 2, `uvtransform::2.0` 2, `output` 2, `collisionsource::2.0` 2, `staticobject` 2, `subnet` 1, `voronoifracture::2.0` 1, `subdivide` 1, `scatter::2.0` 1, `uvunwrap` 1, `color` 1, `switch` 1, `attribnoise` 1, `AB::LowWalls::1.1` 1, `assemble` 1, `dopimport` 1, `rest` 1, `connectadjacentpieces` 1, `attribstringedit` 1, `unpack` 1, `edit` 1, `sphere` 1, `filecache` 1, `dopnet` 1, `gravity` 1, `staticsolver` 1, `rigidbodysolver` 1, `rbdpackedobject` 1, `glueconrel` 1, `constraintnetwork` 1, `sopsolver::2.0` 1

## Nested HDA types used

- `AB::LowWalls::1.1` ×1

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/WallSystem` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_lpetag`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `geo_accelattribute`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/RBD` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_lpetag`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `geo_accelattribute`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/RBDStatic` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_lpetag`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `geo_accelattribute`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/Breaker` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_lpetag`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `geo_accelattribute`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/AutoDopNetwork` — `dopnet`
- parms [defaults: consensus(n=4)]: `isplayer` = "off" · `playfilesname` = $HIP/sim/$HIPNAME.$OS.$SF.sim · `resimulate` = 0 · `tdisplay` = "off" · `display` = 1 · `initialstate` = "" · `timestep` = ƒ`ch("timescale")/(ch("substep")*$FPS)` · `substep` = 1 · `timeoffset` = ƒ`(ch("startframe")-1)/$FPS` · `startframe` = 1 · `timescale` = 1 · `maxfeedback` = 2 · `autoresim` = "on" · `datahints` = "on" · `interpolate` = "on" · `cacheenabled` = "on" · `compresssims` = "blosc" · `cachemaxsize` = 5000 · `cachetodisk` = "off" · `cachetodisknoninteractive` = "off" · `cachesubsteps` = "off" · `timeless` = "off" · `continuouscook` = "off" · `continuouscook_tick` = 0 · `explicitcache` = "off" · `explicitcachename` = $HIP/cache.$OS.$SF.sim · `explicitcachensteps` = 0 · `explicitcachecheckpointspacing` = 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `displayfilter` = * · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on"

#### `/groundplane_object1` — `geo`
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"

#### `/groundplane_object2` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 7.4376749992370605 8.541374206542969 0 · `r` = 0 0 90 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"

#### `/groundplane_object3` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = -7.432006359100342 7.995719909667969 0 · `r` = 180 0 90 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"

### Network `/WallSystem` (6 nodes, context Sop)


#### `/WallSystem/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `wallLength` = 10 · `uv_layout_switch` = "on" · `post_size` = 1 3 1
- spare parms: `copyinput`, `cacheinput`, `wallLength`, `uv_layout_switch`, `post_size`

#### `/WallSystem/wall_fracture` — `subnet`

#### `/WallSystem/OUT_wall_fracture` — `null`
- inputs: 0 ← `wall_fracture`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallSystem/LowWalls1` — `AB::LowWalls::1.1`
- nested HDA instance, locked (matches definition)

#### `/WallSystem/POST_OUT_rbd` — `null`
- inputs: 0 ← `LowWalls1` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallSystem/WallOut` — `null` [display, render]
- inputs: 0 ← `LowWalls1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/WallSystem/wall_fracture` (15 nodes, context Sop)


#### `/WallSystem/wall_fracture/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../WallOut

#### `/WallSystem/wall_fracture/null1` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallSystem/wall_fracture/subdivide1` — `subdivide`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 4 · `overridecrease` = "on" · `creaseweight` = ƒ`ch("iterations")` · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/WallSystem/wall_fracture/group1` — `groupcreate`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 2.6 2.6 2.6 · `t` = ƒ`ch("../../../Breaker/transform1/tx")` ƒ`ch("../../../Breaker/transform1/ty")` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallSystem/wall_fracture/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=1005)]: `group` = group1 · `grouptype` = "points" · `name1` = density · `class1` = "point" · `type1` = "float" · `value1v` = 1 0 0 0 · `string1` = ""

#### `/WallSystem/wall_fracture/attribnoise1` — `attribnoise`
- inputs: 0 ← `attribcreate1`
- parms: `attribs` = densIty · `sepparm` =  · `pdf1pos` = 0 · `pdf1value` = 0.5 · `pdf1interp` = "monotonecubic" · `pdf2pos` = 1 · `pdf2value` = 0.5 · `pdf2interp` = "monotonecubic"

#### `/WallSystem/wall_fracture/scatter1` — `scatter::2.0`
- inputs: 0 ← `attribnoise1`
- parms [defaults: consensus(n=36)]: `npts` = 200 · `usedensityattrib` = "on" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/WallSystem/wall_fracture/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `null1`; 1 ← `scatter1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/WallSystem/wall_fracture/attribpromote3` — `attribpromote`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "vertex" · `outclass` = "primitive" · `method` = "mean"

#### `/WallSystem/wall_fracture/color5` — `color`
- inputs: 0 ← `attribpromote3`
- parms: `group` = inside · `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WallSystem/wall_fracture/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=702)]: `group` = inside · `spacing` = 2

#### `/WallSystem/wall_fracture/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid" · `rectanglesgroup` = 1

#### `/WallSystem/wall_fracture/switch1` — `switch`
- inputs: 0 ← `uvunwrap3`; 1 ← `uvlayout3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CONTROL/uv_layout_switch")`

#### `/WallSystem/wall_fracture/normal2` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WallSystem/wall_fracture/OUT_fracture` — `null` [display, render]
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/RBD` (29 nodes, context Sop)


#### `/RBD/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../WallSystem/OUT_wall_fracture

#### `/RBD/OUT` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RBD/rest1` — `rest`
- inputs: 0 ← `OUT`
- parms [defaults: consensus(n=2)]: `mode` = "store" · `restattribname` = rest · `file` = "" · `nml` = "off" · `normalattribname` = rnml · `xform` = "off" · `xformattribname` = restxform · `quadric` = "poly" · `quadricattribname` = Pref · `precision` = "auto"

#### `/RBD/setup_packed_prims` — `assemble`
- inputs: 0 ← `rest1`
- parms: `newname` = "off" · `pack_geo` = "on" · `createpath` = "on" · `path` = op:`opfullpath('.')/pack · `viewportlod` = "full"

#### `/RBD/dopimport1` — `dopimport`
- inputs: 0 ← `setup_packed_prims`
- parms [defaults: consensus(n=2)]: `doppath` = ../../AutoDopNetwork · `objpattern` = `dopobjscreatedby("../../AutoDopNetwork/rbd")` · `singleobject` = "off" · `importstyle` = "fetch" · `pivot` = "centroid" · `viewportlod` = "full" · `importbyname` = "on" · `objectnames` = "dopobject" · `geodatapath` = "" · `transferattributes` = "" · `transfergroups` = "" · `inverseop` = "off" · `doposxform` = "on" · `doxform` = "on" · `keepworldspacepos` = "on" · `centeratpivot` = "on" · `addname` = "off" · `adddopobjectname` = "on" · `adddopobjectid` = "off" · `addtoexistingvel` = "off" · `deleteabandoned` = "on" · `pointvels` = "none" · `integrateovertime` = ƒ`1/$FPS` · `donotsim` = "off"

#### `/RBD/connectadjacentpieces1` — `connectadjacentpieces`
- inputs: 0 ← `rest1`
- parms: `connecttype` = "pieces" · `nptsperarea` = 400 · `searchradius` = 0.2 · `maxsearchpoints` = 200 · `maxconnections` = 2

#### `/RBD/constraint_attribs` — `attribcreate::2.0`
- inputs: 0 ← `connectadjacentpieces1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 3 · `name1` = constraint_name · `type1` = "index" · `string1` = Glue · `name2` = constraint_type · `class2` = "primitive" · `type2` = "index" · `string2` = all · `precision3` = "auto"

#### `/RBD/add_dop_object_name_prefix` — `attribstringedit`
- inputs: 0 ← `constraint_attribs`
- parms [defaults: consensus(n=2)]: `cardswitcher` = 0 0 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "off" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = name · `vertexattribs` = "off" · `vertexattriblist` = "" · `filters` = 1 · `filter0` = "on" · `regex0` = "off" · `global0` = "off" · `from0` = * · `to0` = `chs("../../AutoDopNetwork/rbd/object_name")`/*

#### `/RBD/CONSTRAINTS` — `null`
- inputs: 0 ← `add_dop_object_name_prefix`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RBD/unpack1` — `unpack`
- inputs: 0 ← `dopimport1`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = "" · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on" · `convertpolysoup` = "off"

#### `/RBD/attribdelete1` — `attribdelete`
- inputs: 0 ← `unpack1`
- parms: `ptdel` = rest · `primdel` = name · `dtldel` = *

#### `/RBD/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/RBD/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../WallSystem/POST_OUT_rbd

#### `/RBD/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = post* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/RBD/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RBD/wall` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RBD/attribpromote1` — `attribpromote`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/RBD/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RBD/wall_broken` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RBD/merge1` — `merge`
- inputs: 0 ← `wall`; 1 ← `wall_broken`

#### `/RBD/delete2` — `delete` [display, render]
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = post* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RBD/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RBD/post` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RBD/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/RBD/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/RBD/merge2` — `merge`
- inputs: 0 ← `post`; 1 ← `uvtransform2`

#### `/RBD/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge2`

#### `/RBD/transform1` — `xform` [template]
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/RBD/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/RBDStatic` (7 nodes, context Sop)


#### `/RBDStatic/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../WallSystem/POST_OUT_rbd

#### `/RBDStatic/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 12.338019132614136 0 -6.769750595092773 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RBDStatic/edit1` — `edit`
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 12-17 · `grouptype` = "prims" · `t` = 17.277758121490486 0 11.193198680877686 · `s` = 5.998293292686237 5.998293292686237 5.998293292686237 · `p` = -9.661980628967285 1.5 -6.769750595092773 · `leadislandhint` = 17 · `distmetric` = "surface"

#### `/RBDStatic/OUT` — `null`
- inputs: 0 ← `edit1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RBDStatic/collisionsource1` — `collisionsource::2.0`
- inputs: 0 ← `OUT`
- parms: `timeblend` = "off" · `velapproximation` = "none" · `voxelsize` = ƒ`ch("../../AutoDopNetwork/rbd_static/divsize")`

#### `/RBDStatic/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `collisionsource1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = doppath · `class1` = "detail" · `type1` = "index" · `string1` = /obj/AutoDopNetwork/rbd_static

#### `/RBDStatic/VDB` — `null` [display, render]
- inputs: 0 ← `collisionsource1` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Breaker` (8 nodes, context Sop)


#### `/Breaker/sphere1` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Breaker/normal1` — `normal`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Breaker/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = KEYFRAMED(2 seg) bezier(); bezier() KEYFRAMED(2 seg) bezier(); bezier() KEYFRAMED(2 seg) bezier(); bezier() · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/Breaker/OUT` — `null` [display, render]
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Breaker/collisionsource1` — `collisionsource::2.0`
- inputs: 0 ← `OUT`
- parms: `timeblend` = "off" · `velapproximation` = "none" · `voxelsize` = ƒ`ch("../../AutoDopNetwork/breaker/divsize")`

#### `/Breaker/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `collisionsource1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = doppath · `class1` = "detail" · `type1` = "index" · `string1` = /obj/AutoDopNetwork/breaker

#### `/Breaker/filecache` — `filecache`
- inputs: 0 ← `collisionsource1` (out 1)
- parms: `file` = $HIP/geo/$HIPNAME.$OS.$FF.bgeo.sc · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `substeps` = ƒ`ch("../../AutoDopNetwork/substep")` · `deleteattributes` = "* ^v ^name ^id ^pscale ^N ^friction ^bounce" · `deletegroups` = * · `numcasts` = 0 · `index` = ƒ`$FF-1`

#### `/Breaker/VDB` — `null`
- inputs: 0 ← `filecache`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/AutoDopNetwork` (17 nodes, context Dop)


#### `/AutoDopNetwork/groundplane1` — `groundplane`
- parms: `display` = "off" · `std_switcher_0` = 0 0 · `objpath` = ../../groundplane_object1

#### `/AutoDopNetwork/rbd_static` — `staticobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `soppath` = "`opinputpath("../../RBDStatic/attribcreate1", 0)`" · `objpath` = ../../RBDStatic · `animategeo` = "on" · `usetransform` = "on" · `active` = "on" · `display` = "off" · `std_switcher_0_2_1` = 0 0 · `bounce` = 0 · `bounceforward` = 0 · `rbd_solver` = 1 1 1 · `std_switcher_3` = 0 0 · `mode` = "volume" · `uniformvoxels` = "size" · `divsize` = 0.29299999594688414 · `proxyvolume` = ../../RBDStatic/VDB · `volumefilemode` = "none" · `sepparm` =  · `bullet_georep` = concave · `bullet_shrink_amount` = ƒ`ch("bullet_collision_margin")`

#### `/AutoDopNetwork/breaker` — `staticobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `soppath` = "`opinputpath("../../Breaker/attribcreate1", 0)`" · `objpath` = ../../Breaker · `animategeo` = "on" · `usetransform` = "on" · `active` = "on" · `display` = "off" · `std_switcher_0_2_1` = 1 1 · `rbd_solver` = 0 0 0 · `std_switcher_3` = 0 0 · `mode` = "volume" · `uniformvoxels` = "size" · `divsize` = 0.025200002193450928 · `proxyvolume` = ../../Breaker/VDB · `volumefilemode` = "none" · `sepparm` =  · `bullet_shrink_amount` = ƒ`ch("bullet_collision_margin")`

#### `/AutoDopNetwork/groundplane2` — `groundplane`
- parms: `display` = "off" · `std_switcher_0` = 0 0 · `objpath` = ../../groundplane_object2

#### `/AutoDopNetwork/groundplane3` — `groundplane`
- parms: `display` = "off" · `std_switcher_0` = 0 0 · `objpath` = ../../groundplane_object3

#### `/AutoDopNetwork/merge2` — `merge`
- inputs: 0 ← `groundplane1`; 1 ← `rbd_static`; 2 ← `breaker`; 3 ← `groundplane2`; 4 ← `groundplane3`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/staticsolver1` — `staticsolver`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3)]: `addaffectors` = "on" · `group` = * · `dataname` = Solver · `uniquedataname` = "off" · `solverperobject` = "off"

#### `/AutoDopNetwork/rbd` — `rbdpackedobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `initialstate` = "active" · `geosource` = "sop" · `soppath` = "`opinputpath("../../RBD/dopimport1", 0)`" · `usetransform` = "on" · `displaygeo` = "simgeo" · `initial_state` = 2 2 2 · `sepparm` =  · `bullet_collision_margin` = 0.001 · `bullet_shrink_amount` = ƒ`ch("bullet_collision_margin")` · `bullet_linear_sleep_threshold` = 0.4 · `bullet_angular_sleep_threshold` = 0.01 · `p` = ƒ`obj = hou.node(hou.parm("soppath").eval()) …` ƒ`obj = hou.node(hou.parm("soppath").eval()) …` ƒ`obj = hou.node(hou.parm("soppath").eval()) …` · `density` = 10000 · `bounce` = 0

#### `/AutoDopNetwork/merge3` — `merge`
- inputs: 0 ← `rbd`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/rigidbodysolver1` — `rigidbodysolver`
- inputs: 0 ← `merge3`
- parms: `substeps` = 20 · `constraintsolver` = 0 · `numiteration` = 20 · `stickycollisions` = 0

#### `/AutoDopNetwork/merge1` — `merge`
- inputs: 0 ← `staticsolver1`; 1 ← `rigidbodysolver1`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "mutual" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/gravity1` — `gravity`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3)]: `parmop_force` = "default" · `force` = 0 -9.80665 0 · `parmop_handlepos` = "default" · `handlepos` = 0 3 0 · `parmop_samplemode` = "default" · `samplemode` = "def" · `defaultparmop` = "initial" · `sharedata` = "off" · `activation` = ƒ`constant()` · `activationrules` = 0 · `group` = * · `dataname` = Forces/Gravity · `uniquedataname` = "off"

#### `/AutoDopNetwork/glue_constraint` — `glueconrel`
- parms [defaults: consensus(n=2)]: `guideswitcher` = 0 0 · `parmop_strength` = "default" · `strength` = 400000 · `parmop_impulse_halflife` = "default" · `impulse_halflife` = 0.1 · `parmop_propagate_rate` = "default" · `propagate_rate` = 1 · `parmop_propagationiterations` = "default" · `propagationiterations` = 1 · `color` = 1 0 0 · `defaultparmop` = "initial" · `sharedata` = "off" · `activation` = ƒ`constant()` · `activationrules` = 0 · `group` = * · `dataname` = Glue · `uniquedataname` = "off"

#### `/AutoDopNetwork/constraints_to_create` — `merge`
- inputs: 0 ← `glue_constraint`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/AutoDopNetwork/remove_broken` — `sopsolver::2.0`
- parms [defaults: consensus(n=3)]: `parmop_usesoppath` = "default" · `usesoppath` = "off" · `parmop_soppath` = "default" · `soppath` = "" · `parmop_datapath` = "default" · `datapath` = Geometry · `parmop_doinvoke` = "default" · `doinvoke` = "off" · `parmop_primaryinputname` = "default" · `primaryinputname` = data · `parmop_numinputs` = "default" · `numinputs` = 0 · `parmop_numoutputs` = "default" · `numoutputs` = 0 · `parmop_transformsopoutput` = "default" · `transformsopoutput` = "on" · `parmop_solveinitframe` = "default" · `solveinitframe` = "off" · `parmop_numstamps` = "default" · `numstamps` = 0 · `parmop_usetimestep` = "default" · `usetimestep` = "on" · `parmop_timescale` = "default" · `timescale` = 1 · `defaultparmop` = "initial" · `addaffectors` = "on" · `group` = * · `dataname` = $OS · `uniquedataname` = "on" · `solverperobject` = "off"

#### `/AutoDopNetwork/glue_rbd` — `constraintnetwork`
- inputs: 0 ← `gravity1`; 1 ← `constraints_to_create`; 2 ← `remove_broken`
- parms: `geosource` = "sop" · `soppath` = ../../RBD/CONSTRAINTS · `usetransform` = "on" · `reloadfromsops` = ƒ`hou.pwd().hdaModule().shouldOverwriteWithSOP()`

#### `/AutoDopNetwork/output` — `output` [display]
- inputs: 0 ← `glue_rbd`
- parms: `f` = ƒ`$FSTART` ƒ`$FEND` 1

### Network `/AutoDopNetwork/remove_broken` (2 nodes, context Dop)


#### `/AutoDopNetwork/remove_broken/relationship_geometry` — `object_merge`
- parms [defaults: consensus(n=3)]: `numobj` = 1 · `xformtype` = "object" · `xformpath` = "" · `invertxform` = "off" · `createptgroups` = "off" · `ptgroupprefix` = _ptgrp_ · `createprimgroups` = "off" · `primgroupprefix` = _primgrp_ · `verbosegroups` = "off" · `suffixfirstgroup` = "on" · `createptstring` = "off" · `createprimstring` = "off" · `pathattrib` = objname · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `addpath` = "on" · `enable1` = "on" · `objpath1` = "`stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")`" · `group1` = "" · `expand1` = "off" · `relnode` = ƒ`import toolutils …`
- spare parms: `xformtype`, `xformpath`, `invertxform`, `createptgroups`, `ptgroupprefix`, `createprimgroups`, `primgroupprefix`, `verbosegroups`, `createptstring`, `createprimstring`, `pathattrib`, `pack`, `pivot`, `viewportlod`, `addpath`, `_separator`, `numobj`, `enable#`, `objpath#`, `group#`, `expand#`, `relnode`, `suffixfirstgroup`

#### `/AutoDopNetwork/remove_broken/delete_broken` — `delete` [display, render]
- inputs: 0 ← `relationship_geometry`
- parms [defaults: consensus(n=2)]: `group` = broken · `label0` = "Warning: Group Is NOT Filtered by Geometry Type" · `negate` = "dele" · `entity` = "primitive" · `geotype` = "all" · `affectnumber` = "on" · `groupop` = "pattern" · `filter` = 1 · `pattern` = !* · `range` = 0 ƒ`$N` · `select` = 1 2 · `affectvolume` = "off" · `boundtype` = "usebbox" · `size` = 1 1 1 · `t` = 0 0 0 · `affectnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `camerapath` = "" · `affectdegenerate` = "off" · `degenerate` = "off" · `zaf` = "off" · `doopen` = "off" · `tol` = 0.001 · `userandom` = "off" · `globalseed` = 1 · `useseedattrib` = "off" · `seedattrib` = id · `percent` = 50 · `removegrp` = "on" · `keeppoints` = "off"

### Network `/groundplane_object1` (1 nodes, context Sop)


#### `/groundplane_object1/import_groundplane` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../AutoDopNetwork/groundplane1/display

### Network `/groundplane_object2` (1 nodes, context Sop)


#### `/groundplane_object2/import_groundplane` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../AutoDopNetwork/groundplane1/display

### Network `/groundplane_object3` (1 nodes, context Sop)


#### `/groundplane_object3/import_groundplane` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../AutoDopNetwork/groundplane1/display

## Code (wrangles, Python, multi-line strings) in full

### `/AutoDopNetwork/rbd` · `p (expression)` (rbdpackedobject)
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

### `/AutoDopNetwork/rbd` · `p (expression)` (rbdpackedobject)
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

### `/AutoDopNetwork/rbd` · `p (expression)` (rbdpackedobject)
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

### `/AutoDopNetwork/remove_broken/relationship_geometry` · `relnode (expression)` (object_merge)
```python
import toolutils

node = hou.node(".")
sopsolver = hou.node("..")

# Attempt to discover a constraint network that we're wired to.
nodetypes = ["constraintnetwork"]
for nodetype in nodetypes:
    network = toolutils.findOutputNodeOfBaseType(sopsolver, nodetype)
    if network:
        return node.relativePathTo(network)

return "../.."
```
