# FireEscapeGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.FireEscapeGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/FireEscapeGenerator_2.0/AB_8_8Sop_1FireEscapeGenerator_8_82.0`
- operator: `AB::FireEscapeGenerator::2.0` label "Fire Escape Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 296
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `uv_layout_on2` "UV Layout " toggle · default `0`
- `uv_light_maps_on` "Light Maps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `color_on` "Use Color" toggle · default `0`
- `floor_slats_number` "Floor Slat Number" integer · default `20` · range `1! 50`
- `fe_length` "Length" float · default `8` · range `0 10`
- `fe_depth` "Depth" float · default `1.6` · range `0 10`
- `up_support_space` "Upright Support Divsion" float · default `0.2` · range `0! 5`
- `up_support_height` "Upright Support Height" float · default `1.5` · range `0 10`
- `num_of_floors` "Floor Number" integer · default `2` · range `1 10`
- `stair_num` "Number of Stairs" integer · default `21` · range `1! 20`
- `angle_support_height` "Angle Support Height" float · default `0.5` · range `0 10`
- `ladder_height` "Height" float · default `1` · range `0 10`
- `parapet_height` "Parapet Height" float · default `1` · range `0 10`
- `ladder_width` "Ladder Width" float · default `1` · range `0 10`
- `ladder_depth` "Ladder Depth" float · default `1` · range `0 10`
- `ladder_tx_adj` "Trans X" float · default `0` · range `-4 4`
- `ladder_tz_adj` "Trans Z" float · default `0` · range `0 4!`
- `radius` "Wire Radius" float · default `0.02` · range `0 10`
- `div` "Divisions" integer · default `12` · range `3! 10`
- `segs` "Segments" integer · default `1` · range `1! 10`
- `sepparm` "Separator" separator · default `` · hidewhen `{ color_on != 1 }`
- `labelparm` "Color Options" label · default `` · hidewhen `{ color_on != 1 }`
- `color` "Base" color size 3 · default `1 0 0` · range `0 1` · hidewhen `{ color_on != 1 }`
- `color2` "Floor Slats" color size 3 · default `1 0.5 0` · range `0 1` · hidewhen `{ color_on != 1 }`
- `color3` "Guard Rail" color size 3 · default `0.5 1 0` · range `0 1` · hidewhen `{ color_on != 1 }`
- `color4` "Upright Supports" color size 3 · default `0 1 1` · range `0 1` · hidewhen `{ color_on != 1 }`
- `color5` "Angle Supports" color size 3 · default `0 0 1` · range `0 1` · hidewhen `{ color_on != 1 }`
- `color6` "Ladder" color size 3 · default `1 0 1` · range `0 1` · hidewhen `{ color_on != 1 }`
- `color7` "Stairs" color size 3 · default `1 1 0` · range `0 1` · hidewhen `{ color_on != 1 }`

## Node type census

`null` 34, `delete` 25, `xform` 22, `merge` 20, `object_merge` 20, `polyextrude::2.0` 17, `groupcreate` 12, `subnet` 11, `convert` 10, `switch` 9, `add` 8, `groupdelete` 7, `output` 7, `uvlayout::3.0` 7, `color` 7, `attribdelete` 6, `normal` 6, `uvunwrap` 6, `bound` 6, `reverse` 5, `grouprange` 4, `resample` 4, `grid` 3, `copyxform` 3, `skin` 3, `knife` 3, `attribwrangle` 3, `copytopoints` 3, `primitive` 2, `fuse` 2, `carve` 2, `line` 1, `block_end` 1, `block_begin` 1, `name` 1, `connectivity` 1, `partition` 1, `join` 1, `edit` 1, `sweep` 1, `ends` 1, `uvtransform::2.0` 1, `AB::LadderGenerator::2.0` 1, `mirror` 1, `uvquickshade` 1, `attribcopy` 1, `material` 1, `matnet` 1, `principledshadercore` 1

## Nested HDA types used

- `AB::LadderGenerator::2.0` ×1

## Networks

### Network `/ (asset root)` (61 nodes, context Sop)


#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../fe_length")` ƒ`ch("../fe_depth")` · `t` = 1 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/create_stairs` — `subnet` [display, render]

#### `/base` — `groupcreate`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge1` — `merge`
- inputs: 0 ← `base`; 1 ← `create_stairs`

