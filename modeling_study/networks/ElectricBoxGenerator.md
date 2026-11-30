# ElectricBoxGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.ElectricBoxGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/ElectricBoxGenerator_2.0/AB_8_8Sop_1ElectricBoxGenerator_8_82.0`
- operator: `AB::ElectricBoxGenerator::2.0` label "AB Electric Boxes"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ViewerStateName.orig`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 86
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `uv_layout_on` "UV Layouy" toggle · default `0`
- `lightmaps_on` "Light Maps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `tool_mode_on` "Tool Mode" toggle · default `0`
- `ElectricBoxOptions` "Electric Box Options" label · default `Electric Box Options`
- `add_elec_box_bev` "Add Bevels" toggle · default `0`
- `offset` "Bevel Amount" float · default `0.015` · range `0! 1`
- `filletshape` "Shape" ordinal · default `chamfer` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `divisions` "Bevel Divisions" integer · default `1` · range `1! 20` · disablewhen `{ filletshape == none }`
- `elec_box_width` "Main Box Width" float · default `0.75` · range `0.01! 2`
- `elec_box_height` "Main Box Height" float · default `1.4` · range `0.01! 4`
- `elec_box_depth` "Main Box Depth" float · default `0.6` · range `0.01! 2`
- `elec_box_door_base_height` "Door Base Height" float · default `0.35` · range `0 2`
- `elec_box_door_height` "Door Height" float · default `1.05` · range `0 2`
- `elec_box_door_height2` "Door Width" float · default `0.26` · range `0 1`
- `mbox_leg_height` "Leg Height" float · default `0.1` · range `-1 1`
- `sepparm` "" separator · default ``
- `labelparm` "Colors" label · default ``
- `color2` "Inset Top" color size 3 · default `0.050381 0.083 0.017762` · range `0 1`
- `elec_box_color` "Main Box" color size 3 · default `0.24518 0.403922 0.0864392` · range `0 1`
- `color5` "Door Vents" color size 3 · default `0.5 1 0` · range `0 1`
- `color4` "Door Lock" color size 3 · default `0.333 0.333 0.333` · range `0 1`

## Node type census

`delete` 10, `groupcreate` 8, `knife` 6, `polyextrude::2.0` 6, `merge` 5, `color` 5, `switch` 5, `subnet` 3, `xform` 3, `convert` 3, `output` 3, `carve` 2, `fuse::2.0` 2, `uvunwrap` 2, `groupdelete` 2, `uvlayout::3.0` 2, `box` 1, `bound` 1, `attribwrangle` 1, `facet` 1, `primitive` 1, `copytopoints::2.0` 1, `circle` 1, `reverse` 1, `polybevel::3.0` 1, `normal` 1, `attribcopy` 1, `matnet` 1, `principledshader::2.0` 1, `material` 1, `null` 1, `uvquickshade` 1, `attribdelete` 1, `name` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/CreateElectricBoxes` — `subnet` [display, render]

#### `/ZoneNames` — `name`
- inputs: 0 ← `CreateElectricBoxes`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = SP_electricBox · `name1` = ElectricBoxBody

#### `/ELEC_BOX_OUT` — `null`
- inputs: 0 ← `ZoneNames`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `ELEC_BOX_OUT`
- parms: `g0` = 0

#### `/switch_VIS_UVS` — `switch`
- inputs: 0 ← `ELEC_BOX_OUT`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uv")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_VIS_UVS`
- parms: `vtxdel` = Cd

#### `/switch_COLOR_OFF` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `switch_VIS_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output` — `output`
- inputs: 0 ← `switch_COLOR_OFF`
- parms: `outputidx` = 0

### Network `/CreateElectricBoxes` (53 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateElectricBoxes/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `consolidatepts` = ƒ`ch("../../elec_box_depth")` · `size` = ƒ`ch("../../elec_box_width")` ƒ`ch("../../elec_box_height")` ƒ`ch("../../elec_box_depth")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateElectricBoxes/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricBoxes/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`ch("../../elec_box_door_height2")` -0.017619501799345016 0 · `dir` = 1 0 0

#### `/CreateElectricBoxes/knife1` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`-ch("../knife2/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateElectricBoxes/knife3` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../elec_box_door_base_height")` 0 · `dir` = 0 1 0

#### `/CreateElectricBoxes/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../elec_box_door_height")` 0 · `dir` = 0 1 0

#### `/CreateElectricBoxes/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0.15 · `dir` = 0 0 1

#### `/CreateElectricBoxes/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 ƒ`-ch("../knife5/originz")` · `dir` = 0 0 1

