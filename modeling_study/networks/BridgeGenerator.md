# BridgeGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.BridgeGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/BridgeGenerator_2.0/AB_8_8Sop_1BridgeGenerator_8_82.0`
- operator: `AB::BridgeGenerator::2.0` label "AB Generate Bridges"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1078
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `BR_BridgeStyle` "Bridge Style" ordinal · default `0` · menu: 0 `0` Arched Truss, 1 `1` Straight Truss, 2 `2` Cabled, 3 `3` Tied Arched
- `BR_MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `BR_UVLayouOn` "UV Layout On" toggle · default `0`
- `BR_LightmapsOn` "Lightmaps On" toggle · default `0`
- `BR_BridgeLenght` "Bridge Length" float · default `200` · range `1 600`
- `BR_BridgeWidth` "Bridge Width" float · default `20` · range `1 600`
- `BR_RoadSideCurbSize` "Road Side Width" float · default `3` · range `0 10`
- `sepparm` "Separator" separator · default ``
- `BR_UnderSupportSTyle` "Under Support Style" ordinal · default `0` · hidewhen `{ BR_BridgeStyle != 0 }` · menu: 0 `0` Large Arch, 1 `1` Small Arch
- `BR_UpperArchHeight` "Upper Arch Height" float · default `27` · range `1 100` · hidewhen `{ BR_BridgeStyle != 0 }`
- `BR_UpperArchHeight2` "Arch Scalar" float · default `45` · range `1 45!` · hidewhen `{ BR_BridgeStyle != 0 }`
- `BR_LowerArchHeight` "Lower Arch Height" float · default `10` · range `1 20` · hidewhen `{ BR_BridgeStyle != 0 }`
- `BR_MainSupportHeight` "Main Support Height" float · default `2` · range `1 4` · hidewhen `{ BR_BridgeStyle != 0 }`
- `BR_MainSupportDepth` "Main Support Depth" float · default `3` · range `1 4` · hidewhen `{ BR_BridgeStyle != 0 }`
- `BR_SidewalkColor` "Sidewalk" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `BR_RoadColor` "Road" color size 3 · default `0.025 0.025 0.025` · range `0 1`
- `BR_StructureColor` "Structure" color size 3 · default `0.12376 0.221 0.12376` · range `0 1`

## Node type census

`delete` 97, `xform` 94, `merge` 89, `grouprange` 75, `null` 61, `polyextrude::2.0` 58, `groupcreate` 57, `object_merge` 43, `fuse::2.0` 32, `attribwrangle` 31, `carve` 27, `reverse` 26, `uvunwrap` 23, `switch` 23, `knife` 22, `convert` 21, `resample` 20, `attribdelete` 19, `skin` 18, `mirror` 18, `subnet` 17, `output` 17, `groupdelete` 17, `normal` 15, `block_end` 14, `block_begin` 14, `uvlayout::3.0` 12, `boolean::2.0` 11, `color` 9, `copytopoints::2.0` 9, `uvtransform::2.0` 8, `sort` 7, `polybevel::3.0` 7, `connectivity` 7, `sweep::2.0` 6, `attribcreate::2.0` 5, `circle` 5, `polyframe` 5, `texture` 5, `polyfill` 4, `polypath` 3, `ray` 3, `clean` 3, `polydoctor` 2, `line` 2, `divide` 2, `grid` 2, `add` 1, `labs::measure_curvature::3.0` 1, `copyxform` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `uvcoords::2.0` 1, `rampparm` 1, `bind` 1, `dissolve::2.0` 1, `polywire` 1, `name` 1

## Nested HDA types used

- `labs::measure_curvature::3.0` ×1

## Networks

### Network `/ (asset root)` (20 nodes, context Sop)


#### `/CreateStraightTruss` — `subnet`

#### `/CreateArched` — `subnet`

#### `/create_stayed_cable_bridge` — `subnet`

#### `/MasterGrid` — `subnet`

#### `/ROAD_IN` — `null`
- inputs: 0 ← `MasterGrid`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ARCHED_OUT` — `null`
- inputs: 0 ← `CreateArched`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ST_TRUSS_OUT` — `null`
- inputs: 0 ← `CreateStraightTruss`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch` — `subnet`

#### `/CABLED_OUT` — `null`
- inputs: 0 ← `CreateCableArch`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge` — `subnet`

#### `/TIED_ARCH_OUT` — `null`
- inputs: 0 ← `create_tied_arch_bridge`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `ARCHED_OUT`; 1 ← `ST_TRUSS_OUT`; 2 ← `CABLED_OUT`; 3 ← `TIED_ARCH_OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BR_BridgeStyle")`

#### `/BRIDGE_SUPPORT_OUT` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BRIDGE_SUPPORT_OUT

#### `/CreateBridgeRoad` — `subnet`

#### `/ROAD_OUT` — `null`
- inputs: 0 ← `CreateBridgeRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_OUT

#### `/merge1` — `merge` [template]
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/name1` — `name`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = BR_Road · `name1` = BR_Road

#### `/output0` — `output` [display, render]
- inputs: 0 ← `name1`
- parms: `outputidx` = 0

### Network `/CreateStraightTruss` (63 nodes, context Sop)


#### `/CreateStraightTruss/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROAD_IN

#### `/CreateStraightTruss/ROAD_IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateStraightTruss/convert5` — `convert`
- inputs: 0 ← `ROAD_IN`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateStraightTruss/bridge_railing_length` — `carve`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateStraightTruss/carve11` — `carve`
- inputs: 0 ← `bridge_railing_length`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateStraightTruss/xform_SUPPORT_HEIGHT_TOP` — `xform`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateStraightTruss/adjust_railing_amount` — `resample`
- inputs: 0 ← `xform_SUPPORT_HEIGHT_TOP`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/CreateStraightTruss/left_bridge_curve1` — `delete`
- inputs: 0 ← `adjust_railing_amount`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/xform_SUPPORT_HEIGHT_BOTTOM` — `xform`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=3618)]: `t` = 0 -5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateStraightTruss/resample4` — `resample`
- inputs: 0 ← `xform_SUPPORT_HEIGHT_BOTTOM`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../adjust_railing_amount/segs")`

#### `/CreateStraightTruss/left_bottom_railing` — `delete`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/merge9` — `merge`
- inputs: 0 ← `left_bridge_curve1`; 1 ← `left_bottom_railing`

#### `/CreateStraightTruss/skin5` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateStraightTruss/right_bridge_curve1` — `delete`
- inputs: 0 ← `adjust_railing_amount`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/right_bottom_railing` — `delete`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/merge10` — `merge`
- inputs: 0 ← `right_bridge_curve1`; 1 ← `right_bottom_railing`

#### `/CreateStraightTruss/skin6` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateStraightTruss/merge11` — `merge`
- inputs: 0 ← `skin5`; 1 ← `skin6`

#### `/CreateStraightTruss/carve13` — `carve`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../adjust_railing_amount/segs") + 1` · `allubreakpoints` = "off"

#### `/CreateStraightTruss/grouprange2` — `grouprange`
- inputs: 0 ← `carve13`
- parms [defaults: consensus(n=378)]: `groupname1` = upward_diag_railing · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/CreateStraightTruss/grouprange3` — `grouprange`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=378)]: `groupname1` = downward_diag_railing · `grouptype1` = "points" · `start1` = 2 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/CreateStraightTruss/delete3` — `delete`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../adjust_railing_amount/segs")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/VertLine` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStraightTruss/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `VertLine`
- parms: `group` = upward_diag_railing · `grouptype` = "points" · `snippet` = "addprim(geoself(), "polyline", @ptnum, @ptnum + 1);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateStraightTruss/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribwrangle3`
- parms: `group` = downward_diag_railing · `grouptype` = "points" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateStraightTruss/delete13` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = VertLine · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/polypath3` — `polypath`
- inputs: 0 ← `delete13`

#### `/CreateStraightTruss/delete14` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = VertLine · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/railing_HorizLine_Left` — `groupcreate`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStraightTruss/fuse7` — `fuse::2.0`
- inputs: 0 ← `polypath3`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.10000000000000001 · `deldegenpoints` = "on"

#### `/CreateStraightTruss/railing_DiagLine_Left` — `groupcreate`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStraightTruss/railing_VertLine_Left` — `groupcreate`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStraightTruss/delete1` — `delete`
- inputs: 0 ← `railing_HorizLine_Left`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/delete4` — `delete`
- inputs: 0 ← `railing_HorizLine_Left`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateStraightTruss/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/reverse1` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateStraightTruss/merge2` — `merge`
- inputs: 0 ← `polyextrude1`; 1 ← `reverse1`

#### `/CreateStraightTruss/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `railing_DiagLine_Left`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude1/translatey")*0.5` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude3/dist")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `railing_VertLine_Left`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`ch("../polyextrude1/translatey")*0.65` · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/transform2` — `xform`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-(ch("../polyextrude6/translatez")*0.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateStraightTruss/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude5/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateStraightTruss/transform3` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 10 10 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0

#### `/CreateStraightTruss/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude5`; 1 ← `transform3`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateStraightTruss/merge3` — `merge`
- inputs: 0 ← `boolean1`; 1 ← `polyextrude7`

#### `/CreateStraightTruss/transform4` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../polyextrude3/dist")*0.5)+(ch("../polyextrude6/translatez")*0.5)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateStraightTruss/merge4` — `merge`
- inputs: 0 ← `polyextrude3`; 1 ← `transform4`

#### `/CreateStraightTruss/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateStraightTruss/mirror1` — `mirror`
- inputs: 0 ← `uvunwrap1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateStraightTruss/reverse2` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateStraightTruss/merge7` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `reverse2`

#### `/CreateStraightTruss/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateStraightTruss/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateStraightTruss/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateStraightTruss/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = *

#### `/CreateStraightTruss/color1` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 1 · `color` = ƒ`ch("../../BR_StructureColorr")` ƒ`ch("../../BR_StructureColorg")` ƒ`ch("../../BR_StructureColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateStraightTruss/BR_SupportsMetal` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateStraightTruss/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `BR_SupportsMetal`
- parms [defaults: consensus(n=1005)]: `group` = BR_SupportsMetal · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalOld_001.MetalOld_001'

#### `/CreateStraightTruss/switch1` — `switch`
- inputs: 0 ← `BR_SupportsMetal`; 1 ← `unreal_material2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateStraightTruss/SUPPORTS_OUT` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateStraightTruss/output0` — `output` [display, render]
- inputs: 0 ← `SUPPORTS_OUT`
- parms: `outputidx` = 0

### Network `/CreateArched` (24 nodes, context Sop)


#### `/CreateArched/subnet3` — `subnet`

#### `/CreateArched/SMALL_ARCH_OUT` — `null`
- inputs: 0 ← `subnet3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LARGE_ARCH_OUT

#### `/CreateArched/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SMALL_ARCH_OUT

#### `/CreateArched/switch3` — `switch`
- inputs: 0 ← `object_merge12`; 1 ← `object_merge13`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BR_UnderSupportSTyle")`

#### `/CreateArched/object_merge14` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../subnet2/ARCH_VERTICAL_SUPPORT_OUT

#### `/CreateArched/merge8` — `merge`
- inputs: 0 ← `switch3`; 1 ← `object_merge14`

#### `/CreateArched/subnet1` — `subnet`

#### `/CreateArched/LARGE_ARCH_OUT` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/color1` — `color`
- inputs: 0 ← `merge8`
- parms: `class` = 3 · `color` = ƒ`ch("../../BR_StructureColorr")` ƒ`ch("../../BR_StructureColorg")` ƒ`ch("../../BR_StructureColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateArched/BR_SupportsMetal` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `BR_SupportsMetal`
- parms [defaults: consensus(n=1005)]: `group` = BR_SupportsMetal · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Bridge_001.Metal_Bridge_001'

#### `/CreateArched/switch1` — `switch`
- inputs: 0 ← `BR_SupportsMetal`; 1 ← `unreal_material2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BR_MaterialStyle")`

#### `/CreateArched/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `primdel` = class

#### `/CreateArched/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/CreateArched/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../subnet3/ARCH_BOOLEAN_REFERENCE

#### `/CreateArched/knife4` — `knife`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateArched/knife5` — `knife`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateArched/BR_SUP_IN_01` — `null`
- inputs: 0 ← `knife4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/BR_SUP_IN_02` — `null`
- inputs: 0 ← `knife5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet2` — `subnet`

#### `/CreateArched/VERT_SUPPORTS` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/divide1` — `divide`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateArched/measure_curvature1` — `labs::measure_curvature::3.0` [display, render]
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `divide1`
- parms: `fd_curvaturevalues` = 0 · `fd_convexadjustment` = 0 · `fd_concaveadjustment` = 0 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

### Network `/CreateArched/subnet3` (76 nodes, context Sop)


#### `/CreateArched/subnet3/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../subnet2/CreateVerticalSupportLines/ARCH_CURVE_IN

#### `/CreateArched/subnet3/carve1` — `carve`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`(ch("../../subnet2/CreateVerticalSupportLines/arch_bridge_vertical_column_amount/divsu")*3)-2` · `allubreakpoints` = "off"

#### `/CreateArched/subnet3/add3` — `add`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `add` = "group" · `inc` = ƒ`ch("../carve1/divsu")` · `closedall` = "off" · `usept0` = "off"

#### `/CreateArched/subnet3/delete8` — `delete`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../carve1/divsu")-1` · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet3/grouprange19` — `grouprange`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=378)]: `groupname1` = horizontal_lines · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/CreateArched/subnet3/grouprange17` — `grouprange`
- inputs: 0 ← `grouprange19`
- parms [defaults: consensus(n=378)]: `groupname1` = rightward_diag_lines · `grouptype1` = "points" · `start1` = 3 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = ƒ`ch("start1")*2`

#### `/CreateArched/subnet3/delete20` — `delete`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../carve1/divsu")-1` · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet3/grouprange18` — `grouprange`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=378)]: `groupname1` = leftward_diag_lines · `grouptype1` = "points" · `start1` = 3 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = ƒ`ch("start1")*2`

#### `/CreateArched/subnet3/merge35` — `merge`
- inputs: 0 ← `grouprange17`; 1 ← `grouprange18`

#### `/CreateArched/subnet3/arch_curve_total` — `groupcreate`
- inputs: 0 ← `merge35`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet3/attribwrangle22` — `attribwrangle`
- inputs: 0 ← `arch_curve_total`
- parms: `group` = horizontal_lines · `grouptype` = "points" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet3/attribwrangle26` — `attribwrangle`
- inputs: 0 ← `arch_curve_total`
- parms: `group` = rightward_diag_lines · `grouptype` = "points" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet3/delete22` — `delete`
- inputs: 0 ← `attribwrangle26`
- parms [defaults: consensus(n=3347)]: `group` = arch_curve_total · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet3/polypath1` — `polypath`
- inputs: 0 ← `delete22`

#### `/CreateArched/subnet3/delete21` — `delete`
- inputs: 0 ← `attribwrangle22`
- parms [defaults: consensus(n=3347)]: `group` = arch_curve_total · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet3/horzLine` — `groupcreate`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet3/outer_piece` — `grouprange`
- inputs: 0 ← `horzLine`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet3/xform_outer_pieces` — `xform`
- inputs: 0 ← `outer_piece`
- parms [defaults: consensus(n=3618)]: `group` = outer_piece · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 0.995 · `scale` = 1

#### `/CreateArched/subnet3/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `xform_outer_pieces`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../subnet1/polyextrude2/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../subnet1/polyextrude3/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/xform_centralize_horz_beams` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../../subnet1/polyextrude26/translatey")-ch("../polyextrude6/translatey"))*0.5` ƒ`ch("../polyextrude7/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/reverse1` — `reverse`
- inputs: 0 ← `xform_centralize_horz_beams`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet3/knife9` — `knife`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../../BR_SUP_IN_01", D_XMIN)` 0 0 · `dir` = 1 0 0

