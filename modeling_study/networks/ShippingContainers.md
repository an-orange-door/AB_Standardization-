# ShippingContainers 4.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.ShippingContainers.4.0.hda`
- extracted: `C:/abtmp/mx/ShippingContainers_4.0/AB_8_8Sop_1ShippingContainers_8_84.0`
- operator: `AB::ShippingContainers::4.0` label "AB Shipping Containers"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 247
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `color` "Color" color size 3 · default `0.3 0.075 0.075` · range `0 1`

## Node type census

`null` 44, `groupcreate` 32, `delete` 31, `object_merge` 30, `polyextrude::2.0` 17, `merge` 14, `groupdelete` 12, `subnet` 11, `polybevel::2.0` 6, `switch` 5, `output` 5, `uvunwrap` 4, `box` 4, `grid` 4, `grouprange` 4, `mirror` 3, `xform` 3, `boolean::2.0` 3, `bound` 3, `reverse` 3, `normal` 2, `uvlayout::3.0` 2, `fuse` 2, `attribdelete` 1, `color` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (95 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructSideFrame/SIDE_FRAME_OUT

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructSideFrame/SIDE_WALL_EXT_OUT

#### `/merge1` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge1`

#### `/mirror1` — `mirror`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructTop/TOP_FRAME_OUT

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructTop/TOP_WALL_EXT_OUT

#### `/merge2` — `merge`
- inputs: 0 ← `object_merge4`; 1 ← `object_merge3`

#### `/null8` — `null`
- inputs: 0 ← `mirror1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/null9` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructFront/FRONT_DOOR_OUT

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructFront/FRONT_FRAME_OUT

#### `/merge4` — `merge`
- inputs: 0 ← `object_merge8`; 1 ← `object_merge6`

#### `/null10` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructBack/BACK_EXT_OUT

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ConstructBack/BACK_FRAME_OUT

#### `/merge5` — `merge`
- inputs: 0 ← `object_merge9`; 1 ← `object_merge5`

#### `/null11` — `null`
- inputs: 0 ← `merge5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge19` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../floor_const/FLOOR_OUT

#### `/null12` — `null`
- inputs: 0 ← `object_merge19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge20` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../interior/OUT

#### `/null7` — `null`
- inputs: 0 ← `object_merge20`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge3` — `merge`
- inputs: 0 ← `null8`; 1 ← `null9`; 2 ← `null10`; 3 ← `null11`; 4 ← `null12`; 5 ← `null7`

#### `/CreateBase` — `subnet`

#### `/null6` — `null`
- inputs: 0 ← `CreateBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFrame` — `subnet`

#### `/null3` — `null`
- inputs: 0 ← `CreateFrame`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateEntrance` — `subnet`

#### `/null5` — `null`
- inputs: 0 ← `CreateEntrance`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBottom` — `subnet`

#### `/null4` — `null`
- inputs: 0 ← `CreateBottom`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge6` — `merge`
- inputs: 0 ← `null6`; 1 ← `null3`; 2 ← `null5`; 3 ← `null4`

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "off"

#### `/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/color1` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../colorr")` ƒ`ch("../colorg")` ƒ`ch("../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 2.4384 2.62128 12.192 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CONT_SIZE_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CONT_SIZE_OUT

#### `/container_base` — `groupcreate`
- inputs: 0 ← `CONT_SIZE_IN`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/sides_1` — `groupcreate`
- inputs: 0 ← `container_base`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/sides_2` — `groupcreate`
- inputs: 0 ← `sides_1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/object_merge14` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CONT_BASE_OUT

#### `/delete1` — `delete`
- inputs: 0 ← `object_merge14`
- parms [defaults: consensus(n=3347)]: `group` = sides_1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.075 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../polyextrude1/inset")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SIDE_BASE_OUT` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete17` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SIDE_FRAME_OUT_CU` — `null`
- inputs: 0 ← `delete17`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/top` — `groupcreate`
- inputs: 0 ← `sides_2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CONT_BASE_OUT

#### `/delete4` — `delete`
- inputs: 0 ← `object_merge13`
- parms [defaults: consensus(n=3347)]: `group` = top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../polyextrude1/inset")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/delete5` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TOP_BASE_OUT` — `null`
- inputs: 0 ← `delete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete16` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/TOP_FRAME_OUT_CU` — `null`
- inputs: 0 ← `delete16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/floor` — `groupcreate`
- inputs: 0 ← `top`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/front` — `groupcreate`
- inputs: 0 ← `floor`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/back` — `groupcreate`
- inputs: 0 ← `front`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CONT_BASE_OUT

#### `/delete7` — `delete`
- inputs: 0 ← `object_merge11`
- parms [defaults: consensus(n=3347)]: `group` = front · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CONT_BASE_OUT

#### `/delete8` — `delete`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=3347)]: `group` = back · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CONT_BASE_OUT

#### `/delete9` — `delete`
- inputs: 0 ← `object_merge12`
- parms [defaults: consensus(n=3347)]: `group` = floor · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FLOOR_BASE_OUT` — `null`
- inputs: 0 ← `delete9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1` — `subnet`
- inputs: 0 ← `delete7`

#### `/delete11` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = frame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FRONT_BASE_OUT_CU` — `null`
- inputs: 0 ← `delete11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/delete14` — `delete`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/BACK_INSET_OUT` — `null`
- inputs: 0 ← `delete14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete10` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = front_door_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FRONT_DOOR_BASE_OUT` — `null`
- inputs: 0 ← `delete10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete15` — `delete`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/BACK_FRAME_OUT_CU` — `null`
- inputs: 0 ← `delete15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CONT_BASE_OUT` — `null`
- inputs: 0 ← `back`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 2.4384 2.62128 6.81 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/switch1` — `switch`
- inputs: 0 ← `box1`; 1 ← `box2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CONT_SIZE_OUT` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructSideFrame` — `subnet` [display, render]

#### `/ConstructTop` — `subnet`

#### `/ConstructFront` — `subnet`

#### `/ConstructBack` — `subnet`

#### `/floor_const` — `subnet`

#### `/bound1` — `bound`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/BBOX` — `null`
- inputs: 0 ← `bound1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete12` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = interior_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/INTERIOR_BASE` — `null`
- inputs: 0 ← `delete12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/interior` — `subnet` [bypass]

#### `/BaseOut` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBase` (29 nodes, context Sop)

- dots: __dot1 ← box3 0 1

#### `/CreateBase/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseOut

#### `/CreateBase/delete19` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = interior_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBase/delete20` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = "side_walls back_walls" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateBase/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateBase/ext_walls` — `null`
- inputs: 0 ← `uvlayout2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBase/null6` — `null`
- inputs: 0 ← `delete19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBase/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ext_walls

#### `/CreateBase/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../null6

#### `/CreateBase/merge7` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateBase/box3` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 4.525174379348755 · `t` = 1.0116416215896606 0 -0.31539690494537354 · `divrate` = 4 4 4

#### `/CreateBase/delete1` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = back_walls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBase/box4` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1.9755661487579346 1.0046298503875732 · `t` = 1.0116416215896606 -0.16212421655654907 4.0590009689331055 · `divrate` = 4 4 4

#### `/CreateBase/merge1` — `merge`
- inputs: 0 ← `box3`; 1 ← `box4`

#### `/CreateBase/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBase/boolean1` — `boolean::2.0`
- inputs: 0 ← `delete1`; 1 ← `switch1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateBase/delete2` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = back_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBase/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `boolean1`

#### `/CreateBase/null1` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBase/boolean2` — `boolean::2.0`
- inputs: 0 ← `merge7`; 1 ← `box3`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateBase/bound2` — `bound`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateBase/merge8` — `merge`
- inputs: 0 ← `ext_walls`; 1 ← `null6`

#### `/CreateBase/boolean3` — `boolean::2.0`
- inputs: 0 ← `merge7`; 1 ← `box4`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateBase/bound3` — `bound`
- inputs: 0 ← `boolean3`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateBase/merge3` — `merge`
- inputs: 0 ← `bound2`; 1 ← `bound3`

#### `/CreateBase/switch3` — `switch` [display, render]
- inputs: 0 ← `bound2`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBase/merge9` — `merge`
- inputs: 0 ← `null1`; 1 ← `switch3`

#### `/CreateBase/switch2` — `switch`
- inputs: 0 ← `merge8`; 1 ← `merge9`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBase/output0` — `output`
- inputs: 0 ← `merge8`
- parms: `outputidx` = 0

### Network `/CreateFrame` (8 nodes, context Sop)


#### `/CreateFrame/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseOut

#### `/CreateFrame/delete18` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = frame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFrame/fuse1` — `fuse`
- inputs: 0 ← `delete18`

#### `/CreateFrame/frame_bev_edges` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateFrame/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `frame_bev_edges`
- parms [defaults: consensus(n=259)]: `group` = frame_bev_edges · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/CreateFrame/groupdelete2` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = frame_bev_edges

#### `/CreateFrame/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFrame/output0` — `output` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/CreateEntrance` (4 nodes, context Sop)


#### `/CreateEntrance/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseOut

#### `/CreateEntrance/delete21` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = front · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateEntrance/uvunwrap2` — `uvunwrap` [display, render]
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateEntrance/output0` — `output`
- inputs: 0 ← `uvunwrap2`
- parms: `outputidx` = 0

### Network `/CreateBottom` (4 nodes, context Sop)


#### `/CreateBottom/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseOut

#### `/CreateBottom/delete22` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = frame_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBottom/uvunwrap3` — `uvunwrap` [display, render]
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBottom/output0` — `output`
- inputs: 0 ← `uvunwrap3`
- parms: `outputidx` = 0

### Network `/subnet1` (21 nodes, context Sop)


#### `/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../polyextrude1/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../polyextrude1/inset")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/subnet1/group1` — `groupcreate`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/delete10` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet1/delete11` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet1/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 extrudeBackSeam extrudeFrontSeam"

#### `/subnet1/frame` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/transform1` — `xform`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.5 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 ƒ`$CEZ`

#### `/subnet1/front_door_base` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/groupdelete3` — `groupdelete`
- inputs: 0 ← `front_door_base`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 extrudeBackSeam extrudeFrontSeam extrudeFront container_base front"

#### `/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = front_ext · `outputback` = "off" · `outputsidegrp` = "off" · `sidegrp` = int_wall_sides

#### `/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = front_ext · `dist` = -12.04200038909912 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = int_wall_back · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = int_wall_sides

#### `/subnet1/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/subnet1/interior_walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/merge4` — `merge`
- inputs: 0 ← `frame`; 1 ← `groupdelete3`; 2 ← `interior_walls`

#### `/subnet1/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BBOX

#### `/subnet1/BBOX_IN` — `null`
- inputs: 0 ← `object_merge15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/OUT` — `null` [display, render]
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = front_ext · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet1/OUT_WINDOW_BASE` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ConstructSideFrame` (14 nodes, context Sop)


#### `/ConstructSideFrame/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "yz" · `size` = ƒ`bbox("../../SIDE_BASE_OUT", D_ZSIZE)` ƒ`bbox("../../SIDE_BASE_OUT", D_YSIZE)` · `t` = ƒ`centroid("../../SIDE_BASE_OUT", D_X)` ƒ`centroid("../../SIDE_BASE_OUT", D_Y)` ƒ`centroid("../../SIDE_BASE_OUT", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 60

#### `/ConstructSideFrame/side_ext_group` — `grouprange`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=378)]: `groupname1` = $OS · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/ConstructSideFrame/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `side_ext_group`
- parms [defaults: consensus(n=2149)]: `group` = side_ext_group · `dist` = 0.005 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `scale` = 1 0.75 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ConstructSideFrame/SIDE_BOUNDS_OUT` — `null`
- inputs: 0 ← `polyextrude3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructSideFrame/group1` — `groupcreate`
- inputs: 0 ← `SIDE_BOUNDS_OUT`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../SIDE_BOUNDS_OUT", D_XSIZE)+1` ƒ`bbox("../SIDE_BOUNDS_OUT", D_YSIZE)*.99` ƒ`bbox("../SIDE_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../SIDE_BOUNDS_OUT", D_X)` ƒ`centroid("../SIDE_BOUNDS_OUT", D_YMAX)+1` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructSideFrame/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../SIDE_BOUNDS_OUT", D_XSIZE)+1` ƒ`bbox("../SIDE_BOUNDS_OUT", D_YSIZE)` ƒ`bbox("../SIDE_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../SIDE_BOUNDS_OUT", D_X)` ƒ`centroid("../SIDE_BOUNDS_OUT", D_YMAX)-1` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructSideFrame/delete3` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ConstructSideFrame/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/ConstructSideFrame/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ConstructSideFrame/side_walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructSideFrame/SIDE_WALL_EXT_OUT` — `null` [display, render]
- inputs: 0 ← `side_walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructSideFrame/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SIDE_FRAME_OUT_CU

#### `/ConstructSideFrame/frame` — `groupcreate`
- inputs: 0 ← `object_merge15`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructSideFrame/SIDE_FRAME_OUT` — `null`
- inputs: 0 ← `frame`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ConstructTop` (14 nodes, context Sop)


#### `/ConstructTop/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../../TOP_BASE_OUT", D_XSIZE)` ƒ`bbox("../../TOP_BASE_OUT", D_ZSIZE)` · `t` = ƒ`centroid("../../TOP_BASE_OUT", D_X)` ƒ`centroid("../../TOP_BASE_OUT", D_Y)` ƒ`centroid("../../TOP_BASE_OUT", D_Z)` · `r` = 0 0 0 · `rows` = ƒ`ch("../../ConstructSideFrame/grid1/cols")` · `cols` = 2

#### `/ConstructTop/top_ext_group` — `grouprange`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=378)]: `groupname1` = $OS · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/ConstructTop/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `top_ext_group`
- parms [defaults: consensus(n=2149)]: `group` = top_ext_group · `dist` = ƒ`ch("../../ConstructSideFrame/polyextrude3/dist")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `scale` = 1 0.75 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ConstructTop/TOP_BOUNDS_OUT` — `null`
- inputs: 0 ← `polyextrude6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructTop/group3` — `groupcreate`
- inputs: 0 ← `TOP_BOUNDS_OUT`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../TOP_BOUNDS_OUT", D_XSIZE)+1` ƒ`bbox("../TOP_BOUNDS_OUT", D_YSIZE)+1` ƒ`bbox("../TOP_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../TOP_BOUNDS_OUT", D_X)+1` ƒ`bbox("../TOP_BOUNDS_OUT", D_YMAX)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructTop/group4` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../../ConstructSideFrame/SIDE_BOUNDS_OUT", D_XSIZE)+1` ƒ`bbox("../../ConstructSideFrame/SIDE_BOUNDS_OUT", D_YSIZE)` ƒ`bbox("../../ConstructSideFrame/SIDE_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../TOP_BOUNDS_OUT", D_X)-1` ƒ`bbox("../../ConstructSideFrame/SIDE_BOUNDS_OUT", D_YMAX)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructTop/delete6` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = "group3 group4" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ConstructTop/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/ConstructTop/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ConstructTop/side_walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructTop/TOP_WALL_EXT_OUT` — `null` [display, render]
- inputs: 0 ← `side_walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructTop/object_merge16` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../TOP_FRAME_OUT_CU

