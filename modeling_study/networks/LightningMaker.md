# LightningMaker 1.5 — network description

- source: `U:/Git/AssetBashTools/Obj/VFX/AB.LightningMaker.1.5.hda`
- extracted: `C:/abtmp/mx/LightningMaker_1.5/AB_8_8Object_1LightningMaker_8_81.5`
- operator: `AB::LightningMaker::1.5` label "AB Lightning Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 126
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
- **[group] Initial Parameters** (`stdswitcher3_2`)
  - `length` "Max Seg Length" float · default `0.05` · range `0! 1`
  - `ramp_prob` "Ramp Prob" ramp_flt · default `4` · range `1! 10`
  - `min_prob` "Min Prob" float · default `0` · range `0 1`
  - `max_prob` "Max Prob" float · default `0.1049` · range `0 1`
  - `ramp_width` "Ramp Width" ramp_flt · default `4` · range `1! 10`
  - `min_width` "Min Width" float · default `0.01` · range `0 1`
  - `max_width` "Max Width" float · default `0.05` · range `0 1`
  - `ramp_pscale` "Ramp Pscale" ramp_flt · default `4` · range `1! 10`
  - `min_pscale` "Min Pscale" float · default `0.11` · range `0 1`
  - `max_pscale` "Max Pscale" float · default `10` · range `0 1`
  - `ramp_blend` "Ramp Blend" ramp_flt · default `4` · range `1! 10`
  - `min_blend` "Min Blend" float · default `1` · range `0 1`
  - `max_blend` "Max Blend" float · default `0` · range `0 1`
  - `color_ramp` "Color Ramp" ramp_rgb · default `2` · range `1! 10`
- **[group] Randomness** (`stdswitcher3_3`)
  - `iterations` "Branch Interations" integer · default `5` · range `0 10`
  - `coneangle` "Normal Range Angle" float · default `90` · range `0! 180`
  - `powerbias` "BNormal Bias" float · default `0` · range `-1! 20`
  - `rand_pscale_ramp` "Random Pscale" ramp_flt · default `5` · range `1! 10`
  - `pscale_fit0to` "Pscale Min Fit" float · default `0.25` · range `-2 2`
  - `pscale_fit1to1` "Pscale Max Fit" float · default `0.5` · range `-2 2`
  - `ramp_rand_width` "Random Width" ramp_flt · default `5` · range `1! 10`
  - `width_fit0to` "Width Min Fit" float · default `0.25` · range `-2 2`
  - `width_fit1to1` "Width Max Fit" float · default `1` · range `-2 2`
- **[group] Noise** (`stdswitcher3_4`)
  - `labelparm` "Line Noise" label · default ``
  - `sepparm` "Separator" separator · default ``
  - `line_freq` "Frequency" float size 4 · default `1 1 1 1` · range `0 10`
  - `line_amp` "Amplitude" float · default `1` · range `-1 1`
  - `line_rough` "Roughness" float · default `0.5` · range `0 1`
  - `line_flow` "Flow" float · default `0` · range `0 1`
  - `line_flowrate` "Flow Rate" float · default `1` · range `0 1`
  - `line_line_advect` "Self-Advection" float · default `0` · range `0 1`
  - `labelparm2` "Surface Noise" label · default ``
  - `sepparm2` "Separator" separator · default ``
  - `freq` "Frequency" float size 4 · default `10 10 10 10` · range `0 10`
  - `amp` "Amplitude" float · default `0.1` · range `-1 1`
  - `rough` "Roughness" float · default `0.5` · range `0 1`
  - `maxoctave` "Max Octaves" integer · default `8` · range `1 32`
  - `flow` "Flow" float · default `0` · range `0 1`
  - `flowrate` "Flow Rate" float · default `1` · range `0 1`
  - `advect` "Self-Advection" float · default `0` · range `0 1`

## Node type census

`parameter` 15, `null` 10, `attribwrangle` 8, `merge` 6, `attribrandomize` 6, `ray` 5, `bind` 5, `geo` 4, `xform` 4, `add` 4, `multiply` 4, `normal` 3, `resample` 3, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `sphere` 2, `object_merge` 2, `block_begin` 2, `line` 2, `copytopoints` 2, `aaflownoise` 2, `vectohvec` 2, `random` 2, `assemble` 1, `blast` 1, `dopnet` 1, `output` 1, `popsolver::2.0` 1, `popobject` 1, `popsource::2.0` 1, `polyframe` 1, `attribdelete` 1, `polywire` 1, `color` 1, `block_end` 1, `delete` 1, `groupcreate` 1, `groupdelete` 1, `copyxform` 1, `rampparm` 1, `cache` 1, `grid` 1, `chopnet` 1, `noise` 1, `math` 1, `control` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (6 nodes, context Sop)