#### `/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_stairs1` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_base` — `subnet`
- inputs: 0 ← `transform1`; 1 ← `create_stairs1`

#### `/create_angle_supports` — `subnet`

#### `/ANGLE_SUPPORTS_OUT` — `null`
- inputs: 0 ← `create_angle_supports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BASE_OUT` — `null`
- inputs: 0 ← `create_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge4` — `merge`
- inputs: 0 ← `ANGLE_SUPPORTS_OUT`; 1 ← `BASE_OUT`

#### `/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MOD_HEIGHT_OUT", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform5` — `xform`
- inputs: 0 ← `create_stairs1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`abs(ch("../create_base/create_floor_slats/polyext_SLAT_THICK/dist"))` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/STAIRS_OUT` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform3` — `xform`
- inputs: 0 ← `STAIRS_OUT`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MOD_HEIGHT_OUT", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge5` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch3` — `switch`
- inputs: 0 ← `merge5`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../uv_layout_on2")`

#### `/delete4` — `delete`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3347)]: `group` = stairs · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/copy2` — `copyxform`
- inputs: 0 ← `delete4`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../MOD_HEIGHT_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/delete5` — `delete`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3347)]: `group` = stairs · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/copy1` — `copyxform`
- inputs: 0 ← `delete5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../num_of_floors")-1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../MOD_HEIGHT_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/merge2` — `merge`
- inputs: 0 ← `copy2`; 1 ← `copy1`

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../FE_BASE_OUT

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../TOP_OUT

#### `/merge3` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`

#### `/CreateTopModule` — `subnet`

#### `/TOP_OUT` — `null`
- inputs: 0 ← `CreateTopModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../TOP_OUT

#### `/delete1` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = FE_floor_slats · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/bound1` — `bound`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/TOP_FLOOR_BASE_OUT` — `null`
- inputs: 0 ← `bound1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete2` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete3` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = FE_floor_slats · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/bound2` — `bound`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/BOT_FLOOR_BASE_OUT` — `null`
- inputs: 0 ← `bound2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `primdel` = copynum

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = copyGroup*

#### `/FE_BASE_OUT` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/establish_bounds` — `subnet`

#### `/MOD_HEIGHT_OUT` — `null`
- inputs: 0 ← `establish_bounds`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet2` — `subnet`

#### `/BASE_BOUNDS_OUT` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `iterations` = 2 · `resolution` = "res5"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = " uv" · `usenewname` = "on" · `newname` = uv2

#### `/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `attribcopy1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../uv_light_maps_on")`

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch1`
- parms: `g0` = 0

#### `/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uv")`

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `group` = FE_base_support · `class` = 3 · `color` = ƒ`ch("../colorr")` ƒ`ch("../colorg")` ƒ`ch("../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = FE_floor_slats · `class` = 3 · `color` = ƒ`ch("../color2r")` ƒ`ch("../color2g")` ƒ`ch("../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = FE_guard_rail · `class` = 3 · `color` = ƒ`ch("../color3r")` ƒ`ch("../color3g")` ƒ`ch("../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = FE_upright_supports · `class` = 3 · `color` = ƒ`ch("../color4r")` ƒ`ch("../color4g")` ƒ`ch("../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = angle_supports · `class` = 3 · `color` = ƒ`ch("../color5r")` ƒ`ch("../color5g")` ƒ`ch("../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = ladder · `class` = 3 · `color` = ƒ`ch("../color6r")` ƒ`ch("../color6g")` ƒ`ch("../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = stairs · `class` = 3 · `color` = ƒ`ch("../color7r")` ƒ`ch("../color7g")` ƒ`ch("../color7b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/switch4` — `switch`
- inputs: 0 ← `groupdelete2`; 1 ← `color8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../color_on")`

#### `/material1` — `material`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/fireescape

#### `/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/FIRE_ESCAPE_OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/mats` — `matnet`

### Network `/create_stairs` (35 nodes, context Sop)


#### `/create_stairs/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = -2 0 0 · `dir` = 1 0 0 · `dist` = 0.40000000000000002 · `points` = 2 · `order` = 2

#### `/create_stairs/copy1` — `copyxform`
- inputs: 0 ← `line2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../stair_num")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0.20000000000000001 0.20000000000000001 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/create_stairs/grouprange1` — `grouprange`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_stairs/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stairs/skin1` — `skin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/create_stairs/delete2` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stairs/primitive1` — `primitive`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=73)]: `s` = 0.80000000000000004 1 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_stairs/convert1` — `convert`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_stairs/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.59999999999999998 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_stairs/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_stairs/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "on"

#### `/create_stairs/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.012 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_stairs/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_stairs/null1` — `null`
- inputs: 0 ← `polyextrude4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stairs/transform3` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude2/translatez")` · `r` = 0 0 0 · `s` = 1 1 -1 · `scale` = 1

