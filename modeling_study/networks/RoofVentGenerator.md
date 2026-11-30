# RoofVentGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.RoofVentGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/RoofVentGenerator_3.0/AB_8_8Sop_1RoofVentGenerator_8_83.0`
- operator: `AB::RoofVentGenerator::3.0` label "AB Roof Vents"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 90
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `PropTypeToolMode` "Prop Type" integer · default `0` · range `0! 10` · hidewhen `{ ToolModeOn != 1 }`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `uv_layout_on` "UV Layout" toggle · default `0`
- `light_map_uvs` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `vent_style` "Vent Style" ordinal · default `0` · menu: 0 `0` Style 01, 1 `1` Style 02, 2 `2` Style 03
- `core_size` "Core Vent Size" float · default `0.5` · range `0.0001! 2` · hidewhen `{ vent_style != 0 }`
- `height_adj` "Height Adjustment" float · default `0` · range `-0.5 3` · hidewhen `{ vent_style != 0 }`
- `extension_ext` "Extension Amount" float · default `0.5` · range `-1 1` · hidewhen `{ vent_style != 0 }`
- `opening_thickness` "Opening Thickness" float · default `0.05` · range `0.0001! 1` · hidewhen `{ vent_style != 0 }`
- `dist` "Distance" float · default `0.2` · range `0.0001 1` · hidewhen `{ vent_style != 0 }`
- `vent_grill_num` "Vent Grill Bars" integer · default `5` · range `3! 20` · hidewhen `{ vent_style != 0 }`
- `cuspangle3` "Normal Angle" float · default `22` · range `0! 180!` · hidewhen `{ vent_style != 0 }`
- `sepparm` "Separator" separator · default ``
- `radscale` "Radius Scale" float · default `1` · range `0! 1` · hidewhen `{ vent_style != 1 }`
- `height` "Height" float · default `1` · range `0 10` · hidewhen `{ vent_style != 1 }`
- `cols2` "Columns" integer · default `24` · range `3! 50` · hidewhen `{ vent_style != 1 }`
- `offset` "Top Bevel Amount" float · default `0.5` · range `0! 1` · hidewhen `{ vent_style != 1 }`
- `filletshape` "Shape" ordinal · default `round` · hidewhen `{ vent_style != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `divisions` "Divisions" integer · default `6` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ vent_style != 1 }`
- `convexity` "Convexity" angle · default `1` · range `-1! 1!` · hidewhen `{ vent_style != 1 }`
- `top_inset_amount` "Inset" float · default `0.084` · range `-1 1` · hidewhen `{ vent_style != 1 }`
- `top_inset_septh` "Top Inset Depth" float · default `-0.1` · range `-1 1` · hidewhen `{ vent_style != 1 }`
- `top_height_adj` "Top Height Adjustment" float · default `0` · range `0! 2` · hidewhen `{ vent_style != 1 }`
- `cuspangle2` "Normal Angle" float · default `33` · range `0! 180!` · hidewhen `{ vent_style != 1 }`
- `sepparm4` "Separator" separator · default `` · hidewhen `{ vent_style != 1 }`
- `labelparm4` "Colors" label · default `` · hidewhen `{ vent_style != 1 }`
- `color` "Main Body" color size 3 · default `0.1 0.1 0.1` · range `0 1` · hidewhen `{ vent_style != 1 }`
- `color2` "Inset" color · default `0.5` · range `0 1` · hidewhen `{ vent_style != 1 }`
- `color3` "Top" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ vent_style != 1 }`
- `sepparm2` "Separator" separator · default ``
- `radscale2` "Radius Scale" float · default `1` · range `0! 1` · hidewhen `{ vent_style != 2 }`
- `height2` "Height" float · default `1` · range `0 10` · hidewhen `{ vent_style != 2 }`
- `cols3` "Columns" integer · default `12` · range `3! 50` · hidewhen `{ vent_style != 2 }`
- `dist2` "Stripe Thickness" float · default `0.868` · range `0.001! 1` · hidewhen `{ vent_style != 2 }`
- `dist3` "Top Distance" float · default `0.868` · range `0.001! 1` · hidewhen `{ vent_style != 2 }`
- `newparameter` "Add Top Bevel" toggle · default `1` · hidewhen `{ vent_style != 2 }`
- `offset2` "Distance" float · default `0.04` · range `0! 1` · hidewhen `{ vent_style != 2 }`
- `filletshape2` "Shape" ordinal · default `chamfer` · hidewhen `{ vent_style != 2 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `divisions2` "Divisions" integer · default `1` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ vent_style != 2 }`
- `cuspangle` "Normal Angle" float · default `22` · range `0! 180!` · hidewhen `{ vent_style != 2 }`
- `sepparm5` "Separator" separator · default `` · hidewhen `{ vent_style != 2 }`
- `labelparm5` "Colors" label · default `` · hidewhen `{ vent_style != 2 }`
- `color6` "Main Body" color size 3 · default `0.75 0 0` · range `0 1` · hidewhen `{ vent_style != 2 }`

## Node type census

`polyextrude::2.0` 8, `output` 7, `color` 7, `subnet` 6, `principledshadercore` 6, `xform` 6, `groupcreate` 5, `polybevel::3.0` 4, `null` 4, `switch` 4, `groupdelete` 3, `uvunwrap` 3, `normal` 3, `uvlayout::3.0` 3, `object_merge` 3, `delete` 2, `convert` 2, `tube` 2, `attribdelete` 2, `matnet` 1, `material` 1, `box` 1, `grouprange` 1, `merge` 1, `bound` 1, `divide` 1, `name` 1, `uvquickshade` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/CreateVents` — `subnet`