#### `/geom_target` — `geo`
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/sim_lightning` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/null1` — `null` [display]
- parms: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `tdisplay` = "off" · `display` = 1 · `renderspace` = "off" · `use_dcolor` = "on" · `dcolor` = 0 0.75 0 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `geoscale` = 1 · `geosize` = 1 1 1 · `geocenter` = 0 0 0 · `georotate` = 0 0 0 · `displayicon` = "icon" · `controltype` = "null" · `geocustom` = "" · `orientation` = "xyz" · `shadedmode` = "off" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `shop_materialpath` = "" · `shop_materialopts` = 0

#### `/geom_source` — `geo`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 4.2751080840826035 ƒ`chop("../chops/NOISE_O1_out/chan1")` 1.1413803100585938 · `r` = 8.985263669647306 11.244471103172552 -69.32624672132772 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/ground` — `geo`
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`

#### `/chops` — `chopnet`

### Network `/geom_target` (9 nodes, context Sop)


#### `/geom_target/sphere1` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 5 · `rows` = 10 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/geom_target/transform1` — `xform`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=3618)]: `t` = 0 5.136594533920288 14.780521512031555 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/geom_target/transform2` — `xform`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=3618)]: `t` = 4.416037321090698 0 10.365331768989563 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/geom_target/transform3` — `xform`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=3618)]: `t` = 4.416037321090698 0 0.20859920978546143 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/geom_target/transform4` — `xform`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=3618)]: `t` = -9.78434693813324 0 -1.5547356605529785 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/geom_target/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform4`

#### `/geom_target/assemble1` — `assemble`
- inputs: 0 ← `merge1`
- parms: `connect` = "off" · `viewportlod` = "full"

#### `/geom_target/normal1` — `normal` [display, render]
- inputs: 0 ← `assemble1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "off"

#### `/geom_target/OUT` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/sim_lightning` (57 nodes, context Sop)


#### `/sim_lightning/get_source` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../geom_source/OUT

#### `/sim_lightning/get_targets` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../geom_target/OUT

#### `/sim_lightning/ray1` — `ray`
- inputs: 0 ← `get_targets`; 1 ← `get_source`
- parms [defaults: consensus(n=28)]: `method` = "minimum" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/sim_lightning/calc_dir` — `attribwrangle`
- inputs: 0 ← `get_targets`; 1 ← `ray1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/sim_lightning/source_attr` — `attribwrangle`
- inputs: 0 ← `get_source`
- parms: `snippet` = "i@source =1;" · `bindings` = 0 · `groupbindings` = 0

#### `/sim_lightning/merge1` — `merge`
- inputs: 0 ← `source_attr`; 1 ← `get_targets`

#### `/sim_lightning/ray2` — `ray`
- inputs: 0 ← `calc_dir`; 1 ← `merge1`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `dotrans` = "off" · `bias` = 0.001 · `sample` = 6 · `jitter` = 0.05 · `combinetype` = "median" · `getptattribs` = "on"

#### `/sim_lightning/blast1` — `blast`
- inputs: 0 ← `ray2`
- parms [defaults: consensus(n=1024)]: `group` = @source=1 · `grouptype` = "points" · `negate` = "on" · `removegrp` = "off"

#### `/sim_lightning/normal1` — `normal`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/sim_lightning/copy_n_to_v` — `attribwrangle`
- inputs: 0 ← `normal1`
- parms: `snippet` = "v@v = v@N;" · `bindings` = 0 · `groupbindings` = 0

