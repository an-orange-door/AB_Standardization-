# FancyCurves 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Curves/AB.FancyCurves.2.0.hda`
- extracted: `C:/abtmp/mx/FancyCurves_2.0/AB_8_8Sop_1FancyCurves_8_82.0`
- operator: `AB::FancyCurves::2.0` label "AB Fancy Curves"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 283
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `CurveStyle` "Curve Style" ordinal · default `0` · menu: 0 `0 ` Molding, 1 `1` Column, 2 `2` Crown, 3 `3` Cornice, 4 `4` Base, 5 `5` Mid Flr Trim
- `planeSet` "Plane" ordinal · default `1` · menu: 0 `0` XY, 1 `1` XZ, 2 `2` YZ
- `ctrWorlTog` "Center World" toggle · default `0`
- `sepparm` "Separator" separator · default ``
- `MoldingOptions` "Molding Options" label · default `Molding Options`
- `MoldingStyle` "Molding Style" ordinal · default `0` · menu: 0 `0` Style 01, 1 `1` Style 02
- `scale` "Circle 01 Scale" float · default `0.1` · range `0.0001 1` · hidewhen `{ MoldingStyle != 0 }`
- `scale2` "Circle 02 Scale" float · default `0.19` · range `1e-05 1` · hidewhen `{ MoldingStyle != 0 }`
- `scale3` "Circle 03 Scale" float · default `0.16` · range `1e-05 1` · hidewhen `{ MoldingStyle != 0 }`
- `ncy` "Total Number" integer · default `2` · range `0! 20` · hidewhen `{ MoldingStyle != 0 }`
- `center_main_width` "Center Width" float · default `0.05` · range `1e-05! 1` · hidewhen `{ MoldingStyle != 0 }`
- `return_len` "Return Length" float · default `0.1` · range `0 10` · hidewhen `{ MoldingStyle != 0 }`
- `return_height` "Return height" float · default `0.1` · range `0 10` · hidewhen `{ MoldingStyle != 0 }`
- `divs` "Divisions" integer · default `12` · range `1! 50` · hidewhen `{ MoldingStyle != 0 }`
- `divs2` "Circle 02 Div" integer · default `12` · range `1! 50` · hidewhen `{ MoldingStyle != 0 }`
- `divs3` "Circle 03 Div" integer · default `12` · range `1! 50` · hidewhen `{ MoldingStyle != 0 }`
- `sepparm2` "Separator" separator · default ``
- `RaduisSize` "Arc Radius" float · default `0.06` · range `0 1` · hidewhen `{ MoldingStyle != 1 }`
- `divs8` "Divisions" integer · default `12` · range `1! 50` · hidewhen `{ MoldingStyle != 1 }`
- `DoorReturnSizr` "Door Return Size" float · default `0.1` · range `0 10` · hidewhen `{ MoldingStyle != 1 }`
- `FirstReturnSize` "First Return" float · default `0.02` · range `0 1` · hidewhen `{ MoldingStyle != 1 }`
- `SecondReturnSize` "Second Return" float · default `0.02` · range `0 1` · hidewhen `{ MoldingStyle != 1 }`
- **[group] Column** (`folder1_1`)
  - `colStyle` "Column Style" ordinal · default `0` · menu: 0 `0` Column 01, 1 `1` Column 02
  - **[group] Style 01** (`folder2`)
    - `divs5` "Divisions" integer · default `50` · range `1! 50`
    - `length` "Small Curve Pts" float · default `0.01` · range `0! 5`
    - `scale6` "Size" float · default `1` · range `0 10`
  - **[group] Style 02** (`folder2_1`)
    - `divs4` "Divisions" integer · default `12` · range `1! 50`
    - `scale5` "Uniform Scale" float · default `1` · range `0 10`
    - `divs6` "Divisions" integer · default `16` · range `1! 50`
    - `divs7` "Divisions" integer · default `12` · range `1! 50`
- **[group] Cornice** (`folder1_1_2`)
  - `LowerFaceDepth` "Lower Face Depth" float · default `0.2` · range `0.0001! 1`
  - `LowerFaceHeight` "Lower Face Height" float · default `0.4` · range `0.0001! 1`
  - `MiddleFaceDepth` "Middle Face Depth" float · default `0.4` · range `0.0001! 1`
  - `MiddleFaceHeight` "Middle Face Height" float · default `0.4` · range `0.0001! 1`
  - `LargeUnderside` "Large Underside" float · default `1` · range `0.0001! 1`
  - `LargeUndersideReturn` "Large Underside Return" float · default `0.2` · range `0.0001! 1`
  - `MainCurveHeight` "Main Curve Height" float · default `0.8` · range `0.0001! 1`
  - `MainCurveDepth` "Main Curve Depth" float · default `0.4` · range `0.0001! 1`
  - `MainCurveAjust1` "Curve Adj 1" float · default `0.16` · range `0! 1!`
  - `MainCurveAjust2` "Curve Adj 2" float · default `0.15` · range `0! 1!`
  - `TopEdgeDepth` "Top Edge Depth" float · default `0.2` · range `1e-05! 4`
  - `TopEdgeHeight` "Top Edge Height" float · default `0.2` · range `1e-05! 4`
  - `add_bev` "Add Bevels" toggle · default `0`
  - `offset` "Distance" float · default `0.02` · range `0! 1`
  - `filletshape` "Shape" ordinal · default `chamfer` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
  - `divisions` "Divisions" integer · default `1` · range `1! 20` · disablewhen `{ filletshape == none }`
