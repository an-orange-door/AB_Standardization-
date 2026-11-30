# AwningGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.AwningGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/AwningGenerator_2.0/AB_8_8Sop_1AwningGenerator_8_82.0`
- operator: `AB::AwningGenerator::2.0` label "Awning Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 127
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity, 3 `3` MaterialX
- `uv_layout_on` "UV Layout" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `0`
- `AwningStyle` "Awning Style" ordinal · default `0` · menu: 0 `0` Traditional, 1 `1` Modern, 2 `2` Entry Way
- `LowerDecorationShape` "Decoration Shape" ordinal · default `0` · hidewhen `{ AwningStyle != 0 }` · menu: 0 `0` Circular, 1 `1` Diamond, 2 `2` Inset
- `LowerDecorationAmount` "Lower Decoration Amount" integer · default `13` · range `2! 16` · hidewhen `{ AwningStyle != 0 }`
- `AddColoredStripes` "Colored Stripes On" toggle · default `0` · hidewhen `{ AwningStyle != 0 }`
- `AddStructure` "Add Structure" toggle · default `1` · hidewhen `{ AwningStyle != 0 }`
- `AwningDepth` "Awning Depth" float · default `2` · range `0.1! 6`
- `AwningHeight` "Awning Height" float · default `1` · range `0.1! 2`
- `AwningWidth` "Awning Width" float · default `3` · range `0.2! 4`
- `top_thinckness` "Top Thickness" float · default `0.05` · range `-1 1` · hidewhen `{ AwningStyle != 1 }`
- `top_overhang` "Top Front Overhang" float · default `0.1` · range `0.001! 1` · hidewhen `{ AwningStyle != 1 }`
- `dist` "Top Side Overhang" float · default `1` · range `0.001! 2` · hidewhen `{ AwningStyle != 1 }`
- `MetalColor` "Metal " color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ AddStructure != 1 }`
- `StripeColor1` "Stripe One" color size 3 · default `0.075 0.1875 0.3` · range `0 1` · hidewhen `{ AddColoredStripes != 1 } { AwningStyle != 0 }`
- `StripeColor2` "Stripe Two" color size 3 · default `0.075 0.3 0.1875` · range `0 1` · hidewhen `{ AddColoredStripes != 1 } { AwningStyle != 0 }`
- `ClothColor` "Cloth" color size 3 · default `0.029355 0.0285 0.114` · range `0 1` · hidewhen `{ AddColoredStripes != 0 }`

## Node type census

`xform` 16, `polyextrude::2.0` 11, `merge` 11, `groupcreate` 9, `color` 8, `switch` 7, `delete` 6, `groupdelete` 4, `skin` 4, `uvunwrap` 3, `normal` 3, `output` 3, `attribcreate::2.0` 3, `circle` 3, `reverse` 3, `subnet` 2, `add` 2, `knife` 2, `object_merge` 2, `uvlayout::3.0` 2, `attribdelete` 2, `null` 2, `carve` 2, `convert` 2, `fuse::2.0` 2, `principledshader::2.0` 2, `material` 1, `bound` 1, `line` 1, `copyxform` 1, `grouprange` 1, `block_end` 1, `block_begin` 1, `groupexpression` 1, `attribpromote` 1, `matnet` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (18 nodes, context Sop)


#### `/Style_02` — `subnet`

#### `/Style_01` — `subnet`

#### `/switch4` — `switch`
- inputs: 0 ← `Style_01`; 1 ← `Style_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AwningStyle")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

#### `/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("pt0y")` ƒ`ch("../AwningDepth")` · `pt2` = 0 ƒ`ch("../AwningHeight")` 0

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.078 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/transform2` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform6` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../AwningWidth")*0.995` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge4` — `merge`
- inputs: 0 ← `transform6`; 1 ← `polyextrude4`

#### `/transform1` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = AngleSupports

#### `/AngledSupportsOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/mats` — `matnet`

### Network `/Style_02` (34 nodes, context Sop)


#### `/Style_02/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("pt0y")` ƒ`ch("../../AwningDepth")` · `pt2` = 0 ƒ`ch("../../AwningHeight")` 0

#### `/Style_02/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../AwningWidth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Style_02/y1` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Style_02/x1` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Style_02/z1` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Style_02/delete1` — `delete`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=3347)]: `group` = "y1 z1 x1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Style_02/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../top_thinckness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 0.10000000000000001 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Style_02/z2` — `groupcreate`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 45

#### `/Style_02/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=2149)]: `group` = z2 · `dist` = ƒ`ch("../../top_overhang")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Style_02/x2` — `groupcreate`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/Style_02/x3` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Style_02/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `x3`
- parms [defaults: consensus(n=2149)]: `group` = "x2 x3" · `dist` = ƒ`ch("../../dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Style_02/z3` — `groupcreate`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 45

#### `/Style_02/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `z3`
- parms [defaults: consensus(n=2149)]: `group` = z3 · `dist` = 0.435 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Style_02/knife1` — `knife`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Style_02/transform1` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_02/groupdelete2` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = "x2 x3 z2 z3"

#### `/Style_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Style_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = AwningUpperMetal

#### `/Style_02/AngledSupportsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../AngledSupportsOut

#### `/Style_02/transform8` — `xform`
- inputs: 0 ← `AngledSupportsIn`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_02/merge7` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `transform8`

#### `/Style_02/switch3` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddStructure")`

