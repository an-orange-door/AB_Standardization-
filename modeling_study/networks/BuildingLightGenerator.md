# BuildingLightGenerator 2.1 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.BuildingLightGenerator.2.1.hda`
- extracted: `C:/abtmp/mx/BuildingLightGenerator_2.1/AB_8_8Sop_1BuildingLightGenerator_8_82.1`
- operator: `AB::BuildingLightGenerator::2.1` label "AB Building Lights"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 285
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `UVLayoutOn` "UV Layout On" toggle · default `0`
- `MasterLightStyle` "LightStyle" ordinal · default `0` · menu: 0 `0` Modern, 1 `1` Art Deco, 2 `2` Classic, 3 `3` Industrial
- `sepparm` "Separator" separator · default ``
- `ModernLightOptions` "Modern Light Options" label · default `Modern Light Options` · hidewhen `{ MasterLightStyle != 0 }`
- `MN_LightStyle` "Light Style" ordinal · default `0` · hidewhen `{ MasterLightStyle != 0 }` · menu: 0 `0` 001, 1 `1` 002, 2 `3` 003
- `MN_WallPlateWidth` "Wall Plate Width" float · default `0.2` · range `0.0001! 1` · hidewhen `{ MasterLightStyle != 0 }`
- `MN_WallPlateHeight` "Wall Plate Height" float · default `0.2` · range `0.0001! 1` · hidewhen `{ MasterLightStyle != 0 }`
- `MN_WallPlateDepth2` "Wall Plate Depth" float · default `0.01` · range `0.0001! 0.1` · hidewhen `{ MasterLightStyle != 0 }`
- `MN_StemWidth` "Stem Width" float · default `0.04` · range `0.0001! 1` · hidewhen `{ MasterLightStyle != 0 }`
- `StemHeight` "Stem Height" float · default `0.1` · range `0.0001! 1` · hidewhen `{ MasterLightStyle != 0 }`
- `StemDepth` "Stem Depth" float · default `0.2` · range `0.0001! 0.1` · hidewhen `{ MasterLightStyle != 0 }`
- `radscale` "Radius Scale" float · default `0.1` · range `0! 1` · hidewhen `{ MasterLightStyle != 0 }`
- `LightTopHeight` "Light Top Height" float · default `0.2` · range `0.0001! 1` · hidewhen `{ MasterLightStyle != 0 }`
- `LightEmitHeight` "Light Emit Height" float · default `0.1` · range `0.0001 1` · hidewhen `{ MasterLightStyle != 0 }`
- `EmitLightBevelOn` "Emit Light Bevel On" toggle · default `0` · hidewhen `{ MasterLightStyle != 0 }`
- `EmitLightBevelDist` "Bevel Amount" float · default `0.01` · range `0! 0.1` · hidewhen `{ EmitLightBevelOn != 1 }`
- `filletshape` "Shape" ordinal · default `round` · hidewhen `{ EmitLightBevelOn != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `divisions` "Divisions" integer · default `4` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ EmitLightBevelOn != 1 }`
- `sepparm2` "Separator" separator · default ``
- `CL_LightStyle` "Light Style" ordinal · default `0` · hidewhen `{ MasterLightStyle != 2 }` · menu: 0 `0` 001, 1 `1` 002, 2 `3` 003
- `sepparm3` "Separator" separator · default ``
- `IndustrialLightOptions` "Industrial Light Options" label · default `Industrial Light Options` · hidewhen `{ MasterLightStyle != 3 }`
- `IndustrialLightStyle` "IndLight Style" ordinal · default `0` · hidewhen `{ MasterLightStyle != 3 }` · menu: 0 `0` Wall Mount 01, 1 `1` Large Security
- `LightSupportElbowHeight` "Elbow Height" float · default `0.243` · range `0 1` · hidewhen `{ IndustrialLightStyle != 0 }`
- `ElbowScaleAdjust` "Elbow Scale Adjust" float · default `0.83` · range `0! 1!` · hidewhen `{ IndustrialLightStyle != 0 }`
- `IND_MountedRotX` "Rot X" float · default `15` · range `0 10` · hidewhen `{ IndustrialLightStyle != 1 }`
- `IND_MountedRotY` "Rot Y" float · default `0` · range `0 10` · hidewhen `{ IndustrialLightStyle != 1 }`
- `IND_MountedMasterScale` "Scale " float · default `0.5` · range `0 10` · hidewhen `{ IndustrialLightStyle != 1 }`
- `sepparm4` "Separator" separator · default ``
- `ColorOptions` "Color Options" label · default ``
- `MN_WallPlateDepth` "Wall Plate Depth" float · default `0.01` · range `0.0001 1` · invisible `yes`
- `MetalColor` "Metal Color" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `EmitColor` "Emit Color" color size 3 · default `1 0.84 0.5` · range `0 1`

## Node type census