#### `/create_stairs/reverse1` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_stairs/merge1` — `merge`
- inputs: 0 ← `null1`; 1 ← `reverse1`

#### `/create_stairs/stair_base` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stairs/merge2` — `merge`
- inputs: 0 ← `stair_base`; 1 ← `merge1`

#### `/create_stairs/transform5` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_stairs/delete7` — `delete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3347)]: `group` = stair_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stairs/create_steps` — `subnet`
- inputs: 0 ← `transform5`

#### `/create_stairs/merge3` — `merge`
- inputs: 0 ← `create_steps`; 1 ← `delete7`

#### `/create_stairs/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = class · `primdel` = "copynum name" · `dtldel` = varmap

#### `/create_stairs/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_stairs/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_stairs/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001 · `r` = -27 0 0

#### `/create_stairs/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_stairs/switch1` — `switch`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_light_maps_on")`

#### `/create_stairs/stairs` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stairs/output0` — `output`
- inputs: 0 ← `stairs`
- parms: `outputidx` = 0

#### `/create_stairs/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stairs/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stairs/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_stairs/STAIR_RAIL_THICK` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_stairs/create_steps` (19 nodes, context Sop)


#### `/create_stairs/create_steps/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = stair_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stairs/create_steps/fuse1` — `fuse`
- inputs: 0 ← `delete3`

#### `/create_stairs/create_steps/delete4` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stairs/create_steps/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_stairs/create_steps/connectivity1` — `connectivity`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=108)]: `connecttype` = "point" · `createvarmap` = "on" · `varname` = $CLASS

#### `/create_stairs/create_steps/partition1` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = piece$CLASS

#### `/create_stairs/create_steps/name1` — `name`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = piece0 · `name1` = piece0

#### `/create_stairs/create_steps/foreach_begin1` — `block_begin`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/create_stairs/create_steps/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_stairs/create_steps/delete5` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stairs/create_steps/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.040000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_stairs/create_steps/tread_support` — `groupcreate`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stairs/create_steps/delete6` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stairs/create_steps/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0099999999999997868 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/create_stairs/create_steps/tread_top` — `groupcreate`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stairs/create_steps/merge3` — `merge`
- inputs: 0 ← `tread_support`; 1 ← `tread_top`

#### `/create_stairs/create_steps/foreach_end1` — `block_end`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = name · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/create_stairs/create_steps/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

#### `/create_stairs/create_steps/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_base` (35 nodes, context Sop)


#### `/create_base/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_base/BASE_IN` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/add1` — `add`
- inputs: 0 ← `BASE_IN`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/create_base/add2` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `group` = "0 2" · `closedall` = "off" · `usept0` = "off"

#### `/create_base/add3` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `group` = "1 3" · `closedall` = "off" · `usept0` = "off"

#### `/create_base/add4` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `group` = "2 3" · `closedall` = "off" · `usept0` = "off"

#### `/create_base/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CURVE_01

#### `/create_base/convert1` — `convert`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/create_base/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CURVE_02

#### `/create_base/convert2` — `convert`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/create_base/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CURVE_03

#### `/create_base/convert3` — `convert`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/create_base/merge2` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`; 2 ← `convert3`

#### `/create_base/join1` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/create_base/create_rail` — `subnet` [display, render]

#### `/create_base/create_upright_supports` — `subnet`

#### `/create_base/merge7` — `merge`
- inputs: 0 ← `create_rail`; 1 ← `create_upright_supports`

#### `/create_base/transform5` — `xform`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_floor_slats` — `subnet`

#### `/create_base/merge4` — `merge`
- inputs: 0 ← `transform5`; 1 ← `create_floor_slats`