#### `/Style_02/normal2` — `normal`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Style_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Style_02/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/Style_02/switch4` — `switch`
- inputs: 0 ← `normal2`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/Style_02/color1` — `color`
- inputs: 0 ← `switch4`
- parms: `group` = @name=AngleSupports · `class` = 3 · `color` = ƒ`ch("../../MetalColorr")` ƒ`ch("../../MetalColorg")` ƒ`ch("../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_02/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=AwningCloth · `class` = 3 · `color` = ƒ`ch("../../ClothColorr")` ƒ`ch("../../ClothColorg")` ƒ`ch("../../ClothColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_02/transform9` — `xform`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_02/normal1` — `normal`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/Style_02/material` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = @name=AngleSupports · `shop_materialpath1` = ../../mats/AWN_angleSupports · `group2` = @name=AwningUpperMetal · `shop_materialpath2` = ../../mats/AWN_angleTop

#### `/Style_02/output0` — `output` [display, render]
- inputs: 0 ← `material`
- parms: `outputidx` = 0

#### `/Style_02/bound1` — `bound`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=101)]: `orientedbbox` = "on" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

### Network `/Style_01` (72 nodes, context Sop)

- dots: __dot1 ← foreach_begin1 0 1; __dot2 ← foreach_begin1 0 1; __dot3 ← skin2 0 1; __dot4 ← Decorations 0 1; __dot5 ← groupexpression1 0 1

#### `/Style_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../copy1/tx")*0.5` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 180 360

#### `/Style_01/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../AwningWidth")` · `points` = ƒ`ch("../../LowerDecorationAmount")` · `order` = 4

#### `/Style_01/delete1` — `delete`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Style_01/SizeOut` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Style_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../copy1/tx")*0.5` · `order` = 2 · `divs` = 2 · `arc` = "openarc" · `angle` = 180 360

#### `/Style_01/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../copy1/tx")*0.5` · `order` = 2 · `divs` = 3 · `arc` = "openarc" · `angle` = 180 360

#### `/Style_01/switch4` — `switch`
- inputs: 0 ← `circle1`; 1 ← `circle2`; 2 ← `circle3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../LowerDecorationShape")`

#### `/Style_01/transform2` — `xform`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../SizeOut", D_X)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/copy1` — `copyxform`
- inputs: 0 ← `transform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../line1/points")-1` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`bbox("../SizeOut", D_XSIZE)` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Style_01/transform3` — `xform`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = 0 ƒ`$YMAX` 0

#### `/Style_01/transform10` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.10000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/merge1` — `merge`
- inputs: 0 ← `transform10`; 1 ← `transform3`

#### `/Style_01/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Style_01/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../AwningHeight")` ƒ`ch("../../AwningDepth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/Style_01/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Style_01/carve1` — `carve`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Style_01/transform5` — `xform`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN`

#### `/Style_01/merge3` — `merge`
- inputs: 0 ← `carve1`; 1 ← `transform5`

#### `/Style_01/skin3` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Style_01/merge4` — `merge`
- inputs: 0 ← `(__dot4)`; 1 ← `(__dot3)`

#### `/Style_01/reverse1` — `reverse`
- inputs: 0 ← `skin3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Style_01/color8` — `color`
- inputs: 0 ← `(__dot5)`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 0.075000002980232239 0.1875 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Style_01/foreach_end1` — `block_end`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Style_01/reverse3` — `reverse`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Style_01/convert1` — `convert`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Style_01/delete4` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = Decorations · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Style_01/convert2` — `convert`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Style_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Style_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -2.2999999999999998 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Style_01/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/Style_01/group1` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Style_01/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Style_01/merge9` — `merge`
- inputs: 0 ← `convert1`; 1 ← `delete5`

#### `/Style_01/transform1` — `xform`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/transform6` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/attribpromote1` — `attribpromote`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/Style_01/groupexpression1` — `groupexpression`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@Cd.r > .9" · `mergeop1` = "replace"

#### `/Style_01/delete2` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Style_01/color5` — `color`
- inputs: 0 ← `delete2`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../StripeColor1r")` ƒ`ch("../../StripeColor1g")` ƒ`ch("../../StripeColor1b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_01/delete3` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Style_01/color6` — `color`
- inputs: 0 ← `delete3`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = ƒ`ch("../../StripeColor2r")` ƒ`ch("../../StripeColor2g")` ƒ`ch("../../StripeColor2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_01/merge8` — `merge`
- inputs: 0 ← `color5`; 1 ← `color6`

#### `/Style_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Style_01/switch3` — `switch`
- inputs: 0 ← `groupdelete2`; 1 ← `groupdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddColoredStripes")`

#### `/Style_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Style_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Style_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Style_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = AwningCloth

#### `/Style_01/AngledSupportsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../AngledSupportsOut

#### `/Style_01/transform8` — `xform`
- inputs: 0 ← `AngledSupportsIn`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/color7` — `color`
- inputs: 0 ← `transform8`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_01/merge7` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `color7`

#### `/Style_01/switch1` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddStructure")`

#### `/Style_01/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Style_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Style_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/Style_01/switch2` — `switch`
- inputs: 0 ← `normal1`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/Style_01/transform9` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Style_01/output0` — `output` [display, render]
- inputs: 0 ← `transform9`
- parms: `outputidx` = 0

#### `/Style_01/carve2` — `carve`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Style_01/transform7` — `xform`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN`

#### `/Style_01/merge5` — `merge`
- inputs: 0 ← `carve2`; 1 ← `transform7`

#### `/Style_01/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Style_01/reverse2` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Style_01/merge6` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `reverse2`

#### `/Style_01/grouprange1` — `grouprange`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/Style_01/color4` — `color`
- inputs: 0 ← `grouprange1`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_01/color3` — `color`
- inputs: 0 ← `color4`
- parms: `group` = grouprange1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Style_01/foreach_begin1` — `block_begin`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Style_01/Decorations` — `groupcreate`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/mats` (2 nodes, context Vop)


#### `/mats/AWN_angleTop` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AWN_angleSupports` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
