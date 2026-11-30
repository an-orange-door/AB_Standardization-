# CameraFrustrum 1.0 — network description

- source: `U:/Git/AssetBashTools/Obj/Utilities/AB.CameraFrustrum.1.0.hda`
- extracted: `C:/abtmp/mx/CameraFrustrum_1.0/AB_8_8Object_1CameraFrustrum_8_81.0`
- operator: `AB::CameraFrustrum::1.0` label "AB Camera frustrum"
- inputlabel 1 parent
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 96
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Transform** (`stdswitcher5`)
  - `keeppos` "Keep Position When Parenting"  · joinnext
  - `pre_xform` "Modify Pre-Transform" 
  - `xOrd` "Transform Order"  · joinnext
  - `rOrd` "Rotate Order" 
  - `t` "Translate" 
  - `r` "Rotate" 
  - `s` "Scale" 
  - `p` "Pivot Translate" 
  - `scale` "Uniform Scale" 
  - `lookatpath` "Look At" 
  - `lookup` "Look At Up Vector" 
  - `pathobjpath` "Path Object" 
  - `roll` "Roll" 
  - `pos` "Position" 
  - `uparmtype` "Parameterization" 
  - `pathorient` "Orient Along Path" 
  - `up` "Orient Up Vector" 
  - `bank` "Auto-Bank factor" 
- **[group] Material** (`stdswitcher5_1`)
  - `shop_materialpath` "Material"  · joinnext
  - `shop_materialopts` "Options" 
- **[group] Render** (`stdswitcher5_2`)
  - `tdisplay` "Display"  · joinnext
  - `display` "Display" 
  - `vm_phantom` "Phantom" toggle · default `0` · range `0 1`
  - `vm_renderable` "Renderable" toggle · default `1` · range `0 1`
  - **[group] Shading** (`folder0`)
    - `categories` "Categories" string · default `` · range `0 1` · help: A list of tags which can be used to select the object
    - `reflectmask` "Reflection Mask" oplist · default `*` · range `0 1` · help: Objects that will be reflected on this object.
    - `refractmask` "Refraction Mask" oplist · default `*` · range `0 1` · help: Objects that will be refracted on this object.
    - `lightmask` "Light Mask" oplist · default `*` · range `0 1` · help: Lights that illuminate this object.
    - `vm_volumefilter` "Volume Filter" string · default `box` · range `0 1` · menu: 0 `box` Box Filter, 1 `gaussian` Gaussian, 2 `bartlett` Bartlett (triangle), 3 `catrom` Catmull-Rom, 4 `hanning` Hanning, 5 `blackman` Blackman, 6 `sinc` Sinc (sharpening)
    - `vm_volumefilterwidth` "Volume Filter Width" float · default `1` · range `0.001 5`
    - `vm_matte` "Matte shading" toggle · default `0` · range `0 1`
    - `vm_rayshade` "Raytrace Shading" toggle · default `0` · range `0 1` · help: Shade every sample rather than shading micropolygon vertices.  This setting enables the raytrace rendering engine on a per-object basis.
  - **[group] Sampling** (`folder0_1`)
    - `geo_velocityblur` "Geometry Velocity Blur" toggle · default `0` · range `0 1` · disablewhen `{ allowmotionblur == 0 }`
  - **[group] Dicing** (`folder0_2`)
    - `vm_shadingquality` "Shading Quality" float · default `1` · range `0 10`
    - `vm_flatness` "Dicing Flatness" float · default `0.05` · range `0 1`
    - `vm_raypredice` "Ray Predicing" integer · default `0` · range `0 10` · menu: 0 `off` Disable Predicing, 1 `on` Full Predicing, 2 `bounds` Precompute Bounds
    - `vm_curvesurface` "Shade Curves As Surfaces" toggle · default `0` · range `0 1`
  - **[group] Geometry** (`folder0_3`)
    - `vm_rmbackface` "Backface Removal" toggle · default `0` · range `0 1`
    - `shop_geometrypath` "Procedural Shader" oppath · default `` · range `0 1`
    - `vm_forcegeometry` "Force Procedural Geometry Output" toggle · default `1` · range `0 1`
    - `vm_rendersubd` "Polygons As Subdivision (Mantra)" toggle · default `0` · range `0 1`
    - `vm_renderpoints` "Render As Points (Mantra)" integer · default `0` · range `0 10` · menu: 0 `0` No Point Rendering, 1 `1` Render Only Points, 2 `2` Render Unconnected Points
    - `vm_usenforpoints` "Use N For Point Rendering" toggle · default `0` · range `0 1` · disablewhen `{ vm_renderpoints == 0 }`
    - `vm_metavolume` "Metaballs as Volume" toggle · default `0` · range `0 1`
    - `vm_coving` "Coving" integer · default `1` · range `0 10` · menu: 0 `0` Disable Coving, 1 `1` Coving for displacement/sub-d, 2 `2` Coving for all primitives
    - `vm_computeN` "Automatically Compute Normals" toggle · default `1` · range `0 1`
    - `vm_overridedetail` "Ignore Geometry Attribute Shaders" toggle · default `0` · range `0 1`