#### `/create_base/transform14` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_base_supports` — `subnet`

#### `/create_base/merge6` — `merge`
- inputs: 0 ← `transform14`; 1 ← `create_base_supports`

#### `/create_base/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `packbetween` = "on" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `iterations` = 2 · `resolution` = "res3"

#### `/create_base/switch1` — `switch`
- inputs: 0 ← `merge6`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_light_maps_on")`

#### `/create_base/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/create_base/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/bound1` — `bound`
- inputs: 0 ← `(1)`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/create_base/transform2` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/STAIRS_IN` — `null`
- inputs: 0 ← `(1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/edit1` — `edit`
- inputs: 0 ← `delete1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1 3" · `grouptype` = "points" · `t` = 2 0 0 · `s` = 1 1 1 · `p` = 4 0 0.80000001192092896 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/create_base/CURVE_01` — `null`
- inputs: 0 ← `add2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/CURVE_02` — `null`
- inputs: 0 ← `add4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/CURVE_03` — `null`
- inputs: 0 ← `add3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/CURVE_ALL` — `null`
- inputs: 0 ← `join1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_base/create_rail` (26 nodes, context Sop)


#### `/create_base/create_rail/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.10000000000000001 0.050000000000000003 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/create_base/create_rail/add1` — `add`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/create_base/create_rail/add2` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `remove` = "on" · `add` = "group" · `closedall` = "off" · `usept0` = "off"

#### `/create_base/create_rail/delete2` — `delete`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_base/create_rail/delete1` — `delete`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_base/create_rail/transform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_base/create_rail/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `transform2`

#### `/create_base/create_rail/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/create_base/create_rail/carve1` — `carve` [template]
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_base/create_rail/PROFILE_OUT` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/create_rail/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CURVE_ALL

#### `/create_base/create_rail/sweep3` — `sweep`
- inputs: 0 ← `PROFILE_OUT`; 1 ← `object_merge6`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "on" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/create_base/create_rail/skin3` — `skin`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/create_base/create_rail/convert4` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_base/create_rail/transform1` — `xform`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_rail/reverse2` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/create_rail/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_base/create_rail/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_base/create_rail/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = class

#### `/create_base/create_rail/FE_guard_rail` — `groupcreate`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_base/create_rail/output0` — `output`
- inputs: 0 ← `FE_guard_rail`
- parms: `outputidx` = 0

#### `/create_base/create_rail/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/create_rail/convert1` — `convert`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/create_base/create_rail/ends1` — `ends`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=70)]: `closeu` = "open" · `closev` = "unroll"

#### `/create_base/create_rail/reverse1` — `reverse`
- parms: `group` = "" · `vtxsort` = "reversev" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/create_rail/add3` — `add`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

### Network `/create_base/create_upright_supports` (37 nodes, context Sop)


#### `/create_base/create_upright_supports/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CURVE_01

#### `/create_base/create_upright_supports/resample_MASTER` — `resample`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../up_support_space")` · `dosegs` = "off" · `segs` = 10

#### `/create_base/create_upright_supports/grouprange1` — `grouprange`
- inputs: 0 ← `resample_MASTER`
- parms [defaults: consensus(n=378)]: `groupname1` = delete_pts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_base/create_upright_supports/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = delete_pts · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_base/create_upright_supports/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete4`
- parms: `snippet` = "@N = {0,-1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_base/create_upright_supports/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CURVE_03

#### `/create_base/create_upright_supports/transform11` — `xform`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_upright_supports/resample_MASTER1` — `resample`
- inputs: 0 ← `transform11`
- comment: Referenced from resample_MASTER
- parms [defaults: consensus(n=443)]: `group` = ƒ`chs("../resample_MASTER/group")` · `lod` = ƒ`ch("../resample_MASTER/lod")` · `edge` = ƒ`ch("../resample_MASTER/edge")` · `method` = ƒ`ch("../resample_MASTER/method")` · `measure` = ƒ`ch("../resample_MASTER/measure")` · `dolength` = ƒ`ch("../resample_MASTER/dolength")` · `length` = ƒ`ch("../resample_MASTER/length")` · `dosegs` = ƒ`ch("../resample_MASTER/dosegs")` · `segs` = ƒ`ch("../resample_MASTER/segs")` · `useattribs` = ƒ`ch("../resample_MASTER/useattribs")` · `allequal` = ƒ`ch("../resample_MASTER/allequal")` · `last` = ƒ`ch("../resample_MASTER/last")` · `randomshift` = ƒ`ch("../resample_MASTER/randomshift")` · `onlypoints` = ƒ`ch("../resample_MASTER/onlypoints")` · `treatpolysas` = ƒ`ch("../resample_MASTER/treatpolysas")` · `outputsubdpoly` = ƒ`ch("../resample_MASTER/outputsubdpoly")` · `doptdistattr` = ƒ`ch("../resample_MASTER/doptdistattr")` · `ptdistattr` = ƒ`chs("../resample_MASTER/ptdistattr")` · `dotangentattr` = ƒ`ch("../resample_MASTER/dotangentattr")` · `tangentattr` = ƒ`chs("../resample_MASTER/tangentattr")` · `docurveuattr` = ƒ`ch("../resample_MASTER/docurveuattr")` · `curveuattr` = ƒ`chs("../resample_MASTER/curveuattr")` · `docurvenumattr` = ƒ`ch("../resample_MASTER/docurvenumattr")` · `curvenumattr` = ƒ`chs("../resample_MASTER/curvenumattr")`