#### `/CreateArched/subnet3/knife10` — `knife`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../../BR_SUP_IN_02", D_XMAX)` 0 0 · `dir` = 1 0 0

#### `/CreateArched/subnet3/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet3/fuse6` — `fuse::2.0`
- inputs: 0 ← `polypath1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet3/Diag_Lines1` — `groupcreate`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet3/grouprange1` — `grouprange`
- inputs: 0 ← `Diag_Lines1`
- parms [defaults: consensus(n=378)]: `groupname1` = right_points · `grouptype1` = "points" · `start1` = ƒ`(((ch("../carve1/divsu")-1)/ch("../grouprange17/start1"))/2)` · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateArched/subnet3/grouprange29` — `grouprange`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=378)]: `groupname1` = front_end_point · `grouptype1` = "points" · `start1` = ƒ`(((ch("../carve1/divsu")-1)/ch("../grouprange17/start1"))/2)-1` · `end1` = ƒ`(ch("../carve1/divsu")-1)/3-ch("start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateArched/subnet3/grouprange30` — `grouprange`
- inputs: 0 ← `grouprange29`
- parms [defaults: consensus(n=378)]: `groupname1` = back_end_point · `grouptype1` = "points" · `start1` = ƒ`(((ch("../carve1/divsu")-1)/ch("../grouprange17/start1"))/2)` · `end1` = ƒ`ch("../grouprange29/start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateArched/subnet3/grouprange31` — `grouprange`
- inputs: 0 ← `grouprange30`
- parms [defaults: consensus(n=378)]: `groupname1` = left_points · `grouptype1` = "points" · `start1` = ƒ`ch("../grouprange1/start1")` · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet3/xform_right_points` — `xform`
- inputs: 0 ← `grouprange31`
- parms [defaults: consensus(n=3618)]: `group` = right_points · `t` = ƒ`ch("../../subnet1/polyextrude27/dist")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/xform_left_points` — `xform`
- inputs: 0 ← `xform_right_points`
- parms [defaults: consensus(n=3618)]: `group` = left_points · `t` = ƒ`-((ch("../../subnet1/polyextrude27/dist")+ch("../polyextrude8/dist"))*0.5+0.1)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/xform_start_point` — `xform`
- inputs: 0 ← `xform_left_points`
- parms [defaults: consensus(n=3618)]: `group` = front_end_point · `t` = ƒ`-((ch("../../subnet1/polyextrude27/dist")+ch("../polyextrude8/dist"))*0.5)-0.2` 0.10000000000000001 ƒ`ch("../polyextrude8/dist")+0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/xform_end_point` — `xform` [template]
- inputs: 0 ← `xform_start_point`
- parms [defaults: consensus(n=3618)]: `group` = back_end_point · `t` = 0 0.10000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0 ƒ`-ch("dist")*0.5` 0 · `dir` = 0 1 0 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/CreateArched/subnet3/sweep1` — `sweep::2.0`
- inputs: 0 ← `xform_end_point`; 1 ← `line1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateArched/subnet3/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../polyextrude11/dist")+.1` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/mirror4` — `mirror`
- inputs: 0 ← `xform_end_point`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 0 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet3/sweep2` — `sweep::2.0`
- inputs: 0 ← `mirror4`; 1 ← `line1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateArched/subnet3/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../polyextrude11/dist")+.1` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/merge1` — `merge`
- inputs: 0 ← `polyextrude10`; 1 ← `polyextrude12`

#### `/CreateArched/subnet3/knife1` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../../BR_SUP_IN_01", D_XMIN)` 0 0 · `dir` = 1 0 0

#### `/CreateArched/subnet3/knife6` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../../BR_SUP_IN_02", D_XMAX)` 0 0 · `dir` = 1 0 0

#### `/CreateArched/subnet3/BRIDGE_ARCH_CUT` — `null`
- inputs: 0 ← `knife6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet3/connectivity1` — `connectivity`
- inputs: 0 ← `BRIDGE_ARCH_CUT`

#### `/CreateArched/subnet3/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateArched/subnet3/polyfill1` — `polyfill`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateArched/subnet3/foreach_end1` — `block_end`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateArched/subnet3/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet3/merge24` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvunwrap3`

#### `/CreateArched/subnet3/switch4` — `switch`
- inputs: 0 ← `uvunwrap2`; 1 ← `merge24`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateArched/subnet3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grouprange17`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../subnet1/polyextrude26/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../subnet1/polyextrude27/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/mirror1` — `mirror`
- inputs: 0 ← `polyextrude5`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet3/merge4` — `merge`
- inputs: 0 ← `polyextrude5`; 1 ← `mirror1`

#### `/CreateArched/subnet3/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet3/ARCH_BOOLEAN_REFERENCE` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet3/merge2` — `merge`
- inputs: 0 ← `ARCH_BOOLEAN_REFERENCE`; 1 ← `switch4`

#### `/CreateArched/subnet3/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateArched/subnet3/normal2` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateArched/subnet3/attribdelete2` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = *

#### `/CreateArched/subnet3/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet3/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_point`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../polyextrude8/dist")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude7/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/xform_y` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../../subnet1/polyextrude26/translatey")-ch("../polyextrude9/translatey"))*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/reverse3` — `reverse`
- inputs: 0 ← `xform_y`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet3/mirror3` — `mirror`
- inputs: 0 ← `xform_end_point`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 0 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet3/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `mirror3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude7/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet3/xform_y1` — `xform`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../../subnet1/polyextrude26/translatey")-ch("../polyextrude10/translatey"))*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet3/reverse5` — `reverse`
- inputs: 0 ← `xform_y1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet3/boolean2` — `boolean::2.0`
- inputs: 0 ← `reverse3`; 1 ← `reverse5`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateArched/subnet3/merge22` — `merge`
- inputs: 0 ← `boolean2`; 1 ← `reverse5`

#### `/CreateArched/subnet3/reverse4` — `reverse`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet3/switch9` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../BR_UVLayouOn")`

#### `/CreateArched/subnet3/output0` — `output` [display, render]
- inputs: 0 ← `switch9`
- parms: `outputidx` = 0

### Network `/CreateArched/subnet1` (114 nodes, context Sop)


#### `/CreateArched/subnet1/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../subnet2/CreateVerticalSupportLines/ARCH_CURVE_IN

#### `/CreateArched/subnet1/braced_ribbed_arch_bridge_y_location1` — `xform`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../../../BR_LowerArchHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/left_bottom_arch1` — `delete`
- inputs: 0 ← `braced_ribbed_arch_bridge_y_location1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/left_arch1` — `delete`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/merge31` — `merge`
- inputs: 0 ← `left_bottom_arch1`; 1 ← `left_arch1`

#### `/CreateArched/subnet1/braced_ribbed_arch_left_curve1` — `groupcreate`
- inputs: 0 ← `merge31`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/TRUSSED_ARCH_IN` — `null`
- inputs: 0 ← `braced_ribbed_arch_left_curve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet1/skin11` — `skin`
- inputs: 0 ← `TRUSSED_ARCH_IN`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateArched/subnet1/braced_ribbed_arch_bridge_vertical_lines1` — `carve`
- inputs: 0 ← `skin11`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../../subnet2/CreateVerticalSupportLines/arch_subdivision/segs")+1` · `allubreakpoints` = "off"

#### `/CreateArched/subnet1/grouprange12` — `grouprange`
- inputs: 0 ← `braced_ribbed_arch_bridge_vertical_lines1`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet1/VertLine_Left1` — `groupcreate`
- inputs: 0 ← `grouprange12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `VertLine_Left1`
- parms: `group` = bottom_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet1/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../object_merge7