- **[group] Base** (`folder1_1_3`)
  - `baseStyle2` "Base Style" ordinal · default `0` · menu: 0 `0` Base 01, 1 `1` Base 02
  - **[group] Set_01** (`folder3`)
    - `arc_div` "Arc Divs" integer · default `5` · range `6! 50`
    - `scale4` "Uniform Scale" float · default `0.04` · range `0 10`
    - `ncy2` "Total Number" integer · default `3` · range `0! 20`
  - **[group] Set_02** (`folder3_1`)
- **[group] Mid Floor Trims** (`folder1_1_4`)
  - `TrimHeight` "Trim Height" float · default `0.5` · range `0.0001! 1`
  - `TrimDepth` "Trim Depth" float · default `0.2` · range `0.0001! 1`
  - `TrimEdge` "Trim Edge" float · default `0.05` · range `0.0001! 1`

## Node type census

`xform` 36, `null` 27, `convert` 24, `subnet` 19, `groupcreate` 16, `merge` 15, `delete` 15, `join` 14, `add` 12, `output` 12, `object_merge` 12, `copytopoints::2.0` 11, `circle` 11, `grouprange` 9, `switch` 7, `copyxform` 6, `resample` 5, `reverse` 4, `curve` 4, `groupdelete` 3, `ends` 3, `texture` 2, `sphere` 2, `polybevel::3.0` 2, `connectivity` 2, `attribwrangle` 2, `fuse` 1, `mirror` 1, `uvtransform::2.0` 1, `carve` 1, `fuse::2.0` 1, `dissolve::2.0` 1, `edit` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (25 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox3`

#### `/MoldingIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../DoorTrimOut

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ColumnsOut

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CrownMoldingOut

#### `/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CorniceMoldingOut

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BaseMoldingOut

#### `/object_merge9` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MidFloorTrimOut

#### `/switch1` — `switch`
- inputs: 0 ← `MoldingIn`; 1 ← `object_merge5`; 2 ← `object_merge6`; 3 ← `object_merge7`; 4 ← `object_merge8`; 5 ← `object_merge9`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../CurveStyle")`

#### `/cornice` — `subnet`

#### `/CreateDoorTrim` — `subnet`

#### `/CreateColumnCurves` — `subnet`

#### `/base` — `subnet`

#### `/crown` — `subnet`

#### `/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform2` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `transform1`; 2 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../planeSet")`

#### `/transform3` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/switch3` — `switch`
- inputs: 0 ← `switch2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ctrWorlTog")`

#### `/subnet1` — `subnet`

#### `/MidFloorTrimOut` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

#### `/DoorTrimOut` — `null`
- inputs: 0 ← `CreateDoorTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ColumnsOut` — `null`
- inputs: 0 ← `CreateColumnCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CrownMoldingOut` — `null`
- inputs: 0 ← `crown`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CorniceMoldingOut` — `null`
- inputs: 0 ← `cornice`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseMoldingOut` — `null`
- inputs: 0 ← `base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/cornice` (2 nodes, context Sop)


#### `/cornice/cornice_01_create` — `subnet` [display, render]

#### `/cornice/CORNICE_01_OUT` — `null`
- inputs: 0 ← `cornice_01_create`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/cornice/cornice_01_create` (24 nodes, context Sop)


#### `/cornice/cornice_01_create/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "off" · `usept0` = "on" · `pt1` = ƒ`ch("../../../LowerFaceDepth")` 0 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("../../../LowerFaceHeight")` 0 · `pt3` = ƒ`ch("pt2x")+ch("../../../MiddleFaceDepth")` ƒ`ch("pt2y")` 0 · `pt4` = ƒ`ch("pt2x")+ch("../../../MiddleFaceDepth")` ƒ`ch("pt2y")+ch("../../../MiddleFaceHeight")` 0 · `pt5` = ƒ`ch("pt4x")+ch("../../../LargeUnderside")` ƒ`ch("pt4y")` 0 · `pt6` = ƒ`ch("pt5x")` ƒ`ch("pt4y")+ch("../../../LargeUndersideReturn")` 0 · `pt7` = ƒ`ch("pt6x")+ch("../../../LargeUndersideReturn")` ƒ`ch("pt6y")` 0

#### `/cornice/cornice_01_create/BevPts1` — `groupcreate`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 3 4 5 6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cornice/cornice_01_create/adad3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt7x")` ƒ`ch("../add2/pt7y")` 0 · `pt1` = ƒ`ch("pt0x")+ch("../../../MainCurveDepth")` ƒ`ch("pt0y")+ch("../../../MainCurveHeight")` 0

#### `/cornice/cornice_01_create/resample1` — `resample`
- inputs: 0 ← `adad3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 3

#### `/cornice/cornice_01_create/transform11` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`-ch("../../../MainCurveAjust1")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/cornice/cornice_01_create/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `group` = 2 · `grouptype` = "points" · `t` = ƒ`ch("../../../MainCurveAjust2")0000000000000001` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/cornice/cornice_01_create/convert2` — `convert`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/cornice/cornice_01_create/resample2` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10

#### `/cornice/cornice_01_create/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 5 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../adad3/pt1x")` ƒ`ch("../adad3/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")+ch("../../../TopEdgeDepth")` ƒ`ch("pt0y")` 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")+ch("../../../TopEdgeHeight")` 0 · `pt3` = 0 ƒ`ch("pt2y")` 0 · `pt4` = 0 0 0

#### `/cornice/cornice_01_create/BevPts2` — `groupcreate`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "1 2" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cornice/cornice_01_create/merge1` — `merge`
- inputs: 0 ← `BevPts1`; 1 ← `resample2`; 2 ← `BevPts2`

#### `/cornice/cornice_01_create/convert3` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/cornice/cornice_01_create/join1` — `join`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/cornice/cornice_01_create/uvtexture1` — `texture`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/cornice/cornice_01_create/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/cornice/cornice_01_create/fuse1` — `fuse`
- inputs: 0 ← `convert1`

#### `/cornice/cornice_01_create/transform8` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/cornice/cornice_01_create/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.01 0.01 0.01 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/cornice/cornice_01_create/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "BevPts1 BevPts2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/cornice/cornice_01_create/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/cornice/cornice_01_create/BevelPointsFn` — `groupcreate`
- inputs: 0 ← `transform8`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/cornice/cornice_01_create/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `BevelPointsFn`
- parms [defaults: consensus(n=385)]: `group` = BevelPointsFn · `grouptype` = "points" · `offset` = ƒ`ch("../../../offset")` · `filletshape` = ƒ`ch("../../../filletshape")` · `divisions` = ƒ`ch("../../../divisions")`

#### `/cornice/cornice_01_create/switch_AddBevels` — `switch`
- inputs: 0 ← `transform8`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_bev")`

#### `/cornice/cornice_01_create/output0` — `output` [display, render]
- inputs: 0 ← `switch_AddBevels`
- parms: `outputidx` = 0

### Network `/CreateDoorTrim` (9 nodes, context Sop)


#### `/CreateDoorTrim/MoldingStyle_01` — `subnet`

#### `/CreateDoorTrim/MoldingStyleOut_01` — `null`
- inputs: 0 ← `MoldingStyle_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDoorTrim/MoldingStyle_02` — `subnet` [display, render]

#### `/CreateDoorTrim/MoldingStyleOut_02` — `null`
- inputs: 0 ← `MoldingStyle_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDoorTrim/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MoldingStyleOut_01

#### `/CreateDoorTrim/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MoldingStyleOut_02

#### `/CreateDoorTrim/switch2` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MoldingStyle")`

#### `/CreateDoorTrim/MoldingOut` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDoorTrim/output0` — `output`
- inputs: 0 ← `MoldingOut`
- parms: `outputidx` = 0

### Network `/CreateDoorTrim/MoldingStyle_01` (40 nodes, context Sop)


#### `/CreateDoorTrim/MoldingStyle_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../scale")` · `order` = 4 · `divs` = ƒ`ch("../../../divs")` · `arc` = "openarc" · `angle` = 0 180.9

#### `/CreateDoorTrim/MoldingStyle_01/circle5` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../scale3")` · `order` = 2 · `divs` = ƒ`ch("../../../divs3")` · `arc` = "openarc" · `angle` = 0 180

#### `/CreateDoorTrim/MoldingStyle_01/CIRC1` — `null`
- inputs: 0 ← `circle5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDoorTrim/MoldingStyle_01/copy1` — `copyxform`
- inputs: 0 ← `CIRC1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../ncy")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-bbox("../CIRC1", D_XSIZE)` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateDoorTrim/MoldingStyle_01/join3` — `join`
- inputs: 0 ← `copy1`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateDoorTrim/MoldingStyle_01/side_detail` — `groupcreate`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorTrim/MoldingStyle_01/transform12` — `xform`
- inputs: 0 ← `side_detail`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../../return_height")` · `pt2` = ƒ`-ch("../../../return_len")` 0 ƒ`ch("pt1z")`

#### `/CreateDoorTrim/MoldingStyle_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../scale2")` · `order` = 4 · `divs` = ƒ`ch("../../../divs2")` · `arc` = "openarc" · `angle` = 0 180

#### `/CreateDoorTrim/MoldingStyle_01/transform8` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/transform13` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -38.070389235469364 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/grouprange2` — `grouprange`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateDoorTrim/MoldingStyle_01/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform8`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = group1 · `idattrib` = variant

#### `/CreateDoorTrim/MoldingStyle_01/merge5` — `merge`
- inputs: 0 ← `copytopoints2`; 1 ← `transform13`

#### `/CreateDoorTrim/MoldingStyle_01/join4` — `join`
- inputs: 0 ← `merge5`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateDoorTrim/MoldingStyle_01/transform1` — `xform`
- inputs: 0 ← `join4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/convert4` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateDoorTrim/MoldingStyle_01/grouprange3` — `grouprange`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=378)]: `groupname1` = endPt2 · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateDoorTrim/MoldingStyle_01/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `grouprange3`
- parms [defaults: consensus(n=335)]: `targetgroup` = endPt2 · `idattrib` = variant