#### `/create_base/create_upright_supports/grouprange2` — `grouprange`
- inputs: 0 ← `resample_MASTER1`
- parms [defaults: consensus(n=378)]: `groupname1` = delete_pts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_base/create_upright_supports/delete5` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = delete_pts · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_base/create_upright_supports/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete5`
- parms: `snippet` = "@N = {0,-1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_base/create_upright_supports/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CURVE_02

#### `/create_base/create_upright_supports/resample_MASTER2` — `resample`
- inputs: 0 ← `object_merge5`
- comment: Referenced from resample_MASTER
- parms [defaults: consensus(n=443)]: `group` = ƒ`chs("../resample_MASTER/group")` · `lod` = ƒ`ch("../resample_MASTER/lod")` · `edge` = ƒ`ch("../resample_MASTER/edge")` · `method` = ƒ`ch("../resample_MASTER/method")` · `measure` = ƒ`ch("../resample_MASTER/measure")` · `dolength` = ƒ`ch("../resample_MASTER/dolength")` · `length` = ƒ`ch("../resample_MASTER/length")` · `dosegs` = ƒ`ch("../resample_MASTER/dosegs")` · `segs` = ƒ`ch("../resample_MASTER/segs")` · `useattribs` = ƒ`ch("../resample_MASTER/useattribs")` · `allequal` = ƒ`ch("../resample_MASTER/allequal")` · `last` = ƒ`ch("../resample_MASTER/last")` · `randomshift` = ƒ`ch("../resample_MASTER/randomshift")` · `onlypoints` = ƒ`ch("../resample_MASTER/onlypoints")` · `treatpolysas` = ƒ`ch("../resample_MASTER/treatpolysas")` · `outputsubdpoly` = ƒ`ch("../resample_MASTER/outputsubdpoly")` · `doptdistattr` = ƒ`ch("../resample_MASTER/doptdistattr")` · `ptdistattr` = ƒ`chs("../resample_MASTER/ptdistattr")` · `dotangentattr` = ƒ`ch("../resample_MASTER/dotangentattr")` · `tangentattr` = ƒ`chs("../resample_MASTER/tangentattr")` · `docurveuattr` = ƒ`ch("../resample_MASTER/docurveuattr")` · `curveuattr` = ƒ`chs("../resample_MASTER/curveuattr")` · `docurvenumattr` = ƒ`ch("../resample_MASTER/docurvenumattr")` · `curvenumattr` = ƒ`chs("../resample_MASTER/curvenumattr")`

#### `/create_base/create_upright_supports/grouprange3` — `grouprange`
- inputs: 0 ← `resample_MASTER2`
- parms [defaults: consensus(n=378)]: `groupname1` = delete_pts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_base/create_upright_supports/delete6` — `delete`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=3347)]: `group` = delete_pts · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_base/create_upright_supports/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete6`
- parms: `snippet` = "@N = {0,-1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_base/create_upright_supports/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PROFILE_OUT

