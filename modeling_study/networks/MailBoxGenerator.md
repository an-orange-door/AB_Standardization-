# MailBoxGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.MailBoxGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/MailBoxGenerator_2.0/AB_8_8Sop_1MailBoxGenerator_8_82.0`
- operator: `AB::MailBoxGenerator::2.0` label "AB Mail Boxes"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ViewerStateName.orig`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 93
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `uv_layout_on` "UV Layouy" toggle · default `0`
- `lightmaps_on` "Light Maps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `tool_mode_on` "Tool Mode" toggle · default `0`
- `MailBoxOptions` "Mail Box Options" label · default `Mail Box Options`
- `mbox_box_width` "Main Box Width" float · default `0.51` · range `0.01! 2`
- `mbox_box_height` "Main Box Height" float · default `0.97` · range `0.01! 4`
- `trsh_box_depth2` "Opening Bottom Height" float · default `0.73` · range `0.01! 2`
- `trsh_box_depth3` "Opening Top Height" float · default `0.97` · range `0.01! 2`
- `mbox_opening_width` "Opening Width" float · default `0.36` · range `0.1 2`
- `inset_1_depth` "Inset One Depth" float · default `0.22` · range `0 10`
- `slot_inset` "Slot Inset" float · default `0.055` · range `0.001 1`
- `inset_2_depth` "Inset Two Depth" float · default `0.22` · range `0 10`
- `sepparm2` "" separator · default ``
- `labelparm2` "Colors" label · default ``
- `mbox_color` "Mailbox" color size 3 · default `0.1 0.1 0.1` · range `0 1`
- `mboc_graph_color1` "Graphic 01" color size 3 · default `0.1575 0.5 0.5` · range `0 1`
- `color6` "Graphic 02" color size 3 · default `0.871 0.134134 0.871` · range `0 1`

## Node type census

`knife` 11, `xform` 10, `groupcreate` 6, `merge` 6, `output` 6, `delete` 6, `subnet` 5, `polyextrude::2.0` 5, `normal` 4, `switch` 4, `color` 3, `facet` 3, `object_merge` 3, `null` 2, `uvunwrap` 2, `uvlayout::3.0` 2, `box` 1, `grid` 1, `polybevel::3.0` 1, `mirror` 1, `reverse` 1, `copytopoints::2.0` 1, `attribcopy` 1, `matnet` 1, `principledshader::2.0` 1, `material` 1, `groupdelete` 1, `uvquickshade` 1, `attribdelete` 1, `name` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/mail_box` — `subnet`

#### `/ZoneNames` — `name`
- inputs: 0 ← `mail_box`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = SP_mailbox · `name1` = MailBoxBody

#### `/MAIL_BOX_OUT` — `null`
- inputs: 0 ← `ZoneNames`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `MAIL_BOX_OUT`
- parms: `g0` = 0

#### `/switch_VIS_UVS` — `switch`
- inputs: 0 ← `MAIL_BOX_OUT`; 1 ← `uvquickshade1`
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

### Network `/mail_box` (34 nodes, context Sop)

- network boxes: `__netbox1`

#### `/mail_box/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../mbox_box_width")` ƒ`ch("../../mbox_box_height")` ƒ`ch("../../mbox_box_width")*.75` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/mail_box/transform3` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `group` = "7 6" · `grouptype` = "points" · `t` = 0 0.3 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/mail_box/transform1` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/mail_box/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`ch("../../mbox_opening_width")` -0.017619501799345016 0 · `dir` = 1 0 0

#### `/mail_box/knife1` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`-ch("../knife2/originx")` 0 0 · `dir` = 1 0 0

#### `/mail_box/knife3` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../trsh_box_depth2")` 0 · `dir` = 0 1 0

#### `/mail_box/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../trsh_box_depth3")` 0 · `dir` = 0 1 0

#### `/mail_box/create_legs` — `subnet`

#### `/mail_box/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MBOX_BASE_OUT

#### `/mail_box/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = 20 · `dist` = ƒ`-ch("../../inset_1_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/mail_box/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = ƒ`ch("../../slot_inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/mail_box/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../inset_2_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/mail_box/merge2` — `merge`
- inputs: 0 ← `create_legs`; 1 ← `polyextrude3`

#### `/mail_box/color1` — `color`
- inputs: 0 ← `merge2`
- parms: `class` = 3 · `color` = ƒ`ch("../../mbox_colorr")` ƒ`ch("../../mbox_colorg")` ƒ`ch("../../mbox_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/mail_box/x1` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/mail_box/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/mail_box/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/mail_box/create_graphics` — `subnet`

#### `/mail_box/subnet2` — `subnet`

#### `/mail_box/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `create_graphics`; 1 ← `subnet2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/mail_box/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `copytopoints1`

#### `/mail_box/y1` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/mail_box/MBOX_BASE_OUT` — `null`
- inputs: 0 ← `y1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/mail_box/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/mail_box/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/mail_box/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/mail_box/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/mail_box/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/mail_box/normal1` — `normal`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/mail_box/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/mail_box/SP_mailbox` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/mail_box/material1` — `material` [display, render]
- inputs: 0 ← `SP_mailbox`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = SP_mailbox · `shop_materialpath1` = ../mats/SP_mailbox