`xform` 32, `polyextrude::2.0` 22, `attribcreate::2.0` 22, `merge` 21, `groupcreate` 16, `delete` 14, `switch` 13, `subnet` 10, `groupdelete` 10, `color` 10, `output` 10, `polybevel::3.0` 10, `normal` 9, `null` 8, `convert` 7, `uvlayout::3.0` 6, `uvflatten::3.0` 6, `circle` 5, `uvunwrap` 5, `texture` 5, `attribdelete` 4, `box` 4, `tube` 4, `skin` 4, `fuse::2.0` 3, `knife` 2, `mirror` 2, `polyfill` 2, `attribwrangle` 2, `copytopoints::2.0` 2, `reverse` 1, `sphere` 1, `copyxform` 1, `add` 1, `resample` 1, `grouprange` 1, `sweep::2.0` 1, `polywire` 1, `carve` 1, `grid` 1, `divide` 1, `connectivity` 1, `groupexpression` 1, `curve::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (6 nodes, context Sop)


#### `/Classic` — `subnet`

#### `/Modern` — `subnet`

#### `/ArtDeco` — `subnet`

#### `/Industrial` — `subnet` [display, render]

#### `/switchLightType` — `switch`
- inputs: 0 ← `Modern`; 1 ← `ArtDeco`; 2 ← `Classic`; 3 ← `Industrial`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MasterLightStyle")`

#### `/output0` — `output`
- inputs: 0 ← `switchLightType`
- parms: `outputidx` = 0

### Network `/Classic` (4 nodes, context Sop)


#### `/Classic/Light_CL_001` — `subnet` [display, render]

#### `/Classic/Light_CL_OUT_001` — `null`
- inputs: 0 ← `Light_CL_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Classic/switch1` — `switch`
- inputs: 0 ← `Light_CL_OUT_001`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Classic/Light_CL_OUT` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Classic/Light_CL_001` (30 nodes, context Sop)


#### `/Classic/Light_CL_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.25 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Classic/Light_CL_001/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Classic/Light_CL_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = 0 · `inset` = 0.026 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.5 · `inset` = 0.07 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Classic/Light_CL_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `splittype` = "elements" · `dist` = 0 · `inset` = 0.018 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = -0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LightGlass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0.018 · `inset` = -0.059 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront4 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront4 · `dist` = 0.02 · `inset` = 0.044 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront5 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront5 · `dist` = 0 · `inset` = 0.081 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront5 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Classic/Light_CL_001/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront5 · `dist` = 0.35 · `inset` = 0 · `divs` = 25 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `interpolation` = "linear" · `spacing` = "curvatureadaptive" · `twistscale` = 360 · `thicknessramp2value` = 0.2222222238779068 · `twistramp1value` = 0 · `twistramp2value` = 0.517241358757019

#### `/Classic/Light_CL_001/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.044 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront6 · `outputback` = "off" · `outputsidegrp` = "off" · `thicknessramp` = 1

#### `/Classic/Light_CL_001/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0 · `divs` = 9 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `thicknessramp` = 3 · `thicknessramp2pos` = 0.5038659572601318 · `thicknessramp3pos` = 0.9961340427398682 · `thicknessramp3value` = 0

#### `/Classic/Light_CL_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Classic/Light_CL_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Classic/Light_CL_001/delete1` — `delete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3347)]: `group` = LightGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Classic/Light_CL_001/delete2` — `delete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3347)]: `group` = LightGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Classic/Light_CL_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classic/Light_CL_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Classic/Light_CL_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightMetal

#### `/Classic/Light_CL_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightEmit

#### `/Classic/Light_CL_001/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/Classic/Light_CL_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `dtldel` = *

#### `/Classic/Light_CL_001/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Classic/Light_CL_001/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `group` = @name=LightEmit · `class` = 3 · `color` = ƒ`ch("../../../EmitColorr")` ƒ`ch("../../../EmitColorg")` ƒ`ch("../../../EmitColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classic/Light_CL_001/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=LightMetal · `class` = 3 · `color` = ƒ`ch("../../../MetalColorr")` ƒ`ch("../../../MetalColorg")` ƒ`ch("../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Classic/Light_CL_001/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Classic/Light_CL_001/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `dtldel` = *

#### `/Classic/Light_CL_001/switch1` — `switch` [display, render]
- inputs: 0 ← `color2`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Classic/Light_CL_001/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Modern` (6 nodes, context Sop)


#### `/Modern/Style_01` — `subnet` [display, render]

#### `/Modern/Light_MN_OUT_001` — `null`
- inputs: 0 ← `Style_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Modern/Style_02` — `subnet`

#### `/Modern/Light_MN_OUT_002` — `null`
- inputs: 0 ← `Style_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Modern/switch1` — `switch`
- inputs: 0 ← `Light_MN_OUT_001`; 1 ← `Light_MN_OUT_002`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MN_LightStyle")`

#### `/Modern/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Modern/Style_01` (32 nodes, context Sop)

- dots: __dot1 ← tube1 0 1

#### `/Modern/Style_01/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../MN_WallPlateWidth")` ƒ`ch("../../../MN_WallPlateHeight")` ƒ`ch("../../../MN_WallPlateDepth2")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/Modern/Style_01/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_01/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../MN_StemWidth")` ƒ`ch("../../../StemHeight")` ƒ`ch("../../../StemDepth")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/Modern/Style_01/transform2` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_01/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/Modern/Style_01/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_01/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`(-ch("../tube1/radscale")*0.5)+.025` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_01/attribcreate1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightBase

#### `/Modern/Style_01/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Modern/Style_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightMetal

#### `/Modern/Style_01/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = ƒ`ch("../../../radscale")` · `height` = ƒ`ch("../../../LightTopHeight")` · `cols` = 50

#### `/Modern/Style_01/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Modern/Style_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../LightEmitHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/Modern/Style_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Modern/Style_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=385)]: `group` = extrudeFrontSeam · `grouptype` = "edges" · `offset` = ƒ`ch("../../../EmitLightBevelDist")` · `filletshape` = ƒ`ch("../../../filletshape")` · `divisions` = ƒ`ch("../../../divisions")`

#### `/Modern/Style_01/switch_BevEmitOn` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../EmitLightBevelOn")`

#### `/Modern/Style_01/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `switch_BevEmitOn`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightEmit

#### `/Modern/Style_01/merge3` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `attribcreate3`

#### `/Modern/Style_01/merge2` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `merge3`

#### `/Modern/Style_01/transform3` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_01/color1` — `color`
- inputs: 0 ← `transform3`
- parms: `group` = "@name=LightBase @name=LightMetal" · `class` = 3 · `color` = ƒ`ch("../../../MetalColorr")` ƒ`ch("../../../MetalColorg")` ƒ`ch("../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Modern/Style_01/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=LightEmit · `class` = 3 · `color` = ƒ`ch("../../../EmitColorr")` ƒ`ch("../../../EmitColorg")` ƒ`ch("../../../EmitColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Modern/Style_01/normal1` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Modern/Style_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Modern/Style_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Modern/Style_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/Modern/Style_01/switch2` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Modern/Style_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1061)]: `group1` = extrudeFrontSeam

#### `/Modern/Style_01/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_VertexColors.Emit_VertexColors'

#### `/Modern/Style_01/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = "@name=LightBase @name=LightMetal" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalOld_001.MetalOld_001'

#### `/Modern/Style_01/switch1` — `switch`
- inputs: 0 ← `groupdelete1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/Modern/Style_01/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Modern/Style_02` (7 nodes, context Sop)


#### `/Modern/Style_02/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.2 0.4 0.01 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/Modern/Style_02/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_02/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.04 0.1 0.1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/Modern/Style_02/transform2` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_02/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/Modern/Style_02/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Modern/Style_02/output0` — `output` [display, render]
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

### Network `/ArtDeco` (4 nodes, context Sop)


#### `/ArtDeco/ArtDecoLight_01` — `subnet`

#### `/ArtDeco/ArtDecoLightOut_01` — `null` [display, render]
- inputs: 0 ← `ArtDecoLight_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/switch1` — `switch`
- inputs: 0 ← `ArtDecoLightOut_01`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ArtDeco/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ArtDeco/ArtDecoLight_01` (32 nodes, context Sop)


#### `/ArtDeco/ArtDecoLight_01/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 44 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/ArtDeco/ArtDecoLight_01/knife1` — `knife`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/ArtDeco/ArtDecoLight_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = ƒ`ch("../sphere1/radx")` ƒ`ch("../sphere1/rady")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../sphere1/scale") * 0.96` · `order` = 4 · `divs` = ƒ`ch("../sphere1/rows")*2` · `arc` = "closed" · `angle` = 0 360

#### `/ArtDeco/ArtDecoLight_01/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.025 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/ArtDecoLight_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.03 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/ArtDecoLight_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ArtDeco/ArtDecoLight_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/ArtDeco/ArtDecoLight_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3

#### `/ArtDeco/ArtDecoLight_01/mirror1` — `mirror`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/ArtDecoLight_01/copy1` — `copyxform`
- inputs: 0 ← `mirror1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/ArtDeco/ArtDecoLight_01/transform2` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `group` = copyGroup1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.98 · `invertxform` = "on"

#### `/ArtDeco/ArtDecoLight_01/knife2` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/ArtDeco/ArtDecoLight_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `rad` = ƒ`ch("../sphere1/radx")` ƒ`ch("../sphere1/rady")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../sphere1/scale") * 0.96` · `order` = 4 · `divs` = ƒ`ch("../sphere1/rows")*2` · `arc` = "closed" · `angle` = 0 360

#### `/ArtDeco/ArtDecoLight_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset") * 1.25` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/ArtDecoLight_01/polyfill1` — `polyfill`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/ArtDeco/ArtDecoLight_01/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/ArtDeco/ArtDecoLight_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightEmit

#### `/ArtDeco/ArtDecoLight_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ArtDeco/ArtDecoLight_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ArtDeco/ArtDecoLight_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/ArtDeco/ArtDecoLight_01/merge2` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/ArtDeco/ArtDecoLight_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightMetal

#### `/ArtDeco/ArtDecoLight_01/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/ArtDeco/ArtDecoLight_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ArtDeco/ArtDecoLight_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/ArtDeco/ArtDecoLight_01/color1` — `color`
- inputs: 0 ← `uvlayout1`
- parms: `group` = @name=LightEmit · `class` = 3 · `color` = ƒ`ch("../../../EmitColorr")` ƒ`ch("../../../EmitColorg")` ƒ`ch("../../../EmitColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ArtDeco/ArtDecoLight_01/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=LightMetal · `class` = 3 · `color` = ƒ`ch("../../../MetalColorr")` ƒ`ch("../../../MetalColorg")` ƒ`ch("../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ArtDeco/ArtDecoLight_01/normal1` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ArtDeco/ArtDecoLight_01/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_VertexColors.Emit_VertexColors'

#### `/ArtDeco/ArtDecoLight_01/unreal_material1` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightMetal · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalOld_001.MetalOld_001'

#### `/ArtDeco/ArtDecoLight_01/switch1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/ArtDeco/ArtDecoLight_01/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Industrial` (4 nodes, context Sop)


#### `/Industrial/WallHanging_01` — `subnet` [display, render]

#### `/Industrial/LightIndustrialMounted_001` — `subnet`

#### `/Industrial/switch1` — `switch`
- inputs: 0 ← `WallHanging_01`; 1 ← `LightIndustrialMounted_001`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../IndustrialLightStyle")`

#### `/Industrial/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Industrial/WallHanging_01` (77 nodes, context Sop)

- dots: __dot1 ← resample1 0 1

#### `/Industrial/WallHanging_01/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`ch("pt2z")*0.5` · `pt2` = 0 0 ƒ`ch("../Control/LightSupportElbowHeight")` · `pt3` = 0 ƒ`ch("../Control/LightSupportElbowHeight")` ƒ`ch("pt2z")` · `pt4` = 0 ƒ`ch("pt3y")` ƒ`ch("pt3z")+.5` · `pt5` = 0 0 ƒ`ch("pt4z")` · `pt6` = 0 -0.1 ƒ`ch("pt4z")`

#### `/Industrial/WallHanging_01/transform1` — `xform`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=3618)]: `group` = "3 4" · `grouptype` = "points" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 ƒ`ch("../Control/ElbowScaleAdjust")` · `scale` = 1 · `p` = 0 0 ƒ`ch("../add3/pt3z")+(ch("../add3/pt3z")*0.5)`

#### `/Industrial/WallHanging_01/convert1` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Industrial/WallHanging_01/resample1` — `resample`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 44

#### `/Industrial/WallHanging_01/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Industrial/WallHanging_01/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Industrial/WallHanging_01/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Industrial/WallHanging_01/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Industrial/WallHanging_01/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Industrial/WallHanging_01/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Industrial/WallHanging_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../circle2/scale")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Industrial/WallHanging_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `circle1`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Industrial/WallHanging_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.02 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Industrial/WallHanging_01/sweep1` — `sweep::2.0`
- inputs: 0 ← `(__dot1)`; 1 ← `circle2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Industrial/WallHanging_01/transform3` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 7.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.011820286512374878 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.011820286512374878 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `transform3`; 2 ← `transform4`; 3 ← `transform5`

#### `/Industrial/WallHanging_01/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Industrial/WallHanging_01/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `circle1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/Industrial/WallHanging_01/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/Industrial/WallHanging_01/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 4 · `orderu` = 4

#### `/Industrial/WallHanging_01/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightMount

#### `/Industrial/WallHanging_01/normal3` — `normal`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Industrial/WallHanging_01/transform18` — `xform`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.01 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform6` — `xform`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 3 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.04 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/merge2` — `merge`
- inputs: 0 ← `transform18`; 1 ← `transform6`; 2 ← `transform7`

#### `/Industrial/WallHanging_01/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Industrial/WallHanging_01/uvtexture2` — `texture`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/Industrial/WallHanging_01/convert5` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/Industrial/WallHanging_01/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 3.63 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.12281962990760803 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.01 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/merge4` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`; 2 ← `transform9`; 3 ← `transform10`

#### `/Industrial/WallHanging_01/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/Industrial/WallHanging_01/uvtexture3` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/Industrial/WallHanging_01/convert6` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 10 · `orderu` = 4

#### `/Industrial/WallHanging_01/merge7` — `merge`
- inputs: 0 ← `convert5`; 1 ← `convert6`

#### `/Industrial/WallHanging_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Industrial/WallHanging_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Industrial/WallHanging_01/convert4` — `convert`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 4 · `orderu` = 4

#### `/Industrial/WallHanging_01/polywire1` — `polywire`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=68)]: `radius` = 0.01 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Industrial/WallHanging_01/merge9` — `merge`
- inputs: 0 ← `polyextrude1`; 1 ← `polywire1`

#### `/Industrial/WallHanging_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightCover

#### `/Industrial/WallHanging_01/normal2` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Industrial/WallHanging_01/merge3` — `merge`
- inputs: 0 ← `normal3`; 1 ← `normal2`

#### `/Industrial/WallHanging_01/uvtexture4` — `texture`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Industrial/WallHanging_01/convert3` — `convert`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert2/divu")` · `divv` = 1 · `orderu` = 4

#### `/Industrial/WallHanging_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightMainPipe

#### `/Industrial/WallHanging_01/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Industrial/WallHanging_01/carve1` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Industrial/WallHanging_01/transform11` — `xform`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.01 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.55 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.042734477669000626 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform14` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.02 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.11 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform16` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.06623192876577377 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.74 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/transform15` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/WallHanging_01/merge6` — `merge`
- inputs: 0 ← `carve1`; 1 ← `transform11`; 2 ← `transform12`; 3 ← `transform13`; 4 ← `transform14`; 5 ← `transform16`; 6 ← `transform15`

#### `/Industrial/WallHanging_01/skin4` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Industrial/WallHanging_01/uvtexture5` — `texture`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/Industrial/WallHanging_01/convert7` — `convert`
- inputs: 0 ← `uvtexture5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 10 · `orderu` = 4

#### `/Industrial/WallHanging_01/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightEmit

#### `/Industrial/WallHanging_01/normal4` — `normal`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Industrial/WallHanging_01/merge5` — `merge`
- inputs: 0 ← `normal1`; 1 ← `normal4`

#### `/Industrial/WallHanging_01/merge8` — `merge`
- inputs: 0 ← `merge3`; 1 ← `merge5`

#### `/Industrial/WallHanging_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Industrial/WallHanging_01/color1` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `group` = "@name=LightCover @name=LightMainPipe @name=LightMount" · `class` = 3 · `color` = ƒ`ch("../../../MetalColorr")` ƒ`ch("../../../MetalColorg")` ƒ`ch("../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Industrial/WallHanging_01/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=LightEmit · `class` = 3 · `color` = ƒ`ch("../../../EmitColorr")` ƒ`ch("../../../EmitColorg")` ƒ`ch("../../../EmitColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Industrial/WallHanging_01/normal5` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Industrial/WallHanging_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Industrial/WallHanging_01/switch1` — `switch`
- inputs: 0 ← `normal5`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Industrial/WallHanging_01/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1005)]: `group` = "@name=LightCover @name=LightMainPipe @name=LightMount" · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/Signage/MAT_Signs_Metal_Galv.MAT_Signs_Metal_Galv'

