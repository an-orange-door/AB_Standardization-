# DomeGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.DomeGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/DomeGenerator_1.0/AB_8_8Sop_1DomeGenerator_8_81.0`
- operator: `AB::DomeGenerator::1.0` label "AB Domes"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 543
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `DomeStyle` "Dome Style" ordinal · default `0` · menu: 0 `0` Venetian, 1 `1` Middle Eastern, 2 `2` Onion, 3 `3` Classical
- `DomeBaseSize` "Dome Base Size" float · default `30` · range `1! 100`
- `sepparm` "Separator" separator · default ``
- `VenetianDomeOptions` "Venetian Dome Options" label · default `Venetian Dome Options` · hidewhen `{ DomeStyle != 0 }`
- `MiddleEastDomeOptions2` "Middle East Dome Options" label · default `Middle East Dome Options` · hidewhen `{ DomeStyle != 1 }`
- `sepparm3` "Spacer" separator · default `` · hidewhen `{ DomeStyle != 1 }`
- `WidthAdjustment1` "Width Adjust" float · default `0` · range `0 4` · hidewhen `{ DomeStyle != 1 }`
- `HeightAdjustment` "Height Adjust" float · default `0` · range `-10 10` · hidewhen `{ DomeStyle != 1 }`
- `sepparm2` "Spacer" separator · default `` · hidewhen `{ DomeStyle != 1 }`
- `AddDomePatterns` "Add Dome Patterns" toggle · default `1` · hidewhen `{ DomeStyle != 1 }`
- `RangeOption` "Range Options" label · default `Range Options` · hidewhen `{ DomeStyle != 1 } { AddDomePatterns !=1 }`
- `selectamount1` "Select" integer · default `2` · range `0! 10` · joinnext · hidewhen `{ DomeStyle != 1 } { AddDomePatterns !=1 }`
- `selecttotal1` "of" integer · default `7` · range `1! 10` · hidewhen `{ DomeStyle != 1 } { AddDomePatterns !=1 }`
- `selectoffset1` "Offset" integer · default `0` · range `0 10` · hidewhen `{ DomeStyle != 1 } { AddDomePatterns !=1 }`
- `ColorOptions` "Color Options" label · default `Color Options` · hidewhen `{ DomeStyle != 1 }`
- `DomeColor` "Dome" color size 3 · default `0.6667 0.6667 0.6667` · range `0 1` · hidewhen `{ DomeStyle != 1 }`
- `TopDetailColor` "Top Detail" color size 3 · default `0.557 0.557 0.13925` · range `0 1` · hidewhen `{ DomeStyle != 1 }`
- `OnionDomeOptions3` "Onion Dome Options" label · default `Onion Dome Options` · hidewhen `{ DomeStyle != 2 }`
- `TwistOn` "Twist On" toggle · default `0` · hidewhen `{ DomeStyle != 2 }`

## Node type census

`xform` 82, `null` 50, `convert` 43, `merge` 41, `object_merge` 33, `subnet` 28, `output` 17, `circle` 17, `delete` 17, `groupcreate` 16, `skin` 15, `attribcreate::2.0` 15, `reverse` 14, `join` 14, `add` 12, `copytopoints::2.0` 11, `grouprange` 11, `switch` 10, `texture` 10, `polyextrude::2.0` 8, `groupdelete` 8, `copyxform` 6, `normal` 5, `carve` 5, `resample` 5, `uvunwrap` 4, `curve` 4, `block_end` 3, `block_begin` 3, `uvlayout::3.0` 3, `sweep::2.0` 3, `polyframe` 3, `attribdelete` 3, `ends` 3, `color` 3, `AB::FancyCurves::2.0` 2, `sphere` 2, `polybevel::3.0` 2, `facet` 1, `primitive` 1, `uvflatten::3.0` 1, `knife` 1, `fuse` 1, `mirror` 1, `uvtransform::2.0` 1, `fuse::2.0` 1, `dissolve::2.0` 1, `edit` 1, `bend` 1

## Nested HDA types used

- `AB::FancyCurves::2.0` ×2

## Networks

### Network `/ (asset root)` (6 nodes, context Sop)


#### `/Renaissance` — `subnet`

#### `/MiddleEastern` — `subnet` [display, render]

#### `/OnionDome` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `Renaissance`; 1 ← `MiddleEastern`; 2 ← `OnionDome`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../DomeStyle")`

#### `/NormalizeTransform` — `subnet`
- inputs: 0 ← `switch1`

#### `/output0` — `output`
- inputs: 0 ← `NormalizeTransform`
- parms: `outputidx` = 0

### Network `/Renaissance` (10 nodes, context Sop)


#### `/Renaissance/AssembleDome` — `subnet`

#### `/Renaissance/output0` — `output`
- inputs: 0 ← `AssembleDome`
- parms: `outputidx` = 0

#### `/Renaissance/CreateVerticalDomeTrim` — `subnet` [display, render]

#### `/Renaissance/VerticalDomeTrimOut` — `null`
- inputs: 0 ← `CreateVerticalDomeTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeWalls` — `subnet`

#### `/Renaissance/DomeWallsOut` — `null`
- inputs: 0 ← `CreateDomeWalls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeTopTrim` — `subnet`

#### `/Renaissance/DomeTopTrimOut` — `null`
- inputs: 0 ← `CreateDomeTopTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeCapDetail` — `subnet`

#### `/Renaissance/DomeCapDetailOut` — `null`
- inputs: 0 ← `CreateDomeCapDetail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/AssembleDome` (9 nodes, context Sop)


#### `/Renaissance/AssembleDome/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DomeWallsOut

#### `/Renaissance/AssembleDome/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `rect_center0` = 0.5 0.69861763715744019 · `rect_size0` = 1 0.60276472568511963