#### `/ConstructTop/frame` — `groupcreate`
- inputs: 0 ← `object_merge16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructTop/TOP_FRAME_OUT` — `null`
- inputs: 0 ← `frame`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ConstructFront` (36 nodes, context Sop)


#### `/ConstructFront/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../../FRONT_DOOR_BASE_OUT", D_XSIZE)` ƒ`bbox("../../FRONT_DOOR_BASE_OUT", D_YSIZE)` · `t` = ƒ`centroid("../../FRONT_DOOR_BASE_OUT", D_X)` ƒ`centroid("../../FRONT_DOOR_BASE_OUT", D_Y)` ƒ`centroid("../../FRONT_DOOR_BASE_OUT", D_Z)` · `r` = 0 0 0 · `rows` = 5 · `cols` = 2

#### `/ConstructFront/frnt_ext_group` — `grouprange`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=378)]: `groupname1` = $OS · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/ConstructFront/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `frnt_ext_group`
- parms [defaults: consensus(n=2149)]: `group` = frnt_ext_group · `dist` = 0.005 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `scale` = 0.8 1 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ConstructFront/transform1` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude8/dist")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ConstructFront/FRNT_DOOR_BOUNDS_OUT` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructFront/group5` — `groupcreate`
- inputs: 0 ← `FRNT_DOOR_BOUNDS_OUT`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../FRNT_DOOR_BOUNDS_OUT", D_XSIZE)` ƒ`bbox("../FRNT_DOOR_BOUNDS_OUT", D_YSIZE)+1` ƒ`bbox("../FRNT_DOOR_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../FRNT_DOOR_BOUNDS_OUT", D_X)+.5` ƒ`centroid("../FRNT_DOOR_BOUNDS_OUT", D_Y)` ƒ`centroid("../FRNT_DOOR_BOUNDS_OUT", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructFront/group6` — `groupcreate`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../FRNT_DOOR_BOUNDS_OUT", D_XSIZE)` ƒ`bbox("../FRNT_DOOR_BOUNDS_OUT", D_YSIZE)+1` ƒ`bbox("../FRNT_DOOR_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../FRNT_DOOR_BOUNDS_OUT", D_X)-.5` ƒ`centroid("../FRNT_DOOR_BOUNDS_OUT", D_Y)` ƒ`centroid("../FRNT_DOOR_BOUNDS_OUT", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructFront/delete12` — `delete`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=3347)]: `group` = "group5 group6" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ConstructFront/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/ConstructFront/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../subnet1/OUT_WINDOW_BASE