#### `/Industrial/WallHanging_01/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/Props/MAT_BuildingLights_01.MAT_BuildingLights_01'

#### `/Industrial/WallHanging_01/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/Industrial/WallHanging_01/output0` — `output` [display, render]
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

#### `/Industrial/WallHanging_01/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `LightSupportElbowHeight` = ƒ`ch("../../../LightSupportElbowHeight")` · `ElbowScaleAdjust` = ƒ`ch("../../../ElbowScaleAdjust")`
- spare parms: `copyinput`, `cacheinput`, `LightSupportElbowHeight`, `ElbowScaleAdjust`

### Network `/Industrial/LightIndustrialMounted_001` (82 nodes, context Sop)


#### `/Industrial/LightIndustrialMounted_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 3.0480000972747794 2.4383999109268184 · `t` = 0 2.743199944496155 0.38100001215934753 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/Industrial/LightIndustrialMounted_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.1 · `filletshape` = "round" · `divisions` = 12

#### `/Industrial/LightIndustrialMounted_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.06 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LightEmit · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Industrial/LightIndustrialMounted_001/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Industrial/LightIndustrialMounted_001/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = LightEmit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/divide1` — `divide`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/Industrial/LightIndustrialMounted_001/group1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Industrial/LightIndustrialMounted_001/transform4` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `group` = group1 · `t` = 0 0 ƒ`-ch("../polyextrude1/dist")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Industrial/LightIndustrialMounted_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/Industrial/LightIndustrialMounted_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.014 · `filletshape` = "round" · `divisions` = 2