#### `/sim_lightning/SOURCES` — `null`
- inputs: 0 ← `copy_n_to_v`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_lightning/popnet` — `dopnet`
- inputs: 0 ← `SOURCES`
- parms [defaults: consensus(n=4)]: `isplayer` = "off" · `playfilesname` = $HIP/sim/$HIPNAME.$OS.$SF.sim · `numobj` = 1 · `resimulate` = 0 · `initialstate` = "" · `timestep` = ƒ`ch("timescale")/(ch("substep")*$FPS)` · `substep` = 1 · `timeoffset` = ƒ`(ch("startframe")-1)/$FPS` · `startframe` = 1 · `timescale` = 1 · `maxfeedback` = 2 · `autoresim` = "on" · `datahints` = "on" · `interpolate` = "on" · `cacheenabled` = "on" · `compresssims` = "blosc" · `cachetodisk` = "off" · `cachetodisknoninteractive` = "off" · `cachesubsteps` = "off" · `cachemaxsize` = 5000 · `timeless` = "off" · `explicitcache` = "off" · `explicitcachename` = $HIP/cache.$OS.$SF.sim · `explicitcachensteps` = 0 · `explicitcachecheckpointspacing` = 1 · `enable1` = "on" · `objname1` = * · `dataname1` = ""

#### `/sim_lightning/ray3` — `ray`
- inputs: 0 ← `popnet`; 1 ← `SOURCES`
- parms [defaults: consensus(n=28)]: `method` = "minimum" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "on" · `ptattribnames` = N

#### `/sim_lightning/ray4` — `ray`
- inputs: 0 ← `popnet`; 1 ← `get_source`
- parms [defaults: consensus(n=28)]: `method` = "minimum" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "on"

#### `/sim_lightning/LIGHTENING_TARGETS` — `null`
- inputs: 0 ← `ray3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_lightning/LIGHTENING_SOURCE` — `null`
- inputs: 0 ← `ray4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_lightning/merge2` — `merge`
- inputs: 0 ← `LIGHTENING_TARGETS`; 1 ← `LIGHTENING_SOURCE`

#### `/sim_lightning/add1` — `add`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `add` = "attribute" · `attrname` = id · `closedall` = "off" · `usept0` = "off"

#### `/sim_lightning/LIGHTNING_LINES` — `null`
- inputs: 0 ← `add1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_lightning/polyframe1` — `polyframe`
- inputs: 0 ← `LIGHTNING_LINES`
- parms [defaults: consensus(n=48)]: `Non` = "off" · `N` = N

#### `/sim_lightning/resample1` — `resample`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../length")` · `dosegs` = "off" · `segs` = 10 · `docurveuattr` = "on"

#### `/sim_lightning/initial_parms` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `ramp_prob` = ƒ`ch("../../ramp_prob")` · `ramp_prob1pos` = ƒ`ch("../../ramp_prob1pos")` · `ramp_prob1value` = ƒ`ch("../../ramp_prob1value")` · `ramp_prob1interp` = ƒ`ch("../../ramp_prob1interp")` · `min_prob` = ƒ`ch("../../min_prob")` · `max_prob` = ƒ`ch("../../max_prob")` · `min_width` = ƒ`ch("../../min_width")` · `max_width` = ƒ`ch("../../max_width")` · `ramp_width` = ƒ`ch("../../ramp_width")` · `ramp_width1pos` = ƒ`ch("../../ramp_width1pos")` · `ramp_width1value` = ƒ`ch("../../ramp_width1value")` · `ramp_width1interp` = ƒ`ch("../../ramp_width1interp")` · `min_pscale` = ƒ`ch("../../min_pscale")` · `max_pscale` = ƒ`ch("../../max_pscale")` · `ramp_pscale` = ƒ`ch("../../ramp_pscale")` · `ramp_pscale1pos` = ƒ`ch("../../ramp_pscale1pos")` · `ramp_pscale1value` = ƒ`ch("../../ramp_pscale1value")` · `ramp_pscale1interp` = ƒ`ch("../../ramp_pscale1interp")` · `min_blend` = ƒ`ch("../../min_blend")` · `max_blend` = ƒ`ch("../../max_blend")` · `ramp_blend` = ƒ`ch("../../ramp_blend")` · `ramp_blend1pos` = ƒ`ch("../../ramp_blend1pos")` · `ramp_blend1value` = ƒ`ch("../../ramp_blend1value")` · `ramp_blend1interp` = ƒ`ch("../../ramp_blend1interp")` · `ramp_prob2pos` = ƒ`ch("../../ramp_prob2pos")` · `ramp_prob2value` = ƒ`ch("../../ramp_prob2value")` · `ramp_prob2interp` = ƒ`ch("../../ramp_prob2interp")` · `ramp_width2pos` = ƒ`ch("../../ramp_width2pos")` · `ramp_width2value` = ƒ`ch("../../ramp_width2value")` · `ramp_width2interp` = ƒ`ch("../../ramp_width2interp")` · `ramp_pscale2pos` = ƒ`ch("../../ramp_pscale2pos")` · `ramp_pscale2value` = ƒ`ch("../../ramp_pscale2value")` · `ramp_pscale2interp` = ƒ`ch("../../ramp_pscale2interp")` · `ramp_blend2pos` = ƒ`ch("../../ramp_blend2pos")` · `ramp_blend2value` = ƒ`ch("../../ramp_blend2value")` · `ramp_blend2interp` = ƒ`ch("../../ramp_blend2interp")` · `ramp_prob3pos` = ƒ`ch("../../ramp_prob3pos")` · `ramp_prob3value` = ƒ`ch("../../ramp_prob3value")` · `ramp_prob3interp` = ƒ`ch("../../ramp_prob3interp")` · `ramp_prob4pos` = ƒ`ch("../../ramp_prob4pos")` · `ramp_prob4value` = ƒ`ch("../../ramp_prob4value")` · `ramp_prob4interp` = ƒ`ch("../../ramp_prob4interp")` · `ramp_width3pos` = ƒ`ch("../../ramp_width3pos")` · `ramp_width3value` = ƒ`ch("../../ramp_width3value")` · `ramp_width3interp` = ƒ`ch("../../ramp_width3interp")` · `ramp_width4pos` = ƒ`ch("../../ramp_width4pos")` · `ramp_width4value` = ƒ`ch("../../ramp_width4value")` · `ramp_width4interp` = ƒ`ch("../../ramp_width4interp")` · `ramp_pscale3pos` = ƒ`ch("../../ramp_pscale3pos")` · `ramp_pscale3value` = ƒ`ch("../../ramp_pscale3value")` · `ramp_pscale3interp` = ƒ`ch("../../ramp_pscale3interp")` · `ramp_pscale4pos` = ƒ`ch("../../ramp_pscale4pos")` · `ramp_pscale4value` = ƒ`ch("../../ramp_pscale4value")` · `ramp_pscale4interp` = ƒ`ch("../../ramp_pscale4interp")` · `ramp_blend3pos` = ƒ`ch("../../ramp_blend3pos")` · `ramp_blend3value` = ƒ`ch("../../ramp_blend3value")` · `ramp_blend3interp` = ƒ`ch("../../ramp_blend3interp")` · `ramp_blend4pos` = ƒ`ch("../../ramp_blend4pos")` · `ramp_blend4value` = ƒ`ch("../../ramp_blend4value")` · `ramp_blend4interp` = ƒ`ch("../../ramp_blend4interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ramp_prob`, `min_prob`, `max_prob`, `min_width`, `max_width`, `ramp_width`, `min_pscale`, `max_pscale`, `ramp_pscale`, `min_blend`, `max_blend`, `ramp_blend`, `vex_precision`

