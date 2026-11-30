# VentGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.VentGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/VentGenerator_2.0/AB_8_8Sop_1VentGenerator_8_82.0`
- operator: `AB::VentGenerator::2.0` label "AB Vent Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 157
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `VentStyle` "Vent Style" ordinal · default `0` · menu: 0 `0` Round, 1 `1` Square, 2 `2` Designed
- **[group] Round Vents** (`folder0`)
  - `VentRoundWidth` "Vent Width" float · default `0.5` · range `0 1`
  - `VentRoundFrameThickness` "Frame Thickness" float · default `0.05` · range `0.0001! 0.2`
  - `VentRoundFrameWidth` "Frame Width" float · default `0.05` · range `-1 1`
  - `VentFanAmount` "Vent Fan Amount" integer · default `10` · range `1! 50`
  - `FrameRes` "Frame Resolution" integer · default `44` · range `3! 50`
  - `DeleteEveryOtherFan` "Every Other Fan" toggle · default `0`
  - `AddFrameBevels` "Add Frame Bevels" toggle · default `1`
  - `BevelAmount` "Bevel Amount" float · default `0.005` · range `0! 1`
  - `filletshape` "Bevel Shape" ordinal · default `round` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
  - `divisions` "Divisions" integer · default `3` · range `1! 20` · disablewhen `{ filletshape == none }`
- **[group] Rectangular Vents** (`folder0_1`)
  - `VentWidth` "Vent Width" float · default `1` · range `0 10`
  - `VentHeight` "Vent Height" float · default `0.6` · range `0 10`
  - `VentFrameThickness` "Frame Thickness" float · default `0.1` · range `0.001! 1`
  - `VentFanAmount2` "Vent Fan Amount" integer · default `10` · range `1! 50`
  - `AddFrameBevels3` "Add Frame Bevels" toggle · default `1`
  - `AddCornerBolts` "Add Corner Bolts" toggle · default `1`
  - `DeleteEveryOtherFan2` "Every Other Fan" toggle · default `0`
  - `BevelAmount2` "Bevel Amount" float · default `0.004` · range `0! 1`
  - `filletshape2` "Shape" ordinal · default `round` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
  - `divisions2` "Divisions" integer · default `3` · range `1! 20` · disablewhen `{ filletshape == none }`
  - `sepparm3` "Separator" separator · default `` · hidewhen `{ AddCornerBolts != 1 }`
  - `Bolt_Details` "Bolt Details" label · default `` · hidewhen `{ AddCornerBolts != 1 }`
  - `sepparm2` "Spacer" separator · default `` · hidewhen `{ AddCornerBolts != 1 }`
  - `BoltScale` "Bolt Scale" float · default `1` · range `0 2` · hidewhen `{ AddCornerBolts != 1 }`
  - `AddWasher` "Add Washer" toggle · default `on` · hidewhen `{ AddCornerBolts != 1 }`
  - `WasherThickness` "Washer Thickness" float · default `0.04` · range `0.0001 0.2` · hidewhen `{ AddCornerBolts != 1 }`
  - `WasherResolution` "Washer Resolution" integer · default `24` · range `3! 50` · hidewhen `{ AddCornerBolts != 1 }`
  - `BoltHeight` "Bolt Height" float · default `0.5` · range `0 10` · hidewhen `{ AddCornerBolts != 1 }`
  - `BoltResolution` "Bolt Resolution" integer · default `12` · range `3! 50` · hidewhen `{ AddCornerBolts != 1 }`

## Node type census

`object_merge` 15, `null` 15, `polyextrude::2.0` 13, `xform` 11, `switch` 9, `uvunwrap` 8, `output` 7, `delete` 7, `subnet` 6, `groupcreate` 5, `reverse` 5, `merge` 4, `normal` 4, `polybevel::3.0` 4, `circle` 3, `uvlayout::3.0` 3, `grid` 3, `block_end` 3, `block_begin` 3, `attribcreate::2.0` 3, `knife` 2, `uvflatten::3.0` 2, `grouprange` 2, `groupdelete` 2, `attribdelete` 2, `convert` 2, `attribrandomize` 2, `sphere` 1, `mirror` 1, `copyxform` 1, `polyfill` 1, `boolean::2.0` 1, `fuse::2.0` 1, `carve` 1, `add` 1, `attribwrangle` 1, `copytopoints::2.0` 1, `AB::HardwareMaker::2.0` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (11 nodes, context Sop)