#### `/Industrial/LightIndustrialMounted_001/group2` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Industrial/LightIndustrialMounted_001/delete3` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0.187 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Industrial/LightIndustrialMounted_001/connectivity1` — `connectivity`
- inputs: 0 ← `polyextrude3`

#### `/Industrial/LightIndustrialMounted_001/DelGroup` — `groupexpression`
- inputs: 0 ← `connectivity1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@class == 0" · `mergeop1` = "replace"

#### `/Industrial/LightIndustrialMounted_001/delete4` — `delete`
- inputs: 0 ← `DelGroup`
- parms [defaults: consensus(n=3347)]: `group` = DelGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/polyfill2` — `polyfill`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/Industrial/LightIndustrialMounted_001/DelFrontFace` — `groupcreate`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/Industrial/LightIndustrialMounted_001/delete5` — `delete`
- inputs: 0 ← `DelFrontFace`
- parms [defaults: consensus(n=3347)]: `group` = DelFrontFace · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Industrial/LightIndustrialMounted_001/EdgeBev2` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 22 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Industrial/LightIndustrialMounted_001/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = "guess" · `offset` = 0.2 · `filletshape` = "round" · `divisions` = 12

#### `/Industrial/LightIndustrialMounted_001/null1` — `null`
- inputs: 0 ← `group2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial/LightIndustrialMounted_001/Seam2` — `groupcreate`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p119-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-155-154-153-152-151-150-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-119 p194-195-196-197-198-199-200-201-202-203-204-205-206-207-156-157-158-159-160-161-162-163-164-165-166-167-168-169-170-171-172-173-174-175-176-177-178-179-180-181-182-183-184-185-186-187-188-189-190-191-192-193-194 p118-39 p118-273-274-275-276-277-66-662-661-660-659-658-195 p119-38 p119-278-279-280-281-282-67-657-656-655-654-653-194 p131-26 p131-338-339-340-341-342-79-597-596-595-594-593-182 p132-25 p132-343-344-345-346-347-80-592-591-590-589-588-181 p144-13 p144-403-404-405-406-407-92-532-531-530-529-528-169 p0-105-208-209-210-211-212-52-727-726-725-724-723-156 p145-12 p145-408-409-410-411-412-93-527-526-525-524-523-168" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/LightIndustrialMounted_001/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `Seam2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/Industrial/LightIndustrialMounted_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvflatten2`
- parms: `primdel` = class

#### `/Industrial/LightIndustrialMounted_001/null2` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Industrial/LightIndustrialMounted_001/Seam3` — `groupcreate`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p620-619-618-617-616-615-614-613-612-611-610-609-608-607-606-605-604-603-602-601-600-599-598-597-596-595-594-593-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-623-622-621-620 p373-372-371-370-369-368-367-366-365-364-415-414-413-412-411-410-409-408-407-406-405-404-403-402-401-400-399-398-397-396-395-394-393-392-391-390-389-388-387-386-385-384-383-382-381-380-379-378-377-376-375-374-373 p611-378-91-351-222-8-299-482-182-455-534-183-611 p623-366-103-363-210-9-311-470-206-467-522-207-623 p529-528-527-526-525-524-523-522-521-520-571-570-569-568-567-566-565-564-563-562-561-560-559-558-557-556-555-554-553-552-551-550-549-548-547-546-545-544-543-542-541-540-539-538-537-536-535-534-533-532-531-530-529 p460-459-458-457-456-455-454-453-452-451-450-449-448-447-446-445-444-443-442-441-440-439-438-437-436-435-434-433-432-431-430-429-428-427-426-425-424-423-422-421-420-419-418-417-416-467-466-465-464-463-462-461-460 p478-477-476-475-474-473-472-471-470-469-468-519-518-517-516-515-514-513-512-511-510-509-508-507-506-505-504-503-502-501-500-499-498-497-496-495-494-493-492-491-490-489-488-487-486-485-484-483-482-481-480-479-478 p509-272-5-249-324-64-405-584-129-561-428-128-509 p260-469-104-416-521-107-572-365-52-312-209-4-260 p273-272-271-270-269-268-267-266-265-264-263-262-261-260-311-310-309-308-307-306-305-304-303-302-301-300-299-298-297-296-295-294-293-292-291-290-289-288-287-286-285-284-283-282-281-280-279-278-277-276-275-274-273 p248-325-65-404-585-131-560-429-130-508-273-6-248 p236-337-77-392-597-155-548-441-154-496-285-7-236 p610-379-90-350-223-11-298-483-180-454-535-181-610 p598-391-78-338-235-10-286-495-156-442-547-157-598" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/LightIndustrialMounted_001/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `Seam3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/Industrial/LightIndustrialMounted_001/merge1` — `merge`
- inputs: 0 ← `null2`; 1 ← `uvflatten3`