#### `/CreateDoorTrim/MoldingStyle_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform12`; 1 ← `copytopoints3`
- parms [defaults: consensus(n=335)]: `targetgroup` = 2 · `idattrib` = variant

#### `/CreateDoorTrim/MoldingStyle_01/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../../center_main_width")` · `pt2` = -0.1 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt1z")-.1` · `pt4` = ƒ`ch("pt3x")-.1` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("pt4x")` 0 ƒ`ch("pt4z")-.05` · `pt6` = ƒ`ch("pt5x")-.1` 0 ƒ`ch("pt5z")`

#### `/CreateDoorTrim/MoldingStyle_01/transform2` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/grouprange4` — `grouprange`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=378)]: `groupname1` = endPt3 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateDoorTrim/MoldingStyle_01/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `grouprange4`
- parms [defaults: consensus(n=335)]: `targetgroup` = endPt3 · `idattrib` = variant

#### `/CreateDoorTrim/MoldingStyle_01/merge1` — `merge`
- inputs: 0 ← `copytopoints3`; 1 ← `convert4`; 2 ← `copytopoints4`; 3 ← `copytopoints1`

#### `/CreateDoorTrim/MoldingStyle_01/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/join1` — `join`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateDoorTrim/MoldingStyle_01/reverse1` — `reverse`
- inputs: 0 ← `join1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDoorTrim/MoldingStyle_01/mirror2` — `mirror`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateDoorTrim/MoldingStyle_01/merge2` — `merge`
- inputs: 0 ← `join1`; 1 ← `mirror2`

#### `/CreateDoorTrim/MoldingStyle_01/join7` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateDoorTrim/MoldingStyle_01/ends1` — `ends`
- inputs: 0 ← `join7`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateDoorTrim/MoldingStyle_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateDoorTrim/MoldingStyle_01/uvtexture1` — `texture`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateDoorTrim/MoldingStyle_01/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` 1 1