#### `/ConstructFront/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ConstructFront/reverse2` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ConstructFront/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.08 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ConstructFront/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ConstructFront/mirror1` — `mirror`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 ƒ`centroid("../delete1", D_Z)-(bbox("../delete1", D_ZSIZE)*.5)` · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.1 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ConstructFront/reverse3` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ConstructFront/fuse1` — `fuse`
- inputs: 0 ← `reverse3`

#### `/ConstructFront/edge_bev_grps` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/ConstructFront/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edge_bev_grps`
- parms [defaults: consensus(n=259)]: `group` = edge_bev_grps · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/ConstructFront/groupdelete2` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeBackSeam extrudeFrontSeam edge_bev_grps"

#### `/ConstructFront/window_frame` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructFront/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ConstructFront/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ConstructFront/groupdelete3` — `groupdelete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeBackSeam extrudeFrontSeam group1 front_ext front extrudeFront container_base"

#### `/ConstructFront/merge1` — `merge`
- inputs: 0 ← `window_frame`; 1 ← `groupdelete3`

#### `/ConstructFront/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ConstructFront/mirror2` — `mirror`
- inputs: 0 ← `polybevel3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ConstructFront/reverse1` — `reverse`
- inputs: 0 ← `mirror2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ConstructFront/groupdelete1` — `groupdelete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ConstructFront/front_doors` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructFront/switch1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `front_doors`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ConstructFront/front` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructFront/FRONT_DOOR_OUT` — `null` [display, render]
- inputs: 0 ← `front`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructFront/object_merge17` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FRONT_BASE_OUT_CU