#### `/Industrial/LightIndustrialMounted_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Industrial/LightIndustrialMounted_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightBody

#### `/Industrial/LightIndustrialMounted_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Industrial/LightIndustrialMounted_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Industrial/LightIndustrialMounted_001/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightEmit

#### `/Industrial/LightIndustrialMounted_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "x" · `cap` = "on" · `t` = 1.7341691255569458 3.352800130844116 -1.2192000150680542 · `rad` = 0.5 0.5 · `radscale` = 0.2591 · `height` = 0.5137412548065186 · `cols` = 24

#### `/Industrial/LightIndustrialMounted_001/group3` — `groupcreate`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Industrial/LightIndustrialMounted_001/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/EdgeBev3` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Industrial/LightIndustrialMounted_001/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 1

#### `/Industrial/LightIndustrialMounted_001/Seam4` — `groupcreate`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69-68-67-66-65 p33-32-31-30-29-28-27-26-25-24-47-46-45-44-43-42-41-40-39-38-37-36-35-34-33 p12-62-35 p50-0 p50-47" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/LightIndustrialMounted_001/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `Seam4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/Industrial/LightIndustrialMounted_001/mirror1` — `mirror`
- inputs: 0 ← `uvflatten4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Industrial/LightIndustrialMounted_001/groupdelete4` — `groupdelete`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Industrial/LightIndustrialMounted_001/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightRotatorsX

#### `/Industrial/LightIndustrialMounted_001/merge2` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `attribcreate3`; 2 ← `attribcreate4`