#### `/sim_lightning/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/sim_lightning/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `line2`
- parms: `group` = 0 · `grouptype` = -1 · `snippet` = "@width = 1;" · `bindings` = 0 · `groupbindings` = 0

#### `/sim_lightning/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribwrangle2`
- parms: `group` = 0 · `grouptype` = -1 · `snippet` = "@blend = 1;" · `bindings` = 0 · `groupbindings` = 0

#### `/sim_lightning/copy1` — `copyxform`
- inputs: 0 ← `LIGHTENING_SOURCE`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 18 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/sim_lightning/rand_n1` — `attribrandomize`
- inputs: 0 ← `copy1`
- parms: `name` = N · `distribution` = uniformball · `useconeangle` = "on" · `coneangle` = 90 · `usepowerbias` = "on" · `directionattrib` = N · `valuetype` = "float" · `values` = 4 · `seed` = ƒ`ch("../SEED/seed") * detail("../repeat_begin1_metadata1", "iteration", 0) +12367` · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/sim_lightning/rand_pscale1` — `attribrandomize`
- inputs: 0 ← `rand_n1`
- parms: `name` = pscale · `distribution` = ramp · `dimensions` = 1 · `usefit0to` = "on" · `fit0to` = 0.25 · `usefit1to` = "on" · `fit1to` = 0.5 · `ramp` = 5 · `valuetype` = "float" · `values` = 4 · `seed` = ƒ`ch("../SEED/seed") * detail("../repeat_begin1_metadata1", "iteration", 0) +12367` · `ramp1pos` = 0 · `ramp1value` = 0.48148149251937866 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.27875733375549316 · `ramp2value` = 0.31481480598449707 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 0.6717044711112976 · `ramp3value` = 0.35185185074806213 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1 · `ramp4pos` = 0.8094038367271423 · `ramp4value` = 0.5740740895271301 · `ramp4interp` = "monotonecubic" · `ramp5pos` = 1 · `ramp5value` = 1 · `ramp5interp` = "monotonecubic"

#### `/sim_lightning/rand_width1` — `attribrandomize`
- inputs: 0 ← `rand_pscale1`
- parms: `name` = width · `distribution` = ramp · `dimensions` = 0 · `usefit0to` = "on" · `fit0to` = 0.0023 · `usefit1to` = "on" · `fit1to` = 0.01 · `ramp` = 5 · `valuetype` = "float" · `values` = 4 · `seed` = 1582 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.1754932552576065 · `ramp2value` = 0.0555555559694767 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 0.4855595529079437 · `ramp3value` = 0.24074074625968933 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1 · `ramp4pos` = 0.8753893971443176 · `ramp4value` = 0.2777777910232544 · `ramp4interp` = "monotonecubic" · `ramp5pos` = 1 · `ramp5value` = 1 · `ramp5interp` = "monotonecubic"