#### `/CreateElectricBoxes/group1` — `groupcreate`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateElectricBoxes/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.08 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricBoxes/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricBoxes/bound1` — `bound`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateElectricBoxes/transform2` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../polyextrude2/dist")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateElectricBoxes/group2` — `groupcreate`
- inputs: 0 ← `delete1`; 1 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricBoxes/delete3` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.124 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricBoxes/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = 17 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.042 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = door_front · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = door_side

#### `/CreateElectricBoxes/subnet1` — `subnet`
- inputs: 0 ← `polyextrude4`

#### `/CreateElectricBoxes/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = 17 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/merge3` — `merge`
- inputs: 0 ← `subnet1`; 1 ← `delete8`; 2 ← `polyextrude4`

#### `/CreateElectricBoxes/elbox_ext_top` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricBoxes/merge1` — `merge`
- inputs: 0 ← `merge3`; 1 ← `delete1`; 2 ← `elbox_ext_top`

#### `/CreateElectricBoxes/delete4` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = elbox_ext_top · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/delete6` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = elbox_ext_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/elbox_main` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricBoxes/merge2` — `merge`
- inputs: 0 ← `delete6`; 1 ← `elbox_main`

#### `/CreateElectricBoxes/color1` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = elbox_main · `class` = 3 · `color` = ƒ`ch("../../elec_box_colorr")` ƒ`ch("../../elec_box_colorg")` ƒ`ch("../../elec_box_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricBoxes/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = elbox_ext_top · `class` = 3 · `color` = ƒ`ch("../../color2r")` ƒ`ch("../../color2g")` ƒ`ch("../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricBoxes/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = "elbox_ext_top door_side" · `class` = 3 · `color` = 0.050381 0.083 0.017762 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricBoxes/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = door_lock · `class` = 3 · `color` = ƒ`ch("../../color4r")` ƒ`ch("../../color4g")` ƒ`ch("../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricBoxes/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = " door_vent_details" · `class` = 3 · `color` = ƒ`ch("../../color5r")` ƒ`ch("../../color5g")` ƒ`ch("../../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateElectricBoxes/fuse1` — `fuse::2.0`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateElectricBoxes/delete10` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = "door_lock door_vent_details" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/delete9` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = "door_lock door_vent_details" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/edgeBev1` — `groupcreate`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateElectricBoxes/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edgeBev1`
- parms [defaults: consensus(n=385)]: `group` = edgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../offset")` · `filletshape` = ƒ`ch("../../filletshape")` · `divisions` = ƒ`ch("../../divisions")`

#### `/CreateElectricBoxes/merge4` — `merge`
- inputs: 0 ← `delete10`; 1 ← `polybevel1`

#### `/CreateElectricBoxes/switch1` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_elec_box_bev")`

#### `/CreateElectricBoxes/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 group2 edgeBev1"

#### `/CreateElectricBoxes/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateElectricBoxes/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateElectricBoxes/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/CreateElectricBoxes/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/CreateElectricBoxes/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/CreateElectricBoxes/normal1` — `normal`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateElectricBoxes/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateElectricBoxes/SP_electricBox` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricBoxes/material1` — `material`
- inputs: 0 ← `SP_electricBox`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = SP_electricBox · `shop_materialpath1` = ../mats/SP_electricBox

#### `/CreateElectricBoxes/OUT` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateElectricBoxes/mats` — `matnet`

### Network `/CreateElectricBoxes/subnet1` (19 nodes, context Sop)


#### `/CreateElectricBoxes/subnet1/delete9` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = door_front · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateElectricBoxes/subnet1/convert1` — `convert`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateElectricBoxes/subnet1/carve2` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.4 · `secondu` = "on" · `domainu2` = 0.6 · `firstv` = "on" · `domainv1` = 0.788 · `secondv` = "on" · `domainv2` = 0.877 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateElectricBoxes/subnet1/convert3` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateElectricBoxes/subnet1/transform3` — `xform`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateElectricBoxes/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateElectricBoxes/subnet1/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateElectricBoxes/subnet1/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.104 · `secondv` = "on" · `domainv2` = 0.29 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateElectricBoxes/subnet1/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateElectricBoxes/subnet1/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateElectricBoxes/subnet1/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 0.95 0.95 0.95 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateElectricBoxes/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricBoxes/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateElectricBoxes/subnet1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `circle1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateElectricBoxes/subnet1/door_vent_details` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricBoxes/subnet1/reverse1` — `reverse`
- inputs: 0 ← `copytopoints1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateElectricBoxes/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateElectricBoxes/subnet1/door_lock` — `groupcreate`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateElectricBoxes/subnet1/merge4` — `merge` [display, render]
- inputs: 0 ← `door_vent_details`; 1 ← `door_lock`

### Network `/CreateElectricBoxes/create_light_map` (4 nodes, context Sop)


#### `/CreateElectricBoxes/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/CreateElectricBoxes/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/CreateElectricBoxes/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/CreateElectricBoxes/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/CreateElectricBoxes/mats` (1 nodes, context Vop)


#### `/CreateElectricBoxes/mats/SP_electricBox` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePackedColor` = "on" · `rough` = 0.7 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