#### `/CreateArched/subnet1/bottom_points2` — `groupcreate`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 0-`chs("../braced_ribbed_arch_bridge_vertical_lines1/divsu")-1` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/top_points2` — `groupcreate`
- inputs: 0 ← `bottom_points2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = `chs("../braced_ribbed_arch_bridge_vertical_lines1/divsu")`-`chs("../braced_ribbed_arch_bridge_vertical_lines1/divsu")*2-1` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/mirror8` — `mirror`
- inputs: 0 ← `object_merge8`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet1/merge36` — `merge`
- inputs: 0 ← `top_points2`; 1 ← `mirror8`

#### `/CreateArched/subnet1/group3` — `groupcreate`
- inputs: 0 ← `merge36`
- parms [defaults: consensus(n=2338)]: `groupname` = group3 · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/attribwrangle16` — `attribwrangle`
- inputs: 0 ← `group3`
- parms: `group` = top_points2 · `snippet` = "addprim(geoself(), "polyline", @ptnum, @ptnum + `chs("../braced_ribbed_arch_bridge_vertical_lines1/divsu")`*2);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet1/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `group3`
- parms: `group` = bottom_points2 · `snippet` = "addprim(geoself(), "polyline", @ptnum, @ptnum + `chs("../braced_ribbed_arch_bridge_vertical_lines1/divsu")`*2);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet1/delete23` — `delete`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=3347)]: `group` = VertLine_Left1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/lone_point` — `grouprange`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 0 · `end1` = 2 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateArched/subnet1/delete24` — `delete`
- inputs: 0 ← `lone_point`
- parms [defaults: consensus(n=3347)]: `group` = lone_point · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/Braced_Ribbed_Arch_DiagLine_L1` — `groupcreate`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/delete15` — `delete`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=3347)]: `group` = VertLine_Left1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/grouprange16` — `grouprange`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/grouprange34` — `grouprange`
- inputs: 0 ← `grouprange16`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/Braced_Ribbed_Arch_VertLine_L1` — `groupcreate`
- inputs: 0 ← `grouprange34`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet1/sort2` — `sort`
- inputs: 0 ← `Braced_Ribbed_Arch_DiagLine_L1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "vtxord" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreateArched/subnet1/grouprange13` — `grouprange`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet1/grouprange24` — `grouprange`
- inputs: 0 ← `grouprange13`
- parms [defaults: consensus(n=378)]: `groupname1` = top_points · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet1/grouprange23` — `grouprange`
- inputs: 0 ← `grouprange24`
- parms [defaults: consensus(n=378)]: `groupname1` = ends · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/xform_top_points1` — `xform`
- inputs: 0 ← `grouprange23`
- parms [defaults: consensus(n=3618)]: `group` = top_points · `t` = 0 -0.10000000000000001 ƒ`-ch("../polyextrude24/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/xform_bottom_points3` — `xform`
- inputs: 0 ← `xform_top_points1`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 ƒ`-ch("../polyextrude22/translatey")+0.05` ƒ`ch("../polyextrude24/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/xform_end_points1` — `xform`
- inputs: 0 ← `xform_bottom_points3`
- parms [defaults: consensus(n=3618)]: `group` = ends · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 0.99980000000000002 · `scale` = 1

#### `/CreateArched/subnet1/polyextrude22` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_points1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude25/dist")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/polyextrude23` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude22`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude25/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/reverse6` — `reverse`
- inputs: 0 ← `polyextrude23`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet1/grouprange14` — `grouprange`
- inputs: 0 ← `Braced_Ribbed_Arch_VertLine_L1`
- parms [defaults: consensus(n=378)]: `groupname1` = top_points · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet1/grouprange21` — `grouprange`
- inputs: 0 ← `grouprange14`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet1/xform_top_points` — `xform`
- inputs: 0 ← `grouprange21`
- parms [defaults: consensus(n=3618)]: `group` = top_points · `t` = 0 0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/xform_bottom_points4` — `xform`
- inputs: 0 ← `xform_top_points`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 -0.20000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/transform1` — `xform`
- inputs: 0 ← `xform_bottom_points4`
- parms [defaults: consensus(n=3618)]: `group` = start · `t` = 0 0 ƒ`(ch("../polyextrude24/translatez"))*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `group` = end · `t` = 0 0 ƒ`-(ch("../polyextrude24/translatez"))*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/polyextrude24` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`(ch("../polyextrude27/dist"))*0.5` · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/polyextrude25` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude24`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-(ch("../polyextrude27/dist"))*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/reverse7` — `reverse`
- inputs: 0 ← `polyextrude25`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet1/xform_centralize_vert_beams` — `xform`
- inputs: 0 ← `reverse7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../polyextrude27/dist")+ch("../polyextrude25/dist"))*0.5` 0 ƒ`-ch("../polyextrude24/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TRUSSED_ARCH_IN

#### `/CreateArched/subnet1/top` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/bottom` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/polyextrude26` — `polyextrude::2.0`
- inputs: 0 ← `top`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../BR_MainSupportHeight")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/polyextrude28` — `polyextrude::2.0`
- inputs: 0 ← `bottom`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../polyextrude26/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/reverse8` — `reverse`
- inputs: 0 ← `polyextrude28`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet1/merge32` — `merge`
- inputs: 0 ← `polyextrude26`; 1 ← `reverse8`

#### `/CreateArched/subnet1/polyextrude27` — `polyextrude::2.0`
- inputs: 0 ← `merge32`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../BR_MainSupportDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude27`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateArched/subnet1/fuse5` — `fuse::2.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.041000000000000002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateArched/subnet1/xform_centralize_diag_beams` — `xform`
- inputs: 0 ← `reverse6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../xform_centralize_vert_beams/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/boolean11` — `boolean::2.0`
- inputs: 0 ← `xform_centralize_diag_beams`; 1 ← `xform_centralize_vert_beams`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateArched/subnet1/EdgeBev2` — `groupcreate`
- inputs: 0 ← `boolean11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateArched/subnet1/fuse6` — `fuse::2.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet1/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = 4 · `offset` = 0.041000000000000002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateArched/subnet1/boolean10` — `boolean::2.0`
- inputs: 0 ← `xform_centralize_vert_beams`; 1 ← `polyextrude27`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateArched/subnet1/EdgeBev3` — `groupcreate`
- inputs: 0 ← `boolean10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateArched/subnet1/fuse7` — `fuse::2.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet1/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.041000000000000002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateArched/subnet1/merge33` — `merge`
- inputs: 0 ← `polybevel1`; 1 ← `polybevel2`; 2 ← `polybevel3`

#### `/CreateArched/subnet1/uvunwrap12` — `uvunwrap`
- inputs: 0 ← `merge33`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet1/mirror9` — `mirror`
- inputs: 0 ← `uvunwrap12`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet1/merge34` — `merge`
- inputs: 0 ← `uvunwrap12`; 1 ← `mirror9`

#### `/CreateArched/subnet1/uvlayout7` — `uvlayout::3.0`
- inputs: 0 ← `merge34`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet1/switch12` — `switch`
- inputs: 0 ← `merge34`; 1 ← `uvlayout7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../BR_UVLayouOn")`

#### `/CreateArched/subnet1/delete27` — `delete`
- inputs: 0 ← `attribwrangle16`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/grouprange15` — `grouprange`
- inputs: 0 ← `delete27`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/grouprange32` — `grouprange`
- inputs: 0 ← `grouprange15`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/xform_start_prim` — `xform`
- inputs: 0 ← `grouprange32`
- parms [defaults: consensus(n=3618)]: `group` = start · `t` = 0 0 ƒ`1.5*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/xform_end_prim` — `xform`
- inputs: 0 ← `xform_start_prim`
- parms [defaults: consensus(n=3618)]: `group` = end · `t` = 0 0 ƒ`-1.5*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_prim`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude26/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/xform_centralize_top_beams` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../polyextrude26/translatey")-ch("../polyextrude2/translatey"))*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/delete28` — `delete`
- inputs: 0 ← `attribwrangle9`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet1/grouprange22` — `grouprange`
- inputs: 0 ← `delete28`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/grouprange33` — `grouprange`
- inputs: 0 ← `grouprange22`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet1/xform_start_prim1` — `xform`
- inputs: 0 ← `grouprange33`
- parms [defaults: consensus(n=3618)]: `group` = start · `t` = 0 0 ƒ`1.5*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/xform_end_prim1` — `xform`
- inputs: 0 ← `xform_start_prim1`
- parms [defaults: consensus(n=3618)]: `group` = end · `t` = 0 0 ƒ`-1.5*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/polyextrude29` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_prim1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude28/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/reverse10` — `reverse`
- inputs: 0 ← `polyextrude29`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet1/xform_centralize_bottom_beams` — `xform`
- inputs: 0 ← `reverse10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../polyextrude28/translatey")-ch("../polyextrude29/translatey"))*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/merge37` — `merge`
- inputs: 0 ← `xform_centralize_top_beams`; 1 ← `xform_centralize_bottom_beams`

#### `/CreateArched/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `merge37`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude24/translatez")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet1/reverse9` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet1/xform_centralize_horz_beams1` — `xform`
- inputs: 0 ← `reverse9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude3/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet1/knife7` — `knife`
- inputs: 0 ← `xform_centralize_horz_beams1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../../BR_SUP_IN_01", D_XMIN)` 0 0 · `dir` = 1 0 0

#### `/CreateArched/subnet1/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../../BR_SUP_IN_02", D_XMAX)` 0 0 · `dir` = 1 0 0

#### `/CreateArched/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet1/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/CreateArched/subnet1/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateArched/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateArched/subnet1/EdgeBev4` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateArched/subnet1/fuse8` — `fuse::2.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet1/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.041000000000000002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateArched/subnet1/uvunwrap13` — `uvunwrap`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet1/foreach_end1` — `block_end`
- inputs: 0 ← `uvunwrap13`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateArched/subnet1/uvlayout6` — `uvlayout::3.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet1/switch11` — `switch` [display, render]
- inputs: 0 ← `foreach_end1`; 1 ← `uvlayout6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../BR_UVLayouOn")`

#### `/CreateArched/subnet1/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `switch11`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CreateArched/subnet1/merge38` — `merge`
- inputs: 0 ← `switch12`; 1 ← `uvtransform2`

#### `/CreateArched/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge38`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateArched/subnet1/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateArched/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = *

#### `/CreateArched/subnet1/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet1/switch10` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `uvlayout3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../BR_UVLayouOn")`

#### `/CreateArched/subnet1/output0` — `output`
- inputs: 0 ← `switch10`
- parms: `outputidx` = 0

### Network `/CreateArched/subnet2` (17 nodes, context Sop)


#### `/CreateArched/subnet2/ProcessVerticalPosts` — `subnet`

#### `/CreateArched/subnet2/VERT_LINE_BOOL_REFERENCE` — `null`
- inputs: 0 ← `ProcessVerticalPosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet2/CreateSideSupports` — `subnet`

#### `/CreateArched/subnet2/VERT_LINE_BOOL_REFERENCE1` — `null` [template]
- inputs: 0 ← `CreateSideSupports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet2/switch1` — `switch`
- inputs: 0 ← `VERT_LINE_BOOL_REFERENCE`; 1 ← `VERT_LINE_BOOL_REFERENCE1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateArched/subnet2/CreateCrossSupports` — `subnet`

#### `/CreateArched/subnet2/merge28` — `merge`
- inputs: 0 ← `switch1`; 1 ← `CreateCrossSupports`

#### `/CreateArched/subnet2/switch5` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge28`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateArched/subnet2/groupdelete5` — `groupdelete`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateArched/subnet2/normal3` — `normal`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateArched/subnet2/attribdelete3` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `dtldel` = *

#### `/CreateArched/subnet2/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet2/switch_UV_LAYOUT_ON` — `switch`
- inputs: 0 ← `attribdelete3`; 1 ← `uvlayout4`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateArched/subnet2/ARCH_VERTICAL_SUPPORT_OUT` — `null`
- inputs: 0 ← `switch_UV_LAYOUT_ON`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `ARCH_VERTICAL_SUPPORT_OUT`
- parms: `outputidx` = 0

#### `/CreateArched/subnet2/CreateVerticalSupportLines` — `subnet`

#### `/CreateArched/subnet2/VERT_LINES_OUT` — `null`
- inputs: 0 ← `CreateVerticalSupportLines`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateArched/subnet2/ProcessVerticalPosts` (21 nodes, context Sop)


#### `/CreateArched/subnet2/ProcessVerticalPosts/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../VERT_LINES_OUT

#### `/CreateArched/subnet2/ProcessVerticalPosts/grouprange7` — `grouprange`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=378)]: `groupname1` = left_tops · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/ProcessVerticalPosts/grouprange26` — `grouprange`
- inputs: 0 ← `grouprange7`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet2/ProcessVerticalPosts/xform_end` — `xform`
- inputs: 0 ← `grouprange26`
- parms [defaults: consensus(n=3618)]: `group` = end · `t` = 0 0 ƒ`-ch("../polyextrude14/translatez")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/ProcessVerticalPosts/grouprange25` — `grouprange`
- inputs: 0 ← `xform_end`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/ProcessVerticalPosts/xform_bottom_points5` — `xform`
- inputs: 0 ← `grouprange25`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 ƒ`ch("../../../subnet1/polyextrude26/translatey")*0.75` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/ProcessVerticalPosts/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `xform_bottom_points5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`-ch("../polyextrude15/dist")` · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/ProcessVerticalPosts/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-(ch("../../../subnet1/polyextrude27/dist"))*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/ProcessVerticalPosts/reverse5` — `reverse`
- inputs: 0 ← `polyextrude15`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateArched/subnet2/ProcessVerticalPosts/xform_centralize_vert_beams1` — `xform`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../../../subnet1/polyextrude27/dist")+ch("../polyextrude15/dist"))*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/ProcessVerticalPosts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../LARGE_ARCH_OUT

#### `/CreateArched/subnet2/ProcessVerticalPosts/boolean13` — `boolean::2.0`
- inputs: 0 ← `xform_centralize_vert_beams1`; 1 ← `object_merge1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateArched/subnet2/ProcessVerticalPosts/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `boolean13`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet2/ProcessVerticalPosts/VERT_SUPPORT_MOD_OUT_1` — `null`
- inputs: 0 ← `uvunwrap5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet2/ProcessVerticalPosts/mirror4` — `mirror`
- inputs: 0 ← `VERT_SUPPORT_MOD_OUT_1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet2/ProcessVerticalPosts/classic_arch_bridge` — `merge`
- inputs: 0 ← `VERT_SUPPORT_MOD_OUT_1`; 1 ← `mirror4`

#### `/CreateArched/subnet2/ProcessVerticalPosts/polydoctor1` — `polydoctor`
- inputs: 0 ← `classic_arch_bridge`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/CreateArched/subnet2/ProcessVerticalPosts/attribdelete2` — `attribdelete`
- inputs: 0 ← `polydoctor1`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = *

#### `/CreateArched/subnet2/ProcessVerticalPosts/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateArched/subnet2/ProcessVerticalPosts/BR_VertSupports` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet2/ProcessVerticalPosts/output0` — `output` [display, render]
- inputs: 0 ← `BR_VertSupports`
- parms: `outputidx` = 0

### Network `/CreateArched/subnet2/CreateSideSupports` (57 nodes, context Sop)


#### `/CreateArched/subnet2/CreateSideSupports/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../VERT_LINES_OUT

#### `/CreateArched/subnet2/CreateSideSupports/grouprange36` — `grouprange`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=378)]: `groupname1` = left_tops · `grouptype1` = "points" · `start1` = 3 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `grouprange36`
- parms: `group` = left_tops · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet2/CreateSideSupports/grouprange37` — `grouprange`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=378)]: `groupname1` = left_bottoms · `grouptype1` = "points" · `start1` = 2 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `grouprange37`
- parms: `group` = left_bottoms · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet2/CreateSideSupports/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ProcessVerticalPosts/VERT_SUPPORT_MOD_OUT_1

#### `/CreateArched/subnet2/CreateSideSupports/connectivity3` — `connectivity`
- inputs: 0 ← `object_merge3`

#### `/CreateArched/subnet2/CreateSideSupports/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateArched/subnet2/CreateSideSupports/polyfill1` — `polyfill`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateArched/subnet2/CreateSideSupports/foreach_end3` — `block_end`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateArched/subnet2/CreateSideSupports/delete18` — `delete`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = VertLine_L · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateSideSupports/sort1` — `sort`
- inputs: 0 ← `delete18`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "vtxord" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/grouprange38` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/grouprange40` — `grouprange`
- inputs: 0 ← `grouprange38`
- parms [defaults: consensus(n=378)]: `groupname1` = top_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/grouprange39` — `grouprange`
- inputs: 0 ← `grouprange40`
- parms [defaults: consensus(n=378)]: `groupname1` = outer_point_end · `grouptype1` = "points" · `start1` = 0 · `end1` = 2 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/xform_bottom_points6` — `xform`
- inputs: 0 ← `grouprange39`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 ƒ`ch("../../../subnet1/polyextrude26/translatey")+0.25` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/xform_top_points3` — `xform`
- inputs: 0 ← `xform_bottom_points6`
- parms [defaults: consensus(n=3618)]: `group` = top_points · `t` = 0 ƒ`-ch("../polyextrude31/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/xform_end_point1` — `xform`
- inputs: 0 ← `xform_top_points3`
- parms [defaults: consensus(n=3618)]: `group` = outer_point_end · `t` = 0 0 ƒ`-ch("../../ProcessVerticalPosts/polyextrude14/translatez")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/polyextrude30` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_point1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`ch("../../ProcessVerticalPosts/polyextrude15/dist")` 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/CreateSideSupports/polyextrude31` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude30`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../ProcessVerticalPosts/polyextrude14/translatez")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/CreateSideSupports/xform_centralize1` — `xform`
- inputs: 0 ← `polyextrude31`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../../../subnet1/polyextrude27/dist")+ch("../polyextrude30/translatex"))*0.5` 0 ƒ`ch("../../ProcessVerticalPosts/polyextrude14/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/connectivity2` — `connectivity`
- inputs: 0 ← `xform_centralize1`

#### `/CreateArched/subnet2/CreateSideSupports/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateArched/subnet2/CreateSideSupports/transform3` — `xform`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.94999999999999996 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateArched/subnet2/CreateSideSupports/foreach_end2` — `block_end`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateArched/subnet2/CreateSideSupports/delete29` — `delete`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=3347)]: `group` = VertLine_L · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateSideSupports/grouprange42` — `grouprange`
- inputs: 0 ← `delete29`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/grouprange41` — `grouprange`
- inputs: 0 ← `grouprange42`
- parms [defaults: consensus(n=378)]: `groupname1` = top_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/grouprange43` — `grouprange`
- inputs: 0 ← `grouprange41`
- parms [defaults: consensus(n=378)]: `groupname1` = outer_point_end · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateSideSupports/xform_bottom_points7` — `xform`
- inputs: 0 ← `grouprange43`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 ƒ`ch("../../../subnet1/polyextrude26/translatey")+0.25` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/xform_top_points4` — `xform`
- inputs: 0 ← `xform_bottom_points7`
- parms [defaults: consensus(n=3618)]: `group` = top_points · `t` = 0 ƒ`-ch("../polyextrude31/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/xform_end_point2` — `xform`
- inputs: 0 ← `xform_top_points4`
- parms [defaults: consensus(n=3618)]: `group` = outer_point_end · `t` = 0 0 ƒ`-ch("../../ProcessVerticalPosts/polyextrude14/translatez")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/polyextrude32` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_point2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`ch("../../ProcessVerticalPosts/polyextrude15/dist")` 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/CreateSideSupports/polyextrude33` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude32`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../ProcessVerticalPosts/polyextrude14/translatez")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/CreateSideSupports/xform_centralize2` — `xform`
- inputs: 0 ← `polyextrude33`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../../../subnet1/polyextrude27/dist")+ch("../polyextrude32/translatex"))*0.5` 0 ƒ`ch("../../ProcessVerticalPosts/polyextrude14/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateSideSupports/fuse3` — `fuse::2.0`
- inputs: 0 ← `xform_centralize2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/connectivity1` — `connectivity`
- inputs: 0 ← `fuse3`

#### `/CreateArched/subnet2/CreateSideSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateArched/subnet2/CreateSideSupports/transform1` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.98999999999999999 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateArched/subnet2/CreateSideSupports/foreach_end1` — `block_end`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateArched/subnet2/CreateSideSupports/merge30` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `foreach_end1`

#### `/CreateArched/subnet2/CreateSideSupports/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge30`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/fuse2` — `fuse::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/polydoctor1` — `polydoctor`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/CreateArched/subnet2/CreateSideSupports/attribdelete2` — `attribdelete`
- inputs: 0 ← `polydoctor1`
- parms: `ptdel` = "P modified_pt valid_pt" · `primdel` = "class repaired_poly valid_poly"

#### `/CreateArched/subnet2/CreateSideSupports/merge26` — `merge`
- inputs: 0 ← `foreach_end3`; 1 ← `attribdelete2`

#### `/CreateArched/subnet2/CreateSideSupports/fuse4` — `fuse::2.0`
- inputs: 0 ← `merge26`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/fuse5` — `fuse::2.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateSideSupports/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.041000000000000002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateArched/subnet2/CreateSideSupports/uvunwrap10` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet2/CreateSideSupports/mirror5` — `mirror`
- inputs: 0 ← `uvunwrap10`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet2/CreateSideSupports/crossed_arch_bridge` — `merge`
- inputs: 0 ← `uvunwrap10`; 1 ← `mirror5`

#### `/CreateArched/subnet2/CreateSideSupports/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `crossed_arch_bridge`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet2/CreateSideSupports/switch_UV_LAYOUT_ON` — `switch`
- inputs: 0 ← `crossed_arch_bridge`; 1 ← `uvlayout5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../BR_UVLayouOn")`

#### `/CreateArched/subnet2/CreateSideSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_UV_LAYOUT_ON`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = *

#### `/CreateArched/subnet2/CreateSideSupports/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/CreateArched/subnet2/CreateCrossSupports` (36 nodes, context Sop)


#### `/CreateArched/subnet2/CreateCrossSupports/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ProcessVerticalPosts/grouprange7

#### `/CreateArched/subnet2/CreateCrossSupports/mirror6` — `mirror`
- inputs: 0 ← `object_merge4`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet2/CreateCrossSupports/grouprange10` — `grouprange`
- inputs: 0 ← `mirror6`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateArched/subnet2/CreateCrossSupports/merge27` — `merge`
- inputs: 0 ← `object_merge4`; 1 ← `grouprange10`

#### `/CreateArched/subnet2/CreateCrossSupports/group2` — `groupcreate`
- inputs: 0 ← `merge27`
- parms [defaults: consensus(n=2338)]: `groupname` = group2 · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet2/CreateCrossSupports/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `group2`
- parms: `group` = left_tops · `snippet` = "addprim(geoself(), "polyline", @ptnum, @ptnum + `chs("../../CreateVerticalSupportLines/arch_bridge_vertical_column_amount/divsu")*2` - 1);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet2/CreateCrossSupports/delete25` — `delete`
- inputs: 0 ← `attribwrangle8`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateCrossSupports/delete26` — `delete`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateCrossSupports/grouprange28` — `grouprange`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=378)]: `groupname1` = end_prim · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/grouprange11` — `grouprange`
- inputs: 0 ← `grouprange28`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = ƒ`ch("../../CreateVerticalSupportLines/arch_bridge_vertical_column_amount/divsu")` · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/grouprange35` — `grouprange`
- inputs: 0 ← `grouprange11`
- parms [defaults: consensus(n=378)]: `groupname1` = top_points · `grouptype1` = "points" · `start1` = ƒ`ch("../../CreateVerticalSupportLines/arch_bridge_vertical_column_amount/divsu")` · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/xform_top_points2` — `xform`
- inputs: 0 ← `grouprange35`
- parms [defaults: consensus(n=3618)]: `group` = top_points · `t` = ƒ`ch("../../ProcessVerticalPosts/xform_centralize_vert_beams1/tx")+ch("../../ProcessVerticalPosts/polyextrude15/dist")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/xform_bottom_points1` — `xform`
- inputs: 0 ← `xform_top_points2`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = ƒ`-(ch("../../ProcessVerticalPosts/xform_centralize_vert_beams1/tx")+ch("../../ProcessVerticalPosts/polyextrude15/dist"))` ƒ`ch("../../../subnet1/polyextrude26/translatey")-ch("../polyextrude19/translatey")+0.1` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/xform_align_to_vert_beams` — `xform`
- inputs: 0 ← `xform_bottom_points1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`(ch("../../ProcessVerticalPosts/polyextrude14/translatez")-ch("../polyextrude18/dist"))*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/xform_end_primitive` — `xform`
- inputs: 0 ← `xform_align_to_vert_beams`
- parms [defaults: consensus(n=3618)]: `group` = end_prim · `t` = 0 0 ƒ`-ch("../../ProcessVerticalPosts/polyextrude14/translatez")1` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_primitive`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../polyextrude18/dist")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/CreateCrossSupports/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude19`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../ProcessVerticalPosts/polyextrude14/translatez")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateArched/subnet2/CreateCrossSupports/mirror7` — `mirror`
- inputs: 0 ← `polyextrude18`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateArched/subnet2/CreateCrossSupports/fuse1` — `fuse::2.0`
- inputs: 0 ← `mirror7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateCrossSupports/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/CreateArched/subnet2/CreateCrossSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateArched/subnet2/CreateCrossSupports/transform1` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1.1000000000000001 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateArched/subnet2/CreateCrossSupports/foreach_end1` — `block_end`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateArched/subnet2/CreateCrossSupports/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude18`; 1 ← `foreach_end1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateArched/subnet2/CreateCrossSupports/merge30` — `merge`
- inputs: 0 ← `boolean1`; 1 ← `foreach_end1`