#### `/create_base/create_upright_supports/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_upright_supports/copytopoints1` — `copytopoints`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_base/create_upright_supports/convert5` — `convert`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_base/create_upright_supports/copytopoints2` — `copytopoints`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_base/create_upright_supports/convert6` — `convert`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_base/create_upright_supports/copytopoints3` — `copytopoints`
- inputs: 0 ← `object_merge1`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_base/create_upright_supports/convert7` — `convert`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_base/create_upright_supports/merge5` — `merge`
- inputs: 0 ← `convert5`; 1 ← `convert6`; 2 ← `convert7`

#### `/create_base/create_upright_supports/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../../../up_support_height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_base/create_upright_supports/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_base/create_upright_supports/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_base/create_upright_supports/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../uv_light_maps_on")`

#### `/create_base/create_upright_supports/reverse1` — `reverse`
- inputs: 0 ← `switch1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/create_upright_supports/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/create_base/create_upright_supports/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = "N class" · `dtldel` = "varmap coverage numnonpacked"

#### `/create_base/create_upright_supports/FE_upright_supports` — `groupcreate`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_base/create_upright_supports/output0` — `output`
- inputs: 0 ← `FE_upright_supports`
- parms: `outputidx` = 0

#### `/create_base/create_upright_supports/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/create_upright_supports/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `type` = "nurbs" · `orient` = "xy" · `size` = 0.050000000000000003 0.02 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/create_base/create_upright_supports/PROFILE_OUT` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_base/create_floor_slats` (28 nodes, context Sop)


#### `/create_base/create_floor_slats/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CURVE_01

#### `/create_base/create_floor_slats/resample1` — `resample`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../../floor_slats_number")`

#### `/create_base/create_floor_slats/carve1` — `carve`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/create_base/create_floor_slats/fuse1` — `fuse`
- inputs: 0 ← `carve1`

#### `/create_base/create_floor_slats/primitive1` — `primitive`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=73)]: `s` = 0.83999999999999997 0.83999999999999997 0.83999999999999997 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_base/create_floor_slats/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`bbox("../../BASE_IN", D_XSIZE)` 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_base/create_floor_slats/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_base/create_floor_slats/group1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../STAIR_BOUNDS_IN", D_XSIZE)+20` ƒ`bbox("../STAIR_BOUNDS_IN", D_YSIZE)+10` ƒ`bbox("../STAIR_BOUNDS_IN", D_ZSIZE)` · `t` = ƒ`centroid("../STAIR_BOUNDS_IN", D_X)` ƒ`centroid("../STAIR_BOUNDS_IN", D_Y)` ƒ`centroid("../STAIR_BOUNDS_IN", D_Z)` · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_base/create_floor_slats/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_base/create_floor_slats/knife1` — `knife`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../STAIR_BOUNDS_IN", D_XMAX)-bbox("../STAIR_RAIL_SIZE", D_XSIZE)` 0 0 · `dir` = 1 0 0

#### `/create_base/create_floor_slats/knife2` — `knife`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../STAIR_BOUNDS_IN", D_XMIN)+bbox("../STAIR_RAIL_SIZE", D_XSIZE)` 0 2 · `dir` = 1 0 0

#### `/create_base/create_floor_slats/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_base/create_floor_slats/merge1` — `merge`
- inputs: 0 ← `delete3`; 1 ← `knife1`; 2 ← `knife2`

#### `/create_base/create_floor_slats/polyext_SLAT_THICK` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_base/create_floor_slats/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyext_SLAT_THICK`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_base/create_floor_slats/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res4"

#### `/create_base/create_floor_slats/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../uv_light_maps_on")`

#### `/create_base/create_floor_slats/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `ptdel` = class · `primdel` = "copynum name" · `dtldel` = "coverage numnonpacked varmap"

#### `/create_base/create_floor_slats/reverse1` — `reverse`
- inputs: 0 ← `attribdelete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/create_floor_slats/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_base/create_floor_slats/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/create_base/create_floor_slats/FE_floor_slats` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_base/create_floor_slats/OUT` — `null` [display, render]
- inputs: 0 ← `FE_floor_slats`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/create_floor_slats/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIRS_IN

#### `/create_base/create_floor_slats/bound1` — `bound`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/create_base/create_floor_slats/STAIR_BOUNDS_IN` — `null`
- inputs: 0 ← `bound1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/create_floor_slats/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../create_stairs/STAIR_RAIL_THICK

#### `/create_base/create_floor_slats/STAIR_RAIL_SIZE` — `null`
- inputs: 0 ← `object_merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_base/create_base_supports` (11 nodes, context Sop)


#### `/create_base/create_base_supports/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_IN