#### `/VentsOut` — `null`
- inputs: 0 ← `CreateVents`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `VentsOut`
- parms: `g0` = 0

#### `/vis_uv` — `switch`
- inputs: 0 ← `VentsOut`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uvs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `vis_uv`
- parms: `vtxdel` = Cd

#### `/switch3` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `vis_uv`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/CreateVents` (17 nodes, context Sop)


#### `/CreateVents/mats` — `matnet`

#### `/CreateVents/VENT_IN_01` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VENT_OUT_01

#### `/CreateVents/VENT_IN_02` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentStyle_02

#### `/CreateVents/VENT_IN_03` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentStyle_03

#### `/CreateVents/switch1` — `switch`
- inputs: 0 ← `VENT_IN_01`; 1 ← `VENT_IN_02`; 2 ← `VENT_IN_03`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../vent_style")`

#### `/CreateVents/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `dtldel` = *

#### `/CreateVents/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront extrudeFront1 extrudeFront2 xform_pts chamferEdge edgeBev"

#### `/CreateVents/name1` — `name`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = VentBody · `name1` = VentBody

#### `/CreateVents/groupdelete2` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateVents/material1` — `material`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/CreateVents/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateVents/VentStyle_01` — `subnet`

#### `/CreateVents/VENT_OUT_01` — `null`
- inputs: 0 ← `VentStyle_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateVents/VentStyle_02` — `subnet`

#### `/CreateVents/VENT_OUT_02` — `null`
- inputs: 0 ← `VentStyle_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateVents/VentStyle_03` — `subnet`

#### `/CreateVents/VENT_OUT_03` — `null`
- inputs: 0 ← `VentStyle_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateVents/mats` (6 nodes, context Vop)


#### `/CreateVents/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/CreateVents/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/CreateVents/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/CreateVents/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/CreateVents/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/CreateVents/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

### Network `/CreateVents/VentStyle_01` (18 nodes, context Sop)


#### `/CreateVents/VentStyle_01/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../core_size")` ƒ`ch("sizex")*2` ƒ`ch("sizex")` · `t` = 0 0 0 · `divrate` = 2 3 2

#### `/CreateVents/VentStyle_01/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateVents/VentStyle_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = ƒ`ch("../../../extension_ext")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateVents/VentStyle_01/chamferEdge` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p2-3 p11-10" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateVents/VentStyle_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `chamferEdge`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = ƒ`ch("../../../opening_thickness")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateVents/VentStyle_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = ƒ`-ch("../../../dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateVents/VentStyle_01/create_grill` — `subnet`
- inputs: 0 ← `polyextrude3`

#### `/CreateVents/VentStyle_01/create_body` — `subnet`
- inputs: 0 ← `polyextrude3`

#### `/CreateVents/VentStyle_01/merge1` — `merge`
- inputs: 0 ← `create_grill`; 1 ← `create_body`

#### `/CreateVents/VentStyle_01/bound1` — `bound`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.10000000000000001 -0.10000000000000001 0.10000000000000001 · `maxpad` = 0.10000000000000001 0.10000000000000001 0.10000000000000001

#### `/CreateVents/VentStyle_01/xform_pts` — `groupcreate`
- inputs: 0 ← `merge1`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateVents/VentStyle_01/transform2` — `xform`
- inputs: 0 ← `xform_pts`
- parms [defaults: consensus(n=3618)]: `group` = xform_pts · `t` = 0 ƒ`ch("../../../height_adj")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateVents/VentStyle_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateVents/VentStyle_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateVents/VentStyle_01/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../cuspangle3")` · `origifzero` = "on"

#### `/CreateVents/VentStyle_01/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `group` = ventBody · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_01/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = ventGrill · `class` = 3 · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_01/output0` — `output` [display, render]
- inputs: 0 ← `color2`
- parms: `outputidx` = 0