#### `/Renaissance/AssembleDome/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../VerticalDomeTrimOut

#### `/Renaissance/AssembleDome/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DomeTopTrimOut

#### `/Renaissance/AssembleDome/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../DomeCapDetailOut

#### `/Renaissance/AssembleDome/merge7` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/Renaissance/AssembleDome/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Renaissance/AssembleDome/merge6` — `merge`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout1`

#### `/Renaissance/AssembleDome/output0` — `output` [display, render]
- inputs: 0 ← `merge6`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateVerticalDomeTrim` (28 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/DomeLowerIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateDomeWalls/DomeLowerNurbsOut

#### `/Renaissance/CreateVerticalDomeTrim/carve2` — `carve`
- inputs: 0 ← `DomeLowerIn1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/convert5` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/polyframe2` — `polyframe`
- inputs: 0 ← `convert5`

#### `/Renaissance/CreateVerticalDomeTrim/foreach_begin2` — `block_begin`
- inputs: 0 ← `polyframe2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Renaissance/CreateVerticalDomeTrim/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1.3 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/Renaissance/CreateVerticalDomeTrim/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`; 1 ← `circle2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "custom" · `upvectoratstart` = "off" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/Renaissance/CreateVerticalDomeTrim/reverse4` — `reverse`
- inputs: 0 ← `sweep2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateVerticalDomeTrim/foreach_end2` — `block_end`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Renaissance/CreateVerticalDomeTrim/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = tangentu · `dtldel` = varmap

#### `/Renaissance/CreateVerticalDomeTrim/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VerticalTrimLower

#### `/Renaissance/CreateVerticalDomeTrim/DomeUpperIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateDomeWalls/DomeNurbsUpperOut

#### `/Renaissance/CreateVerticalDomeTrim/carve1` — `carve`
- inputs: 0 ← `DomeUpperIn1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 40 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/polyframe1` — `polyframe`
- inputs: 0 ← `convert2`

#### `/Renaissance/CreateVerticalDomeTrim/foreach_begin1` — `block_begin`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2` — `AB::FancyCurves::2.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- parms: `CurveStyle` = "1" · `planeSet` = "0" · `sepparm` =  · `sepparm2` =  · `divs5` = 100 · `scale6` = 2

#### `/Renaissance/CreateVerticalDomeTrim/convert1` — `convert`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/knife1` — `knife` [display, render, bypass]
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 -0.10000000000000001 0 · `dir` = 0 1 0

#### `/Renaissance/CreateVerticalDomeTrim/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin1`; 1 ← `knife1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "custom" · `upvectoratstart` = "off" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/Renaissance/CreateVerticalDomeTrim/reverse5` — `reverse`
- inputs: 0 ← `sweep1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateVerticalDomeTrim/foreach_end1` — `block_end`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Renaissance/CreateVerticalDomeTrim/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = "class tangentu" · `dtldel` = varmap

#### `/Renaissance/CreateVerticalDomeTrim/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VerticalTrimUpper

#### `/Renaissance/CreateVerticalDomeTrim/merge3` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `attribcreate1`