#### `/Industrial/LightIndustrialMounted_001/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "polygon" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `enablebezierops` = "off" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEEKwQLdmVydGV4Y291bnQmBBEEKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMDktMTEgMTE6MTk6MjAmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBh4W6r8eFuo/HhZqPx4WakAgpCWjYH2lIisQEXByaW1jb3VudF9zdW1tYXJ5JhAnFCAgICAgICAgICAxIFBvbHlnb24KKxERYXR0cmlidXRlX3N1bW1hcnkmESdIICAgICAxIHBvaW50IGF0dHJpYnV0ZXM6CVAKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOglfX3JvdW5kZWRjb3JuZXJwdHMKKxINZ3JvdXBfc3VtbWFyeSYSJyEgICAgIDEgcG9pbnQgZ3JvdXBzOgkJX19hdXRvX3B0cwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASBAAAAQACAAMAXV0rFgphdHRyaWJ1dGVzJhZbKxcPcG9pbnRhdHRyaWJ1dGVzJhdbW1srGAVzY29wZSYYKxkGcHVibGljJhkrGgR0eXBlJhorGwdudW1lcmljJhsrHARuYW1lJhwrHQFQJh0rHgdvcHRpb25zJh57Jhp7JhorHwZzdHJpbmcmHysgBXZhbHVlJiArIQVwb2ludCYhfX1dWysiBHNpemUmIhEDKyMHc3RvcmFnZSYjKyQIZnByZWFsMzImJCslCGRlZmF1bHRzJiVbJiIRASYjKyYIZnByZWFsNjQmJisnBnZhbHVlcyYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQrKAhwYWdlc2l6ZSYoEgAEKykLcmF3cGFnZWRhdGEmKUAZDB4W6r8eFmpAAAAAAB4W6r8eFmo/AAAAAB4W6j8eFmo/IKQlox4W6j8eFmpAYH2lIl1dXV0rKhBnbG9iYWxhdHRyaWJ1dGVzJipbW1smGCYZJhomHyYcKysSX19yb3VuZGVkY29ybmVycHRzJismHnt9XVsmIhEBJiMrLAVpbnQzMiYsKy0Hc3RyaW5ncyYtW10mFVsmIhEBJiMmLCYoEgAEKy4RY29uc3RhbnRwYWdlZmxhZ3MmLltAEAEBAAAAXSYpQBMB/////11dXV1dKy8KcHJpbWl0aXZlcyYvW1tbJhorMANjX3ImMF1bKzEDc192JjERACsyA25fcCYyEQErMwNuX3YmM0ARAQRdXV0rNAtwb2ludGdyb3VwcyY0W1tbJhwrNQpfX2F1dG9fcHRzJjVdWys2CXNlbGVjdGlvbiY2Wys3CXVub3JkZXJlZCY3Wys4Amk4JjhAEQQAAAAAXV1dXV0nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEHKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMDktMTEgMTE6MTk6MjAmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8s4BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5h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dGhwdHMgLT4gU01PT1RIUFRTJmMrZBJhdXRvcHRzIC0+IEFVVE9QVFMmZCtlIHJvdW5kY29ybmVycHRzIC0+IFJPVU5EQ09STkVSUFRTJmUrZipjb25zdHJhaW5zdHJhaWdodGVuIC0+IENPTlNUUkFJTlNUUkFJR0hURU4mZitnHGludGVycG1ldGhvZCAtPiBJTlRFUlBNRVRIT0QmZytoHmNvbnZlcnRjdXJ2ZXMgLT4gQ09OVkVSVENVUlZFUyZoK2kec29mdHRyYW5zZm9ybSAtPiBTT0ZUVFJBTlNGT1JNJmkraiRzb2Z0dHJhbnNmb3JtcmFkIC0+IFNPRlRUUkFOU0ZPUk1SQUQmaitrFnRyYW5zbGF0ZSAtPiBUUkFOU0xBVEUmaytsEHJvdGF0ZSAtPiBST1RBVEUmbCttDnNjYWxlIC0+IFNDQUxFJm0rbiBwaXZvdHRyYW5zbGF0ZSAtPiBQSVZPVFRSQU5TTEFURSZuK28acGl2b3Ryb3RhdGUgLT4gUElWT1RST1RBVEUmbytwFmhhbmRsZXB0cyAtPiBIQU5ETEVQVFMmcCtxGmhhbmRsZXAwcG9zIC0+IEhBTkRMRVAwUE9TJnErchpoYW5kbGVwMXBvcyAtPiBIQU5ETEVQMVBPUyZyK3MaaGFuZGxlcDJwb3MgLT4gSEFORExFUDJQT1Mmcyt0FnBsYW5lb3JpZyAtPiBQTEFORU9SSUcmdCt1FHBsYW5lbm1sIC0+IFBMQU5FTk1MJnUrdhhhdXRvYmV6aWVyIC0+IEFVVE9CRVpJRVImdit3KHNlZ21lbnRiZXppZXJjbG9zZSAtPiBTRUdNRU5UQkVaSUVSQ0xPU0Umd10mE1smIBEfJiEmKiYmEgAEJidbQBABAQAAAF0mKEATHwAAAAABAAAAAgAAAAMAAAAEAAAABQAAAAYAAAAHAAAACAAAAAkAAAAKAAAACwAAAAwAAAANAAAADgAAAA8AAAAQAAAAEQAAABIAAAATAAAAFAAAABUAAAAWAAAAFwAAABgAAAAZAAAAGgAAABsAAAAcAAAAHQAAAB4AAABdXV1dXSt4CnByaW1pdGl2ZXMmeFtdJwVpbmRleFsnDmludGVnZXJlbnRyaWVze30nDXN0cmluZ2VudHJpZXN7fScRaW50ZWdlcmtleWVudGlyZXN7fScQc3RyaW5na2V5ZW50cmllc3t9XScNaW5kZXhwb3NpdGlvbhRmAAAAAAAAAF0= · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/Industrial/LightIndustrialMounted_001/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.3514 · `filletshape` = "round" · `divisions` = 6