#### `/CreateArched/subnet2/CreateCrossSupports/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge30`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateArched/subnet2/CreateCrossSupports/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateArched/subnet2/CreateCrossSupports/polybevel1` — `polybevel::3.0` [display, render]
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.041000000000000002 · `filletshape` = "round" · `divisions` = 1

#### `/CreateArched/subnet2/CreateCrossSupports/uvunwrap7` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateArched/subnet2/CreateCrossSupports/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap7`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateArched/subnet2/CreateCrossSupports/switch6` — `switch`
- inputs: 0 ← `uvunwrap7`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateArched/subnet2/CreateCrossSupports/attribdelete2` — `attribdelete`
- inputs: 0 ← `switch6`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = *

#### `/CreateArched/subnet2/CreateCrossSupports/normal1` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateArched/subnet2/CreateCrossSupports/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CreateArched/subnet2/CreateCrossSupports/BR_InteriorSupports` — `groupcreate`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet2/CreateCrossSupports/output0` — `output`
- inputs: 0 ← `BR_InteriorSupports`
- parms: `outputidx` = 0

### Network `/CreateArched/subnet2/CreateVerticalSupportLines` (26 nodes, context Sop)

- dots: __dot1 ← carve9 0 1

#### `/CreateArched/subnet2/CreateVerticalSupportLines/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../ROAD_IN

#### `/CreateArched/subnet2/CreateVerticalSupportLines/convert6` — `convert`
- inputs: 0 ← `object_merge15`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateArched/subnet2/CreateVerticalSupportLines/arch_bridge_length` — `carve`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateArched/subnet2/CreateVerticalSupportLines/carve9` — `carve`
- inputs: 0 ← `arch_bridge_length`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateArched/subnet2/CreateVerticalSupportLines/arch_bridge_y_location` — `xform`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../../../../BR_UpperArchHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateVerticalSupportLines/resample5` — `resample`
- inputs: 0 ← `arch_bridge_y_location`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/CreateArched/subnet2/CreateVerticalSupportLines/mid_point1` — `attribwrangle`
- inputs: 0 ← `resample5`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet2/CreateVerticalSupportLines/arch_bridge_inv_ucurve_height` — `xform`
- inputs: 0 ← `mid_point1`
- parms [defaults: consensus(n=3618)]: `group` = midPoint · `t` = 0 ƒ`ch("../../../../BR_UpperArchHeight2")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateArched/subnet2/CreateVerticalSupportLines/to_nurbs1` — `convert`
- inputs: 0 ← `arch_bridge_inv_ucurve_height`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateArched/subnet2/CreateVerticalSupportLines/arch_subdivision` — `resample`
- inputs: 0 ← `to_nurbs1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 41

#### `/CreateArched/subnet2/CreateVerticalSupportLines/resample6` — `resample`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../arch_subdivision/segs")`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/match_XZ_coords1` — `attribwrangle`
- inputs: 0 ← `arch_subdivision`; 1 ← `resample6`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateArched/subnet2/CreateVerticalSupportLines/left_bridge_curve2` — `delete`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/right_bridge_curve2` — `delete`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/ARCH_CURVE_IN` — `null`
- inputs: 0 ← `match_XZ_coords1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateArched/subnet2/CreateVerticalSupportLines/left_support_railing` — `delete`
- inputs: 0 ← `ARCH_CURVE_IN`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/right_support_railing` — `delete`
- inputs: 0 ← `ARCH_CURVE_IN`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/merge16` — `merge`
- inputs: 0 ← `left_support_railing`; 1 ← `left_bridge_curve2`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/merge17` — `merge`
- inputs: 0 ← `right_support_railing`; 1 ← `right_bridge_curve2`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/skin7` — `skin`
- inputs: 0 ← `merge16`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateArched/subnet2/CreateVerticalSupportLines/skin8` — `skin`
- inputs: 0 ← `merge17`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateArched/subnet2/CreateVerticalSupportLines/merge18` — `merge`
- inputs: 0 ← `skin7`; 1 ← `skin8`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/arch_bridge_vertical_column_amount` — `carve`
- inputs: 0 ← `merge18`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 18 · `allubreakpoints` = "off"

#### `/CreateArched/subnet2/CreateVerticalSupportLines/left1` — `delete`
- inputs: 0 ← `arch_bridge_vertical_column_amount`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../arch_bridge_vertical_column_amount/divsu")-1` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateArched/subnet2/CreateVerticalSupportLines/VertLine_L` — `groupcreate` [display, render]
- inputs: 0 ← `left1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateArched/subnet2/CreateVerticalSupportLines/output0` — `output`
- inputs: 0 ← `VertLine_L`
- parms: `outputidx` = 0

### Network `/create_stayed_cable_bridge` (132 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0


#### `/create_stayed_cable_bridge/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROAD_IN

#### `/create_stayed_cable_bridge/convert8` — `convert`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/create_stayed_cable_bridge/tied_arch_bridge_length` — `carve`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.10000000000000001 · `secondu` = "on" · `domainu2` = 0.90000000000000002 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_stayed_cable_bridge/ROAD_IN` — `null`
- inputs: 0 ← `tied_arch_bridge_length`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/carve12` — `carve`
- inputs: 0 ← `ROAD_IN`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_stayed_cable_bridge/resample1` — `resample`
- inputs: 0 ← `carve12`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 71

#### `/create_stayed_cable_bridge/bridge_curve` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/delete1` — `delete`
- inputs: 0 ← `bridge_curve`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/bridge_curve_left` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 50 · `points` = 50 · `order` = 4

#### `/create_stayed_cable_bridge/support_cable_points` — `grouprange`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 0 · `end1` = ƒ`ch("../tower_point_location/start1")` · `invert1` = "on" · `selecttotal1` = 1

#### `/create_stayed_cable_bridge/sort1` — `sort`
- inputs: 0 ← `support_cable_points`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "on" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/create_stayed_cable_bridge/tower_point_location` — `grouprange`
- inputs: 0 ← `bridge_curve_left`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 17 · `end1` = ƒ`ch("../resample1/segs")-ch("start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_stayed_cable_bridge/grouprange2` — `grouprange`
- inputs: 0 ← `tower_point_location`
- parms [defaults: consensus(n=378)]: `groupname1` = tower_point_location · `grouptype1` = "points" · `mergeop1` = "union" · `start1` = ƒ`ch("../tower_point_location/end1")` · `end1` = ƒ`ch("../tower_point_location/start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_stayed_cable_bridge/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sort1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = tower_point_location · `idattrib` = variant

#### `/create_stayed_cable_bridge/group6` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = Tower_Top_Points · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "0 `chs("../line2/points")`" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/group2` — `groupcreate`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=2338)]: `groupname` = left_towers · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/delete3` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge1` — `merge`
- inputs: 0 ← `bridge_curve_left`; 1 ← `delete3`

#### `/create_stayed_cable_bridge/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Left_Front_Cables` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `support_cable_points`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = tower_point_location · `idattrib` = variant

#### `/create_stayed_cable_bridge/group1` — `groupcreate`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=2338)]: `groupname` = left_towers · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/delete7` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge4` — `merge`
- inputs: 0 ← `bridge_curve_left`; 1 ← `delete7`

#### `/create_stayed_cable_bridge/fuse7` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Left_Back_Cables` — `attribwrangle`
- inputs: 0 ← `fuse7`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/delete18` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge13` — `merge`
- inputs: 0 ← `bridge_curve_left`; 1 ← `delete18`

#### `/create_stayed_cable_bridge/fuse4` — `fuse::2.0`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Left_Back_Cables1` — `attribwrangle`
- inputs: 0 ← `fuse4`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/delete4` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge2` — `merge`
- inputs: 0 ← `bridge_curve_left`; 1 ← `delete4`