#### `/mail_box/OUT` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/mail_box/mats` — `matnet`

### Network `/mail_box/create_legs` (14 nodes, context Sop)


#### `/mail_box/create_legs/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MBOX_BASE_OUT

#### `/mail_box/create_legs/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/mail_box/create_legs/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/mail_box/create_legs/knife5` — `knife`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/mail_box/create_legs/knife6` — `knife`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/mail_box/create_legs/transform4` — `xform`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.5 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` 0 0

#### `/mail_box/create_legs/transform5` — `xform`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.5 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 0

#### `/mail_box/create_legs/merge2` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`

#### `/mail_box/create_legs/knife7` — `knife`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0.800000011920929 · `dir` = 0 0 1

#### `/mail_box/create_legs/knife8` — `knife`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0.800000011920929 · `dir` = 0 0 1

#### `/mail_box/create_legs/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 -0.800000011920929 · `dir` = 0 0 1

#### `/mail_box/create_legs/merge3` — `merge`
- inputs: 0 ← `knife7`; 1 ← `knife9`

#### `/mail_box/create_legs/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/mail_box/create_legs/output0` — `output` [display, render]
- inputs: 0 ← `polyextrude4`
- parms: `outputidx` = 0

### Network `/mail_box/create_graphics` (14 nodes, context Sop)


#### `/mail_box/create_graphics/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.2 1 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/mail_box/create_graphics/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "2 3" · `grouptype` = "points" · `offset` = ƒ`ch("../grid1/sizex")0000000000000003` · `collisionsandlimits` = 1 · `filletshape` = "round" · `divisions` = 24

#### `/mail_box/create_graphics/transform4` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 45 · `s` = 1 1 1 · `scale` = 1

#### `/mail_box/create_graphics/knife5` — `knife`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/mail_box/create_graphics/mirror1` — `mirror`
- inputs: 0 ← `knife5`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/mail_box/create_graphics/color2` — `color`
- inputs: 0 ← `mirror1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../mboc_graph_color1r")` ƒ`ch("../../../mboc_graph_color1g")` ƒ`ch("../../../mboc_graph_color1b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/mail_box/create_graphics/transform5` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0.45759744942188263 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/mail_box/create_graphics/color3` — `color`
- inputs: 0 ← `transform5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../color6r")` ƒ`ch("../../../color6g")` ƒ`ch("../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/mail_box/create_graphics/merge1` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/mail_box/create_graphics/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/mail_box/create_graphics/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/mail_box/create_graphics/transform6` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/mail_box/create_graphics/graphic` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/mail_box/create_graphics/output0` — `output` [display, render]
- inputs: 0 ← `graphic`
- parms: `outputidx` = 0

### Network `/mail_box/subnet2` (17 nodes, context Sop)


#### `/mail_box/subnet2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MBOX_BASE_OUT

#### `/mail_box/subnet2/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/mail_box/subnet2/knife5` — `knife`
- inputs: 0 ← `delete1`
- comment: Referenced from knife3
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../knife3/group")` · `knifeop` = "below" · `origin` = ƒ`ch("../../knife3/originx")` ƒ`ch("../../knife3/originy")` ƒ`ch("../../knife3/originz")` · `dist` = ƒ`ch("../../knife3/dist")` · `dir` = ƒ`ch("../../knife3/dirx")` ƒ`ch("../../knife3/diry")` ƒ`ch("../../knife3/dirz")` · `newg` = ƒ`ch("../../knife3/newg")` · `above` = ƒ`chs("../../knife3/above")` · `below` = ƒ`chs("../../knife3/below")` · `clippts` = ƒ`ch("../../knife3/clippts")`

#### `/mail_box/subnet2/facet1` — `facet`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/mail_box/subnet2/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/mail_box/subnet2/delete2` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/mail_box/subnet2/facet2` — `facet`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/mail_box/subnet2/normal2` — `normal`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/mail_box/subnet2/delete3` — `delete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3347)]: `group` = x2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/mail_box/subnet2/facet3` — `facet`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/mail_box/subnet2/normal3` — `normal`
- inputs: 0 ← `facet3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/mail_box/subnet2/delete4` — `delete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/mail_box/subnet2/transform4` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/mail_box/subnet2/transform5` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/mail_box/subnet2/transform6` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/mail_box/subnet2/merge1` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`; 2 ← `transform6`

#### `/mail_box/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/mail_box/create_light_map` (4 nodes, context Sop)


#### `/mail_box/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/mail_box/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/mail_box/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/mail_box/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/mail_box/mats` (1 nodes, context Vop)


#### `/mail_box/mats/SP_mailbox` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `rough` = 0.75 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
