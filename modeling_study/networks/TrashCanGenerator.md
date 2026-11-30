# TrashCanGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.TrashCanGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/TrashCanGenerator_2.0/AB_8_8Sop_1TrashCanGenerator_8_82.0`
- operator: `AB::TrashCanGenerator::2.0` label "AB Trash Cans"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ViewerStateName.orig`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 87
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `work_mode` "Work Mode" ordinal · default `0` · menu: 0 `0` Processing, 1 `1` Output
- `UVLayoutOn` "UV Layout" toggle · default `0`
- `lightmaps_on` "Light Maps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `tool_mode_on` "Tool Mode" toggle · default `0`
- `TrashCanOptions` "Trash Can Options" label · default `Trash Can Options`
- `trsh_box_width` "Main Box Width" float · default `0.6` · range `0.3! 2`
- `trsh_box_height` "Main Box Height" float · default `0.65` · range `0.01! 4`
- `graphic_adjust_y` "Graphic Translate Y" float · default `0` · range `-1 1`
- `graphic_scale` "Graphic Scale " float · default `0.64` · range `0! 2`
- `sepparm3` "" separator · default ``
- `labelparm3` "Colors" label · default ``
- `trashcan_top_color` "Trashcan Top" color size 3 · default `0.251 0.3 0.075` · range `0 1`
- `trashcan_body_color` "Trashcan Body" color size 3 · default `0.0987 0.3 0.0987` · range `0 1`
- `graphic_color` "Graphic" color size 3 · default `0.1 0.1 0.1` · range `0 1`

## Node type census

`delete` 9, `merge` 7, `polyextrude::2.0` 7, `groupcreate` 7, `output` 6, `subnet` 5, `xform` 5, `switch` 4, `color` 3, `reverse` 3, `null` 2, `convert` 2, `normal` 2, `attribdelete` 2, `object_merge` 2, `uvunwrap` 2, `uvlayout::3.0` 2, `circle` 1, `skin` 1, `facet` 1, `primitive` 1, `fuse::2.0` 1, `copytopoints::2.0` 1, `knife` 1, `mirror` 1, `box` 1, `attribcopy` 1, `matnet` 1, `principledshadercore` 1, `material` 1, `groupdelete` 1, `uvquickshade` 1, `name` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/CreateTrashCan_01` — `subnet`

#### `/ZoneNames` — `name`
- inputs: 0 ← `CreateTrashCan_01`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = SP_trashcan · `name1` = TrashCanBody

#### `/TRASH_CAN_OUT` — `null`
- inputs: 0 ← `ZoneNames`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `TRASH_CAN_OUT`
- parms: `g0` = 0

#### `/switch_VIS_UVS` — `switch`
- inputs: 0 ← `TRASH_CAN_OUT`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uv")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_VIS_UVS`
- parms: `vtxdel` = Cd

#### `/switch_COLOR_OFF` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `switch_VIS_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output` — `output` [display, render]
- inputs: 0 ← `switch_COLOR_OFF`
- parms: `outputidx` = 0

### Network `/CreateTrashCan_01` (16 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateTrashCan_01/trash_can_cu` — `subnet`

#### `/CreateTrashCan_01/create_graphic` — `subnet`

#### `/CreateTrashCan_01/merge6` — `merge`
- inputs: 0 ← `trash_can_cu`; 1 ← `create_graphic`

#### `/CreateTrashCan_01/create_trash_can_base` — `subnet`

#### `/CreateTrashCan_01/TRASH_BASE_OUT` — `null`
- inputs: 0 ← `create_trash_can_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateTrashCan_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateTrashCan_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateTrashCan_01/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/CreateTrashCan_01/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/CreateTrashCan_01/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/CreateTrashCan_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateTrashCan_01/SP_trashcan` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateTrashCan_01/normal1` — `normal`
- inputs: 0 ← `SP_trashcan`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateTrashCan_01/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = SP_trashcan · `shop_materialpath1` = ../mats/SP_trashcan

#### `/CreateTrashCan_01/OUT` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateTrashCan_01/mats` — `matnet`

### Network `/CreateTrashCan_01/trash_can_cu` (7 nodes, context Sop)


#### `/CreateTrashCan_01/trash_can_cu/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TRASH_BASE_OUT

#### `/CreateTrashCan_01/trash_can_cu/delete8` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2 y2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/trash_can_cu/delete9` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2 y2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/trash_can_cu/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.020690858364105225 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateTrashCan_01/trash_can_cu/reverse3` — `reverse`
- inputs: 0 ← `polyextrude7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateTrashCan_01/trash_can_cu/merge7` — `merge` [display, render]
- inputs: 0 ← `reverse3`; 1 ← `delete9`