- **[group] Misc** (`stdswitcher5_3`)
  - `use_dcolor` "Set Wireframe Color" 
  - `dcolor` "Wireframe Color" 
  - `picking` "Viewport Selecting Enabled" 
  - `pickscript` "Select Script" 
  - `caching` "Cache Object Transform" 
  - `vport_shadeopen` "Shade Open Curves In Viewport" 
  - `vport_displayassubdiv` "Display as Subdivision in Viewport"  · invisible `yes`
- `pr` "Pivot Rotate"  · invisible `yes`
- `childcomp` "Child Compensation"  · invisible `yes`
- `constraints_on` "Enable Constraints"  · invisible `yes`
- `constraints_path` "Constraints"  · invisible `yes`
- `lookupobjpath` "Look Up Object"  · invisible `yes`
- `vport_onionskin` "Onion Skinning"  · invisible `yes`
- `renderable` "Renderable"  · invisible `yes`
- `camera` "Camera" oppath · default `../../cam1` · range `0 1`
- `color` "Color" color size 3 · default `1 0 0` · range `0 1`

## Node type census

`subnet` 10, `point` 7, `importattrib` 5, `null` 5, `constant` 4, `parameter` 4, `suboutput` 4, `subinput` 4, `delete` 4, `group` 4, `vopsop` 3, `global` 3, `output` 3, `fit` 3, `multiply` 3, `line` 3, `copy` 3, `subtract` 2, `normalize` 2, `translate` 2, `degtorad` 2, `tangent` 2, `negate` 2, `vectofloat` 1, `floattovec` 1, `lookat` 1, `m3tom4` 1, `extractxform` 1, `box` 1, `merge` 1, `add` 1, `xform` 1, `color` 1, `ends` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (9 nodes, context Sop)


#### `/camera_point1` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `camera` = ƒ`chsop("../camera")`
- spare parms: `camera`, `label1`, `label2`, `label3`, `label4`

#### `/camera_focus_properties1` — `subnet`
- inputs: 0 ← `camera_point1`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `camera` = `chsop("../camera_point1/camera")` · `sepparm` =  · `aperture` = ƒ`ch(strcat(chsop("camera"),"/aperture"))` · `focal` = ƒ`ch(strcat(chsop("camera"),"/focal"))` · `sepparm2` =  · `screen_res` = ƒ`ch(strcat(chsop("camera"),"/resx"))` ƒ`ch(strcat(chsop("camera"),"/resy"))` · `aspect` = ƒ`ch(strcat(chsop("camera"),"/aspect"))` · `sepparm3` =  · `cam_aspect` = ƒ`(ch("screen_res2")/ch("screen_res1")) * (1/ch("aspect"))`
- spare parms: `label1`, `label2`, `label3`, `label4`, `camera`, `sepparm`, `aperture`, `focal`, `sepparm2`, `screen_res`, `aspect`, `sepparm3`, `cam_aspect`

#### `/iso_start` — `delete`
- inputs: 0 ← `camera_focus_properties1`
- parms [defaults: consensus(n=3347)]: `group` = start · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N`

#### `/iso_x_end` — `delete`
- inputs: 0 ← `camera_focus_properties1`
- parms [defaults: consensus(n=3347)]: `group` = x_end · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N`