#### `/ConstructFront/frame` — `groupcreate`
- inputs: 0 ← `object_merge17`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructFront/FRONT_FRAME_OUT` — `null`
- inputs: 0 ← `frame`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ConstructBack` (14 nodes, context Sop)


#### `/ConstructBack/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../../BACK_INSET_OUT", D_XSIZE)` ƒ`bbox("../../BACK_INSET_OUT", D_YSIZE)` · `t` = ƒ`centroid("../../BACK_INSET_OUT", D_X)` ƒ`centroid("../../BACK_INSET_OUT", D_Y)` ƒ`centroid("../../BACK_INSET_OUT", D_Z)` · `r` = 0 0 0 · `rows` = ƒ`ch("../../ConstructFront/grid3/rows")` · `cols` = 2

#### `/ConstructBack/back_ext_group` — `grouprange`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=378)]: `groupname1` = $OS · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/ConstructBack/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `back_ext_group`
- parms [defaults: consensus(n=2149)]: `group` = back_ext_group · `dist` = ƒ`-ch("../../ConstructFront/polyextrude8/dist")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `scale` = 0.8 1 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ConstructBack/BACK_BOUNDS_OUT` — `null`
- inputs: 0 ← `polyextrude9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructBack/group8` — `groupcreate`
- inputs: 0 ← `BACK_BOUNDS_OUT`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../BACK_BOUNDS_OUT", D_XSIZE)` ƒ`bbox("../BACK_BOUNDS_OUT", D_YSIZE)+1` ƒ`bbox("../BACK_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../BACK_BOUNDS_OUT", D_X)+.5` ƒ`centroid("../BACK_BOUNDS_OUT", D_Y)` ƒ`centroid("../BACK_BOUNDS_OUT", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructBack/group7` — `groupcreate`
- inputs: 0 ← `group8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../BACK_BOUNDS_OUT", D_XSIZE)` ƒ`bbox("../BACK_BOUNDS_OUT", D_YSIZE)+1` ƒ`bbox("../BACK_BOUNDS_OUT", D_ZSIZE)+1` · `t` = ƒ`centroid("../BACK_BOUNDS_OUT", D_X)-.5` ƒ`centroid("../BACK_BOUNDS_OUT", D_Y)` ƒ`centroid("../BACK_BOUNDS_OUT", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructBack/delete13` — `delete`
- inputs: 0 ← `group7`
- parms [defaults: consensus(n=3347)]: `group` = "group8 group7" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ConstructBack/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/ConstructBack/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ConstructBack/back_walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructBack/BACK_EXT_OUT` — `null` [display, render]
- inputs: 0 ← `back_walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ConstructBack/object_merge18` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BACK_FRAME_OUT_CU

#### `/ConstructBack/frame` — `groupcreate`
- inputs: 0 ← `object_merge18`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ConstructBack/BACK_FRAME_OUT` — `null`
- inputs: 0 ← `frame`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/floor_const` (5 nodes, context Sop)


#### `/floor_const/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FLOOR_BASE_OUT

#### `/floor_const/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/floor_const/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeBack floor container_base"

#### `/floor_const/frame_base` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/floor_const/FLOOR_OUT` — `null` [display, render]
- inputs: 0 ← `frame_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/interior` (2 nodes, context Sop)


#### `/interior/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../INTERIOR_BASE

#### `/interior/OUT` — `null` [display, render]
- inputs: 0 ← `object_merge15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