#### `/create_stayed_cable_bridge/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Left_Front_Cables1` — `attribwrangle`
- inputs: 0 ← `fuse3`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/delete2` — `delete`
- inputs: 0 ← `bridge_curve`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/bridge_curve_right` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/tower_points_right` — `grouprange`
- inputs: 0 ← `bridge_curve_right`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = ƒ`ch("../tower_point_location/start1")` · `end1` = ƒ`ch("../resample1/segs")-ch("start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_stayed_cable_bridge/grouprange4` — `grouprange`
- inputs: 0 ← `tower_points_right`
- parms [defaults: consensus(n=378)]: `groupname1` = tower_points_right · `grouptype1` = "points" · `mergeop1` = "union" · `start1` = ƒ`ch("../tower_points_right/end1")` · `end1` = ƒ`ch("../tower_points_right/start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_stayed_cable_bridge/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `sort1`; 1 ← `grouprange4`
- parms [defaults: consensus(n=335)]: `targetgroup` = tower_points_right · `idattrib` = variant

#### `/create_stayed_cable_bridge/group4` — `groupcreate`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = right_towers · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/delete6` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge3` — `merge`
- inputs: 0 ← `bridge_curve_right`; 1 ← `delete6`

#### `/create_stayed_cable_bridge/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Right_Front_Cables` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/delete5` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge6` — `merge`
- inputs: 0 ← `bridge_curve_right`; 1 ← `delete5`

#### `/create_stayed_cable_bridge/fuse6` — `fuse::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Right_Front_Cables1` — `attribwrangle`
- inputs: 0 ← `fuse6`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `support_cable_points`; 1 ← `grouprange4`
- parms [defaults: consensus(n=335)]: `targetgroup` = tower_points_right · `idattrib` = variant

#### `/create_stayed_cable_bridge/group5` — `groupcreate`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=2338)]: `groupname` = right_towers · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/delete27` — `delete`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge17` — `merge`
- inputs: 0 ← `bridge_curve_right`; 1 ← `delete27`

#### `/create_stayed_cable_bridge/fuse13` — `fuse::2.0`
- inputs: 0 ← `merge17`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Right_Back_Cables` — `attribwrangle`
- inputs: 0 ← `fuse13`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/delete28` — `delete`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge18` — `merge`
- inputs: 0 ← `bridge_curve_right`; 1 ← `delete28`

#### `/create_stayed_cable_bridge/fuse14` — `fuse::2.0`
- inputs: 0 ← `merge18`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/Right_Back_Cables1` — `attribwrangle`
- inputs: 0 ← `fuse14`
- parms: `group` = support_cable_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/merge23` — `merge`
- inputs: 0 ← `group2`; 1 ← `group4`

#### `/create_stayed_cable_bridge/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge23`
- parms: `group` = Tower_Top_Points · `grouptype` = "points" · `snippet` = "addprim(0, "polyline", @ptnum, @ptnum+`chs("../line2/points")`*2);" · `bindings` = 0 · `groupbindings` = 0

#### `/create_stayed_cable_bridge/delete8` — `delete`
- inputs: 0 ← `Left_Front_Cables`
- parms [defaults: consensus(n=3347)]: `group` = "p left_towers" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete9` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_left · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete10` — `delete`
- inputs: 0 ← `Left_Back_Cables`
- parms [defaults: consensus(n=3347)]: `group` = left_towers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete11` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_left · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge8` — `merge`
- inputs: 0 ← `delete9`; 1 ← `delete11`

#### `/create_stayed_cable_bridge/fuse8` — `fuse::2.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/delete19` — `delete`
- inputs: 0 ← `Left_Back_Cables1`
- parms [defaults: consensus(n=3347)]: `group` = left_towers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete20` — `delete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_left · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete21` — `delete`
- inputs: 0 ← `Left_Front_Cables1`
- parms [defaults: consensus(n=3347)]: `group` = "p left_towers" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete22` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_left · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge14` — `merge`
- inputs: 0 ← `delete22`; 1 ← `delete20`

#### `/create_stayed_cable_bridge/fuse12` — `fuse::2.0`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/merge15` — `merge`
- inputs: 0 ← `fuse12`

#### `/create_stayed_cable_bridge/merge16` — `merge`
- inputs: 0 ← `fuse8`; 1 ← `merge15`

#### `/create_stayed_cable_bridge/Cables_Left` — `groupcreate`
- inputs: 0 ← `merge16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/delete23` — `delete`
- inputs: 0 ← `Right_Front_Cables`
- parms [defaults: consensus(n=3347)]: `group` = right_towers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete24` — `delete`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_right · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete25` — `delete`
- inputs: 0 ← `Right_Front_Cables1`
- parms [defaults: consensus(n=3347)]: `group` = right_towers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete26` — `delete`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_right · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete29` — `delete`
- inputs: 0 ← `Right_Back_Cables`
- parms [defaults: consensus(n=3347)]: `group` = right_towers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete30` — `delete`
- inputs: 0 ← `delete29`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_right · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete31` — `delete`
- inputs: 0 ← `Right_Back_Cables1`
- parms [defaults: consensus(n=3347)]: `group` = right_towers · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/delete32` — `delete`
- inputs: 0 ← `delete31`
- parms [defaults: consensus(n=3347)]: `group` = bridge_curve_right · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/merge19` — `merge`
- inputs: 0 ← `delete24`; 1 ← `delete30`

#### `/create_stayed_cable_bridge/fuse15` — `fuse::2.0`
- inputs: 0 ← `merge19`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/merge20` — `merge`
- inputs: 0 ← `delete26`; 1 ← `delete32`

#### `/create_stayed_cable_bridge/fuse16` — `fuse::2.0`
- inputs: 0 ← `merge20`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/merge21` — `merge`
- inputs: 0 ← `fuse15`; 1 ← `fuse16`

#### `/create_stayed_cable_bridge/Cable_Right` — `groupcreate`
- inputs: 0 ← `merge21`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_stayed_cable_bridge/merge22` — `merge`
- inputs: 0 ← `Cables_Left`; 1 ← `Cable_Right`

#### `/create_stayed_cable_bridge/ALL_CABLES_OUT` — `null`
- inputs: 0 ← `merge22`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/BRIDGE_TOWER_OUT` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BRIDGE_TOWER_OUT

#### `/create_stayed_cable_bridge/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ALL_CABLES_OUT

#### `/create_stayed_cable_bridge/merge24` — `merge`
- inputs: 0 ← `object_merge4`; 1 ← `object_merge5`

#### `/create_stayed_cable_bridge/fuse17` — `fuse::2.0`
- inputs: 0 ← `merge24`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/STAYED_CABLE_BRIDGE_SUPPORT_OUT` — `null`
- inputs: 0 ← `fuse17`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/output0` — `output`
- inputs: 0 ← `STAYED_CABLE_BRIDGE_SUPPORT_OUT`
- parms: `outputidx` = 0

#### `/create_stayed_cable_bridge/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_IN

#### `/create_stayed_cable_bridge/carve13` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_stayed_cable_bridge/resample2` — `resample`
- inputs: 0 ← `carve13`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/create_stayed_cable_bridge/delete12` — `delete`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/carve1` — `carve`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_stayed_cable_bridge/BR_CAB_SEG_LENGTH` — `null`
- inputs: 0 ← `delete12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/resample3` — `resample`
- inputs: 0 ← `BR_CAB_SEG_LENGTH`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/create_stayed_cable_bridge/delete13` — `delete`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_stayed_cable_bridge/transform1` — `xform`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMAX`

#### `/create_stayed_cable_bridge/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -10.016056169128419 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/create_stayed_cable_bridge/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.34999999999999998 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/create_stayed_cable_bridge/transform4` — `xform`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMAX`

#### `/create_stayed_cable_bridge/merge25` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/create_stayed_cable_bridge/carve2` — `carve`
- inputs: 0 ← `merge25`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_stayed_cable_bridge/resample4` — `resample`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 10

#### `/create_stayed_cable_bridge/convert1` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/create_stayed_cable_bridge/skin1` — `skin`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/create_stayed_cable_bridge/carve3` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 10 · `allubreakpoints` = "off"

#### `/create_stayed_cable_bridge/CABLES_OUT_1` — `null`
- inputs: 0 ← `carve3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/mirror2` — `mirror`
- inputs: 0 ← `CABLES_OUT_1`
- parms: `group` = "" · `origin` = 0 0 ƒ`bbox("../CABLES_OUT_1", D_ZMAX)` · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_stayed_cable_bridge/convert2` — `convert`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/create_stayed_cable_bridge/fuse18` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_stayed_cable_bridge/polypath1` — `polypath`
- inputs: 0 ← `fuse18`

#### `/create_stayed_cable_bridge/convert3` — `convert` [display, render]
- inputs: 0 ← `polypath1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/create_stayed_cable_bridge/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.20000000000000001 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_stayed_cable_bridge/foreach_begin1` — `block_begin`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/create_stayed_cable_bridge/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin1`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/create_stayed_cable_bridge/foreach_end1` — `block_end`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/create_stayed_cable_bridge/CABLE_FN_1` — `null`
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stayed_cable_bridge/copy1` — `copyxform`
- inputs: 0 ← `CABLE_FN_1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../resample2/segs")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 ƒ`bbox("../BR_CAB_SEG_LENGTH", D_ZSIZE)` · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/create_stayed_cable_bridge/transform5` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../ROAD_IN", D_XSIZE)*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_stayed_cable_bridge/transform6` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-bbox("../ROAD_IN", D_XSIZE)*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_stayed_cable_bridge/merge26` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform6`

### Network `/MasterGrid` (2 nodes, context Sop)


#### `/MasterGrid/grid1` — `grid` [display, render]
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../BR_BridgeWidth")` ƒ`ch("../../BR_BridgeLenght")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 4

#### `/MasterGrid/output0` — `output`
- inputs: 0 ← `grid1`
- parms: `outputidx` = 0

### Network `/CreateCableArch` (6 nodes, context Sop)


#### `/CreateCableArch/CreateMainSupport` — `subnet`

#### `/CreateCableArch/CreateInnerCables` — `subnet`

#### `/CreateCableArch/BR_MAIN_SUPPORTS` — `null`
- inputs: 0 ← `CreateMainSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/BR_INNER_SUPPORTS` — `null`
- inputs: 0 ← `CreateInnerCables`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/merge1` — `merge`
- inputs: 0 ← `BR_MAIN_SUPPORTS`; 1 ← `BR_INNER_SUPPORTS`

#### `/CreateCableArch/output1` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateCableArch/CreateMainSupport` (92 nodes, context Sop)


#### `/CreateCableArch/CreateMainSupport/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MAIN_SUPP_OUT

#### `/CreateCableArch/CreateMainSupport/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MAIN_SUPP_BASE_OUT

#### `/CreateCableArch/CreateMainSupport/merge3` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`

#### `/CreateCableArch/CreateMainSupport/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

#### `/CreateCableArch/CreateMainSupport/OUT_MAIN_CABLES` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateMainSupport/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateInnerCables/SUPPORT_CURVES_OUT

#### `/CreateCableArch/CreateMainSupport/transform1` — `xform`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 0.97999999999999998 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `pr` = 0 2.8500000000000001 0

#### `/CreateCableArch/CreateMainSupport/MAIN_SUPP_CURVES` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateMainSupport/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MAIN_SUPP_CURVES

#### `/CreateCableArch/CreateMainSupport/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/CreateCableArch/CreateMainSupport/convert1` — `convert`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateCableArch/CreateMainSupport/MAIN_CURVE` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateMainSupport/carve2` — `carve`
- inputs: 0 ← `MAIN_CURVE`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.050000000000000003 · `secondu` = "on" · `domainu2` = 0.94999999999999996 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateMainSupport/uvtexture2` — `texture`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/CreateCableArch/CreateMainSupport/resample4` — `resample`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.90000000000000002 · `dosegs` = "on" · `segs` = 100

#### `/CreateCableArch/CreateMainSupport/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$XMIN` 0 0 · `s` = ƒ`1/$SIZEX` 1 1 · `p` = ƒ`$XMIN` 0 0

#### `/CreateCableArch/CreateMainSupport/attribvop1` — `attribvop`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 4 · `ramp1pos` = 0 · `ramp1value` = 0.37 · `ramp1interp` = "linear" · `ramp2pos` = 0.05000000074505806 · `ramp2value` = 1 · `ramp2interp` = "linear" · `ramp3pos` = 0.89999997615814209 · `ramp3value` = 1 · `ramp3interp` = "linear" · `ramp4pos` = 1 · `ramp4value` = 0.37 · `ramp4interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/CreateCableArch/CreateMainSupport/polyframe1` — `polyframe` [bypass]
- inputs: 0 ← `attribvop1`

#### `/CreateCableArch/CreateMainSupport/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.41999999999999998 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateCableArch/CreateMainSupport/convert4` — `convert`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCableArch/CreateMainSupport/foreach_begin1` — `block_begin`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateCableArch/CreateMainSupport/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `circle2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCableArch/CreateMainSupport/skin1` — `skin`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `prim` = "on" · `polys` = "on"

#### `/CreateCableArch/CreateMainSupport/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin1`; 1 ← `circle2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCableArch/CreateMainSupport/carve1` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 4 · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateMainSupport/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.14000000000000001 · `order` = 3 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateCableArch/CreateMainSupport/resample5` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.90000000000000002 · `dosegs` = "on" · `segs` = 100

#### `/CreateCableArch/CreateMainSupport/foreach_end1` — `block_end`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateCableArch/CreateMainSupport/polyframe4` — `polyframe`
- inputs: 0 ← `foreach_end1`

#### `/CreateCableArch/CreateMainSupport/foreach_begin2` — `block_begin`
- inputs: 0 ← `polyframe4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateCableArch/CreateMainSupport/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`; 1 ← `circle3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCableArch/CreateMainSupport/reverse6` — `reverse`
- inputs: 0 ← `sweep2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateMainSupport/normal4` — `normal`
- inputs: 0 ← `reverse6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateCableArch/CreateMainSupport/foreach_end2` — `block_end`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateCableArch/CreateMainSupport/delete1` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = 0-3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/convert2` — `convert`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateCableArch/CreateMainSupport/skin3` — `skin`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCableArch/CreateMainSupport/delete4` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = 0-3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/convert3` — `convert`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateCableArch/CreateMainSupport/skin4` — `skin`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCableArch/CreateMainSupport/uvtexture1` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateCableArch/CreateMainSupport/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 30 1 1

#### `/CreateCableArch/CreateMainSupport/uvtexture3` — `texture`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateCableArch/CreateMainSupport/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 30 1 1

#### `/CreateCableArch/CreateMainSupport/merge2` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `uvtransform2`; 2 ← `uvtransform3`

#### `/CreateCableArch/CreateMainSupport/MAIN_CURVE_IN_1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MAIN_CURVE

#### `/CreateCableArch/CreateMainSupport/carve3` — `carve`
- inputs: 0 ← `MAIN_CURVE_IN_1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = ƒ`ch("../carve2/domainu1")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateMainSupport/carve4` — `carve`
- inputs: 0 ← `MAIN_CURVE_IN_1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../carve2/domainu2")` · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateMainSupport/merge1` — `merge`
- inputs: 0 ← `carve3`; 1 ← `carve4`

#### `/CreateCableArch/CreateMainSupport/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../circle2/scale")+.1` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateCableArch/CreateMainSupport/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `circle4`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCableArch/CreateMainSupport/delete8` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/polyframe5` — `polyframe`
- inputs: 0 ← `delete8`

#### `/CreateCableArch/CreateMainSupport/foreach_begin3` — `block_begin`
- inputs: 0 ← `polyframe5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateCableArch/CreateMainSupport/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `attribwrangle1`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCableArch/CreateMainSupport/delete5` — `delete`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=3347)]: `group` = piece5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../ROAD_IN

#### `/CreateCableArch/CreateMainSupport/transform2` — `xform`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.59999999999999998 0 · `r` = 0 0 0 · `s` = 4 1 3 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCableArch/CreateMainSupport/ray1` — `ray`
- inputs: 0 ← `delete5`; 1 ← `transform2`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateCableArch/CreateMainSupport/delete6` — `delete`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=3347)]: `group` = piece5 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/merge4` — `merge`
- inputs: 0 ← `ray1`; 1 ← `delete6`

#### `/CreateCableArch/CreateMainSupport/sort1` — `sort`
- inputs: 0 ← `merge4`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byy" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreateCableArch/CreateMainSupport/skin5` — `skin`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateCableArch/CreateMainSupport/reverse3` — `reverse`
- inputs: 0 ← `skin5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateMainSupport/foreach_end3` — `block_end`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateCableArch/CreateMainSupport/delete7` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/reverse4` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateMainSupport/polyframe6` — `polyframe`
- inputs: 0 ← `reverse4`

#### `/CreateCableArch/CreateMainSupport/foreach_begin4` — `block_begin`
- inputs: 0 ← `polyframe6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreateCableArch/CreateMainSupport/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `attribwrangle1`; 1 ← `foreach_begin4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCableArch/CreateMainSupport/delete9` — `delete`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=3347)]: `group` = piece0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/delete10` — `delete`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=3347)]: `group` = piece0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateMainSupport/ray2` — `ray`
- inputs: 0 ← `delete10`; 1 ← `transform2`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateCableArch/CreateMainSupport/merge6` — `merge`
- inputs: 0 ← `ray2`; 1 ← `delete9`

#### `/CreateCableArch/CreateMainSupport/sort2` — `sort`
- inputs: 0 ← `merge6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byy" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreateCableArch/CreateMainSupport/skin6` — `skin`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateCableArch/CreateMainSupport/reverse5` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateMainSupport/foreach_end4` — `block_end`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreateCableArch/CreateMainSupport/merge7` — `merge`
- inputs: 0 ← `foreach_end3`; 1 ← `foreach_end4`

#### `/CreateCableArch/CreateMainSupport/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCableArch/CreateMainSupport/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "class tangentu"

#### `/CreateCableArch/CreateMainSupport/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "class tangentu" · `primdel` = shop_materialpath

#### `/CreateCableArch/CreateMainSupport/convert5` — `convert`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCableArch/CreateMainSupport/reverse7` — `reverse`
- inputs: 0 ← `convert5`
- parms: `group` = no_names_CAPS · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateMainSupport/normal3` — `normal`
- inputs: 0 ← `reverse7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateCableArch/CreateMainSupport/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCableArch/CreateMainSupport/BR_main_support` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateMainSupport/deatil_base` — `subnet`
- inputs: 0 ← `attribdelete1`

#### `/CreateCableArch/CreateMainSupport/groupdelete3` — `groupdelete`
- inputs: 0 ← `deatil_base`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCableArch/CreateMainSupport/BR_main_support_base` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateMainSupport/BR_MAIN_SUPP_OUT` — `null`
- inputs: 0 ← `BR_main_support`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateMainSupport/BR_MAIN_SUPP_BASE_OUT` — `null` [display, render]
- inputs: 0 ← `BR_main_support_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateCableArch/CreateMainSupport/attribvop1` (5 nodes, context Vop)


#### `/CreateCableArch/CreateMainSupport/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateCableArch/CreateMainSupport/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/CreateCableArch/CreateMainSupport/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/CreateCableArch/CreateMainSupport/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/CreateCableArch/CreateMainSupport/attribvop1/bind1` — `bind`
- inputs: 0 ← `ramp1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/CreateCableArch/CreateMainSupport/deatil_base` (14 nodes, context Sop)


#### `/CreateCableArch/CreateMainSupport/deatil_base/foreach_begin5` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreateCableArch/CreateMainSupport/deatil_base/convert4` — `convert`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateCableArch/CreateMainSupport/deatil_base/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCableArch/CreateMainSupport/deatil_base/extGrp1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 24-203 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateMainSupport/deatil_base/normal1` — `normal`
- inputs: 0 ← `extGrp1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateCableArch/CreateMainSupport/deatil_base/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2149)]: `group` = extGrp1 · `dist` = -0.14527404308319092 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateCableArch/CreateMainSupport/deatil_base/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=385)]: `group` = p25-26-27-28-29-30-31-32-33-34-35-24-25 · `grouptype` = "edges" · `offset` = 0.42999999999999999 · `filletshape` = "round" · `divisions` = 1

#### `/CreateCableArch/CreateMainSupport/deatil_base/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=160)]: `group` = p13-12-23-22-21-20-19-18-17-16-15-14-13

#### `/CreateCableArch/CreateMainSupport/deatil_base/fuse2` — `fuse::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCableArch/CreateMainSupport/deatil_base/polyfill1` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/CreateCableArch/CreateMainSupport/deatil_base/divide1` — `divide`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `planar` = "off" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateCableArch/CreateMainSupport/deatil_base/normal2` — `normal`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateCableArch/CreateMainSupport/deatil_base/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CreateCableArch/CreateMainSupport/deatil_base/foreach_end5` — `block_end` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