#### `/sim_lightning/copytopoints2` — `copytopoints`
- inputs: 0 ← `attribwrangle3`; 1 ← `rand_width1`
- parms [defaults: consensus(n=54)]: `targetgroup` = "" · `setpt` = "*,^v,^Alpha, ^width" · `mulpt` = "Alpha, width "

#### `/sim_lightning/resample3` — `resample`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../resample1/length")` · `dosegs` = "off" · `segs` = 10 · `docurveuattr` = "on"

#### `/sim_lightning/ray5` — `ray`
- inputs: 0 ← `resample3`; 1 ← `source_attr`
- parms [defaults: consensus(n=28)]: `method` = "minimum" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "on"

#### `/sim_lightning/repeat_begin1` — `block_begin`
- inputs: 0 ← `initial_parms`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../repeat_end1

#### `/sim_lightning/groupdelete1` — `groupdelete`
- inputs: 0 ← `repeat_begin1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/sim_lightning/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/sim_lightning/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `line1`
- parms: `group` = 0 · `grouptype` = -1 · `snippet` = "@width = 1;" · `bindings` = 0 · `groupbindings` = 0

#### `/sim_lightning/iso_active` — `delete`
- inputs: 0 ← `repeat_begin1`
- parms [defaults: consensus(n=3347)]: `group` = active · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/sim_lightning/calc_prob` — `attribwrangle`
- inputs: 0 ← `iso_active`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `overall_seed` = ƒ`ch("../SEED/seed")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `overall_seed`, `vex_precision`

#### `/sim_lightning/rand_n` — `attribrandomize`
- inputs: 0 ← `calc_prob`
- parms: `group` = root · `name` = N · `distribution` = uniformball · `useconeangle` = "on" · `coneangle` = ƒ`ch("../../coneangle")` · `usepowerbias` = "on" · `powerbias` = ƒ`ch("../../powerbias")` · `directionattrib` = N · `valuetype` = "float" · `values` = 4 · `seed` = ƒ`ch("../SEED/seed") * detail("../repeat_begin1_metadata1", "iteration", 0) +12367` · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/sim_lightning/rand_pscale` — `attribrandomize`
- inputs: 0 ← `rand_n`
- parms: `group` = root · `name` = pscale · `operation` = mult · `distribution` = ramp · `dimensions` = 1 · `usefit0to` = "on" · `fit0to` = ƒ`ch("../../pscale_fit0to")` · `usefit1to` = "on" · `fit1to` = ƒ`ch("../../pscale_fit1to1")` · `ramp` = ƒ`ch("../../rand_pscale_ramp")` · `valuetype` = "float" · `values` = 4 · `seed` = ƒ`ch("../SEED/seed") * detail("../repeat_begin1_metadata1", "iteration", 0) +12367` · `ramp1pos` = ƒ`ch("../../rand_pscale_ramp1pos")` · `ramp1value` = ƒ`ch("../../rand_pscale_ramp1value")` · `ramp1interp` = ƒ`ch("../../rand_pscale_ramp1interp")` · `ramp2pos` = ƒ`ch("../../rand_pscale_ramp2pos")` · `ramp2value` = ƒ`ch("../../rand_pscale_ramp2value")` · `ramp2interp` = ƒ`ch("../../rand_pscale_ramp2interp")` · `ramp3pos` = ƒ`ch("../../rand_pscale_ramp3pos")` · `ramp3value` = ƒ`ch("../../rand_pscale_ramp3value")` · `ramp3interp` = ƒ`ch("../../rand_pscale_ramp3interp")` · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1 · `ramp4pos` = ƒ`ch("../../rand_pscale_ramp4pos")` · `ramp4value` = ƒ`ch("../../rand_pscale_ramp4value")` · `ramp4interp` = ƒ`ch("../../rand_pscale_ramp4interp")` · `ramp5pos` = ƒ`ch("../../rand_pscale_ramp5pos")` · `ramp5value` = ƒ`ch("../../rand_pscale_ramp5value")` · `ramp5interp` = ƒ`ch("../../rand_pscale_ramp5interp")`