#### `/CreateDoorTrim/MoldingStyle_01/convert5` — `convert`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateDoorTrim/MoldingStyle_01/transform4` — `xform`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_01/convert1` — `convert`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateDoorTrim/MoldingStyle_01/reverse2` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDoorTrim/MoldingStyle_01/output0` — `output` [display, render]
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/CreateDoorTrim/MoldingStyle_02` (23 nodes, context Sop)


#### `/CreateDoorTrim/MoldingStyle_02/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 -0 0 · `scale` = ƒ`ch("../../../RaduisSize")` · `order` = 2 · `divs` = ƒ`ch("../../../divs8")` · `arc` = "openarc" · `angle` = 0 180

#### `/CreateDoorTrim/MoldingStyle_02/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../circle2/radx")*ch("../circle2/scale")` 0 ƒ`ch("../circle2/radx")*ch("../circle2/scale")` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_02/carve1` — `carve`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateDoorTrim/MoldingStyle_02/merge1` — `merge`
- inputs: 0 ← `circle2`; 1 ← `carve1`

#### `/CreateDoorTrim/MoldingStyle_02/transform13` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_02/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = ƒ`ch("../CONTROL/FirstReturnSize")` 0 0 · `pt2` = ƒ`ch("pt1x")` 0 ƒ`ch("../CONTROL/SecondReturnSize")` · `pt3` = ƒ`ch("pt2x")*2` 0 ƒ`ch("pt2z")*2` · `pt4` = ƒ`ch("pt3x")` 0 ƒ`ch("pt3z")+.02` · `pt5` = ƒ`ch("pt4x")+.02` 0 ƒ`ch("pt4z")` · `pt6` = ƒ`ch("pt5x")` 0 ƒ`ch("pt5z")+(ch("../CONTROL/DoorReturnSizr")*0.5)`