#### `/Industrial/LightIndustrialMounted_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Industrial/LightIndustrialMounted_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.6 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Industrial/LightIndustrialMounted_001/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=385)]: `group` = "p16-3 p32-35 p0-31 p63-62" · `grouptype` = "edges" · `offset` = 0.13 · `filletshape` = "round" · `divisions` = 12

#### `/Industrial/LightIndustrialMounted_001/EdgeBev5` — `groupcreate`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Industrial/LightIndustrialMounted_001/polybevel8` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev5 · `grouptype` = "guess" · `offset` = 0.019 · `filletshape` = "round" · `divisions` = 1

#### `/Industrial/LightIndustrialMounted_001/Seam1` — `groupcreate`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p88-87-86-85-84-83-82-81-80-159-158-157-156-155-154-153-152-151-150-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-119-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-92-91-90-89-88 p307-306-305-304-303-302-301-300-299-298-297-296-295-294-293-292-291-290-289-288-287-286-285-284-283-282-281-280-279-278-277-276-275-274-273-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-251-250-249-248-247-246-245-244-243-242-241-240-319-318-317-316-315-314-313-312-311-310-309-308-307 p127-88-73-168-313-274-207-34-127 p128-87-74-167-314-273-208-33-128 p134-81-0-161-240-267-214-27-134 p121-94 p121-40-201-280-307-174-67-94 p160-1-80 p241-160 p13-228-253 p148-13 p227-14-147 p254-227 p26-215-266 p135-26 p200-41-120 p281-200 p53-188-293 p108-53 p187-54-107 p294-187 p66-175-306 p95-66" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/LightIndustrialMounted_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `Seam1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/Industrial/LightIndustrialMounted_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Industrial/LightIndustrialMounted_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightBodySupport

#### `/Industrial/LightIndustrialMounted_001/transform5` — `xform`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.04999995231628418 -0.9166361689567566 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Industrial/LightIndustrialMounted_001/XFormBody` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = ƒ`ch("../../../IND_MountedRotX")` 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 3.352800130844116 -1.2192000150680542

#### `/Industrial/LightIndustrialMounted_001/merge3` — `merge`
- inputs: 0 ← `transform5`; 1 ← `XFormBody`

#### `/Industrial/LightIndustrialMounted_001/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0.5392128229141235 -1.2192000150680542 · `rad` = 0.5 0.5 · `radscale` = 0.5 · `height` = 1.078425645828247 · `cols` = 24

#### `/Industrial/LightIndustrialMounted_001/tube3` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 -0.05095350893680006 -1.2192000150680542 · `rad` = 0.5 0.5 · `radscale` = 1 · `height` = 0.10190701778046787 · `cols` = ƒ`ch("../tube2/cols")`

#### `/Industrial/LightIndustrialMounted_001/merge6` — `merge`
- inputs: 0 ← `tube2`; 1 ← `tube3`

#### `/Industrial/LightIndustrialMounted_001/group4` — `groupcreate`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/Industrial/LightIndustrialMounted_001/delete8` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Industrial/LightIndustrialMounted_001/EdgeBev4` — `groupcreate`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Industrial/LightIndustrialMounted_001/polybevel7` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev4 · `grouptype` = "guess" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 1

#### `/Industrial/LightIndustrialMounted_001/Seam5` — `groupcreate`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p52-51-50-49-48-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52 p18-92-53 p101-100-99-98-97-96-119-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101 p141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-143-142-141 p42-140-101 p6-80-65 p30-128-113 p81-80-79-78-77-76-75-74-73-72-95-94-93-92-91-90-89-88-87-86-85-84-83-82-81" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Industrial/LightIndustrialMounted_001/uvflatten5` — `uvflatten::3.0`
- inputs: 0 ← `Seam5`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/Industrial/LightIndustrialMounted_001/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvflatten5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Industrial/LightIndustrialMounted_001/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightMainSupport

#### `/Industrial/LightIndustrialMounted_001/merge4` — `merge`
- inputs: 0 ← `merge3`; 1 ← `attribcreate5`

#### `/Industrial/LightIndustrialMounted_001/transform7` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Industrial/LightIndustrialMounted_001/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 1.2192000150680542 · `r` = 0 ƒ`ch("../../../IND_MountedRotY")` 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 -1.2192000150680542

#### `/Industrial/LightIndustrialMounted_001/normal1` — `normal`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Industrial/LightIndustrialMounted_001/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sy")` · `scale` = ƒ`ch("../../../IND_MountedMasterScale")`

#### `/Industrial/LightIndustrialMounted_001/color1` — `color`
- inputs: 0 ← `transform1`
- parms: `group` = "@name=LightBody @name=LightBodySupport @name=LightMainSupport @name=LightRotatorsX" · `color` = ƒ`ch("../../../MetalColorr")` ƒ`ch("../../../MetalColorg")` ƒ`ch("../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Industrial/LightIndustrialMounted_001/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=LightEmit · `color` = ƒ`ch("../../../EmitColorr")` ƒ`ch("../../../EmitColorg")` ƒ`ch("../../../EmitColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Industrial/LightIndustrialMounted_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Industrial/LightIndustrialMounted_001/switch1` — `switch`
- inputs: 0 ← `color2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UVLayoutOn")`

#### `/Industrial/LightIndustrialMounted_001/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