#### `/Renaissance/CreateVerticalDomeTrim/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateVerticalDomeTrim/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Renaissance/CreateVerticalDomeTrim/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2` (25 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox3`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/MoldingIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../DoorTrimOut

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ColumnsOut

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CrownMoldingOut

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CorniceMoldingOut

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BaseMoldingOut

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MidFloorTrimOut

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/switch1` — `switch`
- inputs: 0 ← `MoldingIn`; 1 ← `object_merge5`; 2 ← `object_merge6`; 3 ← `object_merge7`; 4 ← `object_merge8`; 5 ← `object_merge9`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../CurveStyle")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves` — `subnet` [display, render]

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/transform2` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `transform1`; 2 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../planeSet")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/transform3` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/switch3` — `switch`
- inputs: 0 ← `switch2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ctrWorlTog")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/subnet1` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/MidFloorTrimOut` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/DoorTrimOut` — `null`
- inputs: 0 ← `CreateDoorTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/ColumnsOut` — `null`
- inputs: 0 ← `CreateColumnCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CrownMoldingOut` — `null`
- inputs: 0 ← `crown`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CorniceMoldingOut` — `null`
- inputs: 0 ← `cornice`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/BaseMoldingOut` — `null`
- inputs: 0 ← `base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice` (2 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create` — `subnet` [display, render]

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/CORNICE_01_OUT` — `null`
- inputs: 0 ← `cornice_01_create`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create` (24 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "off" · `usept0` = "on" · `pt1` = ƒ`ch("../../../LowerFaceDepth")` 0 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("../../../LowerFaceHeight")` 0 · `pt3` = ƒ`ch("pt2x")+ch("../../../MiddleFaceDepth")` ƒ`ch("pt2y")` 0 · `pt4` = ƒ`ch("pt2x")+ch("../../../MiddleFaceDepth")` ƒ`ch("pt2y")+ch("../../../MiddleFaceHeight")` 0 · `pt5` = ƒ`ch("pt4x")+ch("../../../LargeUnderside")` ƒ`ch("pt4y")` 0 · `pt6` = ƒ`ch("pt5x")` ƒ`ch("pt4y")+ch("../../../LargeUndersideReturn")` 0 · `pt7` = ƒ`ch("pt6x")+ch("../../../LargeUndersideReturn")` ƒ`ch("pt6y")` 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/BevPts1` — `groupcreate`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 3 4 5 6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/adad3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt7x")` ƒ`ch("../add2/pt7y")` 0 · `pt1` = ƒ`ch("pt0x")+ch("../../../MainCurveDepth")` ƒ`ch("pt0y")+ch("../../../MainCurveHeight")` 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/resample1` — `resample`
- inputs: 0 ← `adad3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 3

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/transform11` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`-ch("../../../MainCurveAjust1")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `group` = 2 · `grouptype` = "points" · `t` = ƒ`ch("../../../MainCurveAjust2")0000000000000001` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/convert2` — `convert`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/resample2` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.10000000000000001 · `dosegs` = "off" · `segs` = 10

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 5 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../adad3/pt1x")` ƒ`ch("../adad3/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")+ch("../../../TopEdgeDepth")` ƒ`ch("pt0y")` 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")+ch("../../../TopEdgeHeight")` 0 · `pt3` = 0 ƒ`ch("pt2y")` 0 · `pt4` = 0 0 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/BevPts2` — `groupcreate`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "1 2" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/merge1` — `merge`
- inputs: 0 ← `BevPts1`; 1 ← `resample2`; 2 ← `BevPts2`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/convert3` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/join1` — `join`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/uvtexture1` — `texture`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/fuse1` — `fuse`
- inputs: 0 ← `convert1`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/transform8` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.01 0.01 0.01 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "BevPts1 BevPts2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/BevelPointsFn` — `groupcreate`
- inputs: 0 ← `transform8`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `BevelPointsFn`
- parms [defaults: consensus(n=385)]: `group` = BevelPointsFn · `grouptype` = "points" · `offset` = ƒ`ch("../../../offset")` · `filletshape` = ƒ`ch("../../../filletshape")` · `divisions` = ƒ`ch("../../../divisions")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/switch_AddBevels` — `switch`
- inputs: 0 ← `transform8`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_bev")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/output0` — `output` [display, render]
- inputs: 0 ← `switch_AddBevels`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim` (9 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyleOut_01` — `null`
- inputs: 0 ← `MoldingStyle_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02` — `subnet` [display, render]

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyleOut_02` — `null`
- inputs: 0 ← `MoldingStyle_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MoldingStyleOut_01

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MoldingStyleOut_02

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/switch2` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MoldingStyle")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingOut` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/output0` — `output`
- inputs: 0 ← `MoldingOut`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01` (40 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../scale")` · `order` = 4 · `divs` = ƒ`ch("../../../divs")` · `arc` = "openarc" · `angle` = 0 180.90000000000001

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/circle5` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../scale3")` · `order` = 2 · `divs` = ƒ`ch("../../../divs3")` · `arc` = "openarc" · `angle` = 0 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/CIRC1` — `null`
- inputs: 0 ← `circle5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/copy1` — `copyxform`
- inputs: 0 ← `CIRC1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../ncy")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-bbox("../CIRC1", D_XSIZE)` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/join3` — `join`
- inputs: 0 ← `copy1`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/side_detail` — `groupcreate`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform12` — `xform`
- inputs: 0 ← `side_detail`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../../return_height")` · `pt2` = ƒ`-ch("../../../return_len")` 0 ƒ`ch("pt1z")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../scale2")` · `order` = 4 · `divs` = ƒ`ch("../../../divs2")` · `arc` = "openarc" · `angle` = 0 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform8` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform13` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -38.070389235469364 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/grouprange2` — `grouprange`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform8`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = group1 · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/merge5` — `merge`
- inputs: 0 ← `copytopoints2`; 1 ← `transform13`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/join4` — `join`
- inputs: 0 ← `merge5`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform1` — `xform`
- inputs: 0 ← `join4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/convert4` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/grouprange3` — `grouprange`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=378)]: `groupname1` = endPt2 · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `grouprange3`
- parms [defaults: consensus(n=335)]: `targetgroup` = endPt2 · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform12`; 1 ← `copytopoints3`
- parms [defaults: consensus(n=335)]: `targetgroup` = 2 · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../../center_main_width")` · `pt2` = -0.10000000000000001 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt1z")-.1` · `pt4` = ƒ`ch("pt3x")-.1` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("pt4x")` 0 ƒ`ch("pt4z")-.05` · `pt6` = ƒ`ch("pt5x")-.1` 0 ƒ`ch("pt5z")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform2` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/grouprange4` — `grouprange`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=378)]: `groupname1` = endPt3 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `grouprange4`
- parms [defaults: consensus(n=335)]: `targetgroup` = endPt3 · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/merge1` — `merge`
- inputs: 0 ← `copytopoints3`; 1 ← `convert4`; 2 ← `copytopoints4`; 3 ← `copytopoints1`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/join1` — `join`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/reverse1` — `reverse`
- inputs: 0 ← `join1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/mirror2` — `mirror`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/merge2` — `merge`
- inputs: 0 ← `join1`; 1 ← `mirror2`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/join7` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/ends1` — `ends`
- inputs: 0 ← `join7`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/uvtexture1` — `texture`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` 1 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/convert5` — `convert`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform4` — `xform`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/convert1` — `convert`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/reverse2` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/output0` — `output` [display, render]
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02` (23 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../RaduisSize")` · `order` = 2 · `divs` = ƒ`ch("../../../divs8")` · `arc` = "openarc" · `angle` = 0 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../circle2/radx")*ch("../circle2/scale")` 0 ƒ`ch("../circle2/radx")*ch("../circle2/scale")` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/carve1` — `carve`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/merge1` — `merge`
- inputs: 0 ← `circle2`; 1 ← `carve1`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform13` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = ƒ`ch("../CONTROL/FirstReturnSize")` 0 0 · `pt2` = ƒ`ch("pt1x")` 0 ƒ`ch("../CONTROL/SecondReturnSize")` · `pt3` = ƒ`ch("pt2x")*2` 0 ƒ`ch("pt2z")*2` · `pt4` = ƒ`ch("pt3x")` 0 ƒ`ch("pt3z")+.02` · `pt5` = ƒ`ch("pt4x")+.02` 0 ƒ`ch("pt4z")` · `pt6` = ƒ`ch("pt5x")` 0 ƒ`ch("pt5z")+(ch("../CONTROL/DoorReturnSizr")*0.5)`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/convert4` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/merge5` — `merge`
- inputs: 0 ← `transform13`; 1 ← `convert4`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform14` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/join2` — `join`
- inputs: 0 ← `transform14`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform15` — `xform`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 180 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/merge6` — `merge`
- inputs: 0 ← `transform15`; 1 ← `join2`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/join3` — `join`
- inputs: 0 ← `merge6`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/ends1` — `ends`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/convert6` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.001 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/group4` — `groupcreate`
- inputs: 0 ← `convert6`; 1 ← `sphere1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/delete5` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform16` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/reverse4` — `reverse`
- inputs: 0 ← `transform16`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/convert7` — `convert`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/output0` — `output` [display, render]
- inputs: 0 ← `convert7`
- parms: `outputidx` = 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `DoorReturnSizr` = ƒ`ch("../../../DoorReturnSizr")` · `FirstReturnSize` = ƒ`ch("../../../FirstReturnSize")` · `SecondReturnSize` = ƒ`ch("../../../SecondReturnSize")`
- spare parms: `copyinput`, `cacheinput`, `DoorReturnSizr`, `FirstReturnSize`, `SecondReturnSize`

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves` (8 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/CURVE_01` — `null`
- inputs: 0 ← `col_curve_create1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/CURVE_02` — `null`
- inputs: 0 ← `col_curve_create2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/CURVE_03` — `null`
- inputs: 0 ← `col_curve_create3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/switch3` — `switch`
- inputs: 0 ← `CURVE_01`; 1 ← `CURVE_02`; 2 ← `CURVE_03`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../colStyle")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/OUT` — `null` [display, render]
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1` (20 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete3` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = piece0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete4` — `delete`
- inputs: 0 ← `subnet5`
- parms [defaults: consensus(n=3347)]: `group` = piece13 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete5` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = piece1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete6` — `delete`
- inputs: 0 ← `subnet5`
- parms [defaults: consensus(n=3347)]: `group` = piece10 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete7` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = piece2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete8` — `delete`
- inputs: 0 ← `subnet5`
- parms [defaults: consensus(n=3347)]: `group` = piece11 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete9` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = piece3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/delete10` — `delete`
- inputs: 0 ← `subnet5`
- parms [defaults: consensus(n=3347)]: `group` = piece12 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/merge3` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`; 4 ← `delete7`; 5 ← `delete8`; 6 ← `delete9`; 7 ← `delete10`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/merge4` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `subnet5`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/transform1` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` ƒ`1/$SIZEZ` · `scale` = ƒ`ch("../../../scale6")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/OUT` — `null` [display, render]
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3` — `subnet`
- inputs: 0 ← `merge3`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4` — `subnet`
- inputs: 0 ← `merge3`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/merge1` — `merge`
- inputs: 0 ← `subnet3`; 1 ← `subnet4`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `tol3d` = ƒ`ch("../../../tol3d")` · `deldegenpoints` = "on"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/join2` — `join`
- inputs: 0 ← `fuse2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0 · `knotmult` = "on" · `proximity` = "off" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "on"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2` (7 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.115 · `order` = 4 · `divs` = 270 · `arc` = "openarc" · `angle` = 0 359

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group2` — `groupcreate`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.13700000000000001 0.13700000000000001 0.13700000000000001 · `t` = 0.125 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group3` — `groupcreate`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.13700000000000001 0.13700000000000001 0.13700000000000001 · `t` = -0.125 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group4` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.13700000000000001 0.13700000000000001 0.13700000000000001 · `t` = 0 0 -0.125 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group5` — `groupcreate`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.13700000000000001 0.13700000000000001 0.13700000000000001 · `t` = 0 0 0.125 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/delete2` — `delete`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=3347)]: `group` = "group2 group3 group4 group5" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/dissolve1` — `dissolve::2.0` [display, render]
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=160)]: `group` = "p17-18 p35-36 p53-54"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5` (5 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.070000000000000007 · `order` = 4 · `divs` = 50 · `arc` = "openarc" · `angle` = 0 360

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.125 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/copy2` — `copyxform`
- inputs: 0 ← `transform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/group1` — `groupcreate`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.22005073726177216 0.20000000000000001 0.22168357670307159 · `t` = 3.3352524042129517e-05 0 0.0025475211441516876 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/delete1` — `delete` [display, render]
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3` (6 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3/delete11` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "piece0 piece1 piece2 piece3" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3/col_curve_outside` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3/resample2` — `resample`
- inputs: 0 ← `col_curve_outside`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.023 · `dosegs` = "off" · `segs` = 10

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3/convert1` — `convert`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet3/OUT` — `null` [display, render]
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4` (6 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4/delete12` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "piece0 piece1 piece2 piece3" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4/col_curve_inside` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4/resample1` — `resample`
- inputs: 0 ← `col_curve_inside`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.01 · `dosegs` = "off" · `segs` = 10

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4/convert2` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet4/OUT` — `null` [display, render]
- inputs: 0 ← `convert2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2` (30 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = ƒ`ch("../../../divs6")` · `arc` = "openarc" · `angle` = 0 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 1 0 0 · `pt2` = 1 -1 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/convert1` — `convert`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/grouprange1` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/grouprange2` — `grouprange`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = start · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = end · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `grouprange2`; 2 ← `copytopoints2`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/convert2` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/join1` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform2` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/MAIN_CURVE_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform3` — `xform`
- inputs: 0 ← `MAIN_CURVE_OUT`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MAIN_CURVE_OUT", D_YSIZE)/2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/copy1` — `copyxform`
- inputs: 0 ← `transform3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/join3` — `join`
- inputs: 0 ← `copy1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/convert3` — `convert`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/main_col_curve` — `groupcreate`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.24 1.24 · `t` = 0 0.28999999999999998 0 · `r` = 0 0 20 · `scale` = 0.40000000000000002 · `order` = 2 · `divs` = ƒ`ch("../../../divs7")` · `arc` = "openarc" · `angle` = 0 130

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/copy2` — `copyxform`
- inputs: 0 ← `circle2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/join2` — `join`
- inputs: 0 ← `copy2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 0 · `bias` = 1 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "on" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform6` — `xform`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 4.6799999999999997

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/base1` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/convert4` — `convert`
- inputs: 0 ← `base1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.24 1.24 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 3.8199999999999998 · `order` = 2 · `divs` = 8 · `arc` = "closed" · `angle` = 0 360

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform5` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 22 · `s` = 1 1 1 · `scale` = 0.92500000000000004

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/base2` — `groupcreate`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/convert5` — `convert`
- inputs: 0 ← `base2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/merge2` — `merge`
- inputs: 0 ← `main_col_curve`; 1 ← `convert4`; 2 ← `convert5`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform4` — `xform` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` ƒ`1/$SIZEZ` · `scale` = ƒ`ch("../../../scale5")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3` (15 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 1 0 0 · `pt2` = 1 -1 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/convert1` — `convert`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/grouprange1` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/grouprange2` — `grouprange`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = start · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = end · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `grouprange2`; 2 ← `copytopoints2`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/convert2` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/join1` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/transform2` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/MAIN_CURVE_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/transform3` — `xform`
- inputs: 0 ← `MAIN_CURVE_OUT`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MAIN_CURVE_OUT", D_YSIZE)/2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/copy1` — `copyxform` [display, render]
- inputs: 0 ← `transform3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base` (6 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/OUT_01` — `null`
- inputs: 0 ← `base_molding_create_1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/OUT_02` — `null`
- inputs: 0 ← `base_molding_create_2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/switch4` — `switch`
- inputs: 0 ← `OUT_01`; 1 ← `OUT_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../baseStyle2")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/output0` — `output` [display, render]
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1` (34 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 0 0.20000000000000001 · `pt1` = 0 0.5 ƒ`ch("pt0z")` · `pt2` = 0 ƒ`ch("pt1y")+ (ch("pt0z")*.5)` ƒ`ch("pt0z")*.5` · `pt3` = 0 ƒ`ch("pt2y")+.25` ƒ`ch("pt2z")` · `pt4` = 0 ƒ`ch("pt3y")` ƒ`ch("pt3z")+.05` · `pt5` = 0 ƒ`ch("pt4y")+.05` ƒ`ch("pt4z")`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "yz" · `t` = 0 0 0 · `r` = 90 0 0 · `scale` = ƒ`ch("../../../scale4")` · `order` = 4 · `divs` = ƒ`ch("../../../arc_div")` · `arc` = "openarc" · `angle` = 0 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LOWER_BASE_OUT

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 5 · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ARC_OUT2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/convert6` — `convert`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/grouprange1` — `grouprange`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0.050000000000000003 0 · `pt2` = 0.050000000000000003 ƒ`ch("pt1y")` -0.14999999999999999

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform2` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `grouprange1`
- parms [defaults: consensus(n=335)]: `targetgroup` = group1 · `idattrib` = variant

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/grouprange2` — `grouprange`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/delete1` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform3` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `transform3`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/add3` — `add`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LOWER_BASE_OUT

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ARC_OUT2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/convert2` — `convert`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/convert3` — `convert`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/convert4` — `convert`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/merge3` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`; 2 ← `convert3`; 3 ← `convert4`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/join1` — `join`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform4` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/ends1` — `ends`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/LOWER_BASE_OUT` — `null`
- inputs: 0 ← `add1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/ARC_OUT1` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/copy1` — `copyxform`
- inputs: 0 ← `ARC_OUT1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../ncy2")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../ARC_OUT1", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/convert5` — `convert`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/join2` — `join`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/ARC_OUT2` — `null`
- inputs: 0 ← `join2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform5` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/reverse1` — `reverse` [display, render]
- inputs: 0 ← `transform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2` (4 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 0,1,0 0.1,1,0 0.1,0.6,0 0.2,0.5,0 0.2,0.2,0 0.3,0.2,0 0.3,0,0 " · `close` = "on"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/bevPt1` — `groupcreate`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bevPt1`
- parms [defaults: consensus(n=385)]: `group` = bevPt1 · `grouptype` = "points" · `offset` = 0.050000000000000003 · `filletshape` = "round" · `divisions` = 6

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/transform1` — `xform` [display, render]
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown` (2 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01` — `subnet`

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/CROWN_01` — `null` [display, render]
- inputs: 0 ← `crown_create_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01` (6 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 0,0.075,0 0.4,0.35,0 0.5,0.35,0 0.5,0.3,0 0.45,0.3,0 0.45,0.25,0 0.425,0.25,0 " · `close` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.425,0.25,0 0.35,0.225,0 0.25,0.15,0 0.251357,0.104072,0 " · `close` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0.25,0.1,0 0.225,0.1,0 0.225,0.075,0 0.175,0.075,0 0.175,0.025,0 0.075,0.025,0 0.075,0,0 0,0,0 " · `close` = "off"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/edit1` — `edit`
- inputs: 0 ← `curve2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 3 · `grouptype` = "points" · `t` = -0.0013569891452789307 -0.0040719956159591675 0 · `s` = 1 1 1 · `p` = 0.25135698914527893 0.10407199710607529 0 · `leadislandhint` = 3 · `distmetric` = "surface"

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 6

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/merge1` — `merge` [display, render]
- inputs: 0 ← `curve1`; 1 ← `resample1`; 2 ← `curve3`

### Network `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/subnet1` (2 nodes, context Sop)


#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/subnet1/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../TrimHeight")` 0 · `pt2` = ƒ`ch("../../TrimDepth")` ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt2y")-ch("../../TrimEdge")` 0 · `pt4` = ƒ`ch("pt2x")-ch("../../TrimEdge")` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("pt4x")` ƒ`ch("../../TrimEdge")` 0 · `pt6` = ƒ`ch("pt2x")` ƒ`ch("pt5y")` 0 · `pt7` = ƒ`ch("pt6x")` 0 0

#### `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `add1`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateDomeWalls` (42 nodes, context Sop)

- dots: __dot1 ← transform2 0 1

#### `/Renaissance/CreateDomeWalls/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../DomeBaseSize")*0.5` · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Renaissance/CreateDomeWalls/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 4 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateDomeWalls/merge1` — `merge`
- inputs: 0 ← `circle1`; 1 ← `transform2`

#### `/Renaissance/CreateDomeWalls/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 4 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Renaissance/CreateDomeWalls/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 6 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Renaissance/CreateDomeWalls/transform6` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.20000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Renaissance/CreateDomeWalls/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `transform3`; 2 ← `transform4`; 3 ← `transform6`

#### `/Renaissance/CreateDomeWalls/skin1` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Renaissance/CreateDomeWalls/skin2` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Renaissance/CreateDomeWalls/DomeNurbsUpperOut` — `null`
- inputs: 0 ← `skin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeWalls/reverse2` — `reverse`
- inputs: 0 ← `DomeNurbsUpperOut`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateDomeWalls/convert3` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 44 · `orderu` = 4

#### `/Renaissance/CreateDomeWalls/DomeLowerNurbsOut` — `null`
- inputs: 0 ← `skin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeWalls/reverse3` — `reverse`
- inputs: 0 ← `DomeLowerNurbsOut`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateDomeWalls/convert4` — `convert`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateDomeWalls/DomeLowerIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeLowerOut

#### `/Renaissance/CreateDomeWalls/DomeUpperIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeUpperOut

#### `/Renaissance/CreateDomeWalls/DomeLowerTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeLowerTrimOut

#### `/Renaissance/CreateDomeWalls/merge6` — `merge`
- inputs: 0 ← `DomeLowerIn`; 1 ← `DomeUpperIn`; 2 ← `DomeLowerTrimIn`

#### `/Renaissance/CreateDomeWalls/normal1` — `normal`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Renaissance/CreateDomeWalls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Renaissance/CreateDomeWalls/output0` — `output` [display, render]
- inputs: 0 ← `uvlayout1`
- parms: `outputidx` = 0

#### `/Renaissance/CreateDomeWalls/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeLowerOut

#### `/Renaissance/CreateDomeWalls/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Renaissance/CreateDomeWalls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeWallLower

#### `/Renaissance/CreateDomeWalls/DomeLowerOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeWalls/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Renaissance/CreateDomeWalls/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeWallUpper

#### `/Renaissance/CreateDomeWalls/DomeUpperOut` — `null`
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Renaissance/CreateDomeWalls/facet1` — `facet`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/Renaissance/CreateDomeWalls/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 0.69999999999999996 0.69999999999999996 ƒ`ch("sx")0000000000000002` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/Renaissance/CreateDomeWalls/foreach_begin1` — `block_begin`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Renaissance/CreateDomeWalls/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.59999999999999998 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeWalls/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeWalls/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.20000000000000001 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeWalls/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeWalls/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeWalls/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Renaissance/CreateDomeWalls/foreach_end1` — `block_end`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Renaissance/CreateDomeWalls/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeWallLowerTrim

#### `/Renaissance/CreateDomeWalls/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateDomeWalls/DomeLowerTrimOut` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Renaissance/CreateDomeTopTrim` (13 nodes, context Sop)


#### `/Renaissance/CreateDomeTopTrim/DomeUpperIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateDomeWalls/DomeNurbsUpperOut

#### `/Renaissance/CreateDomeTopTrim/carve3` — `carve`
- inputs: 0 ← `DomeUpperIn2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 1 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Renaissance/CreateDomeTopTrim/convert6` — `convert`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Renaissance/CreateDomeTopTrim/polyframe3` — `polyframe`
- inputs: 0 ← `convert6`

#### `/Renaissance/CreateDomeTopTrim/FancyCurves1` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `CurveStyle` = "3" · `planeSet` = "2" · `sepparm` =  · `sepparm2` =  · `LowerFaceDepth` = 1.8999999999999999

#### `/Renaissance/CreateDomeTopTrim/transform1` — `xform`
- inputs: 0 ← `FancyCurves1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateDomeTopTrim/sweep3` — `sweep::2.0`
- inputs: 0 ← `polyframe3`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `lengthweighteduvs` = "off" · `attributes_folder` = 0

#### `/Renaissance/CreateDomeTopTrim/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Renaissance/CreateDomeTopTrim/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateDomeTopTrim/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "uv tangentu"

#### `/Renaissance/CreateDomeTopTrim/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopTrim

#### `/Renaissance/CreateDomeTopTrim/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Renaissance/CreateDomeTopTrim/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Renaissance/CreateDomeCapDetail` (11 nodes, context Sop)


#### `/Renaissance/CreateDomeCapDetail/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = ƒ`bbox("../../DomeTopTrimOut", D_XSIZE)*.35` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 45 · `arc` = "closed" · `angle` = 0 360

#### `/Renaissance/CreateDomeCapDetail/transform7` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../DomeTopTrimOut", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Renaissance/CreateDomeCapDetail/reverse1` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Renaissance/CreateDomeCapDetail/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeCapDetail/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 4 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeCapDetail/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Renaissance/CreateDomeCapDetail/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeCapDetail

#### `/Renaissance/CreateDomeCapDetail/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Renaissance/CreateDomeCapDetail/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Renaissance/CreateDomeCapDetail/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Renaissance/CreateDomeCapDetail/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/MiddleEastern` (98 nodes, context Sop)


#### `/MiddleEastern/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../DomeBaseSize")*0.5` · `order` = 4 · `divs` = 66 · `arc` = "closed" · `angle` = 0 360

#### `/MiddleEastern/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/MiddleEastern/CurveBaseOut` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/transform2` — `xform`
- inputs: 0 ← `CurveBaseOut`
- parms [defaults: consensus(n=3618)]: `t` = 0 10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1.6+ch("../../WidthAdjustment1")`

#### `/MiddleEastern/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`10+ch("../../HeightAdjustment")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform5` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.089999999999999997 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge1` — `merge`
- inputs: 0 ← `CurveBaseOut`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform5`

#### `/MiddleEastern/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/DomeIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeOut

#### `/MiddleEastern/TopDetailBaseIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailBaseOut

#### `/MiddleEastern/TopDetailOrbIn_01` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailOrb_01

#### `/MiddleEastern/TopDetailOrbIn_02` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailBand_01

#### `/MiddleEastern/TopDetailOrb_02_In` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailOrb_02

#### `/MiddleEastern/TopDetailBand_02_In1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailBand_02

#### `/MiddleEastern/TopDetailOrb_03_In` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailOrb_03

#### `/MiddleEastern/TopDetailBand_03_In` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopDetailBand_03

#### `/MiddleEastern/merge4` — `merge`
- inputs: 0 ← `DomeIn1`; 1 ← `TopDetailBaseIn`; 2 ← `TopDetailOrbIn_01`; 3 ← `TopDetailOrbIn_02`; 4 ← `TopDetailOrb_02_In`; 5 ← `TopDetailBand_02_In1`; 6 ← `TopDetailOrb_03_In`; 7 ← `TopDetailBand_03_In`

#### `/MiddleEastern/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `group` = @name=Dome · `class` = 3 · `color` = ƒ`ch("../../DomeColorr")` ƒ`ch("../../DomeColorg")` ƒ`ch("../../DomeColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/MiddleEastern/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=DomeTopDetail · `class` = 3 · `color` = ƒ`ch("../../TopDetailColorr")` ƒ`ch("../../TopDetailColorg")` ƒ`ch("../../TopDetailColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/MiddleEastern/delete2` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = @name=Dome · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MiddleEastern/delete1` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = @name=Dome · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MiddleEastern/grouprange1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../../selectamount1")` · `selecttotal1` = ƒ`ch("../../selecttotal1")` · `selectoffset1` = ƒ`ch("../../selectoffset1")`

#### `/MiddleEastern/color3` — `color`
- inputs: 0 ← `grouprange1`
- parms: `group` = grouprange1 · `class` = 3 · `color` = 0 0.5 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/MiddleEastern/groupdelete1` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/MiddleEastern/switch_AddDomePatterns` — `switch`
- inputs: 0 ← `delete1`; 1 ← `groupdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddDomePatterns")`

#### `/MiddleEastern/merge12` — `merge`
- inputs: 0 ← `delete2`; 1 ← `switch_AddDomePatterns`

#### `/MiddleEastern/normal1` — `normal`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/MiddleEastern/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/MiddleEastern/transform1` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.202880859375 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform7` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.7526092529296875 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.34000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.7526092529296875 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge2` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform1`

#### `/MiddleEastern/merge3` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform7`; 2 ← `transform8`

#### `/MiddleEastern/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/MiddleEastern/skin3` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/merge5` — `merge`
- inputs: 0 ← `skin2`; 1 ← `skin3`

#### `/MiddleEastern/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.0777473449707031 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.21 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.3378944396972656 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge6` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform10`; 2 ← `transform11`

#### `/MiddleEastern/skin4` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.22298049926757812 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.29 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform14` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.22298049926757812 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.79000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge7` — `merge`
- inputs: 0 ← `transform12`; 1 ← `transform13`; 2 ← `transform14`

#### `/MiddleEastern/skin5` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Dome

#### `/MiddleEastern/DomeOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/uvtexture2` — `texture`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert11` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailBaseOut` — `null`
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/uvtexture3` — `texture`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert12` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `convert12`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailOrb_01` — `null`
- inputs: 0 ← `attribcreate3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/uvtexture4` — `texture`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert13` — `convert`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `convert13`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailBand_01` — `null`
- inputs: 0 ← `attribcreate4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/transform15` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform16` — `xform`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.69999999999999996 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.21 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform17` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge8` — `merge`
- inputs: 0 ← `transform15`; 1 ← `transform16`; 2 ← `transform17`

#### `/MiddleEastern/skin6` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/uvtexture5` — `texture`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert14` — `convert`
- inputs: 0 ← `uvtexture5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `convert14`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailOrb_02` — `null`
- inputs: 0 ← `attribcreate5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/transform18` — `xform`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform19` — `xform`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.22298049926757812 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.29 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform20` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.22298049926757812 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.79000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge9` — `merge`
- inputs: 0 ← `transform18`; 1 ← `transform19`; 2 ← `transform20`

#### `/MiddleEastern/skin7` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/uvtexture6` — `texture`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert15` — `convert`
- inputs: 0 ← `uvtexture6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `convert15`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailBand_02` — `null`
- inputs: 0 ← `attribcreate6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/transform21` — `xform`
- inputs: 0 ← `transform20`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform22` — `xform`
- inputs: 0 ← `transform21`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.69999999999999996 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.21 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform23` — `xform`
- inputs: 0 ← `transform22`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge10` — `merge`
- inputs: 0 ← `transform21`; 1 ← `transform22`; 2 ← `transform23`

#### `/MiddleEastern/skin8` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/uvtexture7` — `texture`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert16` — `convert`
- inputs: 0 ← `uvtexture7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `convert16`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailOrb_03` — `null`
- inputs: 0 ← `attribcreate7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MiddleEastern/transform24` — `xform`
- inputs: 0 ← `transform23`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform25` — `xform`
- inputs: 0 ← `transform24`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.22298049926757812 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.29 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/transform26` — `xform`
- inputs: 0 ← `transform25`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.22298049926757812 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.79000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/MiddleEastern/merge11` — `merge`
- inputs: 0 ← `transform24`; 1 ← `transform25`; 2 ← `transform26`

#### `/MiddleEastern/skin9` — `skin`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "off"

#### `/MiddleEastern/uvtexture8` — `texture`
- inputs: 0 ← `skin9`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1 · `offset` = 1 0 0

#### `/MiddleEastern/convert17` — `convert`
- inputs: 0 ← `uvtexture8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 30 · `orderu` = 4

#### `/MiddleEastern/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `convert17`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DomeTopDetail

#### `/MiddleEastern/TopDetailBand_03` — `null`
- inputs: 0 ← `attribcreate8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/OnionDome` (48 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/OnionDome/circle1` — `circle` [display, render]
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 20 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/OnionDome/grouprange1` — `grouprange`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/OnionDome/transform1` — `xform`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3618)]: `group` = grouprange1 · `grouptype` = "points" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.84999999999999998

#### `/OnionDome/convert1` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/OnionDome/reverse1` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/OnionDome/null1` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OnionDome/transform2` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.49

#### `/OnionDome/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 20 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.6000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform5` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 26.542102813720703 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.29999999999999999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform10` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.67000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform4` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 21.866523742675781 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.20000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/merge1` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform5`; 4 ← `transform10`; 5 ← `transform4`

#### `/OnionDome/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/OnionDome/BaseDomeOut` — `null`
- inputs: 0 ← `skin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OnionDome/twist1` — `bend`
- inputs: 0 ← `BaseDomeOut`
- parms: `maskmode` = "maskoff" · `bendfolder` = 0 · `enablebend` = "off" · `bendmode` = "angle" · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `twistfolder` = 0 · `enabletwist` = "on" · `twist` = 180 · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `taperfolder` = 0 · `tapermode` = "linear" · `taperscalemode` = "none" · `squishscalemode` = "none" · `dir` = 0 1 0 · `length` = ƒ`bbox("../BaseDomeOut", D_YSIZE)` · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/OnionDome/switch_TwistOn` — `switch`
- inputs: 0 ← `BaseDomeOut`; 1 ← `twist1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../TwistOn")`

#### `/OnionDome/carve1` — `carve`
- inputs: 0 ← `switch_TwistOn`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.51200000000000001 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/OnionDome/TopCurveOut` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OnionDome/merge3` — `merge`
- inputs: 0 ← `switch_TwistOn`; 1 ← `TopCurveOut`

#### `/OnionDome/convert2` — `convert`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 5 · `divv` = 30 · `orderu` = 4

#### `/OnionDome/DomeIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeOut

#### `/OnionDome/DomeTopDetailIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DomeTopDetail

#### `/OnionDome/merge8` — `merge`
- inputs: 0 ← `DomeIn1`; 1 ← `DomeTopDetailIn`

#### `/OnionDome/output0` — `output`
- inputs: 0 ← `merge8`
- parms: `outputidx` = 0

#### `/OnionDome/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../circle1/divs")` · `arc` = "closed" · `angle` = 0 360

#### `/OnionDome/transform6` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../TopCurveOut", D_X)` ƒ`centroid("../TopCurveOut", D_Y)` ƒ`centroid("../TopCurveOut", D_Z)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`bbox("../TopCurveOut", D_XSIZE)*0.46`

#### `/OnionDome/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/merge4` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform7`

#### `/OnionDome/skin2` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/OnionDome/reverse2` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/OnionDome/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 6 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/merge5` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform9`

#### `/OnionDome/skin3` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/OnionDome/reverse3` — `reverse`
- inputs: 0 ← `skin3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/OnionDome/convert3` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/OnionDome/convert4` — `convert`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/OnionDome/transform11` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.3200836181640625 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.78 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.931793212890625 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3999999999999999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.9197998046875 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.75 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/transform14` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.4197998046875 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/OnionDome/merge7` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform11`; 2 ← `transform12`; 3 ← `transform13`; 4 ← `transform14`

#### `/OnionDome/skin4` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/OnionDome/reverse4` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/OnionDome/convert5` — `convert`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/OnionDome/merge6` — `merge`
- inputs: 0 ← `convert3`; 1 ← `convert4`; 2 ← `convert5`

#### `/OnionDome/DomeOut` — `null`
- inputs: 0 ← `convert2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OnionDome/DomeTopDetail` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/NormalizeTransform` (3 nodes, context Sop)


#### `/NormalizeTransform/transform1` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`1/$SIZEX` · `scale` = 1

#### `/NormalizeTransform/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../DomeBaseSize")`

#### `/NormalizeTransform/output0` — `output` [display, render]
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
