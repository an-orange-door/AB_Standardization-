# AirConCondeserGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.AirConCondeserGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/AirConCondeserGenerator_1.0/AB_8_8Sop_1AirConCondeserGenerator_8_83.0`
- operator: `AB::AirConCondeserGenerator::3.0` label "AB Air-Con Condeser"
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

## Node type census

`principledshadercore` 12, `delete` 9, `xform` 9, `polyextrude::2.0` 7, `output` 6, `subnet` 5, `null` 5, `groupcreate` 5, `merge` 3, `reverse` 3, `object_merge` 3, `boolean::2.0` 2, `matnet` 2, `material` 2, `box` 2, `primitive` 2, `switch` 2, `block_end` 1, `block_begin` 1, `grouprange` 1, `tube` 1, `facet` 1, `normal` 1, `fuse::2.0` 1, `copytopoints::2.0` 1, `uvquickshade` 1, `attribdelete` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (9 nodes, context Sop)


#### `/create_ac_condensers` — `subnet`

#### `/AC_COND_OUT` — `null` [display, render]
- inputs: 0 ← `create_ac_condensers`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_ac_duct` — `subnet`

#### `/AC_DUCT_OUT` — `null`
- inputs: 0 ← `create_ac_duct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `AC_COND_OUT`
- parms: `g0` = 0

#### `/vis_uv` — `switch`
- inputs: 0 ← `AC_COND_OUT`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uvs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `vis_uv`
- parms: `vtxdel` = Cd

#### `/switch3` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `vis_uv`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/create_ac_condensers` (17 nodes, context Sop)


#### `/create_ac_condensers/CUTTER_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CUTTERS_OUT

#### `/create_ac_condensers/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AC_BASE_OUT

#### `/create_ac_condensers/boolean1` — `boolean::2.0`
- inputs: 0 ← `CUTTER_IN`; 1 ← `object_merge2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `subtractchoices` = "bminusa" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_ac_condensers/boolean2` — `boolean::2.0`
- inputs: 0 ← `CUTTER_IN`; 1 ← `object_merge2`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `subtractchoices` = "bminusa" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_ac_condensers/z3` — `groupcreate`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/create_ac_condensers/delete3` — `delete`
- inputs: 0 ← `z3`
- parms [defaults: consensus(n=3347)]: `group` = z3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans` — `subnet`
- inputs: 0 ← `delete3`

#### `/create_ac_condensers/merge3` — `merge`
- inputs: 0 ← `boolean1`; 1 ← `create_fans`

#### `/create_ac_condensers/transform5` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_ac_condensers/material1` — `material`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/create_ac_condensers/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/create_ac_condensers/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_ac_condensers/AC_create_base` — `subnet`

#### `/create_ac_condensers/AC_BASE_OUT` — `null`
- inputs: 0 ← `AC_create_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_ac_condensers/mats` — `matnet`

#### `/create_ac_condensers/create_cutters` — `subnet`

#### `/create_ac_condensers/CUTTERS_OUT` — `null`
- inputs: 0 ← `create_cutters`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_ac_condensers/create_fans` (25 nodes, context Sop)


#### `/create_ac_condensers/create_fans/foreach_begin1` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/create_ac_condensers/create_fans/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.029000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_fans/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.09256860613822937 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_fans/reverse2` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_ac_condensers/create_fans/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.33500000000000002 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_fans/grouprange1` — `grouprange`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_ac_condensers/create_fans/delete6` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.025000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_fans/transform5` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-(ch("../polyextrude3/dist")*0.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_ac_condensers/create_fans/reverse4` — `reverse`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_ac_condensers/create_fans/delete7` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans/transform6` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.69999999999999996 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_ac_condensers/create_fans/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-(ch("../polyextrude3/dist")*0.25)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_ac_condensers/create_fans/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_fans/delete8` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans/delete9` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_fans/transform8` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.69999999999999996 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_ac_condensers/create_fans/merge2` — `merge`
- inputs: 0 ← `delete8`; 1 ← `transform8`

#### `/create_ac_condensers/create_fans/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.025000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_fans/reverse3` — `reverse`
- inputs: 0 ← `polyextrude6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_ac_condensers/create_fans/merge1` — `merge`
- inputs: 0 ← `reverse2`; 1 ← `reverse4`; 2 ← `reverse3`

#### `/create_ac_condensers/create_fans/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/create_ac_condensers/create_fans/output0` — `output`
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/create_ac_condensers/AC_create_base` (7 nodes, context Sop)


#### `/create_ac_condensers/AC_create_base/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 2.3500000000000001 ƒ`ch("sizex")*2` 1 · `t` = 0 0 0 · `divrate` = 2 3 2

#### `/create_ac_condensers/AC_create_base/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_ac_condensers/AC_create_base/x1` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/create_ac_condensers/AC_create_base/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/create_ac_condensers/AC_create_base/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/create_ac_condensers/AC_create_base/z2` — `groupcreate` [display, render]
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/create_ac_condensers/AC_create_base/output0` — `output`
- inputs: 0 ← `z2`
- parms: `outputidx` = 0

### Network `/create_ac_condensers/mats` (6 nodes, context Vop)


#### `/create_ac_condensers/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_condensers/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_condensers/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_condensers/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_condensers/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_condensers/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

### Network `/create_ac_condensers/create_cutters` (15 nodes, context Sop)


#### `/create_ac_condensers/create_cutters/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../AC_BASE_OUT

#### `/create_ac_condensers/create_cutters/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = z2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_cutters/facet1` — `facet`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/create_ac_condensers/create_cutters/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 0.65000000000000002 ƒ`ch("sx")` ƒ`ch("sx")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_ac_condensers/create_cutters/delete2` — `delete`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_ac_condensers/create_cutters/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.27150201797485352 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_ac_condensers/create_cutters/tube1` — `tube`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 1 · `cols` = 24

#### `/create_ac_condensers/create_cutters/transform2` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/create_ac_condensers/create_cutters/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_ac_condensers/create_cutters/primitive2` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 ƒ`ch("sx")` ƒ`ch("sx")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_ac_condensers/create_cutters/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_ac_condensers/create_cutters/transform4` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_ac_condensers/create_cutters/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform4`; 1 ← `fuse1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_ac_condensers/create_cutters/transform3` — `xform` [display, render]
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.13495723307132712 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_ac_condensers/create_cutters/output0` — `output`
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

### Network `/create_ac_duct` (4 nodes, context Sop)


#### `/create_ac_duct/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/create_ac_duct/mats` — `matnet`

#### `/create_ac_duct/material1` — `material`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/create_ac_duct/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

### Network `/create_ac_duct/mats` (6 nodes, context Vop)


#### `/create_ac_duct/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_duct/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_duct/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_duct/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_duct/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_ac_duct/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

## Code (wrangles, Python, multi-line strings) in full
