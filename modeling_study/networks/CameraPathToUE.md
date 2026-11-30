# CameraPathToUE 1.0 — network description

- source: `U:/Git/AssetBashTools/Obj/Utilities/AB.CameraPathToUE.1.0.hda`
- extracted: `C:/abtmp/mx/CameraPathToUE_1.0/AB_8_8Object_1CameraPathToUE_8_81.0`
- operator: `AB::CameraPathToUE::1.0` label "AB Camera to Unreal"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 34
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
- `CurveInput` "Curve Input" oppath · default `../../../DS_Road/MainRoadCurveOut1`
- `startnode` "Export Camera" oplist · default `/obj/UT_CameraPathToUE1/cameraExport/camExport` · scripted menureplace: `opmenu -l -a rop/_CamPath startnode`
- `execute` "Save to Disk" button · default `0`
- `trange` "Valid Frame Range" ordinal · default `on` · menu: 0 `off` Render Current Frame, 1 `normal` Render Frame Range, 2 `on` Render Frame Range Only (Strict)
- `f` "Start/End/Inc" float size 3 · default `[ $FSTART hscript-expr ] [ $FEND hscript-expr ] 1` · range `0 10`
- `take` "Render with Take" string · default `_current_` · scripted menu: `opmenu -l -a rop/_CamPath take`
- `sopoutput` "Output File" file · default `$JOB/UnrealData/$OS.fbx` · scripted menureplace: `opmenu -l -a rop/_CamPath sopoutput`

## Node type census

`add` 4, `null` 3, `subnet` 2, `cam` 2, `file` 2, `xform` 2, `chopnet` 2, `control` 2, `object` 1, `vopchop` 1, `gettransformchannels` 1, `makexform` 1, `multiply` 1, `settransformchannels` 1, `constant` 1, `export` 1, `geo` 1, `object_merge` 1, `constraintgetworldspace` 1, `constraintpath` 1, `ropnet` 1, `filmboxfbx` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (4 nodes, context Sop)


#### `/cameraExport` — `subnet`