#### `/CreateDoorTrim/MoldingStyle_02/convert4` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateDoorTrim/MoldingStyle_02/merge5` — `merge`
- inputs: 0 ← `transform13`; 1 ← `convert4`

#### `/CreateDoorTrim/MoldingStyle_02/transform14` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_02/join2` — `join`
- inputs: 0 ← `transform14`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateDoorTrim/MoldingStyle_02/transform15` — `xform`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 180 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_02/merge6` — `merge`
- inputs: 0 ← `transform15`; 1 ← `join2`

#### `/CreateDoorTrim/MoldingStyle_02/join3` — `join`
- inputs: 0 ← `merge6`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateDoorTrim/MoldingStyle_02/ends1` — `ends`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateDoorTrim/MoldingStyle_02/convert6` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateDoorTrim/MoldingStyle_02/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.001 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateDoorTrim/MoldingStyle_02/group4` — `groupcreate`
- inputs: 0 ← `convert6`; 1 ← `sphere1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateDoorTrim/MoldingStyle_02/delete5` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateDoorTrim/MoldingStyle_02/transform16` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDoorTrim/MoldingStyle_02/reverse4` — `reverse`
- inputs: 0 ← `transform16`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDoorTrim/MoldingStyle_02/convert7` — `convert`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateDoorTrim/MoldingStyle_02/output0` — `output` [display, render]
- inputs: 0 ← `convert7`
- parms: `outputidx` = 0

#### `/CreateDoorTrim/MoldingStyle_02/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `DoorReturnSizr` = ƒ`ch("../../../DoorReturnSizr")` · `FirstReturnSize` = ƒ`ch("../../../FirstReturnSize")` · `SecondReturnSize` = ƒ`ch("../../../SecondReturnSize")`
- spare parms: `copyinput`, `cacheinput`, `DoorReturnSizr`, `FirstReturnSize`, `SecondReturnSize`

### Network `/CreateColumnCurves` (8 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_01` — `subnet`

#### `/CreateColumnCurves/CURVE_01` — `null`
- inputs: 0 ← `CreateColumnCurve_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_02` — `subnet`

#### `/CreateColumnCurves/CURVE_02` — `null`
- inputs: 0 ← `CreateColumnCurve_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_03` — `subnet` [display, render]

#### `/CreateColumnCurves/CURVE_03` — `null`
- inputs: 0 ← `CreateColumnCurve_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateColumnCurves/switch3` — `switch`
- inputs: 0 ← `CURVE_01`; 1 ← `CURVE_02`; 2 ← `CURVE_03`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../colStyle")`

#### `/CreateColumnCurves/OUT` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateColumnCurves/CreateColumnCurve_01` (20 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves` — `subnet`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete3` — `delete`
- inputs: 0 ← `InsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = "piece0 piece_0" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves` — `subnet`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete4` — `delete`
- inputs: 0 ← `OutsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete5` — `delete`
- inputs: 0 ← `InsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete6` — `delete`
- inputs: 0 ← `OutsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete7` — `delete`
- inputs: 0 ← `InsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete8` — `delete`
- inputs: 0 ← `OutsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete9` — `delete`
- inputs: 0 ← `InsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/delete10` — `delete`
- inputs: 0 ← `OutsideCurves`
- parms [defaults: consensus(n=3347)]: `group` = piece_3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/merge3` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`; 4 ← `delete7`; 5 ← `delete8`; 6 ← `delete9`; 7 ← `delete10`

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3` — `subnet`
- inputs: 0 ← `merge3`

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4` — `subnet`
- inputs: 0 ← `merge3`

#### `/CreateColumnCurves/CreateColumnCurve_01/merge1` — `merge`
- inputs: 0 ← `subnet3`; 1 ← `subnet4`

#### `/CreateColumnCurves/CreateColumnCurve_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateColumnCurves/CreateColumnCurve_01/join2` — `join`
- inputs: 0 ← `fuse2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0 · `knotmult` = "on" · `proximity` = "off" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "on"