#### `/iso_y_end` — `delete`
- inputs: 0 ← `camera_focus_properties1`
- parms [defaults: consensus(n=3347)]: `group` = y_end · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N`

#### `/camera_frustrum` — `subnet`
- inputs: 0 ← `iso_start`; 1 ← `iso_x_end`; 2 ← `iso_y_end`
- parms [defaults: consensus(n=1877)]: `label1` = camera_pt · `label2` = x_end · `label3` = y_end · `label4` = "Sub-Network Input #4" · `camera` = ../../cam1 · `sepparm` =  · `near` = ƒ`ch(strcat(chsop("camera"),"/near"))` · `far` = ƒ`ch(strcat(chsop("camera"),"/far"))`
- spare parms: `label1`, `label2`, `label3`, `label4`, `camera`, `sepparm`, `near`, `far`

#### `/ends1` — `ends`
- inputs: 0 ← `camera_frustrum`
- parms [defaults: consensus(n=70)]: `closeu` = "open"

#### `/color1` — `color` [display, render]
- inputs: 0 ← `ends1`
- parms: `color` = ƒ`ch("../colorr")` ƒ`ch("../colorg")` ƒ`ch("../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/OUT` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/camera_point1` (3 nodes, context Sop)


#### `/camera_point1/pt` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

#### `/camera_point1/N_up` — `point`
- inputs: 0 ← `pt`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = 0 0 -1 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "on" · `up` = 0 1 0 · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/camera_point1/move_to_camera` — `xform` [display, render]
- inputs: 0 ← `N_up`
- parms [defaults: consensus(n=3618)]: `group` = "" · `grouptype` = "guess" · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`vtorigin("",chsop("camera"))[0]` ƒ`vtorigin("",chsop("camera"))[1]` ƒ`vtorigin("",chsop("camera"))[2]` · `r` = ƒ`vrorigin("",chsop("camera"))[0]` ƒ`vrorigin("",chsop("camera"))[1]` ƒ`vrorigin("",chsop("camera"))[2]` · `s` = 1 1 1 · `shear` = 0 0 0 · `scale` = 1 · `p` = 0 0 0 · `pr` = 0 0 0 · `prexform_xOrd` = "srt" · `prexform_rOrd` = "xyz" · `prexform_t` = 0 0 0 · `prexform_r` = 0 0 0 · `prexform_s` = 1 1 1 · `prexform_shear` = 0 0 0 · `movecentroid` = 0 · `movepivot` = 0 · `attribs` = * · `updatenmls` = "off" · `updateaffectednmls` = "off" · `vlength` = "on" · `invertxform` = "off" · `addattrib` = "off" · `outputattrib` = xform · `outputmerge` = "post" · `camera` = `chsop("../camera")` · `sepparm` = 
- spare parms: `camera`, `sepparm`, `group`, `grouptype`, `xOrd`, `rOrd`, `t`, `r`, `s`, `shear`, `p`, `scale`, `updatenmls`, `vlength`, `invertxform`, `movecentroid`, `pr`, `prexform_xOrd`, `prexform_rOrd`, `prexform_t`, `prexform_r`, `prexform_s`, `prexform_shear`, `attribs`, `updateaffectednmls`, `addattrib`, `outputattrib`, `outputmerge`, `movepivot`

### Network `/camera_focus_properties1` (15 nodes, context Sop)


#### `/camera_focus_properties1/focal_length_line` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../focal")/1000` · `points` = 2 · `order` = 4

#### `/camera_focus_properties1/attribs` — `subnet`
- inputs: 0 ← `focal_length_line`

#### `/camera_focus_properties1/set_to_camera_pos_rot` — `copy`
- inputs: 0 ← `attribs`; 1 ← `(0)`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/camera_focus_properties1/iso_end_point` — `delete`
- inputs: 0 ← `set_to_camera_pos_rot`
- parms [defaults: consensus(n=3347)]: `group` = end · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N`

#### `/camera_focus_properties1/screen_x_aperture_line` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../aperture") * .5 * .001` · `points` = 2 · `order` = 4

#### `/camera_focus_properties1/attribs_` — `subnet`
- inputs: 0 ← `screen_x_aperture_line`

#### `/camera_focus_properties1/set_to_end_point_x` — `copy`
- inputs: 0 ← `attribs_`; 1 ← `iso_end_point`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/camera_focus_properties1/screen_y_line` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../aperture") * .5 * ch("../cam_aspect") * .001` · `points` = 2 · `order` = 4

#### `/camera_focus_properties1/attribs__` — `subnet`
- inputs: 0 ← `screen_y_line`

#### `/camera_focus_properties1/set_to_end_point_y` — `copy`
- inputs: 0 ← `attribs__`; 1 ← `iso_end_point`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/camera_focus_properties1/red` — `point`
- inputs: 0 ← `set_to_end_point_x`
- parms [defaults: consensus(n=18)]: `group` = x_end · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "on" · `diff` = 1 0 0 · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/camera_focus_properties1/green` — `point`
- inputs: 0 ← `set_to_end_point_y`
- parms [defaults: consensus(n=18)]: `group` = y_end · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "on" · `diff` = 0 1 0 · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/camera_focus_properties1/blue` — `point`
- inputs: 0 ← `set_to_camera_pos_rot`
- parms [defaults: consensus(n=18)]: `group` = end · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "on" · `diff` = 0 0 1 · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "off" · `n` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/camera_focus_properties1/merge` — `merge`
- inputs: 0 ← `red`; 1 ← `green`; 2 ← `blue`

#### `/camera_focus_properties1/OUTPUT` — `null` [display, render]
- inputs: 0 ← `merge`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/camera_focus_properties1/attribs` (3 nodes, context Sop)


#### `/camera_focus_properties1/attribs/end_point` — `group`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=53)]: `crname` = end · `entity` = "point" · `groupnumber` = "on" · `pattern` = 1 · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/camera_focus_properties1/attribs/start_point` — `group`
- inputs: 0 ← `end_point`
- parms [defaults: consensus(n=53)]: `crname` = start · `entity` = "point" · `groupnumber` = "on" · `pattern` = 0 · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/camera_focus_properties1/attribs/set_N_up` — `point` [display, render]
- inputs: 0 ← `start_point`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = 0 0 -1 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "on" · `up` = 0 1 0 · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

### Network `/camera_focus_properties1/attribs_` (2 nodes, context Sop)


#### `/camera_focus_properties1/attribs_/end_point` — `group`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=53)]: `crname` = x_end · `entity` = "point" · `groupnumber` = "on" · `pattern` = 1 · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/camera_focus_properties1/attribs_/set_N_up` — `point` [display, render]
- inputs: 0 ← `end_point`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = 0 0 -1 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "on" · `up` = 0 1 0 · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

### Network `/camera_focus_properties1/attribs__` (2 nodes, context Sop)


#### `/camera_focus_properties1/attribs__/end_point` — `group`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=53)]: `crname` = y_end · `entity` = "point" · `groupnumber` = "on" · `pattern` = 1 · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/camera_focus_properties1/attribs__/set_N_up` — `point` [display, render]
- inputs: 0 ← `end_point`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = 0 0 -1 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "on" · `up` = 0 1 0 · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

### Network `/camera_frustrum` (7 nodes, context Sop)


#### `/camera_frustrum/camera_N` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/camera_frustrum/set_x_N` — `vopsop`
- inputs: 0 ← `camera_N`; 1 ← `(1)`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -r -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = ""

#### `/camera_frustrum/get_angle_x` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `standardfolder` = 0 0 · `path_1` = ../camera_N · `n1` = ƒ`point(chsop("path_1"),0,"N",0)` ƒ`point(chsop("path_1"),0,"N",1)` ƒ`point(chsop("path_1"),0,"N",2)` · `path_2` = ../set_x_N · `n2` = ƒ`point(chsop("path_2"),0,"N",0)` ƒ`point(chsop("path_2"),0,"N",1)` ƒ`point(chsop("path_2"),0,"N",2)` · `angle` = ƒ`vangle(vector3(ch("n1x"),ch("n1y"),ch("n1z")),vector3(ch("n2x"),ch("n2y"),ch("n2z")))`
- spare parms: `copyinput`, `cacheinput`, `path_1`, `n1`, `path_2`, `n2`, `angle`

#### `/camera_frustrum/set_y_N` — `vopsop`
- inputs: 0 ← `camera_N`; 1 ← `(2)`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -r -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = ""

#### `/camera_frustrum/get_angle_y` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `standardfolder` = 0 0 · `path_1` = ../camera_N · `n1` = ƒ`point(chsop("path_1"),0,"N",0)` ƒ`point(chsop("path_1"),0,"N",1)` ƒ`point(chsop("path_1"),0,"N",2)` · `path_2` = ../set_y_N · `n2` = ƒ`point(chsop("path_2"),0,"N",0)` ƒ`point(chsop("path_2"),0,"N",1)` ƒ`point(chsop("path_2"),0,"N",2)` · `angle` = ƒ`vangle(vector3(ch("n1x"),ch("n1y"),ch("n1z")),vector3(ch("n2x"),ch("n2y"),ch("n2z")))`
- spare parms: `copyinput`, `cacheinput`, `path_1`, `n1`, `path_2`, `n2`, `angle`

#### `/camera_frustrum/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/camera_frustrum/frustrum_calcs` — `vopsop` [display, render]
- inputs: 0 ← `box1`; 1 ← `camera_N`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -r -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `near` = ƒ`ch("../near")` · `far` = ƒ`ch("../far")` · `x_angle` = ƒ`ch("../get_angle_x/angle")` · `y_angle` = ƒ`ch("../get_angle_y/angle")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `near`, `far`, `x_angle`, `y_angle`, `vex_cwdpath`

### Network `/camera_frustrum/set_x_N` (6 nodes, context Vop)


#### `/camera_frustrum/set_x_N/P` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = sop · `usemenu` = "on"

#### `/camera_frustrum/set_x_N/ptnum` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 0 · `constname` = ptnum · `constlabel` = "Point Number"

#### `/camera_frustrum/set_x_N/P_1` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 1

#### `/camera_frustrum/set_x_N/vector` — `subtract`
- inputs: 0 ← `P`; 1 ← `P_1` (out 1)

#### `/camera_frustrum/set_x_N/norm_vec` — `normalize`
- inputs: 0 ← `vector`

#### `/camera_frustrum/set_x_N/OUTPUT` — `output` [display, render]
- inputs: 9 ← `norm_vec`
- parms: `contexttype` = sop · `outputcodelast` = "off" · `parmorder` = ""

### Network `/camera_frustrum/set_y_N` (6 nodes, context Vop)


#### `/camera_frustrum/set_y_N/P` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = sop · `usemenu` = "on"

#### `/camera_frustrum/set_y_N/ptnum` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 0 · `constname` = ptnum · `constlabel` = "Point Number"

#### `/camera_frustrum/set_y_N/P_1` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 1

#### `/camera_frustrum/set_y_N/vector` — `subtract`
- inputs: 0 ← `P`; 1 ← `P_1` (out 1)

#### `/camera_frustrum/set_y_N/norm_vec` — `normalize`
- inputs: 0 ← `vector`

#### `/camera_frustrum/set_y_N/OUTPUT` — `output` [display, render]
- inputs: 9 ← `norm_vec`
- parms: `contexttype` = sop · `outputcodelast` = "off" · `parmorder` = ""

### Network `/camera_frustrum/frustrum_calcs` (12 nodes, context Vop)


#### `/camera_frustrum/frustrum_calcs/P` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop · `usemenu` = "on"

#### `/camera_frustrum/frustrum_calcs/x_angle` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = x_angle · `parmlabel` = "X Angle" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/camera_frustrum/frustrum_calcs/vectofloat1` — `vectofloat`
- inputs: 0 ← `P`

#### `/camera_frustrum/frustrum_calcs/near` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = near · `parmlabel` = Near · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/camera_frustrum/frustrum_calcs/far` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = far · `parmlabel` = Far · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/camera_frustrum/frustrum_calcs/fit1` — `fit`
- inputs: 0 ← `vectofloat1` (out 2); 3 ← `near`; 4 ← `far`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/camera_frustrum/frustrum_calcs/calc_x` — `subnet`
- inputs: 0 ← `x_angle`; 1 ← `fit1`; 2 ← `vectofloat1`

#### `/camera_frustrum/frustrum_calcs/y_angle` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = y_angle · `parmlabel` = "Y Angle" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/camera_frustrum/frustrum_calcs/calc_y` — `subnet`
- inputs: 0 ← `y_angle`; 1 ← `fit1`; 2 ← `vectofloat1` (out 1)

#### `/camera_frustrum/frustrum_calcs/floattovec1` — `floattovec`
- inputs: 0 ← `calc_x`; 1 ← `calc_y`; 2 ← `fit1`

#### `/camera_frustrum/frustrum_calcs/xform_to_camera` — `subnet`
- inputs: 0 ← `floattovec1`

#### `/camera_frustrum/frustrum_calcs/OUTPUT` — `output`
- inputs: 0 ← `xform_to_camera`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/camera_frustrum/frustrum_calcs/calc_x` (7 nodes, context Vop)


#### `/camera_frustrum/frustrum_calcs/calc_x/subinput1` — `subinput`

#### `/camera_frustrum/frustrum_calcs/calc_x/degtorad1` — `degtorad`
- inputs: 0 ← `subinput1`
- parms [defaults: consensus(n=6)]: `signature` = default · `deg` = 1 · `deg_u` = 0 0 · `deg_v` = 1 1 1 · `deg_p` = 1 1 1 · `deg_n` = 1 1 1 · `deg_c` = 1 1 1 · `deg_v4` = 1 1 1 1 · `deg_uf` = 1 · `deg_uv` = 1 1 1 · `deg_up` = 1 1 1 · `deg_un` = 1 1 1 · `deg_uc` = 1 1 1

#### `/camera_frustrum/frustrum_calcs/calc_x/tangent1` — `tangent`
- inputs: 0 ← `degtorad1`
- parms [defaults: consensus(n=2)]: `signature` = default · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0

#### `/camera_frustrum/frustrum_calcs/calc_x/multiply1` — `multiply`
- inputs: 0 ← `tangent1`; 1 ← `subinput1` (out 1)

#### `/camera_frustrum/frustrum_calcs/calc_x/negate1` — `negate` [display, render]
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=8)]: `signature` = f

#### `/camera_frustrum/frustrum_calcs/calc_x/fit2` — `fit`
- inputs: 0 ← `subinput1` (out 2); 3 ← `negate1`; 4 ← `multiply1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/camera_frustrum/frustrum_calcs/calc_x/suboutput1` — `suboutput`
- inputs: 3 ← `fit2`
- parms [defaults: consensus(n=5)]: `name1` = "" · `label1` = "" · `name2` = "" · `label2` = "" · `name3` = "" · `label3` = "" · `name4` = "" · `label4` = "" · `name5` = "" · `label5` = "" · `name6` = "" · `label6` = "" · `name7` = "" · `label7` = "" · `name8` = "" · `label8` = "" · `name9` = "" · `label9` = "" · `name10` = "" · `label10` = "" · `name11` = "" · `label11` = "" · `name12` = "" · `label12` = "" · `name13` = "" · `label13` = "" · `name14` = "" · `label14` = "" · `name15` = "" · `label15` = "" · `name16` = "" · `label16` = "" · `name17` = "" · `label17` = "" · `name18` = "" · `label18` = "" · `name19` = "" · `label19` = "" · `name20` = "" · `label20` = "" · `name21` = "" · `label21` = "" · `name22` = "" · `label22` = "" · `name23` = "" · `label23` = "" · `name24` = "" · `label24` = "" · `name25` = "" · `label25` = "" · `name26` = "" · `label26` = "" · `name27` = "" · `label27` = "" · `name28` = "" · `label28` = "" · `name29` = "" · `label29` = "" · `name30` = "" · `label30` = "" · `name31` = "" · `label31` = "" · `name32` = "" · `label32` = "" · `name33` = "" · `label33` = "" · `name34` = "" · `label34` = "" · `name35` = "" · `label35` = "" · `name36` = "" · `label36` = "" · `name37` = "" · `label37` = "" · `name38` = "" · `label38` = "" · `name39` = "" · `label39` = "" · `name40` = "" · `label40` = "" · `name41` = "" · `label41` = "" · `name42` = "" · `label42` = "" · `name43` = "" · `label43` = "" · `name44` = "" · `label44` = "" · `name45` = "" · `label45` = "" · `name46` = "" · `label46` = "" · `name47` = "" · `label47` = "" · `name48` = "" · `label48` = "" · `name49` = "" · `label49` = "" · `name50` = "" · `label50` = "" · `name51` = "" · `label51` = "" · `name52` = "" · `label52` = "" · `name53` = "" · `label53` = "" · `name54` = "" · `label54` = "" · `name55` = "" · `label55` = "" · `name56` = "" · `label56` = "" · `name57` = "" · `label57` = "" · `name58` = "" · `label58` = "" · `name59` = "" · `label59` = "" · `name60` = "" · `label60` = "" · `name61` = "" · `label61` = "" · `name62` = "" · `label62` = "" · `name63` = "" · `label63` = "" · `name64` = "" · `label64` = ""

### Network `/camera_frustrum/frustrum_calcs/calc_y` (7 nodes, context Vop)


#### `/camera_frustrum/frustrum_calcs/calc_y/subinput1` — `subinput`

#### `/camera_frustrum/frustrum_calcs/calc_y/degtorad1` — `degtorad`
- inputs: 0 ← `subinput1`
- parms [defaults: consensus(n=6)]: `signature` = default · `deg` = 1 · `deg_u` = 0 0 · `deg_v` = 1 1 1 · `deg_p` = 1 1 1 · `deg_n` = 1 1 1 · `deg_c` = 1 1 1 · `deg_v4` = 1 1 1 1 · `deg_uf` = 1 · `deg_uv` = 1 1 1 · `deg_up` = 1 1 1 · `deg_un` = 1 1 1 · `deg_uc` = 1 1 1

#### `/camera_frustrum/frustrum_calcs/calc_y/tangent1` — `tangent`
- inputs: 0 ← `degtorad1`
- parms [defaults: consensus(n=2)]: `signature` = default · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0

#### `/camera_frustrum/frustrum_calcs/calc_y/multiply1` — `multiply`
- inputs: 0 ← `tangent1`; 1 ← `subinput1` (out 1)

#### `/camera_frustrum/frustrum_calcs/calc_y/negate1` — `negate` [display, render]
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=8)]: `signature` = f

#### `/camera_frustrum/frustrum_calcs/calc_y/fit2` — `fit`
- inputs: 0 ← `subinput1` (out 2); 3 ← `negate1`; 4 ← `multiply1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/camera_frustrum/frustrum_calcs/calc_y/suboutput1` — `suboutput`
- inputs: 3 ← `fit2`
- parms [defaults: consensus(n=5)]: `name1` = "" · `label1` = "" · `name2` = "" · `label2` = "" · `name3` = "" · `label3` = "" · `name4` = "" · `label4` = "" · `name5` = "" · `label5` = "" · `name6` = "" · `label6` = "" · `name7` = "" · `label7` = "" · `name8` = "" · `label8` = "" · `name9` = "" · `label9` = "" · `name10` = "" · `label10` = "" · `name11` = "" · `label11` = "" · `name12` = "" · `label12` = "" · `name13` = "" · `label13` = "" · `name14` = "" · `label14` = "" · `name15` = "" · `label15` = "" · `name16` = "" · `label16` = "" · `name17` = "" · `label17` = "" · `name18` = "" · `label18` = "" · `name19` = "" · `label19` = "" · `name20` = "" · `label20` = "" · `name21` = "" · `label21` = "" · `name22` = "" · `label22` = "" · `name23` = "" · `label23` = "" · `name24` = "" · `label24` = "" · `name25` = "" · `label25` = "" · `name26` = "" · `label26` = "" · `name27` = "" · `label27` = "" · `name28` = "" · `label28` = "" · `name29` = "" · `label29` = "" · `name30` = "" · `label30` = "" · `name31` = "" · `label31` = "" · `name32` = "" · `label32` = "" · `name33` = "" · `label33` = "" · `name34` = "" · `label34` = "" · `name35` = "" · `label35` = "" · `name36` = "" · `label36` = "" · `name37` = "" · `label37` = "" · `name38` = "" · `label38` = "" · `name39` = "" · `label39` = "" · `name40` = "" · `label40` = "" · `name41` = "" · `label41` = "" · `name42` = "" · `label42` = "" · `name43` = "" · `label43` = "" · `name44` = "" · `label44` = "" · `name45` = "" · `label45` = "" · `name46` = "" · `label46` = "" · `name47` = "" · `label47` = "" · `name48` = "" · `label48` = "" · `name49` = "" · `label49` = "" · `name50` = "" · `label50` = "" · `name51` = "" · `label51` = "" · `name52` = "" · `label52` = "" · `name53` = "" · `label53` = "" · `name54` = "" · `label54` = "" · `name55` = "" · `label55` = "" · `name56` = "" · `label56` = "" · `name57` = "" · `label57` = "" · `name58` = "" · `label58` = "" · `name59` = "" · `label59` = "" · `name60` = "" · `label60` = "" · `name61` = "" · `label61` = "" · `name62` = "" · `label62` = "" · `name63` = "" · `label63` = "" · `name64` = "" · `label64` = ""

### Network `/camera_frustrum/frustrum_calcs/xform_to_camera` (7 nodes, context Vop)


#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform` — `subnet`

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/identity` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float16" · `floatdef` = 0 · `intdef` = 0 · `constname` = constant · `constlabel` = Constant

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/subinput1` — `subinput`

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/translate1` — `translate`
- inputs: 0 ← `identity`; 1 ← `subinput1`
- parms [defaults: consensus(n=2)]: `signature` = default · `hmatx` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `amount` = 0 0 0 · `amount_m4` = 0 0 0 0

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/multiply1` — `multiply`
- inputs: 0 ← `translate1`; 1 ← `camera_xform`

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/extractxform1` — `extractxform` [display, render]
- inputs: 3 ← `multiply1`
- parms [defaults: consensus(n=1)]: `trs` = 0 · `xyz` = 0 · `extract` = 0 · `pivot` = 0 0 0

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/suboutput1` — `suboutput`
- inputs: 1 ← `extractxform1`
- parms [defaults: consensus(n=5)]: `name1` = "" · `label1` = "" · `name2` = "" · `label2` = "" · `name3` = "" · `label3` = "" · `name4` = "" · `label4` = "" · `name5` = "" · `label5` = "" · `name6` = "" · `label6` = "" · `name7` = "" · `label7` = "" · `name8` = "" · `label8` = "" · `name9` = "" · `label9` = "" · `name10` = "" · `label10` = "" · `name11` = "" · `label11` = "" · `name12` = "" · `label12` = "" · `name13` = "" · `label13` = "" · `name14` = "" · `label14` = "" · `name15` = "" · `label15` = "" · `name16` = "" · `label16` = "" · `name17` = "" · `label17` = "" · `name18` = "" · `label18` = "" · `name19` = "" · `label19` = "" · `name20` = "" · `label20` = "" · `name21` = "" · `label21` = "" · `name22` = "" · `label22` = "" · `name23` = "" · `label23` = "" · `name24` = "" · `label24` = "" · `name25` = "" · `label25` = "" · `name26` = "" · `label26` = "" · `name27` = "" · `label27` = "" · `name28` = "" · `label28` = "" · `name29` = "" · `label29` = "" · `name30` = "" · `label30` = "" · `name31` = "" · `label31` = "" · `name32` = "" · `label32` = "" · `name33` = "" · `label33` = "" · `name34` = "" · `label34` = "" · `name35` = "" · `label35` = "" · `name36` = "" · `label36` = "" · `name37` = "" · `label37` = "" · `name38` = "" · `label38` = "" · `name39` = "" · `label39` = "" · `name40` = "" · `label40` = "" · `name41` = "" · `label41` = "" · `name42` = "" · `label42` = "" · `name43` = "" · `label43` = "" · `name44` = "" · `label44` = "" · `name45` = "" · `label45` = "" · `name46` = "" · `label46` = "" · `name47` = "" · `label47` = "" · `name48` = "" · `label48` = "" · `name49` = "" · `label49` = "" · `name50` = "" · `label50` = "" · `name51` = "" · `label51` = "" · `name52` = "" · `label52` = "" · `name53` = "" · `label53` = "" · `name54` = "" · `label54` = "" · `name55` = "" · `label55` = "" · `name56` = "" · `label56` = "" · `name57` = "" · `label57` = "" · `name58` = "" · `label58` = "" · `name59` = "" · `label59` = "" · `name60` = "" · `label60` = "" · `name61` = "" · `label61` = "" · `name62` = "" · `label62` = "" · `name63` = "" · `label63` = "" · `name64` = "" · `label64` = ""

### Network `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform` (9 nodes, context Vop)


#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/ptnum` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 0 · `constname` = ptnum · `constlabel` = "Point Number"

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/N_1` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = N · `input_index` = 1

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/up_1` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = up · `input_index` = 1

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/P_1` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 1

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/lookat1` — `lookat`
- inputs: 1 ← `N_1` (out 1); 2 ← `up_1` (out 1)
- parms [defaults: consensus(n=1)]: `from` = 0 0 0 · `to` = 0 1 0

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/m3tom41` — `m3tom4`
- inputs: 0 ← `lookat1`

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/translate1` — `translate` [display, render]
- inputs: 0 ← `m3tom41`; 1 ← `P_1` (out 1)
- parms [defaults: consensus(n=2)]: `signature` = default · `hmatx` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `amount` = 0 0 0 · `amount_m4` = 0 0 0 0

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/suboutput1` — `suboutput`
- inputs: 0 ← `translate1`
- parms [defaults: consensus(n=5)]: `name1` = "" · `label1` = "" · `name2` = "" · `label2` = "" · `name3` = "" · `label3` = "" · `name4` = "" · `label4` = "" · `name5` = "" · `label5` = "" · `name6` = "" · `label6` = "" · `name7` = "" · `label7` = "" · `name8` = "" · `label8` = "" · `name9` = "" · `label9` = "" · `name10` = "" · `label10` = "" · `name11` = "" · `label11` = "" · `name12` = "" · `label12` = "" · `name13` = "" · `label13` = "" · `name14` = "" · `label14` = "" · `name15` = "" · `label15` = "" · `name16` = "" · `label16` = "" · `name17` = "" · `label17` = "" · `name18` = "" · `label18` = "" · `name19` = "" · `label19` = "" · `name20` = "" · `label20` = "" · `name21` = "" · `label21` = "" · `name22` = "" · `label22` = "" · `name23` = "" · `label23` = "" · `name24` = "" · `label24` = "" · `name25` = "" · `label25` = "" · `name26` = "" · `label26` = "" · `name27` = "" · `label27` = "" · `name28` = "" · `label28` = "" · `name29` = "" · `label29` = "" · `name30` = "" · `label30` = "" · `name31` = "" · `label31` = "" · `name32` = "" · `label32` = "" · `name33` = "" · `label33` = "" · `name34` = "" · `label34` = "" · `name35` = "" · `label35` = "" · `name36` = "" · `label36` = "" · `name37` = "" · `label37` = "" · `name38` = "" · `label38` = "" · `name39` = "" · `label39` = "" · `name40` = "" · `label40` = "" · `name41` = "" · `label41` = "" · `name42` = "" · `label42` = "" · `name43` = "" · `label43` = "" · `name44` = "" · `label44` = "" · `name45` = "" · `label45` = "" · `name46` = "" · `label46` = "" · `name47` = "" · `label47` = "" · `name48` = "" · `label48` = "" · `name49` = "" · `label49` = "" · `name50` = "" · `label50` = "" · `name51` = "" · `label51` = "" · `name52` = "" · `label52` = "" · `name53` = "" · `label53` = "" · `name54` = "" · `label54` = "" · `name55` = "" · `label55` = "" · `name56` = "" · `label56` = "" · `name57` = "" · `label57` = "" · `name58` = "" · `label58` = "" · `name59` = "" · `label59` = "" · `name60` = "" · `label60` = "" · `name61` = "" · `label61` = "" · `name62` = "" · `label62` = "" · `name63` = "" · `label63` = "" · `name64` = "" · `label64` = ""

#### `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform/subinput1` — `subinput`

## Code (wrangles, Python, multi-line strings) in full