### Network `/CreateCableArch/CreateInnerCables` (93 nodes, context Sop)


#### `/CreateCableArch/CreateInnerCables/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `type` = "nurbs" · `orient` = "zx" · `size` = ƒ`bbox("../ROAD_IN", D_XSIZE)` ƒ`bbox("../ROAD_IN", D_ZSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 10 · `cols` = 10

#### `/CreateCableArch/CreateInnerCables/carve2` — `carve`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateInnerCables/carve3` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.02 · `secondu` = "on" · `domainu2` = 0.97999999999999998 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateInnerCables/resample1` — `resample`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/CreateCableArch/CreateInnerCables/convert1` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateCableArch/CreateInnerCables/movPts` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "1 3 5 7" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateInnerCables/transform12` — `xform`
- inputs: 0 ← `movPts`
- parms [defaults: consensus(n=3618)]: `group` = movPts · `t` = 0 30 0 · `r` = 0 0 0 · `s` = 0 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCableArch/CreateInnerCables/merge7` — `merge`
- inputs: 0 ← `transform12`; 1 ← `carve2`

#### `/CreateCableArch/CreateInnerCables/delete3` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/delete4` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/delete5` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/delete6` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/transform1` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCableArch/CreateInnerCables/merge8` — `merge`
- inputs: 0 ← `delete3`; 1 ← `transform1`

#### `/CreateCableArch/CreateInnerCables/transform4` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../transform1/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCableArch/CreateInnerCables/merge9` — `merge`
- inputs: 0 ← `transform4`; 1 ← `delete4`

#### `/CreateCableArch/CreateInnerCables/skin7` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateCableArch/CreateInnerCables/skin8` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateCableArch/CreateInnerCables/carve9` — `carve`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.10000000000000001 · `secondu` = "on" · `domainu2` = 0.90000000000000002 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 40 · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateInnerCables/carve10` — `carve`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.10000000000000001 · `secondu` = "on" · `domainu2` = 0.90000000000000002 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve9/divsu")` · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateInnerCables/reverse1` — `reverse`
- inputs: 0 ← `carve10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateInnerCables/merge10` — `merge`
- inputs: 0 ← `carve9`; 1 ← `reverse1`

#### `/CreateCableArch/CreateInnerCables/SUPPORT_CURVES_OUT` — `null`
- inputs: 0 ← `transform12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateInnerCables/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.050000000000000003 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateCableArch/CreateInnerCables/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `circle1`
- parms: `snippet` = "@N = {0.0,0.0,- 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCableArch/CreateInnerCables/null1` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateInnerCables/transform6` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.5

#### `/CreateCableArch/CreateInnerCables/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BRIDGE_SUPP_CURVES

#### `/CreateCableArch/CreateInnerCables/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateCableArch/CreateInnerCables/resample2` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.20000000000000001 · `dosegs` = "off" · `segs` = 10

#### `/CreateCableArch/CreateInnerCables/polyframe1` — `polyframe`
- inputs: 0 ← `resample2`

#### `/CreateCableArch/CreateInnerCables/start` — `grouprange`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 3 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateCableArch/CreateInnerCables/end` — `grouprange`
- inputs: 0 ← `start`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 0 · `end1` = 6 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateCableArch/CreateInnerCables/delete7` — `delete`
- inputs: 0 ← `end`
- parms [defaults: consensus(n=3347)]: `group` = end · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/color1` — `color`
- inputs: 0 ← `delete7`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCableArch/CreateInnerCables/carve1` — `carve`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.90000000000000002 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCableArch/CreateInnerCables/resample5` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 1

#### `/CreateCableArch/CreateInnerCables/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `resample5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCableArch/CreateInnerCables/delete12` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/transform7` — `xform`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCableArch/CreateInnerCables/delete11` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/delete10` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ROAD_TOP_OUT

#### `/CreateCableArch/CreateInnerCables/ray1` — `ray`
- inputs: 0 ← `delete10`; 1 ← `object_merge4`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateCableArch/CreateInnerCables/merge2` — `merge`
- inputs: 0 ← `transform7`; 1 ← `delete11`; 2 ← `ray1`

#### `/CreateCableArch/CreateInnerCables/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCableArch/CreateInnerCables/uvtexture3` — `texture`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateCableArch/CreateInnerCables/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 1 1

#### `/CreateCableArch/CreateInnerCables/convert2` — `convert`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCableArch/CreateInnerCables/br_supp_cable_base` — `groupcreate`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateInnerCables/transform9` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2

#### `/CreateCableArch/CreateInnerCables/delete1` — `delete`
- inputs: 0 ← `end`
- parms [defaults: consensus(n=3347)]: `group` = start · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/color2` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCableArch/CreateInnerCables/resample4` — `resample`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 1

#### `/CreateCableArch/CreateInnerCables/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform9`; 1 ← `resample4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCableArch/CreateInnerCables/delete14` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/delete13` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/transform8` — `xform`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCableArch/CreateInnerCables/merge3` — `merge`
- inputs: 0 ← `delete14`; 1 ← `delete13`; 2 ← `transform8`

#### `/CreateCableArch/CreateInnerCables/skin3` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCableArch/CreateInnerCables/uvtexture2` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateCableArch/CreateInnerCables/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 1 1

#### `/CreateCableArch/CreateInnerCables/convert3` — `convert`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCableArch/CreateInnerCables/br_supp_cable_upper` — `groupcreate`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateInnerCables/int` — `grouprange`
- inputs: 0 ← `end`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 2 · `end1` = 5 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateCableArch/CreateInnerCables/delete8` — `delete`
- inputs: 0 ← `int`
- parms [defaults: consensus(n=3347)]: `group` = int · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCableArch/CreateInnerCables/resample3` — `resample`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 1

#### `/CreateCableArch/CreateInnerCables/color3` — `color`
- inputs: 0 ← `resample3`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCableArch/CreateInnerCables/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004

#### `/CreateCableArch/CreateInnerCables/sweep1` — `sweep::2.0`
- inputs: 0 ← `color3`; 1 ← `transform5`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCableArch/CreateInnerCables/reverse2` — `reverse`
- inputs: 0 ← `sweep1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateInnerCables/convert4` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCableArch/CreateInnerCables/br_supp_cable` — `groupcreate`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCableArch/CreateInnerCables/merge1` — `merge`
- inputs: 0 ← `br_supp_cable_base`; 1 ← `br_supp_cable_upper`; 2 ← `br_supp_cable`

#### `/CreateCableArch/CreateInnerCables/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = "Cd tangentu N" · `primdel` = shop_materialpath

#### `/CreateCableArch/CreateInnerCables/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = "end start"

#### `/CreateCableArch/CreateInnerCables/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateCableArch/CreateInnerCables/foreach_end1` — `block_end`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateCableArch/CreateInnerCables/BRIDGE_SUPP_CURVES` — `null`
- inputs: 0 ← `merge10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateInnerCables/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = class

#### `/CreateCableArch/CreateInnerCables/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = "UV_reverse no_names no_names_CAPS"

#### `/CreateCableArch/CreateInnerCables/output0` — `output`
- inputs: 0 ← `groupdelete3`
- parms: `outputidx` = 0

#### `/CreateCableArch/CreateInnerCables/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateInnerCables/convert5` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateCableArch/CreateInnerCables/transform13` — `xform`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.2 1 1.2 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCableArch/CreateInnerCables/ROAD_CURVES_OUT` — `null`
- inputs: 0 ← `transform13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateInnerCables/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_CURVES_OUT

#### `/CreateCableArch/CreateInnerCables/skin1` — `skin`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateCableArch/CreateInnerCables/reverse3` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCableArch/CreateInnerCables/convert6` — `convert`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCableArch/CreateInnerCables/ROAD_TOP_OUT` — `null`
- inputs: 0 ← `convert6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCableArch/CreateInnerCables/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ROAD_IN

#### `/CreateCableArch/CreateInnerCables/ROAD_IN` — `null`
- inputs: 0 ← `object_merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_tied_arch_bridge` (244 nodes, context Sop)

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0


#### `/create_tied_arch_bridge/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROAD_IN

#### `/create_tied_arch_bridge/BRIDGE_ROAD_IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/convert9` — `convert`
- inputs: 0 ← `BRIDGE_ROAD_IN`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/create_tied_arch_bridge/tied_arch_bridge_length1` — `carve`
- inputs: 0 ← `convert9`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.10000000000000001 · `secondu` = "on" · `domainu2` = 0.90000000000000002 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_tied_arch_bridge/carve16` — `carve`
- inputs: 0 ← `tied_arch_bridge_length1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/create_tied_arch_bridge/tied_arch_bridge_y_location1` — `xform`
- inputs: 0 ← `carve16`
- parms [defaults: consensus(n=3618)]: `t` = 0 -20 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/resample12` — `resample`
- inputs: 0 ← `tied_arch_bridge_y_location1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/create_tied_arch_bridge/mid_point3` — `attribwrangle`
- inputs: 0 ← `resample12`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/tied_arch_bridge_inv_ucurve_height1` — `xform`
- inputs: 0 ← `mid_point3`
- parms [defaults: consensus(n=3618)]: `group` = midPoint · `t` = 0 90 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/to_nurbs3` — `convert`
- inputs: 0 ← `tied_arch_bridge_inv_ucurve_height1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/create_tied_arch_bridge/arch_subdivision1` — `resample`
- inputs: 0 ← `to_nurbs3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 27

#### `/create_tied_arch_bridge/resample11` — `resample`
- inputs: 0 ← `carve16`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../arch_subdivision1/segs")`

#### `/create_tied_arch_bridge/match_XZ_coords3` — `attribwrangle`
- inputs: 0 ← `arch_subdivision1`; 1 ← `resample11`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/Solid_Tied_Arch1` — `groupcreate`
- inputs: 0 ← `match_XZ_coords3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/SOLID_TIED_ARCH_IN` — `null`
- inputs: 0 ← `Solid_Tied_Arch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/left_curve1` — `delete`
- inputs: 0 ← `SOLID_TIED_ARCH_IN`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/left_points_for_horz1` — `grouprange`
- inputs: 0 ← `left_curve1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = ƒ`ch("../arch_subdivision1/segs")-(ch("../arch_subdivision1/segs")-(ch("../arch_subdivision1/segs")/4)+1)` · `end1` = ƒ`ch("start1")` · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/left_points_for_diag2` — `grouprange`
- inputs: 0 ← `left_points_for_horz1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = ƒ`ch("../left_points_for_horz1/start1")` · `end1` = ƒ`ch("start1")+1` · `invert1` = "off" · `selecttotal1` = 4

#### `/create_tied_arch_bridge/right_curve1` — `delete`
- inputs: 0 ← `SOLID_TIED_ARCH_IN`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/right_points_for_diag2` — `grouprange`
- inputs: 0 ← `right_curve1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = ƒ`ch("../left_points_for_diag2/start1")+ch("../left_points_for_diag2/selecttotal1")*0.5` · `end1` = ƒ`ch("../left_points_for_diag2/start1")+1` · `invert1` = "off" · `selecttotal1` = 4

#### `/create_tied_arch_bridge/merge14` — `merge`
- inputs: 0 ← `left_points_for_diag2`; 1 ← `right_points_for_diag2`

#### `/create_tied_arch_bridge/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `merge14`
- parms: `group` = left_points_for_horz1 · `snippet` = "addprim(0, "polyline", @ptnum, @ptnum+`chs("../arch_subdivision1/segs")`+1);" · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/left_bridge1` — `delete`
- inputs: 0 ← `resample11`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/merge39` — `merge`
- inputs: 0 ← `left_curve1`; 1 ← `left_bridge1`

#### `/create_tied_arch_bridge/skin17` — `skin`
- inputs: 0 ← `merge39`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/create_tied_arch_bridge/carve17` — `carve`
- inputs: 0 ← `skin17`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../arch_subdivision1/segs")+1` · `allubreakpoints` = "off"

#### `/create_tied_arch_bridge/grouprange14` — `grouprange`
- inputs: 0 ← `carve17`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange15` — `grouprange`
- inputs: 0 ← `grouprange14`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange23` — `grouprange`
- inputs: 0 ← `grouprange15`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/xform_start_prim` — `xform`
- inputs: 0 ← `grouprange23`
- parms [defaults: consensus(n=3618)]: `group` = start · `t` = 0 0 ƒ`ch("../polywire2/radius")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_end_prim` — `xform`
- inputs: 0 ← `xform_start_prim`
- parms [defaults: consensus(n=3618)]: `group` = end · `t` = 0 0 ƒ`-ch("../polywire2/radius")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_center_cables` — `xform`
- inputs: 0 ← `xform_end_prim`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../polyextrude2/dist")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/knife10` — `knife`
- inputs: 0 ← `xform_center_cables`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`bbox("../BRIDGE_ROAD_IN", D_YMAX)` 0 · `dir` = 0 1 0

#### `/create_tied_arch_bridge/clean2` — `clean`
- inputs: 0 ← `knife10`

#### `/create_tied_arch_bridge/polywire2` — `polywire`
- inputs: 0 ← `clean2`
- parms [defaults: consensus(n=68)]: `radius` = 0.10000000000000001 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 10 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/create_tied_arch_bridge/mirror3` — `mirror`
- inputs: 0 ← `polywire2`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/merge29` — `merge`
- inputs: 0 ← `polywire2`; 1 ← `mirror3`

#### `/create_tied_arch_bridge/object_merge18` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SOILD_TIED_ARCH_OUT1

#### `/create_tied_arch_bridge/boolean3` — `boolean::2.0`
- inputs: 0 ← `merge29`; 1 ← `object_merge18`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_tied_arch_bridge/xform_center_beams` — `xform`
- inputs: 0 ← `grouprange23`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(-ch("../polyextrude2/dist")-ch("../polyextrude17/dist"))*0.5` 0 ƒ`-ch("../polyextrude17/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_start_prim3` — `xform`
- inputs: 0 ← `xform_center_beams`
- parms [defaults: consensus(n=3618)]: `group` = start · `t` = 0 0 ƒ`ch("../polyextrude16/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_end_prim6` — `xform`
- inputs: 0 ← `xform_start_prim3`
- parms [defaults: consensus(n=3618)]: `group` = end · `t` = 0 0 ƒ`-ch("../polyextrude16/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_bottom_points1` — `xform`
- inputs: 0 ← `xform_end_prim6`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 ƒ`ch("../polyextrude1/translatey")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/knife9` — `knife`
- inputs: 0 ← `xform_bottom_points1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../BRIDGE_ROAD_IN", D_YMIN)` 0 · `dir` = 0 1 0

#### `/create_tied_arch_bridge/clean1` — `clean`
- inputs: 0 ← `knife9`

#### `/create_tied_arch_bridge/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`ch("../polyextrude17/dist")` · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude2/dist")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude1/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/mirror4` — `mirror`
- inputs: 0 ← `polyextrude17`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/merge42` — `merge`
- inputs: 0 ← `polyextrude17`; 1 ← `mirror4`

#### `/create_tied_arch_bridge/boolean5` — `boolean::2.0`
- inputs: 0 ← `merge42`; 1 ← `object_merge18`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_tied_arch_bridge/merge44` — `merge`
- inputs: 0 ← `boolean3`; 1 ← `boolean5`