#### `/create_base/create_base_supports/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_base/create_base_supports/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_base/create_base_supports/transform1` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_base_supports/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`abs(ch("../../create_floor_slats/polyext_SLAT_THICK/dist"))` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/create_base_supports/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_base/create_base_supports/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_base/create_base_supports/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = class · `primdel` = "copynum name" · `dtldel` = varmap

#### `/create_base/create_base_supports/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_base/create_base_supports/FE_base_support` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_base/create_base_supports/OUT` — `null` [display, render]
- inputs: 0 ← `FE_base_support`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_angle_supports` (15 nodes, context Sop)


#### `/create_angle_supports/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "on" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../../BASE_BOUNDS_OUT", D_YMIN)` ƒ`bbox("../../BASE_OUT", D_ZMIN)` · `pt1` = 0 ƒ`ch("pt0y")` ƒ`bbox("../../BASE_OUT", D_ZMAX)` · `pt2` = 0 ƒ`-ch("../../angle_support_height")` ƒ`bbox("../../BASE_OUT", D_ZMIN)`

#### `/create_angle_supports/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.078 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_angle_supports/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/create_angle_supports/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_angle_supports/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_angle_supports/transform4` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../../BASE_BOUNDS_OUT", D_XMAX)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_angle_supports/mirror1` — `mirror`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_angle_supports/transform6` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../../BASE_BOUNDS_OUT", D_XMIN)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_angle_supports/transform7` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_angle_supports/merge4` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform4`

#### `/create_angle_supports/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_angle_supports/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/create_angle_supports/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_angle_supports/angle_supports` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_angle_supports/OUT` — `null` [display, render]
- inputs: 0 ← `angle_supports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateTopModule` (17 nodes, context Sop)


#### `/CreateTopModule/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/CreateTopModule/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../ANGLE_SUPPORTS_OUT

#### `/CreateTopModule/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateTopModule/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../copy2/ncy")* bbox("../../MOD_HEIGHT_OUT", D_YSIZE)+bbox("../../MOD_HEIGHT_OUT", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateTopModule/group1` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateTopModule/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = FE_floor_slats · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateTopModule/bound1` — `bound`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateTopModule/LadderGenerator1` — `AB::LadderGenerator::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ladder_height` = ƒ`ch("../../ladder_height")` · `parapet_height` = ƒ`ch("../../parapet_height")` · `ladder_width` = ƒ`ch("../../ladder_width")` · `ladder_depth` = ƒ`ch("../../ladder_depth")` · `radius` = ƒ`ch("../../radius")` · `div` = ƒ`ch("../../div")` · `segs` = ƒ`ch("../../segs")`

#### `/CreateTopModule/transform1` — `xform`
- inputs: 0 ← `LadderGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 4 ƒ`bbox("../FLOOR_BBOX", D_YMAX)` 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateTopModule/transform5` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../ladder_tx_adj")` 0 ƒ`ch("../../ladder_tz_adj")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateTopModule/merge2` — `merge`
- inputs: 0 ← `group1`; 1 ← `transform5`

#### `/CreateTopModule/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateTopModule/switch1` — `switch`
- inputs: 0 ← `merge2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on2")`

#### `/CreateTopModule/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CreateTopModule/OUT` — `null`
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateTopModule/FLOOR_BBOX` — `null`
- inputs: 0 ← `bound1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateTopModule/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/establish_bounds` (6 nodes, context Sop)


#### `/establish_bounds/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/establish_bounds/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIRS_OUT

#### `/establish_bounds/merge4` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge5`

#### `/establish_bounds/knife1` — `knife`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/establish_bounds/bound3` — `bound`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/establish_bounds/OUT` — `null` [display, render]
- inputs: 0 ← `bound3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/subnet2` (4 nodes, context Sop)


#### `/subnet2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/subnet2/delete5` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = FE_base_support · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/delete4` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/OUT` — `null` [display, render]
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/mats` (1 nodes, context Vop)


#### `/mats/fireescape` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

## Code (wrangles, Python, multi-line strings) in full