#### `/sim_lightning/rand_width` — `attribrandomize`
- inputs: 0 ← `rand_pscale`
- parms: `group` = root · `name` = width · `operation` = mult · `distribution` = ramp · `dimensions` = 0 · `usefit0to` = "on" · `fit0to` = ƒ`ch("../../width_fit0to")` · `usefit1to` = "on" · `fit1to` = ƒ`ch("../../width_fit1to1")` · `ramp` = ƒ`ch("../../ramp_rand_width")` · `valuetype` = "float" · `values` = 4 · `seed` = 1582 · `ramp1pos` = ƒ`ch("../../ramp_rand_width1pos")` · `ramp1value` = ƒ`ch("../../ramp_rand_width1value")` · `ramp1interp` = ƒ`ch("../../ramp_rand_width1interp")` · `ramp2pos` = ƒ`ch("../../ramp_rand_width2pos")` · `ramp2value` = ƒ`ch("../../ramp_rand_width2value")` · `ramp2interp` = ƒ`ch("../../ramp_rand_width2interp")` · `ramp3pos` = ƒ`ch("../../ramp_rand_width3pos")` · `ramp3value` = ƒ`ch("../../ramp_rand_width3value")` · `ramp3interp` = ƒ`ch("../../ramp_rand_width3interp")` · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1 · `ramp4pos` = ƒ`ch("../../ramp_rand_width4pos")` · `ramp4value` = ƒ`ch("../../ramp_rand_width4value")` · `ramp4interp` = ƒ`ch("../../ramp_rand_width4interp")` · `ramp5pos` = ƒ`ch("../../ramp_rand_width5pos")` · `ramp5value` = ƒ`ch("../../ramp_rand_width5value")` · `ramp5interp` = ƒ`ch("../../ramp_rand_width5interp")`

#### `/sim_lightning/copytopoints1` — `copytopoints`
- inputs: 0 ← `attribwrangle1`; 1 ← `rand_width`
- parms [defaults: consensus(n=54)]: `targetgroup` = root · `setpt` = "*,^v,^Alpha, ^width" · `mulpt` = "Alpha, width "

#### `/sim_lightning/resample2` — `resample`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../resample1/length")` · `dosegs` = "off" · `segs` = 10 · `docurveuattr` = "on"

#### `/sim_lightning/active` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/sim_lightning/merge3` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `active`

#### `/sim_lightning/repeat_end1` — `block_end`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../../iterations")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../repeat_begin1 · `templatepath` = ""

#### `/sim_lightning/merge4` — `merge`
- inputs: 0 ← `ray5`; 1 ← `repeat_end1`

#### `/sim_lightning/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge4`
- parms: `ptdel` = N

#### `/sim_lightning/create_line_noise` — `attribvop`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../line_freq1")` ƒ`ch("../../line_freq2")` ƒ`ch("../../line_freq3")` ƒ`ch("../../line_freq4")` · `amp` = ƒ`ch("../../line_amp")` · `rough` = ƒ`ch("../../line_rough")` · `flow` = ƒ`ch("../../line_flow")` · `flowrate` = ƒ`ch("../../line_flowrate")` · `advect` = ƒ`ch("../../line_line_advect")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `input2`, `freq`, `amp`, `rough`, `flow`, `flowrate`, `advect`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/sim_lightning/polywire1` — `polywire` [template]
- inputs: 0 ← `create_line_noise`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`@width` · `jointcorrect` = "off" · `maxscale` = 100 · `div` = 6 · `segs` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/sim_lightning/create_surf_noise` — `attribvop`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../freq1")` ƒ`ch("../../freq2")` ƒ`ch("../../freq3")` ƒ`ch("../../freq4")` · `amp` = ƒ`ch("../../amp")` · `rough` = ƒ`ch("../../rough")` · `maxoctave` = ƒ`ch("../../maxoctave")` · `flow` = ƒ`ch("../../flow")` · `flowrate` = ƒ`ch("../../flowrate")` · `advect` = ƒ`ch("../../advect")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `input2`, `freq`, `amp`, `rough`, `maxoctave`, `flow`, `flowrate`, `advect`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/sim_lightning/attribvop1` — `attribvop`
- inputs: 0 ← `create_surf_noise`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `color_ramp` = ƒ`ch("../../color_ramp")` · `color_ramp1pos` = ƒ`ch("../../color_ramp1pos")` · `color_ramp1c` = ƒ`ch("../../color_ramp1cr")` ƒ`ch("../../color_ramp1cg")` ƒ`ch("../../color_ramp1cb")` · `color_ramp1interp` = ƒ`ch("../../color_ramp1interp")` · `color_ramp2pos` = ƒ`ch("../../color_ramp2pos")` · `color_ramp2c` = ƒ`ch("../../color_ramp2cr")` ƒ`ch("../../color_ramp2cg")` ƒ`ch("../../color_ramp2cb")` · `color_ramp2interp` = ƒ`ch("../../color_ramp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `color_ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/sim_lightning/color1` — `color`
- inputs: 0 ← `attribvop1`
- parms: `color` = 0.40859997272491455 0.7645920515060425 0.8999999761581421 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sim_lightning/cache1` — `cache`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1)]: `anyframe` = "on" · `maxframes` = 240 · `range` = ƒ`$FSTART` ƒ`$FEND` 1 · `index` = ƒ`$F` · `param` = i · `indextime` = "on" · `loadmethod` = "needed" · `clearonchange` = "on" · `cachepoints` = "off" · `blendpos` = "off" · `reload` = 0 · `clear` = 0 · `clearframe` = 0