#### `/create_tied_arch_bridge/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `merge44`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_tied_arch_bridge/switch9` — `switch`
- inputs: 0 ← `uvunwrap4`; 1 ← `uvlayout3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_tied_arch_bridge/groupdelete6` — `groupdelete`
- inputs: 0 ← `switch9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_tied_arch_bridge/normal3` — `normal`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_tied_arch_bridge/attribdelete3` — `attribdelete`
- inputs: 0 ← `normal3`
- parms: `dtldel` = *

#### `/create_tied_arch_bridge/TIED_ARCH_VERTICAL_CABLE_AND_BEAM_OUT` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/object_merge17` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SOLID_TIED_ARCH_IN

#### `/create_tied_arch_bridge/delete24` — `delete`
- inputs: 0 ← `object_merge17`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 2 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude1/translatey")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/reverse4` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_tied_arch_bridge/mirror1` — `mirror`
- inputs: 0 ← `reverse4`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/merge25` — `merge`
- inputs: 0 ← `reverse4`; 1 ← `mirror1`

#### `/create_tied_arch_bridge/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge25`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/SOLID_TIED_ARCH_NO_CROSS_OUT1` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/attribwrangle26` — `attribwrangle`
- inputs: 0 ← `merge14`
- parms: `group` = "left_points_for_diag2 right_points_for_diag2" · `grouptype` = "points" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/delete13` — `delete`
- inputs: 0 ← `attribwrangle26`
- parms [defaults: consensus(n=3347)]: `group` = Solid_Tied_Arch1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/sort1` — `sort`
- inputs: 0 ← `delete13`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "vtxord" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/create_tied_arch_bridge/grouprange24` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = right_points · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/grouprange29` — `grouprange`
- inputs: 0 ← `grouprange24`
- parms [defaults: consensus(n=378)]: `groupname1` = front_end_point · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange30` — `grouprange`
- inputs: 0 ← `grouprange29`
- parms [defaults: consensus(n=378)]: `groupname1` = back_end_point · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange31` — `grouprange`
- inputs: 0 ← `grouprange30`
- parms [defaults: consensus(n=378)]: `groupname1` = left_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/xform_centralize_beam` — `xform`
- inputs: 0 ← `grouprange31`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../polyextrude1/translatey")-ch("../polyextrude18/translatey"))*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_left_points` — `xform`
- inputs: 0 ← `xform_centralize_beam`
- parms [defaults: consensus(n=3618)]: `group` = left_points · `t` = ƒ`-ch("../polyextrude2/dist")*0.8` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `xform_left_points`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude1/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude18`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude2/dist")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/knife7` — `knife`
- inputs: 0 ← `polyextrude19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../BR_SUP_IN_01/", D_XMIN)` 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/knife12` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../BR_SUP_IN_02/", D_XMAX)` 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/mirror8` — `mirror`
- inputs: 0 ← `knife12`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/merge45` — `merge`
- inputs: 0 ← `knife12`; 1 ← `mirror8`

#### `/create_tied_arch_bridge/boolean1` — `boolean::2.0`
- inputs: 0 ← `merge45`; 1 ← `merge45`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_tied_arch_bridge/uvunwrap11` — `uvunwrap`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/merge28` — `merge`
- inputs: 0 ← `SOLID_TIED_ARCH_NO_CROSS_OUT1`; 1 ← `uvunwrap11`

#### `/create_tied_arch_bridge/SOLID_TIED_ARCH_CROSS_OUT1` — `null`
- inputs: 0 ← `merge28`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/delete25` — `delete`
- inputs: 0 ← `attribwrangle9`
- parms [defaults: consensus(n=3347)]: `group` = Solid_Tied_Arch1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude1/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude4/translatey")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude1/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/xform_centralize_horz_beams` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude4/translatey")*0.5` ƒ`ch("../polyextrude5/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `xform_centralize_horz_beams`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/merge26` — `merge`
- inputs: 0 ← `SOLID_TIED_ARCH_NO_CROSS_OUT1`; 1 ← `uvunwrap3`

#### `/create_tied_arch_bridge/SOLID_TIED_ARCH_HORZ_OUT1` — `null`
- inputs: 0 ← `merge26`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/switch3` — `switch`
- inputs: 0 ← `SOLID_TIED_ARCH_NO_CROSS_OUT1`; 1 ← `SOLID_TIED_ARCH_CROSS_OUT1`; 2 ← `SOLID_TIED_ARCH_HORZ_OUT1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/create_tied_arch_bridge/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SOILD_TIED_ARCH_OUT1

#### `/create_tied_arch_bridge/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TIED_ARCH_VERTICAL_CABLE_AND_BEAM_OUT

#### `/create_tied_arch_bridge/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_tied_arch_bridge/switch8` — `switch`
- inputs: 0 ← `switch3`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_tied_arch_bridge/groupdelete3` — `groupdelete`
- inputs: 0 ← `switch8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_tied_arch_bridge/normal2` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_tied_arch_bridge/attribdelete2` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = *

#### `/create_tied_arch_bridge/SOILD_TIED_ARCH_OUT1` — `null`
- inputs: 0 ← `attribdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TRUSSED_TIED_ARCH_OUT1

#### `/create_tied_arch_bridge/switch4` — `switch`
- inputs: 0 ← `object_merge15`; 1 ← `object_merge9`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_tied_arch_bridge/merge16` — `merge`
- inputs: 0 ← `object_merge10`; 1 ← `switch4`

#### `/create_tied_arch_bridge/TIED_ARCH_BRIDGE_OUT1` — `null`
- inputs: 0 ← `merge16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/object_merge16` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SOLID_TIED_ARCH_IN

#### `/create_tied_arch_bridge/xform_arch_y_coords1` — `xform`
- inputs: 0 ← `object_merge16`
- parms [defaults: consensus(n=3618)]: `t` = 0 -10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/left_bottom1` — `delete`
- inputs: 0 ← `xform_arch_y_coords1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/delete23` — `delete`
- inputs: 0 ← `object_merge16`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/merge17` — `merge`
- inputs: 0 ← `left_bottom1`; 1 ← `delete23`

#### `/create_tied_arch_bridge/trussed_arc_left1` — `groupcreate`
- inputs: 0 ← `merge17`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/skin3` — `skin`
- inputs: 0 ← `trussed_arc_left1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/create_tied_arch_bridge/merge19` — `merge`
- inputs: 0 ← `skin3`

#### `/create_tied_arch_bridge/carve2` — `carve`
- inputs: 0 ← `merge19`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../arch_subdivision1/segs")+1` · `allubreakpoints` = "off"

#### `/create_tied_arch_bridge/top_points1` — `grouprange`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/bottom_points` — `grouprange`
- inputs: 0 ← `top_points1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/delete14` — `delete`
- inputs: 0 ← `bottom_points`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../arch_subdivision1/segs")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/VertLine_Left1` — `groupcreate`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `VertLine_Left1`
- parms: `group` = top_points1 · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/attribwrangle15` — `attribwrangle`
- inputs: 0 ← `attribwrangle11`
- parms: `group` = bottom_points · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/delete16` — `delete`
- inputs: 0 ← `attribwrangle15`
- parms [defaults: consensus(n=3347)]: `group` = VertLine_Left1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/Trussed_Arch_Diag_Lines_Left1` — `groupcreate`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/grouprange16` — `grouprange`
- inputs: 0 ← `VertLine_Left1`
- parms [defaults: consensus(n=378)]: `groupname1` = start_prim · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange17` — `grouprange`
- inputs: 0 ← `grouprange16`
- parms [defaults: consensus(n=378)]: `groupname1` = end_prim · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange18` — `grouprange`
- inputs: 0 ← `grouprange17`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_points · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/xform_centralize_verticle_beams` — `xform`
- inputs: 0 ← `grouprange18`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../polyextrude9/dist")-ch("../polyextrude11/dist"))*0.5` 0 ƒ`-ch("../polyextrude10/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_start_prim1` — `xform`
- inputs: 0 ← `xform_centralize_verticle_beams`
- parms [defaults: consensus(n=3618)]: `group` = start_prim · `t` = 0 0 ƒ`-ch("../polyextrude10/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_end_prim1` — `xform`
- inputs: 0 ← `xform_start_prim1`
- parms [defaults: consensus(n=3618)]: `group` = end_prim · `t` = 0 0 ƒ`ch("../polyextrude10/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_top_points` — `xform`
- inputs: 0 ← `xform_end_prim1`
- parms [defaults: consensus(n=3618)]: `group` = top_points1 · `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_bottom_points` — `xform`
- inputs: 0 ← `xform_top_points`
- parms [defaults: consensus(n=3618)]: `group` = bottom_points · `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `xform_bottom_points`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`ch("../polyextrude9/dist")*0.5` · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude10/translatez")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/reverse2` — `reverse`
- inputs: 0 ← `polyextrude11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_tied_arch_bridge/Trussed_Arch_Vert_Lines_Left1` — `groupcreate`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/delete26` — `delete`
- inputs: 0 ← `trussed_arc_left1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete26`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../polyextrude1/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/reverse1` — `reverse`
- inputs: 0 ← `polyextrude7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_tied_arch_bridge/delete27` — `delete`
- inputs: 0 ← `trussed_arc_left1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `delete27`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude1/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/merge30` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `polyextrude8`

#### `/create_tied_arch_bridge/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `merge30`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude2/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/reverse5` — `reverse`
- inputs: 0 ← `polyextrude9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_tied_arch_bridge/merge31` — `merge`
- inputs: 0 ← `reverse5`

#### `/create_tied_arch_bridge/uvunwrap12` — `uvunwrap`
- inputs: 0 ← `merge31`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/TRUSSED_ARCH_BOOL_REF` — `null`
- inputs: 0 ← `uvunwrap12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/object_merge19` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TRUSSED_ARCH_BOOL_REF

#### `/create_tied_arch_bridge/boolean4` — `boolean::2.0`
- inputs: 0 ← `Trussed_Arch_Vert_Lines_Left1`; 1 ← `object_merge19`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_tied_arch_bridge/uvunwrap9` — `uvunwrap`
- inputs: 0 ← `boolean4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/TRUSS_VERT_LINES_OUT` — `null`
- inputs: 0 ← `uvunwrap9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/clean3` — `clean`
- inputs: 0 ← `Trussed_Arch_Diag_Lines_Left1`

#### `/create_tied_arch_bridge/sort2` — `sort`
- inputs: 0 ← `clean3`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "vtxord" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/create_tied_arch_bridge/bottom_diag_points` — `grouprange`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/top_diag_points` — `grouprange`
- inputs: 0 ← `bottom_diag_points`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/create_tied_arch_bridge/xform_centralize_beams` — `xform`
- inputs: 0 ← `top_diag_points`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-(ch("../polyextrude9/dist")-ch("../polyextrude21/dist"))*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_bottom_points2` — `xform`
- inputs: 0 ← `xform_centralize_beams`
- parms [defaults: consensus(n=3618)]: `group` = bottom_diag_points · `t` = 0 -0.59999999999999998 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_top_points4` — `xform`
- inputs: 0 ← `xform_bottom_points2`
- parms [defaults: consensus(n=3618)]: `group` = top_diag_points · `t` = 0 -0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/polyextrude20` — `polyextrude::2.0`
- inputs: 0 ← `xform_top_points4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude8/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude21` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude20`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude20/translatey")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/reverse6` — `reverse`
- inputs: 0 ← `polyextrude21`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_tied_arch_bridge/scale_bool_reference` — `polyextrude::2.0`
- inputs: 0 ← `boolean4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `scale` = 1 3 3 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/boolean6` — `boolean::2.0`
- inputs: 0 ← `reverse6`; 1 ← `scale_bool_reference`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_tied_arch_bridge/uvunwrap10` — `uvunwrap`
- inputs: 0 ← `boolean6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/merge46` — `merge`
- inputs: 0 ← `TRUSS_VERT_LINES_OUT`; 1 ← `uvunwrap10`

#### `/create_tied_arch_bridge/TRUSS_DIAG_AND_VERT_LINES_OUT` — `null`
- inputs: 0 ← `merge46`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/switch5` — `switch`
- inputs: 0 ← `TRUSS_VERT_LINES_OUT`; 1 ← `TRUSS_DIAG_AND_VERT_LINES_OUT`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/create_tied_arch_bridge/merge20` — `merge`
- inputs: 0 ← `TRUSSED_ARCH_BOOL_REF`; 1 ← `switch5`

#### `/create_tied_arch_bridge/mirror5` — `mirror`
- inputs: 0 ← `merge20`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/merge32` — `merge`
- inputs: 0 ← `merge20`; 1 ← `mirror5`

#### `/create_tied_arch_bridge/fuse6` — `fuse::2.0`
- inputs: 0 ← `merge32`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_tied_arch_bridge/delete20` — `delete`
- inputs: 0 ← `trussed_arc_left1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/delete21` — `delete`
- inputs: 0 ← `trussed_arc_left1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/trussed_arc_left_top1` — `groupcreate`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/grouprange7` — `grouprange`
- inputs: 0 ← `trussed_arc_left_top1`
- parms [defaults: consensus(n=378)]: `groupname1` = top_no_cross · `grouptype1` = "points" · `start1` = ƒ`ch("../arch_subdivision1/segs")/8+1` · `end1` = ƒ`(ch("../arch_subdivision1/segs")-((ch("../arch_subdivision1/segs")-ch("start1"))/2)+1)*1.2` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange8` — `grouprange`
- inputs: 0 ← `grouprange7`
- parms [defaults: consensus(n=378)]: `groupname1` = top_no_cross · `grouptype1` = "points" · `mergeop1` = "union" · `start1` = ƒ`ch("../grouprange7/end1")` · `end1` = ƒ`ch("../grouprange7/start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange9` — `grouprange`
- inputs: 0 ← `grouprange8`
- parms [defaults: consensus(n=378)]: `groupname1` = trussed_arc_left_top1 · `group1` = top_no_cross · `grouptype1` = "points" · `mergeop1` = "subtract" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/trussed_arc_left_bottom1` — `groupcreate`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/grouprange10` — `grouprange`
- inputs: 0 ← `trussed_arc_left_bottom1`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_no_cross · `grouptype1` = "points" · `start1` = ƒ`ch("../left_points_for_horz1/start1")` · `end1` = ƒ`ch("../arch_subdivision1/segs")-((ch("../arch_subdivision1/segs")-ch("start1"))/2)` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange11` — `grouprange`
- inputs: 0 ← `grouprange10`
- parms [defaults: consensus(n=378)]: `groupname1` = bottom_no_cross · `grouptype1` = "points" · `mergeop1` = "union" · `start1` = ƒ`ch("../grouprange10/end1")` · `end1` = ƒ`ch("../grouprange10/start1")` · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange12` — `grouprange`
- inputs: 0 ← `grouprange11`
- parms [defaults: consensus(n=378)]: `groupname1` = trussed_arc_left_bottom1 · `group1` = bottom_no_cross · `grouptype1` = "points" · `mergeop1` = "subtract" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/BottomFreqControl1` — `grouprange`
- inputs: 0 ← `grouprange12`
- parms [defaults: consensus(n=378)]: `groupname1` = HorzLine_bottom_frequency · `group1` = trussed_arc_left_bottom1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/mirror6` — `mirror`
- inputs: 0 ← `BottomFreqControl1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/groupdelete4` — `groupdelete`
- inputs: 0 ← `mirror6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_tied_arch_bridge/merge40` — `merge`
- inputs: 0 ← `BottomFreqControl1`; 1 ← `groupdelete4`