#### `/CreateColumnCurves/CreateColumnCurve_01/transform1` — `xform`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_01/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` ƒ`1/$SIZEZ` · `scale` = ƒ`ch("../../../scale6")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateColumnCurves/CreateColumnCurve_01/OUT` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_01/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves` (10 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.115 · `order` = 4 · `divs` = 270 · `arc` = "openarc" · `angle` = 0 359

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group2` — `groupcreate`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.137 0.137 0.137 · `t` = 0.125 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group3` — `groupcreate`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.137 0.137 0.137 · `t` = -0.125 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group4` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.137 0.137 0.137 · `t` = 0 0 -0.125 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group5` — `groupcreate`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.137 0.137 0.137 · `t` = 0 0 0.125 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/delete2` — `delete`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=3347)]: `group` = "group2 group3 group4 group5" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=160)]: `group` = "p17-18 p35-36 p53-54"

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/connectivity1` — `connectivity`
- inputs: 0 ← `dissolve1`

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `connectivity1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/output0` — `output` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `outputidx` = 0

### Network `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves` (8 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.07 · `order` = 4 · `divs` = 50 · `arc` = "openarc" · `angle` = 0 360

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.125 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/copy2` — `copyxform`
- inputs: 0 ← `transform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/group1` — `groupcreate`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.22005073726177216 0.2 0.2216835767030716 · `t` = 3.3352524042129517e-5 0 0.0025475211441516876 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/connectivity1` — `connectivity`
- inputs: 0 ← `delete1`

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `connectivity1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/output0` — `output`
- inputs: 0 ← `attribwrangle1`
- parms: `outputidx` = 0