#### `/sim_lightning/OUT` — `null` [display, render]
- inputs: 0 ← `cache1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sim_lightning/SEED` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `standardfolder` = 0 0 · `seed` = 5
- spare parms: `copyinput`, `cacheinput`, `seed`

#### `/sim_lightning/repeat_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../repeat_end1

### Network `/sim_lightning/popnet` (5 nodes, context Dop)


#### `/sim_lightning/popnet/popobject` — `popobject`
- parms: `createframe` = ƒ`ch(opcreator(".")+"/startframe")` · `friction` = 0

#### `/sim_lightning/popnet/source_first_input` — `popsource::2.0`
- parms: `usecontextgeo` = "first" · `removeoverlap` = "none" · `constantrate` = 4 · `life` = 0.4 · `lifevar` = 0.2 · `jittermethod` = "topology" · `initvel` = "add" · `inheritvel` = 2 · `var` = 4 4 4

#### `/sim_lightning/popnet/wire_pops_into_here` — `merge`
- inputs: 0 ← `source_first_input`
- parms: `activation` = ƒ`constant()` · `activationrules` = 0 · `affectortype` = "ordered" · `relationship` = SIM_RelationshipCollide

#### `/sim_lightning/popnet/popsolver` — `popsolver::2.0`
- inputs: 0 ← `popobject`; 2 ← `wire_pops_into_here`
- parms: `hitattribute` = "off"

#### `/sim_lightning/popnet/output` — `output` [display]
- inputs: 0 ← `popsolver`
- parms: `f` = ƒ`$FSTART` ƒ`$FEND` 1

### Network `/sim_lightning/create_line_noise` (17 nodes, context Vop)


#### `/sim_lightning/create_line_noise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/sim_lightning/create_line_noise/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Input Number 2" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/multiply2` — `multiply`
- inputs: 0 ← `geometryvopglobal1` (out 10); 1 ← `input2`

#### `/sim_lightning/create_line_noise/vectohvec1` — `vectohvec`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply2`
- parms [defaults: consensus(n=4)]: `vec` = 0 0 0 · `fval4` = 0

#### `/sim_lightning/create_line_noise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 1 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/bind2` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = id · `parmtype` = "int" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/sim_lightning/create_line_noise/random1` — `random`
- inputs: 0 ← `bind2`
- parms [defaults: consensus(n=6)]: `signature` = i4d · `pos` = 0 · `pos_i` = 0 · `pos_v1d` = 0 0 0 · `pos_p1d` = 0 0 0 · `pos_n1d` = 0 0 0 · `pos_c1d` = 0 0 0 · `pos_v41d` = 0 0 0 0 · `pos_uf1d` = 0 · `pos_uv1d` = 0 0 0 · `pos_up1d` = 0 0 0 · `pos_un1d` = 0 0 0 · `pos_uc1d` = 0 0 0 · `roundtoint` = "on"

#### `/sim_lightning/create_line_noise/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_line_noise/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `vectohvec1`; 1 ← `freq`; 2 ← `random1`; 3 ← `amp`; 4 ← `rough`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = vp · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/sim_lightning/create_line_noise/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aaflownoise1`

#### `/sim_lightning/create_line_noise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

#### `/sim_lightning/create_line_noise/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = blend · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/sim_lightning/create_line_noise/multiply1` — `multiply`
- inputs: 0 ← `bind1`; 1 ← `add1`

### Network `/sim_lightning/create_surf_noise` (18 nodes, context Vop)


#### `/sim_lightning/create_surf_noise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/sim_lightning/create_surf_noise/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Input Number 2" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/multiply2` — `multiply`
- inputs: 0 ← `geometryvopglobal1` (out 10); 1 ← `input2`

#### `/sim_lightning/create_surf_noise/vectohvec1` — `vectohvec`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply2`
- parms [defaults: consensus(n=4)]: `vec` = 0 0 0 · `fval4` = 0

#### `/sim_lightning/create_surf_noise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float4" · `floatdef` = 0 · `float3def` = 0 0 0 · `float4def` = 10 10 10 10 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/bind2` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = id · `parmtype` = "int" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/sim_lightning/create_surf_noise/random1` — `random`
- inputs: 0 ← `bind2`
- parms [defaults: consensus(n=6)]: `signature` = i4d · `pos` = 0 · `pos_i` = 0 · `pos_v1d` = 0 0 0 · `pos_p1d` = 0 0 0 · `pos_n1d` = 0 0 0 · `pos_c1d` = 0 0 0 · `pos_v41d` = 0 0 0 0 · `pos_uf1d` = 0 · `pos_uv1d` = 0 0 0 · `pos_up1d` = 0 0 0 · `pos_un1d` = 0 0 0 · `pos_uc1d` = 0 0 0 · `roundtoint` = "on"