#### `/create_tied_arch_bridge/bottom_arch` — `groupcreate`
- inputs: 0 ← `merge40`
- parms [defaults: consensus(n=2338)]: `groupname` = bottom_arch · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `bottom_arch`
- parms: `group` = HorzLine_bottom_frequency · `snippet` = "addprim(0, "polyline", @ptnum, @ptnum+`chs("../arch_subdivision1/segs")`+1);" · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/delete28` — `delete`
- inputs: 0 ← `attribwrangle8`
- parms [defaults: consensus(n=3347)]: `group` = bottom_arch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/grouprange19` — `grouprange`
- inputs: 0 ← `delete28`
- parms [defaults: consensus(n=378)]: `groupname1` = start_prim · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange20` — `grouprange`
- inputs: 0 ← `grouprange19`
- parms [defaults: consensus(n=378)]: `groupname1` = end_prim · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/xform_start_prim2` — `xform`
- inputs: 0 ← `grouprange20`
- parms [defaults: consensus(n=3618)]: `group` = start_prim · `t` = 0 ƒ`-ch("../polyextrude12/translatey")*0.15` ƒ`-ch("../polyextrude13/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_end_prim3` — `xform`
- inputs: 0 ← `xform_start_prim2`
- parms [defaults: consensus(n=3618)]: `group` = end_prim · `t` = 0 ƒ`-ch("../polyextrude12/translatey")*0.15` ƒ`ch("../polyextrude13/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_prim3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude7/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude12/translatey")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/reverse3` — `reverse`
- inputs: 0 ← `polyextrude13`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_tied_arch_bridge/xform_centralize_bottom_horz_beams` — `xform`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../polyextrude7/translatey")-ch("../polyextrude12/translatey"))*0.5` ƒ`-ch("../polyextrude13/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/knife3` — `knife`
- inputs: 0 ← `xform_centralize_bottom_horz_beams`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../BR_SUP_IN_01", D_XMIN)` 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../BR_SUP_IN_02", D_XMAX)` 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/uvunwrap7` — `uvunwrap`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/TopFreqControl1` — `grouprange`
- inputs: 0 ← `grouprange9`
- parms [defaults: consensus(n=378)]: `groupname1` = HorzLine_top_frequency · `group1` = trussed_arc_left_top1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = ƒ`ch("../BottomFreqControl1/selecttotal1")`

#### `/create_tied_arch_bridge/mirror7` — `mirror`
- inputs: 0 ← `TopFreqControl1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_tied_arch_bridge/groupdelete5` — `groupdelete`
- inputs: 0 ← `mirror7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_tied_arch_bridge/merge41` — `merge`
- inputs: 0 ← `TopFreqControl1`; 1 ← `groupdelete5`

#### `/create_tied_arch_bridge/group2` — `groupcreate`
- inputs: 0 ← `merge41`
- parms [defaults: consensus(n=2338)]: `groupname` = top_arch · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/attribwrangle14` — `attribwrangle`
- inputs: 0 ← `group2`
- parms: `group` = HorzLine_top_frequency · `snippet` = "addprim(0, "polyline", @ptnum, @ptnum+`chs("../arch_subdivision1/segs")`+1);" · `bindings` = 0 · `groupbindings` = 0

#### `/create_tied_arch_bridge/delete29` — `delete`
- inputs: 0 ← `attribwrangle14`
- parms [defaults: consensus(n=3347)]: `group` = top_arch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_tied_arch_bridge/grouprange21` — `grouprange`
- inputs: 0 ← `delete29`
- parms [defaults: consensus(n=378)]: `groupname1` = start_prim · `grouptype1` = "prims" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/grouprange22` — `grouprange`
- inputs: 0 ← `grouprange21`
- parms [defaults: consensus(n=378)]: `groupname1` = end_prim · `grouptype1` = "prims" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_tied_arch_bridge/xform_start_prim5` — `xform`
- inputs: 0 ← `grouprange22`
- parms [defaults: consensus(n=3618)]: `group` = start_prim · `t` = 0 ƒ`-ch("../polyextrude12/translatey")*0.15` ƒ`-ch("../polyextrude13/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/xform_end_prim2` — `xform`
- inputs: 0 ← `xform_start_prim5`
- parms [defaults: consensus(n=3618)]: `group` = end_prim · `t` = 0 ƒ`-ch("../polyextrude12/translatey")*0.15` ƒ`ch("../polyextrude13/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `xform_end_prim2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../polyextrude8/translatey")*0.5` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude14/translatey")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_tied_arch_bridge/xform_centralize_bottom_horz_beams1` — `xform`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../polyextrude7/translatey")-ch("../polyextrude12/translatey"))*0.5` ƒ`-ch("../polyextrude13/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_tied_arch_bridge/knife5` — `knife`
- inputs: 0 ← `xform_centralize_bottom_horz_beams1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../BR_SUP_IN_01", D_XMIN)` 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../BR_SUP_IN_02", D_XMAX)` 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_tied_arch_bridge/merge43` — `merge`
- inputs: 0 ← `uvunwrap7`; 1 ← `uvunwrap8`

#### `/create_tied_arch_bridge/trussed_tied_arch_horz_lines1` — `groupcreate`
- inputs: 0 ← `merge43`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_tied_arch_bridge/switch7` — `switch`
- inputs: 0 ← `fuse6`; 1 ← `uvlayout5`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_tied_arch_bridge/groupdelete8` — `groupdelete`
- inputs: 0 ← `switch7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_tied_arch_bridge/normal5` — `normal`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_tied_arch_bridge/attribdelete5` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `dtldel` = *

#### `/create_tied_arch_bridge/TRUSSED_ARCH_OUT` — `null`
- inputs: 0 ← `attribdelete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `trussed_tied_arch_horz_lines1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_tied_arch_bridge/switch6` — `switch`
- inputs: 0 ← `trussed_tied_arch_horz_lines1`; 1 ← `uvlayout4`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_tied_arch_bridge/groupdelete7` — `groupdelete`
- inputs: 0 ← `switch6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_tied_arch_bridge/normal4` — `normal`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_tied_arch_bridge/attribdelete4` — `attribdelete`
- inputs: 0 ← `normal4`
- parms: `dtldel` = *

#### `/create_tied_arch_bridge/TRUSSED_TIED_ARCH_HORZ_LINES_OUT` — `null`
- inputs: 0 ← `attribdelete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TRUSSED_ARCH_OUT

#### `/create_tied_arch_bridge/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TRUSSED_TIED_ARCH_HORZ_LINES_OUT

#### `/create_tied_arch_bridge/merge24` — `merge`
- inputs: 0 ← `object_merge12`; 1 ← `object_merge13`

#### `/create_tied_arch_bridge/fuse8` — `fuse::2.0`
- inputs: 0 ← `merge24`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_tied_arch_bridge/TRUSSED_TIED_ARCH_OUT1` — `null`
- inputs: 0 ← `fuse8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/object_merge21` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SOLID_TIED_ARCH_NO_CROSS_OUT1

#### `/create_tied_arch_bridge/knife1` — `knife`
- inputs: 0 ← `object_merge21`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/knife2` — `knife`
- inputs: 0 ← `object_merge21`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/create_tied_arch_bridge/BR_SUP_IN_01` — `null`
- inputs: 0 ← `knife1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/BR_SUP_IN_02` — `null`
- inputs: 0 ← `knife2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_tied_arch_bridge/color1` — `color`
- inputs: 0 ← `TIED_ARCH_BRIDGE_OUT1`
- parms: `class` = 1 · `color` = ƒ`ch("../../BR_StructureColorr")` ƒ`ch("../../BR_StructureColorg")` ƒ`ch("../../BR_StructureColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_tied_arch_bridge/BR_SupportsMetal` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_tied_arch_bridge/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `BR_SupportsMetal`
- parms [defaults: consensus(n=1005)]: `group` = BR_SupportsMetal · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalOld_001.MetalOld_001'

#### `/create_tied_arch_bridge/switch1` — `switch`
- inputs: 0 ← `BR_SupportsMetal`; 1 ← `unreal_material2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_tied_arch_bridge/output1` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 1

### Network `/CreateBridgeRoad` (35 nodes, context Sop)

- dots: __dot1 ← ROAD_IN 0 1

#### `/CreateBridgeRoad/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ROAD_IN

#### `/CreateBridgeRoad/knife1` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../ROAD_IN", D_XMAX)-ch("../../BR_RoadSideCurbSize")` 0 0 · `dir` = 1 0 0

#### `/CreateBridgeRoad/ROAD_IN` — `null`
- inputs: 0 ← `object_merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBridgeRoad/knife2` — `knife`
- inputs: 0 ← `ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../ROAD_IN", D_XMAX)-ch("../../BR_RoadSideCurbSize")` 0 0 · `dir` = 1 0 0

#### `/CreateBridgeRoad/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../ROAD_IN", D_XMIN)+ch("../../BR_RoadSideCurbSize")` 0 0 · `dir` = 1 0 0

#### `/CreateBridgeRoad/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../ROAD_IN", D_XMIN)+ch("../../BR_RoadSideCurbSize")` 0 0 · `dir` = 1 0 0

#### `/CreateBridgeRoad/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateBridgeRoad/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBridgeRoad/color1` — `color`
- inputs: 0 ← `uvunwrap4`
- parms: `class` = 3 · `color` = ƒ`ch("../../BR_SidewalkColorr")` ƒ`ch("../../BR_SidewalkColorg")` ƒ`ch("../../BR_SidewalkColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBridgeRoad/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateBridgeRoad/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBridgeRoad/color2` — `color`
- inputs: 0 ← `uvunwrap3`
- parms: `class` = 3 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBridgeRoad/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/dist")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoadTop · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = RoadBack · `outputsidegrp` = "on" · `sidegrp` = RoadSide

#### `/CreateBridgeRoad/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = RoadSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBridgeRoad/connectivity1` — `connectivity`
- inputs: 0 ← `delete1`

#### `/CreateBridgeRoad/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateBridgeRoad/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/CreateBridgeRoad/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1

#### `/CreateBridgeRoad/foreach_end1` — `block_end`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateBridgeRoad/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `primdel` = class

#### `/CreateBridgeRoad/delete2` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = RoadSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBridgeRoad/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBridgeRoad/merge2` — `merge`
- inputs: 0 ← `attribdelete2`; 1 ← `uvunwrap2`

#### `/CreateBridgeRoad/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBridgeRoad/color3` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../../BR_RoadColorr")` ƒ`ch("../../BR_RoadColorg")` ƒ`ch("../../BR_RoadColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBridgeRoad/group1` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = BR_Sidewalk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBridgeRoad/BR_Road` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBridgeRoad/group2` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = BR_Sidewalk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBridgeRoad/merge1` — `merge`
- inputs: 0 ← `group1`; 1 ← `BR_Road`; 2 ← `group2`

#### `/CreateBridgeRoad/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/CreateBridgeRoad/normal2` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBridgeRoad/unreal_material` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = BR_Road · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/Road/M_Freeway_Asphalt.M_Freeway_Asphalt'

#### `/CreateBridgeRoad/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = BR_Sidewalk · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Concretes/ConcreteTriplanar_01.ConcreteTriplanar_01'

#### `/CreateBridgeRoad/switch1` — `switch`
- inputs: 0 ← `normal2`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BR_MaterialStyle")`

#### `/CreateBridgeRoad/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/CreateStraightTruss/attribwrangle2` · `snippet` (attribwrangle)
```c
addprim(geoself(), "polyline", @ptnum, @ptnum + 3);
```

### `/CreateArched/subnet3/attribwrangle22` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum +`chs("../carve1/divsu")`);
```

### `/CreateArched/subnet3/attribwrangle26` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum + 3 + `chs("../carve1/divsu")`);
addprim(0, "polyline", @ptnum, @ptnum - 3 + `chs("../carve1/divsu")`);
```

### `/CreateArched/subnet1/attribwrangle4` · `snippet` (attribwrangle)
```c
addprim(geoself(), "polyline", @ptnum, @ptnum +3);
```

### `/CreateArched/subnet2/CreateSideSupports/attribwrangle5` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum-3);
```

### `/CreateArched/subnet2/CreateSideSupports/attribwrangle6` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum-1);
```

### `/CreateArched/subnet2/CreateVerticalSupportLines/mid_point1` · `snippet` (attribwrangle)
```c
int neighcount = neighbourcount(0, @ptnum);
if(neighcount == 2)
{
    i@group_midPoint = 1;
}
```

### `/CreateArched/subnet2/CreateVerticalSupportLines/match_XZ_coords1` · `snippet` (attribwrangle)
```c
vector otherpos = point(1, "P", @ptnum);
@P.x = otherpos.x;
@P.z = otherpos.z;
```

### `/create_stayed_cable_bridge/Left_Front_Cables` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum-(`chs("../resample1/segs")`+1));
```

### `/create_stayed_cable_bridge/Left_Back_Cables` · `snippet` (attribwrangle)
```c
int pointDifferenceBack = (`chs("../line2/points")`-`chs("../support_cable_points/end1")`)-(-`chs("../resample1/segs")`+`chs("../tower_point_location/start1")`+1);
addprim(0, "polyline", @ptnum, @ptnum-pointDifferenceBack);

// Add adjustable value to end of last argument in addprim() to adjust how far the cables start from the tower
```

### `/create_stayed_cable_bridge/Left_Back_Cables1` · `snippet` (attribwrangle)
```c
int pointDifferenceBack = (`chs("../line2/points")`-`chs("../support_cable_points/end1")`)+`chs("../tower_point_location/start1")`-1;
addprim(0, "polyline", @ptnum, @ptnum-pointDifferenceBack);
```

### `/create_stayed_cable_bridge/Left_Front_Cables1` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum-(`chs("../tower_point_location/start1")`*2+1));
```

### `/create_stayed_cable_bridge/Right_Front_Cables` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum-(`chs("../resample1/segs")`+1));
```

### `/create_stayed_cable_bridge/Right_Front_Cables1` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum-(`chs("../tower_point_location/start1")`*2+1));
```

### `/create_stayed_cable_bridge/Right_Back_Cables` · `snippet` (attribwrangle)
```c
int pointDifferenceBack = (`chs("../line2/points")`-`chs("../support_cable_points/end1")`)-(-`chs("../resample1/segs")`+`chs("../tower_point_location/start1")`+1);
addprim(0, "polyline", @ptnum, @ptnum-pointDifferenceBack);
```

### `/create_stayed_cable_bridge/Right_Back_Cables1` · `snippet` (attribwrangle)
```c
int pointDifferenceBack = (`chs("../line2/points")`-`chs("../support_cable_points/end1")`)+`chs("../tower_point_location/start1")`-1;
addprim(0, "polyline", @ptnum, @ptnum-pointDifferenceBack);
```

### `/create_tied_arch_bridge/mid_point3` · `snippet` (attribwrangle)
```c
int neighcount = neighbourcount(0, @ptnum);
if(neighcount == 2)
{
    i@group_midPoint = 1;
}
```

### `/create_tied_arch_bridge/match_XZ_coords3` · `snippet` (attribwrangle)
```c
vector otherpos = point(1, "P", @ptnum);
@P.x = otherpos.x;
@P.z = otherpos.z;
```

### `/create_tied_arch_bridge/attribwrangle26` · `snippet` (attribwrangle)
```c
addprim(0, "polyline", @ptnum, @ptnum+`chs("../arch_subdivision1/segs")`+3);
addprim(0, "polyline", @ptnum, @ptnum-`chs("../arch_subdivision1/segs")`+1);
```

### `/create_tied_arch_bridge/attribwrangle11` · `snippet` (attribwrangle)
```c
if(@ptnum<`chs("../carve2/divsu")`+1){
    addprim(0, "polyline", @ptnum, @ptnum+1);
}
```

### `/create_tied_arch_bridge/attribwrangle15` · `snippet` (attribwrangle)
```c
if(@ptnum>`chs("../carve2/divsu")-1`){
    addprim(0, "polyline", @ptnum, @ptnum+3);
}
```