#### `/CameraCurve` — `geo` [display]
- parms [defaults: consensus(n=15)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `shop_materialpath` = "" · `shop_materialopts` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `vport_onionskin` = "off" · `RS_objprop_switcher` = 0 0 0 0 0 0 0 0 · `RS_campropshapes_switcher` = 0 0 0 0 0 0 · `RS_objpro_sep00` =  · `RS_objpro_sep0a` =  · `RS_objpro_sep0b` =  · `RS_objprop_mb_deformSteps` = "-1" · `RS_objpro_sep0c` =  · `RS_objprop_inst_mode` = "insPointClouds" · `RS_objprop_inst_mb` = "insMBFull" · `RS_objprop_inst_lightShader` = "insLightsShared" · `RS_objprop_attr_detail_sep` =  · `RS_objpro_sep5a` =  · `RS_objprop_proxy_preview` = "proxyPrevBB" · `RS_objpro_sep5b` =  · `RS_objprop_proxy_materials` = "proxyMatProxy" · `RS_objprop_proxy_overrideList` = 0 · `RS_objpro_sep5c` =  · `RS_objpro_sep5d` =  · `RS_objpro_sep1a` =  · `RS_objpro_sep1b` =  · `RS_objpro_sep1c` =  · `RS_objpro_sep1d` =  · `RS_objprop_rstess_rule` = "ccLoop" · `RS_objpro_sepTessellationDisplacement` =  · `RS_objpro_sep4b` =  · `RS_objprop_strands_type` = "RS_STRAND_SHAPE_STRIP" · `RS_objprop_volume_type` = "vOpenVDB"
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `shop_materialpath`, `shop_materialopts`, `tdisplay`, `display`, `viewportlod`, `vm_rendervisibility`, `vm_rendersubd`, `vm_subdstyle`, `vm_subdgroup`, `vm_osd_quality`, `vm_osd_vtxinterp`, `vm_osd_fvarinterp`, `categories`, `reflectmask`, `refractmask`, `lightmask`, `lightcategories`, `vm_lpetag`, `vm_volumefilter`, `vm_volumefilterwidth`, `vm_matte`, `vm_rayshade`, `geo_velocityblur`, `geo_accelattribute`, `vm_shadingquality`, `vm_flatness`, `vm_raypredice`, `vm_curvesurface`, `vm_rmbackface`, `shop_geometrypath`, `vm_forcegeometry`, `vm_rendersubdcurves`, `vm_renderpoints`, `vm_renderpointsas`, `vm_usenforpoints`, `vm_pointscale`, `vm_pscalediameter`, `vm_metavolume`, `vm_coving`, `vm_materialoverride`, `vm_overridedetail`, `vm_procuseroottransform`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `vport_shadeopen`, `vport_displayassubdiv`, `vport_onionskin`, `RS_objpro_first`, `RS_objprop_ID`, `RS_objprop_CryptoID`, `RS_objprop_CryptoMatID_AllMat`, `RS_objpro_sep00`, `RS_objprop_ngons_enable`, `RS_objprop_ngons_tessMode`, `RS_objprop_ngons_avoidDegen`, `RS_objprop_normals_normalize`, `RS_objpro_sep0a`, `RS_objprop_renderAsHair`, `RS_objprop_defaultHairWidth`, `RS_objprop_hairHalfThickness`, `RS_objpro_sep0b`, `RS_objprop_mb_trans`, `RS_objprop_mb_def`, `RS_objprop_mb_points`, `RS_objprop_mb_def_use_v`, `RS_objprop_mb_v_attr`, `RS_objprop_mb_deformSteps`, `RS_objprop_mb_fd_scale`, `RS_objprop_mb_offset`, `RS_objpro_sep0c`, `RS_objprop_renderSOPsubnets`, `RS_objprop_tess_enable`, `RS_objprop_tess_u`, `RS_objprop_tess_v`, `RS_objprop_tess_trim`, `RS_objprop_inst_mode`, `RS_objprop_inst_mb`, `RS_objprop_inst_lightShader`, `RS_objprop_inst_universalIF`, `RS_objprop_inst_ignorePivot`, `RS_objprop_inst_fileOverride`, `RS_objprop_inst_packed`, `RS_objprop_inst_PackedPrimInstancing`, `RS_objprop_inst_subnetInstancing`, `RS_objprop_attr_auto`, `RS_objprop_attr_vertex`, `RS_objprop_attr_points`, `RS_objprop_attr_primitives`, `RS_objprop_attr_detail`, `RS_objprop_attr_detail_sep`, `RS_objprop_pckattr_promotion`, `RS_objprop_pckattr_replace`, `RS_objprop_pckattr_mult`, `RS_objprop_pckattr_add`, `RS_objprop_tracesets_enabled`, `RS_objprop_tracesets_reflection`, `RS_objprop_tracesets_refraction`, `RS_objprop_tracesets_sss`, `RS_objprop_ipr_forceMeshUpdate`, `RS_objpro_label5`, `RS_objprop_proxy_enable`, `RS_objprop_proxy_file`, `RS_objpro_sep5a`, `RS_objprop_proxy_preview`, `RS_objprop_proxy_prevPercent`, `RS_objprop_proxy_prevLines`, `RS_objprop_proxy_prevAnimated`, `RS_objpro_sep5b`, `RS_objprop_proxy_materials`, `RS_objprop_proxy_override`, `RS_objprop_proxy_overrideList`, `RS_objprop_proxy_overrideListFrom_#`, `RS_objprop_proxy_overrideListTo_#`, `RS_objpro_sep5c`, `RS_objprop_proxy_elements_mesh`, `RS_objprop_proxy_elements_volume`, `RS_objprop_proxy_elements_light`, `RS_objprop_proxy_elements_proxy`, `RS_objpro_sep5d`, `RS_objprop_proxy_ovrID`, `RS_objprop_proxy_ovrVis`, `RS_objprop_proxy_ovrTess`, `RS_objprop_proxy_ovrTraceS`, `RS_objprop_proxy_ovrUserData`, `RS_objpro_label1o`, `MESHFLAG_PRIMARYRAYVISIBLE`, `MESHFLAG_SECONDARYRAYVISIBLE`, `RS_objpro_sep1a`, `MESHFLAG_SHADOWCASTER`, `MESHFLAG_SHADOWRECEIVER`, `MESHFLAG_NOSELFSHADOW`, `MESHFLAG_AOCASTER`, `RS_objpro_sep1b`, `MESHFLAG_REFLECTIONVISIBLE`, `MESHFLAG_REFRACTIONVISIBLE`, `MESHFLAG_REFLECTIONCASTER`, `MESHFLAG_REFRACTIONCASTER`, `RS_objpro_sep1c`, `MESHFLAG_FGVISIBLE`, `MESHFLAG_GIVISIBLE`, `MESHFLAG_CAUSTICVISIBLE`, `RS_objpro_sep1d`, `MESHFLAG_FGCASTER`, `MESHFLAG_FORCEBRUTEFORCEGI`, `MESHFLAG_GICASTER`, `MESHFLAG_CAUSTICCASTER`, `MESHFLAG_CAUSTICSRECEIVER`, `RS_objpro_label2`, `RS_objprop_rstess_enable`, `RS_objprop_rstess_rule`, `RS_objprop_rstess_ssadaptive`, `RS_objprop_rstess_smoothsub`, `RS_objprop_rstess_triQuads`, `RS_objprop_rstess_melenght`, `RS_objprop_rstess_maxsubd`, `RS_objprop_rstess_ooftf`, `RS_objprop_rstess_looft`, `RS_objprop_rstess_looftSubd`, `RS_objprop_rstess_smooth`, `RS_objprop_rstess_smoothBound`, `RS_objpro_sepTessellationDisplacement`, `RS_objpro_label3`, `RS_objprop_displace_enable`, `RS_objprop_displace_max`, `RS_objprop_displace_scale`, `RS_objprop_displace_autob`, `RS_objpro_label4`, `RS_objprop_matte_enable`, `RS_objprop_matte_showbackg`, `RS_objprop_matte_applysec`, `RS_objprop_matte_abyml`, `RS_objprop_matte_includePM`, `RS_objprop_matte_alpha`, `RS_objprop_matte_reflscale`, `RS_objprop_matte_refrscale`, `RS_objprop_matte_diffscale`, `RS_objpro_sep4b`, `RS_objprop_matte_shadowenable`, `RS_objprop_matte_shadowsFromM`, `RS_objprop_matte_shadowalpha`, `RS_objprop_matte_shadowcolor`, `RS_objprop_matte_shadowtrans`, `RS_objpro_label6`, `RS_objprop_strands_enable`, `RS_objprop_strands_type`, `RS_objprop_strands_maxSubd`, `RS_objprop_strands_scale`, `RS_objprop_strands_scaleMult`, `RS_objprop_strands_ignorePScale`, `RS_objprop_strands_useCamera`, `RS_objpro_label10`, `RS_objprop_particles_enable`, `RS_objprop_particles_ignoreScale`, `RS_objprop_particles_scale`, `RS_objprop_particles_scaleMult`, `RS_objpro_label7`, `RS_objprop_volume_enable`, `RS_objprop_volume_type`, `RS_objprop_volume_filterN`, `RS_objprop_volume_filterDeg`, `RS_objprop_volume_filterDegThr`, `RS_objprop_volume_cleanBackg`, `RS_objprop_volume_v`, `RS_objprop_volume_vx`, `RS_objprop_volume_vy`, `RS_objprop_volume_vz`, `RS_objprop_volume_vs`, `RS_objpro_last`

#### `/cameraAnim` — `subnet` [display]

#### `/rop` — `ropnet`
- parms [defaults: consensus(n=2)]: `execute` = 0 · `renderdialog` = 0

### Network `/cameraExport` (2 nodes, context Sop)


#### `/cameraExport/camExport` — `cam` [display]
- parms [defaults: consensus(n=2)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`lock(1)` ƒ`lock(1)` ƒ`lock(1)` · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = ƒ`lock(1)` · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `focal` = 22
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `tdisplay`, `display`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `iconscale`, `res`, `resMenu`, `aspect`, `projection`, `vm_lensshader`, `focal`, `focalunits`, `aperture`, `orthowidth`, `near`, `far`, `vm_bgenable`, `vm_background`, `win`, `winsize`, `winmask`, `cropl`, `cropr`, `cropb`, `cropt`, `cropmask`, `shutter`, `focus`, `fstop`, `vm_bokeh`, `vm_bokehfile`, `vm_bokehrotation`

#### `/cameraExport/chopnet1` — `chopnet`

### Network `/cameraExport/camExport` (3 nodes, context Sop)


#### `/cameraExport/camExport/camOrigin` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

#### `/cameraExport/camExport/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = defcam.bgeo · `index` = ƒ`$FF-ch("f1")`

#### `/cameraExport/camExport/xform1` — `xform` [display, render]
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`property("../iconscale", 1)`

### Network `/cameraExport/chopnet1` (3 nodes, context Chop)


#### `/cameraExport/chopnet1/object1` — `object` [render]
- extra files (locked/stashed data?): object1.chop
- parms [defaults: consensus(n=1)]: `targetpath` = ../../../cameraAnim/cam1 · `referencepath` = "" · `usereflength` = "off" · `compute` = "fullxform" · `rOrd` = "xyz" · `bearingref` = "z" · `bearing` = 0 0 1 · `tscope` = tx ty tz · `nameformat` = "channel" · `samplerate` = 30 · `range` = "full" · `start` = 0 · `end` = 10 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/cameraExport/chopnet1/vopchop1` — `vopchop`
- inputs: 0 ← `object1`
- extra files (locked/stashed data?): vopchop1.chop
- parms [defaults: consensus(n=1)]: `vex_name` = chan0 · `vex_count` = 1 · `vex_iterate` = "over_trs" · `vex_iterate_step` = 3 · `vex_iterate_names` = "px py pz" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_precision` = auto · `vex_align` = "none" · `vex_range` = "full" · `vex_start` = 0 · `vex_end` = 10 · `vex_rate` = 30 · `vex_num_threads` = "none" · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../.. · `gcolor` = 0.44999998807907104 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/cameraExport/chopnet1/export1` — `export` [display]
- inputs: 0 ← `vopchop1`
- extra files (locked/stashed data?): export1.chop
- parms [defaults: consensus(n=1)]: `channels` = * · `nodepath` = ../../camExport · `path` = "t[xyz] r[xyz]" · `active` = "on" · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../.. · `gcolor` = 0 0.8999999761581421 0 · `gcolorstep` = 0.05

### Network `/cameraExport/chopnet1/vopchop1` (5 nodes, context Chop)


#### `/cameraExport/chopnet1/vopchop1/gettransformchannels1` — `gettransformchannels`
- parms [defaults: consensus(n=1)]: `input_index` = 0 · `C` = -1 · `I` = -1

#### `/cameraExport/chopnet1/vopchop1/const1` — `constant` [display, render]
- parms [defaults: consensus(n=6)]: `consttype` = "float" · `floatdef` = 100 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `parmuniform` = "on" · `constname` = Value · `constlabel` = Constant

#### `/cameraExport/chopnet1/vopchop1/makexform1` — `makexform`
- inputs: 4 ← `const1`
- parms [defaults: consensus(n=1)]: `trs` = 0 · `xyz` = 0 · `trans` = 0 0 0 · `rot` = 0 0 0 · `scale` = 1 1 1 · `shear` = 0 0 0 · `pivot` = 0 0 0 · `pivotrotate` = 0 0 0

#### `/cameraExport/chopnet1/vopchop1/multiply1` — `multiply`
- inputs: 0 ← `gettransformchannels1` (out 3); 1 ← `makexform1`

#### `/cameraExport/chopnet1/vopchop1/settransformchannels1` — `settransformchannels`
- inputs: 3 ← `multiply1`
- parms [defaults: consensus(n=1)]: `signature` = default · `trans` = 0 0 0 · `rot` = 0 0 0 · `scale` = 1 1 1

### Network `/CameraCurve` (2 nodes, context Sop)


#### `/CameraCurve/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ƒ`chsop("../../CurveInput")`

#### `/CameraCurve/CamPath` — `null` [display, render]
- inputs: 0 ← `object_merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/cameraAnim` (3 nodes, context Sop)


#### `/cameraAnim/cam` — `null` [display]
- parms: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `tdisplay` = "off" · `display` = 1 · `renderspace` = "off" · `use_dcolor` = "on" · `dcolor` = 0 0.75 0 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `geoscale` = 1 · `geosize` = 1 1 1 · `geocenter` = 0 0 0 · `georotate` = 0 0 0 · `displayicon` = "icon" · `controltype` = "null" · `geocustom` = "" · `orientation` = "xyz" · `shadedmode` = "off" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `shop_materialpath` = "" · `shop_materialopts` = 0

#### `/cameraAnim/cam1` — `cam` [display]
- inputs: 0 ← `cam`
- parms [defaults: consensus(n=2)]: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`lock(1)` ƒ`lock(1)` ƒ`lock(1)` · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = ƒ`lock(1)` · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "on" · `constraints_path` = constraints · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `tdisplay` = "off" · `display` = 1 · `use_dcolor` = "off" · `dcolor` = 1 1 1 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `RS_camprop_switcher` = 0 0 0 0 0 · `RS_campro_projection` = "houdini_camera" · `RS_campro_sep1b` =  · `RS_campro_sep2` =  · `RS_campro_sep3` =  · `RS_campro_stereoMode` = "side_by_side" · `RS_campro_sep3b` =  · `RS_campro_sep5` =  · `RS_campro_sep6` =  · `RS_campro_sep7` =  · `RS_campro_dofBokehNorm` = "1" · `RS_campro_sep8` =  · `RS_campro_sep9` =  · `RS_campro_ocioSwitcher` = 0 · `RS_campro_lutSwitcher` = 0 · `RS_campro_colorSwitcher` = 0 · `RS_campro_colorCurvesSwitcher` = 0 · `RS_campro_bloomSwitcher` = 0 · `RS_campro_bloomTintSwicther` = 0 · `RS_campro_flareSwitcher` = 0 · `RS_campro_flareTintSwitcher` = 0 · `RS_campro_streakSwitcher` = 0 · `RS_campro_sep10` = 
- spare parms: `xOrd`, `rOrd`, `t`, `r`, `s`, `p`, `pr`, `scale`, `pre_xform`, `keeppos`, `childcomp`, `constraints_on`, `constraints_path`, `lookatpath`, `lookupobjpath`, `lookup`, `pathobjpath`, `roll`, `pos`, `uparmtype`, `pathorient`, `up`, `bank`, `tdisplay`, `display`, `use_dcolor`, `dcolor`, `picking`, `pickscript`, `caching`, `iconscale`, `res`, `resMenu`, `aspect`, `projection`, `vm_lensshader`, `focal`, `focalunits`, `aperture`, `orthowidth`, `near`, `far`, `vm_bgenable`, `vm_background`, `win`, `winsize`, `winmask`, `cropl`, `cropr`, `cropb`, `cropt`, `cropmask`, `fgimage`, `shutter`, `focus`, `fstop`, `vm_bokeh`, `vm_bokehfile`, `vm_bokehrotation`, `RS_campro_first`, `RS_campro_label0`, `RS_campro_projection`, `RS_campro_sep1b`, `RS_campro_label1`, `RS_campro_fisheyeHScale`, `RS_campro_fisheyeVScale`, `RS_campro_fisheyeFOV`, `RS_campro_sep2`, `RS_campro_label2`, `RS_campro_cylHFOV`, `RS_campro_cylVFOV`, `RS_campro_cylOrtho`, `RS_campro_cylOrthoHeight`, `RS_campro_sep3`, `RS_campro_label3`, `RS_campro_stereoMode`, `RS_campro_stereoSeparation`, `RS_campro_stereoFocus`, `RS_campro_stereoFocusCam`, `RS_campro_stereoFocusDist`, `RS_campro_stereoHFov`, `RS_campro_stereoVFov`, `RS_campro_sep3b`, `RS_campro_mbDisable`, `RS_campro_label4`, `RS_campro_dofEnable`, `RS_campro_sep5`, `RS_campro_dofUseHoudiniCamera`, `RS_campro_dofLegacyTechnique`, `RS_campro_dofDistance`, `RS_campro_dofCoC`, `RS_campro_dofPower`, `RS_campro_dofApect`, `RS_campro_sep6`, `RS_campro_dofBladesCount`, `RS_campro_dofBladesAngle`, `RS_campro_sep7`, `RS_campro_dofBokeh`, `RS_campro_dofBokehNorm`, `RS_campro_dofBokehImage`, `RS_campro_label5`, `RS_campro_PyCamEnable`, `RS_campro_sep8`, `RS_campro_label5b`, `RS_campro_PyCamISO`, `RS_campro_PyCamShutter`, `RS_campro_PyCamfstop`, `RS_campro_PyCamWPoint`, `RS_campro_PyCamVignetting`, `RS_campro_sep9`, `RS_campro_label5c`, `RS_campro_PyCamOverExp`, `RS_campro_PyCamAllowDesat`, `RS_campro_PyCamCrushT`, `RS_campro_PyCamCrushA`, `RS_campro_PyCamSaturation`, `RS_campro_label7`, `RS_campro_enablePFX`, `RS_campro_applyPFX`, `RS_campro_ocioDisplay`, `RS_campro_ocioView`, `RS_campro_lutEnable`, `RS_campro_lutFile`, `RS_campro_lutBeforeCM`, `RS_campro_lutIsLog`, `RS_campro_lutStrength`, `RS_campro_colorEnable`, `RS_campro_colorExposure`, `RS_campro_colorContrast`, `RS_campro_colorCurvesR`, `RS_campro_colorCurvesG`, `RS_campro_colorCurvesB`, `RS_campro_colorCurvesRGB`, `RS_campro_bloomEnable`, `RS_campro_bloomThreshold`, `RS_campro_bloomSoftness`, `RS_campro_bloomIntensity`, `RS_campro_bloomTint1`, `RS_campro_bloomTint2`, `RS_campro_bloomTint3`, `RS_campro_bloomTint4`, `RS_campro_bloomTint5`, `RS_campro_flareEnable`, `RS_campro_flareThreshold`, `RS_campro_flareSoftness`, `RS_campro_flareChromatic`, `RS_campro_flareSize`, `RS_campro_flareHalo`, `RS_campro_flareIntensity`, `RS_campro_flareTint1`, `RS_campro_flareTint2`, `RS_campro_flareTint3`, `RS_campro_flareTint4`, `RS_campro_flareTint5`, `RS_campro_flareTint6`, `RS_campro_streakEnable`, `RS_campro_streakThreshold`, `RS_campro_streakTail`, `RS_campro_streakSoftness`, `RS_campro_streakNumber`, `RS_campro_streakAngle`, `RS_campro_streakIntensity`, `RS_campro_label6`, `RS_campro_distortionEnable`, `RS_campro_sep10`, `RS_campro_distortionImage`, `RS_campro_last`

#### `/cameraAnim/AXIS` — `null` [display]
- inputs: 0 ← `cam1`
- parms: `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `scale` = 1 · `pre_xform` = 0 · `keeppos` = "off" · `childcomp` = "off" · `constraints_on` = "off" · `constraints_path` = "" · `lookatpath` = "" · `lookupobjpath` = "" · `lookup` = on · `pathobjpath` = "" · `roll` = 0 · `pos` = 0 · `uparmtype` = "arc" · `pathorient` = 1 · `up` = 0 1 0 · `bank` = 0 · `tdisplay` = "off" · `display` = 1 · `renderspace` = "off" · `use_dcolor` = "on" · `dcolor` = 0 0.75 0 · `picking` = "on" · `pickscript` = "" · `caching` = "on" · `geoscale` = 1 · `geosize` = 1 1 1 · `geocenter` = 0 0 0 · `georotate` = 0 0 0 · `displayicon` = "icon" · `controltype` = "null" · `geocustom` = "" · `orientation` = "xyz" · `shadedmode` = "off" · `vport_shadeopen` = "off" · `vport_displayassubdiv` = "off" · `shop_materialpath` = "" · `shop_materialopts` = 0

### Network `/cameraAnim/cam` (2 nodes, context Sop)


#### `/cameraAnim/cam/control1` — `control` [display, render]
- parms [defaults: consensus(n=3)]: `usecolor` = ƒ`ch("../use_dcolor")` · `color` = ƒ`ch("../dcolorr")` ƒ`ch("../dcolorg")` ƒ`ch("../dcolorb")` · `size` = ƒ`ch("../geosizex")` ƒ`ch("../geosizey")` ƒ`ch("../geosizez")` · `t` = ƒ`ch("../geocenterx")` ƒ`ch("../geocentery")` ƒ`ch("../geocenterz")` · `r` = ƒ`ch("../georotatex")` ƒ`ch("../georotatey")` ƒ`ch("../georotatez")` · `scale` = ƒ`ch("../geoscale")` · `displayicon` = ƒ`ch("../displayicon")` · `controltype` = ƒ`ch("../controltype")` · `orientation` = ƒ`ch("../orientation")` · `shadedmode` = ƒ`ch("../shadedmode")` · `packed` = "on" · `numsnappoints` = 0

#### `/cameraAnim/cam/point1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

### Network `/cameraAnim/cam1` (4 nodes, context Sop)


#### `/cameraAnim/cam1/camOrigin` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

#### `/cameraAnim/cam1/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = defcam.bgeo · `index` = ƒ`$FF-ch("f1")`

#### `/cameraAnim/cam1/xform1` — `xform` [display, render]
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`property("../iconscale", 1)`

#### `/cameraAnim/cam1/constraints` — `chopnet`
- parms [defaults: consensus(n=4)]: `chopnet_rate` = ƒ`$FPS*ch("motionsamples")` · `motionsamples` = ƒ`$CHOPMOTIONSAMPLES`
- spare parms: `chopnet_rate`, `motionsamples`

### Network `/cameraAnim/cam1/constraints` (2 nodes, context Chop)


#### `/cameraAnim/cam1/constraints/getworldspace` — `constraintgetworldspace` [render]
- extra files (locked/stashed data?): getworldspace.chop
- parms: `vex_align` = "none" · `vex_name` = "tx ty tz rx ry rz sx sy sz" · `vex_range` = "frame" · `vex_start` = 0 · `vex_end` = 10 · `vex_rate` = ƒ`ch("../chopnet_rate")` · `vex_num_threads` = "none" · `vex_precision` = auto · `vex_edit` = 0 · `vex_reload` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../.. · `gcolor` = 0.8999999761581421 0 0 · `gcolorstep` = 0.05 · `obj_path` = ../..

#### `/cameraAnim/cam1/constraints/path` — `constraintpath`
- inputs: 0 ← `getworldspace`
- extra files (locked/stashed data?): path.chop
- parms: `vex_align` = "none" · `vex_name` = "tx ty tz rx ry rz sx sy sz" · `vex_range` = "frame" · `vex_start` = 0 · `vex_end` = 10 · `vex_rate` = ƒ`ch("../chopnet_rate")` · `vex_num_threads` = "none" · `vex_precision` = auto · `vex_edit` = 0 · `vex_reload` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05 · `soppath` = ../../../../CameraCurve · `uparmtype` = "0" · `pos` = ƒ`$FF/$RFEND` · `lookupmode` = "0" · `upvector` = 0 1 0

### Network `/cameraAnim/AXIS` (2 nodes, context Sop)


#### `/cameraAnim/AXIS/control1` — `control` [display, render]
- parms [defaults: consensus(n=3)]: `usecolor` = ƒ`ch("../use_dcolor")` · `color` = ƒ`ch("../dcolorr")` ƒ`ch("../dcolorg")` ƒ`ch("../dcolorb")` · `size` = ƒ`ch("../geosizex")` ƒ`ch("../geosizey")` ƒ`ch("../geosizez")` · `t` = ƒ`ch("../geocenterx")` ƒ`ch("../geocentery")` ƒ`ch("../geocenterz")` · `r` = ƒ`ch("../georotatex")` ƒ`ch("../georotatey")` ƒ`ch("../georotatez")` · `scale` = ƒ`ch("../geoscale")` · `displayicon` = ƒ`ch("../displayicon")` · `controltype` = ƒ`ch("../controltype")` · `orientation` = ƒ`ch("../orientation")` · `shadedmode` = ƒ`ch("../shadedmode")` · `packed` = "on" · `numsnappoints` = 0

#### `/cameraAnim/AXIS/point1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

### Network `/rop` (1 nodes, context Driver)


#### `/rop/_CamPath` — `filmboxfbx` [display, render]
- parms [defaults: consensus(n=1)]: `execute` = ƒ`ch("../../execute")` · `renderdialog` = 0 · `trange` = ƒ`ch("../../trange")` · `f` = ƒ`ch("../../f1")` ƒ`ch("../../f2")` ƒ`ch("../../f3")` · `take` = ƒ`chs("../../take")` · `startnode` = ƒ`chsop("../../startnode")` · `createsubnetroot` = "on" · `sopoutput` = ƒ`chs("../../sopoutput")` · `mkpath` = "on" · `buildfrompath` = "off" · `pathattrib` = path · `exportkind` = "on" · `sdkversion` = "" · `vcformat` = "mayaformat" · `invisobj` = "nullnodes" · `axissystem` = "yupright" · `convertaxis` = "off" · `convertunits` = "off" · `polylod` = 1 · `detectconstpointobjs` = "on" · `convertsurfaces` = "off" · `preserveshapenames` = "off" · `conservemem` = "off" · `deformsasvcs` = "off" · `forceblendshape` = "off" · `forceskindeform` = "off" · `exportendeffectors` = "on" · `embedmedia` = "off" · `computesmoothinggroups` = "off" · `exportclips` = "off" · `numclips` = 0 · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

## Code (wrangles, Python, multi-line strings) in full