#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoundVentsOut

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquareVentsOut

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DesignedVentsOut

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../VentStyle")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/DesignedVents` — `subnet`

#### `/DesignedVentsOut` — `null`
- inputs: 0 ← `DesignedVents`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundVents` — `subnet` [display, render]

#### `/RoundVentsOut` — `null`
- inputs: 0 ← `RoundVents`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareVents` — `subnet`

#### `/SquareVentsOut` — `null`
- inputs: 0 ← `SquareVents`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/DesignedVents` (5 nodes, context Sop)


#### `/DesignedVents/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentOut_01

#### `/DesignedVents/switch1` — `switch`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/DesignedVents/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/DesignedVents/Vent_01` — `subnet`

#### `/DesignedVents/VentOut_01` — `null`
- inputs: 0 ← `Vent_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/DesignedVents/Vent_01` (23 nodes, context Sop)


#### `/DesignedVents/Vent_01/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 44 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/DesignedVents/Vent_01/knife1` — `knife`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/DesignedVents/Vent_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = ƒ`ch("../sphere1/radx")` ƒ`ch("../sphere1/rady")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../sphere1/scale") * 0.96` · `order` = 4 · `divs` = ƒ`ch("../sphere1/rows")*2` · `arc` = "closed" · `angle` = 0 360

#### `/DesignedVents/Vent_01/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.025 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/DesignedVents/Vent_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.03 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/DesignedVents/Vent_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/DesignedVents/Vent_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/DesignedVents/Vent_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3

#### `/DesignedVents/Vent_01/mirror1` — `mirror`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/DesignedVents/Vent_01/copy1` — `copyxform`
- inputs: 0 ← `mirror1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/DesignedVents/Vent_01/transform2` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `group` = copyGroup1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.98 · `invertxform` = "on"

#### `/DesignedVents/Vent_01/knife2` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/DesignedVents/Vent_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `rad` = ƒ`ch("../sphere1/radx")` ƒ`ch("../sphere1/rady")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../sphere1/scale") * 0.96` · `order` = 4 · `divs` = ƒ`ch("../sphere1/rows")*2` · `arc` = "closed" · `angle` = 0 360

#### `/DesignedVents/Vent_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset") * 1.25` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/DesignedVents/Vent_01/polyfill1` — `polyfill`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/DesignedVents/Vent_01/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/DesignedVents/Vent_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/DesignedVents/Vent_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/DesignedVents/Vent_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/DesignedVents/Vent_01/merge1` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvunwrap1`; 2 ← `uvunwrap2`

#### `/DesignedVents/Vent_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/DesignedVents/Vent_01/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/DesignedVents/Vent_01/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/RoundVents` (5 nodes, context Sop)


#### `/RoundVents/Vent_RoundWithFans` — `subnet`

#### `/RoundVents/VentOut_01` — `null`
- inputs: 0 ← `Vent_RoundWithFans`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundVents/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentOut_01

#### `/RoundVents/switch1` — `switch`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/RoundVents/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/RoundVents/Vent_RoundWithFans` (47 nodes, context Sop)


#### `/RoundVents/Vent_RoundWithFans/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.5 · `order` = 4 · `divs` = ƒ`ch("../../../FrameRes")` · `arc` = "closed" · `angle` = 0 360

#### `/RoundVents/Vent_RoundWithFans/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../VentRoundWidth")`

#### `/RoundVents/Vent_RoundWithFans/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RoundVents/Vent_RoundWithFans/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../VentRoundFrameThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoundVents/Vent_RoundWithFans/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = ƒ`ch("../../../VentRoundFrameWidth")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoundVents/Vent_RoundWithFans/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../polyextrude1/dist")* 0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoundVents/Vent_RoundWithFans/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/RoundVents/Vent_RoundWithFans/delete2` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoundVents/Vent_RoundWithFans/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../GridBaseOut", D_XSIZE)` ƒ`bbox("../GridBaseOut", D_YSIZE)` · `t` = ƒ`centroid("../GridBaseOut", D_X)` ƒ`centroid("../GridBaseOut", D_Y)` ƒ`centroid("../GridBaseOut", D_Z)` · `r` = 0 180 0 · `rows` = ƒ`ch("../../../VentFanAmount")` · `cols` = 2