### Network `/CreateVents/VentStyle_01/create_grill` (10 nodes, context Sop)


#### `/CreateVents/VentStyle_01/create_grill/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateVents/VentStyle_01/create_grill/convert1` — `convert`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateVents/VentStyle_01/create_grill/convert2` — `convert`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../vent_grill_num")*2` · `divv` = 0 · `orderu` = 4

#### `/CreateVents/VentStyle_01/create_grill/grouprange1` — `grouprange`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=378)]: `groupname1` = grill · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateVents/VentStyle_01/create_grill/delete3` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grill · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateVents/VentStyle_01/create_grill/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0076413154602050781 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateVents/VentStyle_01/create_grill/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateVents/VentStyle_01/create_grill/VentGrill` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateVents/VentStyle_01/create_grill/transform1` — `xform`
- inputs: 0 ← `VentGrill`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude4/dist")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateVents/VentStyle_01/create_grill/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CreateVents/VentStyle_01/create_body` (5 nodes, context Sop)


#### `/CreateVents/VentStyle_01/create_body/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=385)]: `group` = chamferEdge · `grouptype` = 4 · `offset` = 0.20000000000000001 · `filletshape` = "round" · `divisions` = 1

#### `/CreateVents/VentStyle_01/create_body/edgeBev` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateVents/VentStyle_01/create_body/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edgeBev`
- parms [defaults: consensus(n=385)]: `group` = edgeBev · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CreateVents/VentStyle_01/create_body/VentBody` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateVents/VentStyle_01/create_body/output0` — `output` [display, render]
- inputs: 0 ← `VentBody`
- parms: `outputidx` = 0

### Network `/CreateVents/VentStyle_02` (14 nodes, context Sop)


#### `/CreateVents/VentStyle_02/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = ƒ`ch("../../../radscale")` · `height` = ƒ`ch("../../../height")` · `cols` = ƒ`ch("../../../cols2")`

#### `/CreateVents/VentStyle_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=385)]: `group` = 0 · `grouptype` = "prims" · `offset` = ƒ`ch("../../../offset")` · `filletshape` = ƒ`ch("../../../filletshape")` · `divisions` = ƒ`ch("../../../divisions")` · `convexity` = ƒ`ch("../../../convexity")`

#### `/CreateVents/VentStyle_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0 · `inset` = ƒ`ch("../../../top_inset_amount")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = top_stripe

#### `/CreateVents/VentStyle_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = top_stripe · `dist` = ƒ`-ch("../../../top_inset_septh")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateVents/VentStyle_02/transform1` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `group` = top · `t` = 0 ƒ`ch("../../../top_height_adj")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateVents/VentStyle_02/divide1` — `divide`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=182)]: `group` = top · `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateVents/VentStyle_02/color3` — `color`
- inputs: 0 ← `divide1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../colorr")` 0.10000000000000001 0.10000000000000001 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_02/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = top_stripe · `class` = 3 · `color` = ƒ`ch("../../../color2")` 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_02/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = top · `class` = 3 · `color` = ƒ`ch("../../../color3r")` 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_02/transform2` — `xform`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateVents/VentStyle_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateVents/VentStyle_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateVents/VentStyle_02/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../cuspangle2")` · `origifzero` = "on"

#### `/CreateVents/VentStyle_02/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateVents/VentStyle_03` (12 nodes, context Sop)


#### `/CreateVents/VentStyle_03/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = ƒ`ch("../../../radscale2")` · `height` = ƒ`ch("../../../height2")` · `cols` = ƒ`ch("../../../cols3")`

#### `/CreateVents/VentStyle_03/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = ƒ`ch("../../../dist2")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = stripe

#### `/CreateVents/VentStyle_03/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../../dist3")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on"

#### `/CreateVents/VentStyle_03/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=385)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = ƒ`ch("../../../offset2")` · `filletshape` = ƒ`ch("../../../filletshape2")` · `divisions` = ƒ`ch("../../../divisions2")`

#### `/CreateVents/VentStyle_03/switch1` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../newparameter")`

#### `/CreateVents/VentStyle_03/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateVents/VentStyle_03/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateVents/VentStyle_03/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../cuspangle")` · `origifzero` = "on"

#### `/CreateVents/VentStyle_03/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../color6r")` ƒ`ch("../../../color6g")` ƒ`ch("../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_03/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = stripe · `class` = 3 · `color` = 0.20000000000000001 0.20000000000000001 0.20000000000000001 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateVents/VentStyle_03/transform1` — `xform`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateVents/VentStyle_03/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