#### `/sim_lightning/create_surf_noise/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/sim_lightning/create_surf_noise/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `vectohvec1`; 1 ← `freq`; 2 ← `random1`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = vp · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 10 10 10 10 · `amp` = 0.1 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/sim_lightning/create_surf_noise/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aaflownoise1`

#### `/sim_lightning/create_surf_noise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

#### `/sim_lightning/create_surf_noise/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = blend · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/sim_lightning/create_surf_noise/multiply1` — `multiply`
- inputs: 0 ← `bind1`; 1 ← `add1`

### Network `/sim_lightning/attribvop1` (4 nodes, context Vop)


#### `/sim_lightning/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/sim_lightning/attribvop1/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = curveu · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/sim_lightning/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `parmname` = color_ramp · `parmlabel` = "Color Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/sim_lightning/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/null1` (2 nodes, context Sop)


#### `/null1/control1` — `control` [display, render]
- parms [defaults: consensus(n=3)]: `usecolor` = ƒ`ch("../use_dcolor")` · `color` = ƒ`ch("../dcolorr")` ƒ`ch("../dcolorg")` ƒ`ch("../dcolorb")` · `size` = ƒ`ch("../geosizex")` ƒ`ch("../geosizey")` ƒ`ch("../geosizez")` · `t` = ƒ`ch("../geocenterx")` ƒ`ch("../geocentery")` ƒ`ch("../geocenterz")` · `r` = ƒ`ch("../georotatex")` ƒ`ch("../georotatey")` ƒ`ch("../georotatez")` · `scale` = ƒ`ch("../geoscale")` · `displayicon` = ƒ`ch("../displayicon")` · `controltype` = ƒ`ch("../controltype")` · `orientation` = ƒ`ch("../orientation")` · `shadedmode` = ƒ`ch("../shadedmode")` · `packed` = "on" · `numsnappoints` = 0

#### `/null1/point1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

### Network `/geom_source` (3 nodes, context Sop)


#### `/geom_source/sphere1` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = 0.5 · `orient` = "y" · `freq` = 5 · `rows` = 10 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/geom_source/normal1` — `normal`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "off"

#### `/geom_source/OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ground` (1 nodes, context Sop)


#### `/ground/grid1` — `grid` [display, render]
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 100 100 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 10 · `cols` = 10

### Network `/chops` (3 nodes, context Chop)


#### `/chops/noise1` — `noise` [render]
- extra files (locked/stashed data?): noise1.chop
- parms [defaults: consensus(n=3)]: `function` = "sparse" · `seed` = 1 · `period` = 1 · `harmon` = 3 · `spread` = 2 · `rough` = 0.5 · `exp` = 1 · `numint` = 2 · `amp` = 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `trans` = 0 0 0 · `rotate` = 0 0 0 · `scale` = 1 1 1 · `pivot` = 0 0 0 · `constraint` = "none" · `constrstart` = 0 · `constrend` = 0 · `constrmean` = 0 · `normal` = "on" · `channelname` = chan1 · `range` = "full" · `start` = 0 · `end` = 10 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../.. · `gcolor` = 0.8999999761581421 0.44999998807907104 0 · `gcolorstep` = 0.05

#### `/chops/math1` — `math`
- inputs: 0 ← `noise1`
- extra files (locked/stashed data?): math1.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 1 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 20 30 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../.. · `gcolor` = 0.44999998807907104 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/NOISE_O1_out` — `null` [display]
- inputs: 0 ← `math1`
- extra files (locked/stashed data?): NOISE_O1_out.chop
- parms: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

## Code (wrangles, Python, multi-line strings) in full

### `/sim_lightning/calc_dir` · `snippet` (attribwrangle)
```c
@N = point(1, "P", @ptnum) - @P;    
```

### `/sim_lightning/initial_parms` · `snippet` (attribwrangle)
```c
@group_active = 1;
@prob = fit(chramp("ramp_prob", @curveu),0, 1, ch("min_prob"), ch("max_prob"));
@width = fit(chramp("ramp_width", @curveu),0, 1, ch("min_width"), ch("max_width"));
@pscale = fit(chramp("ramp_pscale", @curveu),0, 1, ch("min_pscale"), ch("max_pscale"));
@blend = fit(chramp("ramp_blend", @curveu),0, 1, ch("min_blend"), ch("max_blend"));
```

### `/sim_lightning/calc_prob` · `snippet` (attribwrangle)
```c
@group_root = rand(@ptnum + @id * ch("overall_seed") * detail("../repeat_begin1_metadata1", "iteration")) < @prob;
```