### Network `/CreateColumnCurves/CreateColumnCurve_01/subnet3` (6 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3/delete11` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "piece0 piece1 piece2 piece3" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3/col_curve_outside` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3/resample2` — `resample`
- inputs: 0 ← `col_curve_outside`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.023 · `dosegs` = "off" · `segs` = 10

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3/convert1` — `convert`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet3/OUT` — `null` [display, render]
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateColumnCurves/CreateColumnCurve_01/subnet4` (6 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4/delete12` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "piece0 piece1 piece2 piece3" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4/col_curve_inside` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4/resample1` — `resample`
- inputs: 0 ← `col_curve_inside`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.01 · `dosegs` = "off" · `segs` = 10

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4/convert2` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateColumnCurves/CreateColumnCurve_01/subnet4/OUT` — `null` [display, render]
- inputs: 0 ← `convert2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateColumnCurves/CreateColumnCurve_02` (31 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_02/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = ƒ`ch("../../../divs6")` · `arc` = "openarc" · `angle` = 0 180

#### `/CreateColumnCurves/CreateColumnCurve_02/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 1 0 0 · `pt2` = 1 -1 0

#### `/CreateColumnCurves/CreateColumnCurve_02/convert1` — `convert`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateColumnCurves/CreateColumnCurve_02/grouprange1` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateColumnCurves/CreateColumnCurve_02/grouprange2` — `grouprange`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateColumnCurves/CreateColumnCurve_02/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = start · `idattrib` = variant

#### `/CreateColumnCurves/CreateColumnCurve_02/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_02/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = end · `idattrib` = variant

#### `/CreateColumnCurves/CreateColumnCurve_02/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `grouprange2`; 2 ← `copytopoints2`

#### `/CreateColumnCurves/CreateColumnCurve_02/convert2` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateColumnCurves/CreateColumnCurve_02/join1` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_02/transform2` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_02/MAIN_CURVE_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_02/transform3` — `xform`
- inputs: 0 ← `MAIN_CURVE_OUT`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MAIN_CURVE_OUT", D_YSIZE)/2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_02/copy1` — `copyxform`
- inputs: 0 ← `transform3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateColumnCurves/CreateColumnCurve_02/join3` — `join`
- inputs: 0 ← `copy1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_02/convert3` — `convert`
- inputs: 0 ← `join3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateColumnCurves/CreateColumnCurve_02/main_col_curve` — `groupcreate`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_02/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.24 1.24 · `t` = 0 0.29 0 · `r` = 0 0 20 · `scale` = 0.4 · `order` = 2 · `divs` = ƒ`ch("../../../divs7")` · `arc` = "openarc" · `angle` = 0 130

#### `/CreateColumnCurves/CreateColumnCurve_02/copy2` — `copyxform`
- inputs: 0 ← `circle2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateColumnCurves/CreateColumnCurve_02/join2` — `join`
- inputs: 0 ← `copy2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 0 · `bias` = 1 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "on" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_02/transform6` — `xform`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 4.68

#### `/CreateColumnCurves/CreateColumnCurve_02/base1` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_02/convert4` — `convert`
- inputs: 0 ← `base1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateColumnCurves/CreateColumnCurve_02/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.24 1.24 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 3.82 · `order` = 2 · `divs` = 8 · `arc` = "closed" · `angle` = 0 360

#### `/CreateColumnCurves/CreateColumnCurve_02/transform5` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 22 · `s` = 1 1 1 · `scale` = 0.925

#### `/CreateColumnCurves/CreateColumnCurve_02/base2` — `groupcreate`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateColumnCurves/CreateColumnCurve_02/convert5` — `convert`
- inputs: 0 ← `base2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateColumnCurves/CreateColumnCurve_02/merge2` — `merge`
- inputs: 0 ← `main_col_curve`; 1 ← `convert4`; 2 ← `convert5`

#### `/CreateColumnCurves/CreateColumnCurve_02/transform4` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` ƒ`1/$SIZEZ` · `scale` = ƒ`ch("../../../scale5")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateColumnCurves/CreateColumnCurve_02/output0` — `output` [display, render]
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

### Network `/CreateColumnCurves/CreateColumnCurve_03` (16 nodes, context Sop)


#### `/CreateColumnCurves/CreateColumnCurve_03/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/CreateColumnCurves/CreateColumnCurve_03/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 1 0 0 · `pt2` = 1 -1 0

#### `/CreateColumnCurves/CreateColumnCurve_03/convert1` — `convert`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateColumnCurves/CreateColumnCurve_03/grouprange1` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = start · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateColumnCurves/CreateColumnCurve_03/grouprange2` — `grouprange`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=378)]: `groupname1` = end · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateColumnCurves/CreateColumnCurve_03/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `add1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = start · `idattrib` = variant

#### `/CreateColumnCurves/CreateColumnCurve_03/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_03/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `grouprange2`
- parms [defaults: consensus(n=335)]: `targetgroup` = end · `idattrib` = variant

#### `/CreateColumnCurves/CreateColumnCurve_03/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `grouprange2`; 2 ← `copytopoints2`

#### `/CreateColumnCurves/CreateColumnCurve_03/convert2` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateColumnCurves/CreateColumnCurve_03/join1` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_03/transform2` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_03/MAIN_CURVE_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateColumnCurves/CreateColumnCurve_03/transform3` — `xform`
- inputs: 0 ← `MAIN_CURVE_OUT`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MAIN_CURVE_OUT", D_YSIZE)/2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateColumnCurves/CreateColumnCurve_03/copy1` — `copyxform`
- inputs: 0 ← `transform3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateColumnCurves/CreateColumnCurve_03/output0` — `output` [display, render]
- inputs: 0 ← `copy1`
- parms: `outputidx` = 0

### Network `/base` (6 nodes, context Sop)


#### `/base/base_molding_create_1` — `subnet`

#### `/base/OUT_01` — `null`
- inputs: 0 ← `base_molding_create_1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/base/base_molding_create_2` — `subnet`

#### `/base/OUT_02` — `null`
- inputs: 0 ← `base_molding_create_2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/base/switch4` — `switch`
- inputs: 0 ← `OUT_01`; 1 ← `OUT_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../baseStyle2")`

#### `/base/output0` — `output` [display, render]
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

### Network `/base/base_molding_create_1` (34 nodes, context Sop)


#### `/base/base_molding_create_1/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 0 0.2 · `pt1` = 0 0.5 ƒ`ch("pt0z")` · `pt2` = 0 ƒ`ch("pt1y")+ (ch("pt0z")*.5)` ƒ`ch("pt0z")*.5` · `pt3` = 0 ƒ`ch("pt2y")+.25` ƒ`ch("pt2z")` · `pt4` = 0 ƒ`ch("pt3y")` ƒ`ch("pt3z")+.05` · `pt5` = 0 ƒ`ch("pt4y")+.05` ƒ`ch("pt4z")`

#### `/base/base_molding_create_1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "yz" · `t` = 0 0 0 · `r` = 90 0 0 · `scale` = ƒ`ch("../../../scale4")` · `order` = 4 · `divs` = ƒ`ch("../../../arc_div")` · `arc` = "openarc" · `angle` = 0 180

#### `/base/base_molding_create_1/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/base/base_molding_create_1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LOWER_BASE_OUT

#### `/base/base_molding_create_1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 5 · `idattrib` = variant

#### `/base/base_molding_create_1/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ARC_OUT2

#### `/base/base_molding_create_1/convert6` — `convert`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/base/base_molding_create_1/grouprange1` — `grouprange`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/base/base_molding_create_1/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0.05 0 · `pt2` = 0.05 ƒ`ch("pt1y")` -0.15

#### `/base/base_molding_create_1/transform2` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/base/base_molding_create_1/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `grouprange1`
- parms [defaults: consensus(n=335)]: `targetgroup` = group1 · `idattrib` = variant

#### `/base/base_molding_create_1/grouprange2` — `grouprange`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/base/base_molding_create_1/delete1` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/base/base_molding_create_1/transform3` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/base/base_molding_create_1/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `transform3`

#### `/base/base_molding_create_1/add3` — `add`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/base/base_molding_create_1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LOWER_BASE_OUT

#### `/base/base_molding_create_1/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/base/base_molding_create_1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ARC_OUT2

#### `/base/base_molding_create_1/convert2` — `convert`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/base/base_molding_create_1/convert3` — `convert`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/base/base_molding_create_1/convert4` — `convert`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/base/base_molding_create_1/merge3` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`; 2 ← `convert3`; 3 ← `convert4`

#### `/base/base_molding_create_1/join1` — `join`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/base/base_molding_create_1/transform4` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 1 1 · `scale` = 1

#### `/base/base_molding_create_1/ends1` — `ends`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/base/base_molding_create_1/LOWER_BASE_OUT` — `null`
- inputs: 0 ← `add1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/base/base_molding_create_1/ARC_OUT1` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/base/base_molding_create_1/copy1` — `copyxform`
- inputs: 0 ← `ARC_OUT1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../ncy2")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../ARC_OUT1", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/base/base_molding_create_1/convert5` — `convert`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/base/base_molding_create_1/join2` — `join`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/base/base_molding_create_1/ARC_OUT2` — `null`
- inputs: 0 ← `join2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/base/base_molding_create_1/transform5` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/base/base_molding_create_1/reverse1` — `reverse` [display, render]
- inputs: 0 ← `transform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/base/base_molding_create_2` (4 nodes, context Sop)


#### `/base/base_molding_create_2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 0,1,0 0.1,1,0 0.1,0.6,0 0.2,0.5,0 0.2,0.2,0 0.3,0.2,0 0.3,0,0 " · `close` = "on"

#### `/base/base_molding_create_2/bevPt1` — `groupcreate`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/base/base_molding_create_2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bevPt1`
- parms [defaults: consensus(n=385)]: `group` = bevPt1 · `grouptype` = "points" · `offset` = 0.05 · `filletshape` = "round" · `divisions` = 6

#### `/base/base_molding_create_2/transform1` — `xform` [display, render]
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.4

### Network `/crown` (2 nodes, context Sop)


#### `/crown/crown_create_01` — `subnet`

#### `/crown/CROWN_01` — `null` [display, render]
- inputs: 0 ← `crown_create_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/crown/crown_create_01` (6 nodes, context Sop)


#### `/crown/crown_create_01/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 0,0.075,0 0.4,0.35,0 0.5,0.35,0 0.5,0.3,0 0.45,0.3,0 0.45,0.25,0 0.425,0.25,0 " · `close` = "off"

#### `/crown/crown_create_01/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.425,0.25,0 0.35,0.225,0 0.25,0.15,0 0.251357,0.104072,0 " · `close` = "off"

#### `/crown/crown_create_01/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0.25,0.1,0 0.225,0.1,0 0.225,0.075,0 0.175,0.075,0 0.175,0.025,0 0.075,0.025,0 0.075,0,0 0,0,0 " · `close` = "off"

#### `/crown/crown_create_01/edit1` — `edit`
- inputs: 0 ← `curve2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 3 · `grouptype` = "points" · `t` = -0.0013569891452789307 -0.0040719956159591675 0 · `s` = 1 1 1 · `p` = 0.25135698914527893 0.10407199710607529 0 · `leadislandhint` = 3 · `distmetric` = "surface"

#### `/crown/crown_create_01/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 6

#### `/crown/crown_create_01/merge1` — `merge` [display, render]
- inputs: 0 ← `curve1`; 1 ← `resample1`; 2 ← `curve3`

### Network `/subnet1` (2 nodes, context Sop)


#### `/subnet1/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../TrimHeight")` 0 · `pt2` = ƒ`ch("../../TrimDepth")` ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt2y")-ch("../../TrimEdge")` 0 · `pt4` = ƒ`ch("pt2x")-ch("../../TrimEdge")` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("pt4x")` ƒ`ch("../../TrimEdge")` 0 · `pt6` = ƒ`ch("pt2x")` ƒ`ch("pt5y")` 0 · `pt7` = ƒ`ch("pt6x")` 0 0

#### `/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `add1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/attribwrangle1` · `snippet` (attribwrangle)
```c
string gname = sprintf("piece_%d", i@class);
setprimgroup(0, gname, @primnum, 1);
```

### `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/attribwrangle1` · `snippet` (attribwrangle)
```c
string gname = sprintf("piece_%d", i@class);
setprimgroup(0, gname, @primnum, 1);
```