#### `/RoundVents/Vent_RoundWithFans/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/RoundVents/Vent_RoundWithFans/GridBaseOut` — `null`
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundVents/Vent_RoundWithFans/grouprange1` — `grouprange`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/RoundVents/Vent_RoundWithFans/delete3` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/RoundVents/Vent_RoundWithFans/switch1` — `switch`
- inputs: 0 ← `grid1`; 1 ← `delete3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../DeleteEveryOtherFan")`

#### `/RoundVents/Vent_RoundWithFans/foreach_begin1` — `block_begin`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/RoundVents/Vent_RoundWithFans/TopMovePts` — `groupcreate`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 3" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RoundVents/Vent_RoundWithFans/transform2` — `xform`
- inputs: 0 ← `TopMovePts`
- parms [defaults: consensus(n=3618)]: `group` = TopMovePts · `t` = 0 0 -0.01 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoundVents/Vent_RoundWithFans/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.005 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/RoundVents/Vent_RoundWithFans/foreach_end1` — `block_end`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/RoundVents/Vent_RoundWithFans/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GridBaseOut

#### `/RoundVents/Vent_RoundWithFans/reverse2` — `reverse`
- inputs: 0 ← `object_merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RoundVents/Vent_RoundWithFans/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.287 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoundVents/Vent_RoundWithFans/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.475 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/RoundVents/Vent_RoundWithFans/reverse3` — `reverse`
- inputs: 0 ← `polyextrude6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RoundVents/Vent_RoundWithFans/transform3` — `xform`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/RoundVents/Vent_RoundWithFans/boolean1` — `boolean::2.0`
- inputs: 0 ← `foreach_end1`; 1 ← `transform3`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/RoundVents/Vent_RoundWithFans/reverse4` — `reverse`
- inputs: 0 ← `boolean1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RoundVents/Vent_RoundWithFans/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.0005 · `filletshape` = "chamfer" · `divisions` = 1

#### `/RoundVents/Vent_RoundWithFans/transform4` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polyextrude3/dist") - 0.01` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoundVents/Vent_RoundWithFans/null1` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundVents/Vent_RoundWithFans/EdgeBev1` — `groupcreate`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/RoundVents/Vent_RoundWithFans/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../../BevelAmount")` · `filletshape` = ƒ`ch("../../../filletshape")` · `divisions` = ƒ`ch("../../../divisions")`

#### `/RoundVents/Vent_RoundWithFans/switch2` — `switch`
- inputs: 0 ← `null1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddFrameBevels")`

#### `/RoundVents/Vent_RoundWithFans/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/RoundVents/Vent_RoundWithFans/VentRingOut` — `null`
- inputs: 0 ← `uvflatten1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundVents/Vent_RoundWithFans/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentRingOut

#### `/RoundVents/Vent_RoundWithFans/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/RoundVents/Vent_RoundWithFans/VentFans` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoundVents/Vent_RoundWithFans/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentFans

#### `/RoundVents/Vent_RoundWithFans/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GridBaseOut

#### `/RoundVents/Vent_RoundWithFans/merge1` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/RoundVents/Vent_RoundWithFans/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoundVents/Vent_RoundWithFans/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/RoundVents/Vent_RoundWithFans/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/RoundVents/Vent_RoundWithFans/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/RoundVents/Vent_RoundWithFans/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VentRound_001

#### `/RoundVents/Vent_RoundWithFans/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/SquareVents` (5 nodes, context Sop)


#### `/SquareVents/subnet1` — `subnet`

#### `/SquareVents/VentOut_01` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareVents/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentOut_01

#### `/SquareVents/switch1` — `switch`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/SquareVents/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/SquareVents/subnet1` (60 nodes, context Sop)


#### `/SquareVents/subnet1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../VentWidth")` ƒ`ch("../../../VentHeight")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SquareVents/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../VentFrameThickness")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SquareVents/subnet1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentRingOut

#### `/SquareVents/subnet1/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VentFans

#### `/SquareVents/subnet1/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GridBaseOut1

#### `/SquareVents/subnet1/merge1` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/SquareVents/subnet1/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SquareVent

#### `/SquareVents/subnet1/normal2` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SquareVents/subnet1/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ConerBoltsOut