#### `/CreateTrashCan_01/trash_can_cu/output0` — `output`
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/CreateTrashCan_01/create_graphic` (24 nodes, context Sop)


#### `/CreateTrashCan_01/create_graphic/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../trsh_box_width")*.25` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateTrashCan_01/create_graphic/reverse2` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateTrashCan_01/create_graphic/convert1` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/CreateTrashCan_01/create_graphic/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.35

#### `/CreateTrashCan_01/create_graphic/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2

#### `/CreateTrashCan_01/create_graphic/merge4` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/CreateTrashCan_01/create_graphic/skin1` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateTrashCan_01/create_graphic/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/CreateTrashCan_01/create_graphic/knife1` — `knife`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0.05 0 · `dir` = 0 1 0

#### `/CreateTrashCan_01/create_graphic/mirror1` — `mirror`
- inputs: 0 ← `knife1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateTrashCan_01/create_graphic/merge5` — `merge`
- inputs: 0 ← `convert1`; 1 ← `mirror1`

#### `/CreateTrashCan_01/create_graphic/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateTrashCan_01/create_graphic/transform4` — `xform`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateTrashCan_01/create_graphic/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../graphic_adjust_y")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../graphic_scale")`

#### `/CreateTrashCan_01/create_graphic/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TRASH_BASE_OUT

#### `/CreateTrashCan_01/create_graphic/delete7` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_graphic/facet1` — `facet`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateTrashCan_01/create_graphic/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateTrashCan_01/create_graphic/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateTrashCan_01/create_graphic/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateTrashCan_01/create_graphic/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = Cd

#### `/CreateTrashCan_01/create_graphic/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform5`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateTrashCan_01/create_graphic/color1` — `color`
- inputs: 0 ← `copytopoints1`
- parms: `group` = elbox_main · `class` = 3 · `color` = ƒ`ch("../../../graphic_colorr")` ƒ`ch("../../../graphic_colorg")` ƒ`ch("../../../graphic_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateTrashCan_01/create_graphic/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CreateTrashCan_01/create_trash_can_base` (26 nodes, context Sop)


#### `/CreateTrashCan_01/create_trash_can_base/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../../trsh_box_width")` ƒ`ch("../../../trsh_box_height")` ƒ`ch("sizex")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateTrashCan_01/create_trash_can_base/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateTrashCan_01/create_trash_can_base/x1` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateTrashCan_01/create_trash_can_base/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateTrashCan_01/create_trash_can_base/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateTrashCan_01/create_trash_can_base/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateTrashCan_01/create_trash_can_base/y1` — `groupcreate`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateTrashCan_01/create_trash_can_base/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateTrashCan_01/create_trash_can_base/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=2149)]: `group` = y1 · `dist` = 0.084 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateTrashCan_01/create_trash_can_base/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.08 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateTrashCan_01/create_trash_can_base/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.3 · `inset` = 0.195 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateTrashCan_01/create_trash_can_base/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_trash_can_base/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_trash_can_base/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.084 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateTrashCan_01/create_trash_can_base/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_trash_can_base/merge1` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `delete4`

#### `/CreateTrashCan_01/create_trash_can_base/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.010988812313631855 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateTrashCan_01/create_trash_can_base/reverse1` — `reverse`
- inputs: 0 ← `polyextrude5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateTrashCan_01/create_trash_can_base/delete2` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_trash_can_base/delete5` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2 y2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_trash_can_base/merge2` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `delete5`

#### `/CreateTrashCan_01/create_trash_can_base/color2` — `color`
- inputs: 0 ← `merge2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../trashcan_top_colorr")` ƒ`ch("../../../trashcan_top_colorg")` ƒ`ch("../../../trashcan_top_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateTrashCan_01/create_trash_can_base/delete6` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2 y2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateTrashCan_01/create_trash_can_base/color3` — `color`
- inputs: 0 ← `delete6`
- parms: `class` = 3 · `color` = ƒ`ch("../../../trashcan_body_colorr")` ƒ`ch("../../../trashcan_body_colorg")` ƒ`ch("../../../trashcan_body_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateTrashCan_01/create_trash_can_base/merge3` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/CreateTrashCan_01/create_trash_can_base/output0` — `output` [display, render]
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/CreateTrashCan_01/create_light_map` (4 nodes, context Sop)


#### `/CreateTrashCan_01/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/CreateTrashCan_01/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/CreateTrashCan_01/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/CreateTrashCan_01/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/CreateTrashCan_01/mats` (1 nodes, context Vop)


#### `/CreateTrashCan_01/mats/SP_trashcan` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

## Code (wrangles, Python, multi-line strings) in full