#### `/SquareVents/subnet1/merge2` — `merge`
- inputs: 0 ← `normal2`; 1 ← `object_merge5`

#### `/SquareVents/subnet1/switchAddCornerBolts` — `switch`
- inputs: 0 ← `normal2`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddCornerBolts")`

#### `/SquareVents/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `switchAddCornerBolts`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SquareVents/subnet1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SquareVents/subnet1/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/SquareVents/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/SquareVents/subnet1/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SquareVents/subnet1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VentrECTANGLE_001

#### `/SquareVents/subnet1/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/SquareVents/subnet1/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SquareVents/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SquareVents/subnet1/delete3` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SquareVents/subnet1/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude2/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SquareVents/subnet1/GridBaseOut` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareVents/subnet1/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../GridBaseOut", D_XSIZE)` ƒ`bbox("../GridBaseOut", D_YSIZE)` · `t` = ƒ`centroid("../GridBaseOut", D_X)` ƒ`centroid("../GridBaseOut", D_Y)` ƒ`centroid("../GridBaseOut", D_Z)` · `r` = 0 180 0 · `rows` = ƒ`ch("../../../VentFanAmount2")` · `cols` = 2

#### `/SquareVents/subnet1/grouprange1` — `grouprange`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/SquareVents/subnet1/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SquareVents/subnet1/switch1` — `switch`
- inputs: 0 ← `grid3`; 1 ← `delete4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../DeleteEveryOtherFan2")`

#### `/SquareVents/subnet1/foreach_begin1` — `block_begin`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/SquareVents/subnet1/TopMovePts` — `groupcreate`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 3" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SquareVents/subnet1/transform2` — `xform`
- inputs: 0 ← `TopMovePts`
- parms [defaults: consensus(n=3618)]: `group` = TopMovePts · `t` = 0 0 -0.034 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SquareVents/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.005 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/SquareVents/subnet1/foreach_end1` — `block_end`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/SquareVents/subnet1/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/SquareVents/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../../BevelAmount2")` · `filletshape` = ƒ`ch("../../../filletshape2")` · `divisions` = ƒ`ch("../../../divisions2")`

#### `/SquareVents/subnet1/switch2` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddFrameBevels3")`

#### `/SquareVents/subnet1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SquareVents/subnet1/VentRingOut` — `null`
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareVents/subnet1/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SquareVents/subnet1/reverse1` — `reverse`
- inputs: 0 ← `uvunwrap4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/SquareVents/subnet1/VentFans` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareVents/subnet1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GridBaseOut

#### `/SquareVents/subnet1/transform4` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SquareVents/subnet1/transform3` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../VentRingOut", D_ZMIN)+ 0.01` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$CEZ`

#### `/SquareVents/subnet1/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SquareVents/subnet1/GridBaseOut1` — `null`
- inputs: 0 ← `uvunwrap3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SquareVents/subnet1/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SquareVents/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SquareVents/subnet1/convert1` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 2 · `orderv` = 2

#### `/SquareVents/subnet1/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SquareVents/subnet1/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SquareVents/subnet1/add1` — `add`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 0 · `closedall` = "off"

#### `/SquareVents/subnet1/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `add1`
- parms: `name` = RotZ · `dimensions` = 1 · `min` = -360 0 0 0 · `max` = 360 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 2946 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/SquareVents/subnet1/attribrandomize2` — `attribrandomize`
- inputs: 0 ← `attribrandomize1`
- parms: `name` = pscale · `min` = 1 0 0 0 · `max` = 1.1 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 4676 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/SquareVents/subnet1/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `attribrandomize2`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SquareVents/subnet1/HardwareMaker1` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = ƒ`(ch("../../../VentFrameThickness")*.8)*ch("../../../BoltScale")` · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/SquareVents/subnet1/transform6` — `xform`
- inputs: 0 ← `HardwareMaker1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 ƒ`point("../foreachBolts", 0, "RotZ", 0)` · `s` = 1 1 1 · `scale` = 1

#### `/SquareVents/subnet1/foreachBolts` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/SquareVents/subnet1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `foreachBolts`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/SquareVents/subnet1/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreachBolts · `templatepath` = ../foreachBolts

#### `/SquareVents/subnet1/ConerBoltsOut` — `null` [display, render]
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
