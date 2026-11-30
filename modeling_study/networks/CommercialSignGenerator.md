# CommercialSignGenerator 4.8 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.CommercialSignGenerator.4.8.hda`
- extracted: `C:/abtmp/mx/CommercialSignGenerator_4.8/AB_8_8Sop_1CommercialSignGenerator_8_84.8`
- operator: `AB::CommercialSignGenerator::4.8` label "Commercial Signs"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `Contents.gz`, `CreateScript`, `InternalFileOptions`, `IconSVG`, `ViewerStateName.orig`, `ExtraFileOptions`, `HDA_SignMaker.svg`
- node count (incl. root, excl. locked nested HDA contents): 1294
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `CreateType` "Create Type" ordinal · default `0` · menu: 0 `0` Sign, 1 `1` Neon Text, 2 `2` Arrows
- `AddUVLayout` "UV Layout" toggle · default `0`
- `AddUVLayoutSepBBFront` "UV Layout Front Sign" toggle · default `0`
- `AddLightmapUVs` "Add Lightmaps" toggle · default `0`
- `DCCEngine` "Engine" ordinal · default `0` · hidewhen `{ AddLightmapUVs != 1 }` · menu: 0 `0` Unreal Engine, 1 `1` Unity, 2 `2` USD
- `VisUVs` "UV Quickshade" toggle · default `0`
- `AddNameAndPack` "Name & Pack" toggle · default `0`
- `PrepUSD` "USD Prep" toggle · default `0`
- `DelMatPaths` "Delete Material Paths" toggle · default `0`
- `ColorMaterialID` "Material ID Color" toggle · default `0`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `sepparm16` "Separator" separator · default ``
- `labelparm3` "Heading" label · default `Sign Options`
- `CommercialSignType` "Sign Type" ordinal · default `0` · menu: 0 `0` Side Mounted, 1 `1` Pole Mounted
- `SignShapeStyle` "Sign Shape Style" ordinal · default `0` · menu: 0 `0` Rectangle with Circle, 1 `1` Circle, 2 `2` Chevron, 3 `3` Rectangular
- `PoleShape` "Pole Shape" ordinal · default `0` · hidewhen `{ CommercialSignType != 1 }` · menu: 0 `0` Circle, 1 `1` Square, 2 `1` Ibeam
- `SideSupportLength` "Side Support Length" float · default `1.5` · range `0.1 4`
- `SideSupportSize` "Side Support Size" float · default `0.14` · range `0.0001! 1`
- `AddBracketBolts` "Add Bolts" toggle · default `1`
- `PoleHeight` "Pole Height" float · default `6` · range `0.01! 10` · hidewhen `{ CommercialSignType != 1 }`
- `PoleSize` "Pole Size" float · default `0.25` · range `0 10` · hidewhen `{ CommercialSignType != 1 }`
- `sepparm17` "Separator" separator · default `` · hidewhen `{ SignShapeStyle != 0 }`
- `TextOptions` "Text Options" label · default ``
- `AddMainText` "Add Main Text" toggle · default `1`
- `NeonText` "Neon Text" toggle · default `1` · hidewhen `{ AddMainText != 1 }`
- `AddCasingNeon` "Add Casing Neon" toggle · default `1`
- `MainTextFont` "Font" file · default `Arial Bold` · hidewhen `{ AddMainText != 1 }` · scripted menureplace: `opmenu -l -a SignShapes/Shape_001/font1 file`
- `SignMainText` "Text" string · default `OPEN
` · hidewhen `{ AddMainText != 1 }`
- `MainFontLOD` "Font Detail" float · default `1` · range `0.001! 5` · hidewhen `{ AddMainText != 1 }`
- `TextScale` "Text Scale" float · default `1` · range `0 2` · hidewhen `{ AddMainText != 1 }`
- `sepparm` "Separator" separator · default ``
- `ShapeOneOptions` "Rectangle with Circle" label · default `Rectangle with Circle` · hidewhen `{ SignShapeStyle != 0 }`
- `CircleRadius` "Circle Radius" float · default `1` · range `0 10` · hidewhen `{ SignShapeStyle != 0 }`
- `SideExtend` "Extend Sides" float · default `2` · range `0! 4` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001CornerRadius` "Corner Radius" float · default `0.2` · range `0! 1` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001Depth` "Sign Depth" float · default `0.2` · range `0.0001! 1` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001CasingEdge` "Casing Edge" float · default `0.1` · range `0.0001! 1` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001CasingInset` "Casing Inset" float · default `-0.06` · range `-0.5 0.5` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001SignFace` "Sign Face" color size 3 · default `0.75 0.75 0.75` · range `0 1` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001CasingColor` "Casing Color" color size 3 · default `0.4 0.4 0.4` · range `0 1` · hidewhen `{ SignShapeStyle != 0 }`
- `Sign001NeonColor` "Neon Color" color size 3 · default `1 0.317 0` · range `0 1` · hidewhen `{ SignShapeStyle != 0 }`
- `sepparm18` "Separator" separator · default ``
- `AddNeon` "Add Neon" toggle · default `1`
- `ShapeTwoOptions` "Circle" label · default `Circle` · hidewhen `{ SignShapeStyle != 1 }`
- `Sign002Resolution` "Sign Resolution" integer · default `100` · range `3! 100` · hidewhen `{ SignShapeStyle != 1 }`
- `Sign002Scale` "Sign Scale" float · default `1` · range `0.001! 10` · hidewhen `{ SignShapeStyle != 1 }`
- `SignCircleThickness` "Sign Thickness" float · default `0.4` · range `-1 1`
- `SignCircleCasingEdge` "Casing Edge" float · default `0.05` · range `1e-06! 1`
- `CentruCutsOn` "Center Cuts On" toggle · default `1`
- `CenterCutSize` "Center Cut Size" float · default `0.1` · range `0 10`
- `SignRoundFaceColor` "Main Sign" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `SignRoundCasinColor` "Casing" color size 3 · default `0.1 0.1 0.1` · range `0 1`
- `SignRoundCasinNeonColor` "Casing Neon" color size 3 · default `0 1 1` · range `0 1`
- `SignCircleGraphicBand1` "Graphic Band One" color size 3 · default `0.049 0.1225 0.196` · range `0 1`
- `SignCircleGraphicBand2` "Graphic Band Two" color size 3 · default `0 0.25 0.5` · range `0 1`
- `SignCircleGraphicBand3` "Graphic Band Three" color size 3 · default `0 0.5 1` · range `0 1`
- `sepparm20` "Separator" separator · default ``
- `ShapeThreeOptions` "Chevron" label · default `Chevron` · hidewhen `{ SignShapeStyle != 2 }`
- `SignThickness` "Sign Thickness" float · default `0.4` · range `-1 1` · hidewhen `{ SignShapeStyle != 2 }`
- `TransformTopSign003` "Transform Top" float · default `0.5` · range `-1 1` · hidewhen `{ SignShapeStyle != 2 }`
- `TransformBottomSign003` "Transform Bottom" float · default `0.5` · range `-1 1` · hidewhen `{ SignShapeStyle != 2 }`
- `SignChevronFaceColor` "Main Sign" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ SignShapeStyle != 2 }`
- `SignChevronCasingColor` "Casing" color size 3 · default `0.05 0.05 0.05` · range `0 1` · hidewhen `{ SignShapeStyle != 2 }`
- `SignTextSolidColor` "Text Color" color size 3 · default `0.05 0.05 0.05` · range `0 1` · hidewhen `{ SignShapeStyle != 2 }`
- `SignTextNeonColor` "Text Color" color size 3 · default `1 0.317 0` · range `0 1` · hidewhen `{ SignShapeStyle != 2 }`
- `sepparm22` "Separator" separator · default ``
- `sepparm21` "Separator" separator · default ``
- `font1_file` "font1 Font" file · default `BankGothic Lt BT` · hidewhen `{ CreateType != 1 }` · scripted menureplace: `opmenu -l -a CreateNeonText/font1 file`
- `font1_text` "font1 Text" string · default `SLAB CITY   ` · hidewhen `{ CreateType != 1 }`
- `sepparm19` "Separator" separator · default ``
- `AddArrowHead` "Add Arrow Head" toggle · default `1`
- `ArrowStyle` "Arrow Style" ordinal · default `0` · menu: 0 `0` Elbow, 1 `1` Straight
- `AddNeon2` "Add Neon" toggle · default `1` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowSide` "Arrow Side" ordinal · default `0` · hidewhen `{ ArrowStyle != 0 }` · menu: 0 `0` left, 1 `1` Right
- `ArrowLegHeight` "Arrow Leg Height" float · default `2` · range `0.1! 6` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowLegDepth` "Arrow Leg Depth" float · default `1` · range `0.1! 6` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowLegWidth` "Arrow Leg Width" float · default `0.5` · range `0.1! 6` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowHeadDepth` "Arrow Head Depth" float · default `0.5` · range `0.1! 6` · hidewhen `{ ArrowStyle != 0 }`
- `NeonDiam` "Arrow Neon Tube Diam" float · default `0.02` · range `0.001! 1` · hidewhen `{ ArrowStyle != 0 }`
- `MainSignDepth` "Sign Depth" float · default `0.2` · range `0.01! 1` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowCasingEdge` "Arrow Casing Edge" float · default `0.02` · range `0.001! 1` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowInnerRadius` "Arrow Inner Radius" float · default `0.25` · range `0 2` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowRadiusDivs` "Arrow Rad Div" integer · default `12` · range `1! 20` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowSheer` "Arrow Sheer" float · default `0` · range `0! 0.4` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowScale` "Arrow Scale" float · default `1` · range `0 10` · hidewhen `{ ArrowStyle != 0 }`
- `AddCasingBevels` "Add Casing Bevels" toggle · default `1` · hidewhen `{ ArrowStyle != 0 }`
- `CasingBevelDist` "Casing Bevel Dist" float · default `0.01` · range `0! 1` · hidewhen `{ ArrowStyle != 0 }`
- `CasingBevelShape` "Casing Bevel Shape" ordinal · default `chamfer` · hidewhen `{ ArrowStyle != 0 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `CasingBevelsDivisions` "Casing Bevel Div" integer · default `1` · range `1! 20` · hidewhen `{ ArrowStyle != 0 }`
- `ArrowNeonColor` "Arrow Neon Color" color size 3 · default `1 0 0` · range `0 1` · hidewhen `{ ArrowStyle != 0 }`
- `sepparm2` "Separator" separator · default `` · hidewhen `{ ArrowStyle != 1 }`
- `ArrowStraightMidLength` "Arrow Mid Length" float · default `2` · range `0 10` · hidewhen `{ ArrowStyle != 1 }`
- `ArrowFinHeight` "Arrow Fin Height" float · default `0.4` · range `0 10`
- `ArrowHeadLength` "Arrow Head Length" float · default `1.5` · range `0 10`
- `ArrowStraightCasingColor` "Casing" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ ArrowStyle != 1 }`
- `StraightArrowColor` "Arrow Faces" ramp_rgb · default `2` · range `1! 10` · hidewhen `{ ArrowStyle != 1 }`
- `second_angle_translater` "Translate Scalar" float · default `0.5` · range `0 2` · invisible `yes`

## Node type census

`xform` 125, `delete` 95, `merge` 90, `null` 86, `groupcreate` 74, `polyextrude::2.0` 64, `color` 55, `switch` 47, `attribcreate::2.0` 47, `uvunwrap` 40, `groupdelete` 36, `object_merge` 35, `subnet` 34, `output` 31, `add` 26, `fuse::2.0` 22, `knife` 20, `polybevel::3.0` 19, `attribwrangle` 19, `convert` 17, `fuse` 17, `normal` 13, `uvtransform::2.0` 13, `reverse` 11, `carve` 11, `polybevel::2.0` 11, `polywire` 10, `skin` 10, `material` 10, `ends` 9, `grid` 8, `copytopoints::2.0` 8, `resample` 8, `blast` 8, `divide` 7, `circle` 7, `font` 7, `edit` 7, `principledshader::2.0` 7, `boolean::2.0` 6, `over` 6, `curve` 6, `box` 6, `polysplit::2.0` 6, `polyfill` 5, `attribdelete` 5, `uvlayout::3.0` 5, `geometry` 5, `composite` 5, `mirror` 4, `texture` 4, `attribpromote` 4, `block_end` 4, `block_begin` 4, `bound` 3, `AB::HardwareMaker::2.0` 3, `file` 3, `copyxform` 2, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `uvcoords::2.0` 2, `cop2net` 2, `shape` 2, `multiply` 2, `uvflatten::3.0` 2, `tube` 2, `dissolve::2.0` 2, `connectivity` 2, `polybridge` 2, `grouprename` 1, `rampparm` 1, `sphere` 1, `line` 1, `copytopoints` 1, `grouprange` 1, `polyexpand2d` 1, `sweep` 1, `polystitch` 1, `join` 1, `blur` 1, `edge` 1, `dilateerode` 1, `cornerramp` 1, `matnet` 1, `surfacecolor::3.0` 1, `labs::straight_skeleton_2D` 1, `refine` 1, `polypath` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×3
- `labs::straight_skeleton_2D` ×1

## Networks

### Network `/ (asset root)` (16 nodes, context Sop)


#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `metal_ext_thickness` = 0.17999999999999999
- spare parms: `copyinput`, `cacheinput`, `metal_ext_thickness`, `chamfer_size`

#### `/CommercialSigns` — `subnet`

#### `/CreateNeonText` — `subnet`

#### `/Arrows` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `CommercialSigns`; 1 ← `CreateNeonText`; 2 ← `Arrows`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../CreateType")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CurveTypes` — `subnet`

#### `/Parts` — `subnet`

#### `/SignShapes` — `subnet`

#### `/CreatePoles` — `subnet`

#### `/PoleOut` — `null`
- inputs: 0 ← `CreatePoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ImageProcessing` — `cop2net`
- parms [defaults: consensus(n=3)]: `usecoppath` = "off" · `coppath` = "" · `frame` = ƒ`$F` · `planemask` = * · `method` = "mesh" · `plane` = "xy" · `sampling` = "center" · `t` = 0 0 0 · `scale` = 1 · `visualize` = "on" · `visrange` = 0 1

#### `/mats` — `matnet`

#### `/PoleAttachPtOut` — `null`
- inputs: 0 ← `CreatePoles` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSideMount` — `subnet`

#### `/SideMountOut` — `null`
- inputs: 0 ← `CreateSideMount`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CommercialSigns` (7 nodes, context Sop)


#### `/CommercialSigns/AssembleSidemountedSign` — `subnet`

#### `/CommercialSigns/SideMountedSignsOut` — `null`
- inputs: 0 ← `AssembleSidemountedSign`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CommercialSigns/AssemblePoleMountedSigns` — `subnet`

#### `/CommercialSigns/PoleMountedSignsOut` — `null`
- inputs: 0 ← `AssemblePoleMountedSigns`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CommercialSigns/switch1` — `switch`
- inputs: 0 ← `SideMountedSignsOut`; 1 ← `PoleMountedSignsOut`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CommercialSignType")`

#### `/CommercialSigns/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CommercialSigns/subnet1` — `subnet`

### Network `/CommercialSigns/AssembleSidemountedSign` (43 nodes, context Sop)

- dots: __dot1 ← Injest 0 1; __dot2 ← Injest 0 1; __dot3 ← (__dot2) 0 1; __dot4 ← Injest 0 1

#### `/CommercialSigns/AssembleSidemountedSign/MainShapeIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_001

#### `/CommercialSigns/AssembleSidemountedSign/normal1` — `normal`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CommercialSigns/AssembleSidemountedSign/MainShapeIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_002

#### `/CommercialSigns/AssembleSidemountedSign/MainShapeIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_003

#### `/CommercialSigns/AssembleSidemountedSign/MainShapeIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_004

#### `/CommercialSigns/AssembleSidemountedSign/switch1` — `switch`
- inputs: 0 ← `MainShapeIn`; 1 ← `MainShapeIn1`; 2 ← `MainShapeIn2`; 3 ← `MainShapeIn3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../SignShapeStyle")`

#### `/CommercialSigns/AssembleSidemountedSign/Injest` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CommercialSigns/AssembleSidemountedSign/OutToArrow` — `null`
- inputs: 0 ← `Injest`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow` — `subnet`
- inputs: 0 ← `OutToArrow`

#### `/CommercialSigns/AssembleSidemountedSign/transform4` — `xform`
- inputs: 0 ← `AddArrow`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/transform5` — `xform`
- inputs: 0 ← `AddArrow`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.25 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/transform6` — `xform`
- inputs: 0 ← `AddArrow`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.29999999999999999 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/switch3` — `switch`
- inputs: 0 ← `transform4`; 1 ← `transform5`; 2 ← `transform6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../SignShapeStyle")`

#### `/CommercialSigns/AssembleSidemountedSign/merge1` — `merge`
- inputs: 0 ← `normal1`; 1 ← `switch3`

#### `/CommercialSigns/AssembleSidemountedSign/switchAddArrow` — `switch`
- inputs: 0 ← `(__dot3)`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddArrowHead")`

#### `/CommercialSigns/AssembleSidemountedSign/transform8` — `xform`
- inputs: 0 ← `switchAddArrow`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.20000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CommercialSigns/AssembleSidemountedSign/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SideMountOut

#### `/CommercialSigns/AssembleSidemountedSign/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = PointLeft · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CommercialSigns/AssembleSidemountedSign/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `groupdelete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CommercialSigns/AssembleSidemountedSign/transform7` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/merge2` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform7`

#### `/CommercialSigns/AssembleSidemountedSign/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CommercialSigns/AssembleSidemountedSign/delete2` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = "PointBottom PointLeft PointRight PointTop" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CommercialSigns/AssembleSidemountedSign/transform3` — `xform`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CommercialSigns/AssembleSidemountedSign/transform1` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/delete3` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=SignBack @name=SignFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/delete8` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Neon · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/delete7` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Neon · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=*Neon · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CommercialSigns/AssembleSidemountedSign/switch4` — `switch`
- inputs: 0 ← `delete7`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddUVLayout")`

#### `/CommercialSigns/AssembleSidemountedSign/merge4` — `merge`
- inputs: 0 ← `delete8`; 1 ← `switch4`

#### `/CommercialSigns/AssembleSidemountedSign/delete4` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=SignBack @name=SignFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CommercialSigns/AssembleSidemountedSign/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `group` = @name=SignBack · `t` = 1 0 0 · `s` = 1 1 1

#### `/CommercialSigns/AssembleSidemountedSign/merge3` — `merge`
- inputs: 0 ← `merge4`; 1 ← `uvtransform2`

#### `/CommercialSigns/AssembleSidemountedSign/null2` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CommercialSigns/AssembleSidemountedSign/material1` — `material`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=77)]: `num_materials` = 4 · `group1` = "@name=SignBack @name=SignFront" · `shop_materialpath1` = ../../../mats/SignFaces · `group2` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=SideMountStructure @name=SignArrowCasing @name=SignFrame" · `shop_materialpath2` = ../../../mats/SignMetal · `group3` = "@name=Neon @name=SignArrowNeon" · `shop_materialpath3` = ../../../mats/Emits · `group4` = "" · `shop_materialpath4` = ""

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials` — `subnet`
- inputs: 0 ← `null2`

#### `/CommercialSigns/AssembleSidemountedSign/switch2` — `switch`
- inputs: 0 ← `material1`; 1 ← `CreateUnrealMaterials`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CommercialSigns/AssembleSidemountedSign/output0` — `output` [display, render]
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

### Network `/CommercialSigns/AssembleSidemountedSign/AddArrow` (15 nodes, context Sop)

- dots: __dot1 ← ArrowIn 0 1

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/ArrowIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../SignShapes/ArrowOut

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform2` — `xform` [display, render]
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.40000000000000002 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../../ArrowScale")`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform3` — `xform`
- inputs: 0 ← `ArrowIn`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 180 -90 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../../ArrowScale")`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform5` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform4` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/switch3` — `switch`
- inputs: 0 ← `transform2`; 1 ← `transform4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../ArrowStyle")`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = PointRight · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = PointLeft · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/switch2` — `switch`
- inputs: 0 ← `delete2`; 1 ← `delete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../ArrowSide")`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = PointBottom · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/switch1` — `switch`
- inputs: 0 ← `switch2`; 1 ← `delete3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../ArrowStyle")`

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch3`; 1 ← `groupdelete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform1` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssembleSidemountedSign/AddArrow/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials` (9 nodes, context Sop)


#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = "@name=SignArrowCasing @name=SignFrame @name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=SideMountStructure" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_03.Metal_Galvanized_03'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignArrowNeon · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material3` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = "@name=SignBack @name=SignFront" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignArrowNeon · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material4` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material2`
- parms [defaults: consensus(n=1005)]: `group` = "@name=SignBack @name=SignFront" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Signs/Emit_SignFacesRound_001.Emit_SignFacesRound_001'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material6` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignArrowNeon · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/unreal_material5` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material6`
- parms [defaults: consensus(n=1005)]: `group` = "@name=SignBack @name=SignFront" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/switch1` — `switch`
- inputs: 0 ← `unreal_material3`; 1 ← `unreal_material4`; 2 ← `unreal_material5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../SignShapeStyle")`

#### `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CommercialSigns/AssemblePoleMountedSigns` (19 nodes, context Sop)

- dots: __dot1 ← (__dot2) 0 1; __dot2 ← merge1 0 1

#### `/CommercialSigns/AssemblePoleMountedSigns/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_001

#### `/CommercialSigns/AssemblePoleMountedSigns/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_002

#### `/CommercialSigns/AssemblePoleMountedSigns/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_003

#### `/CommercialSigns/AssemblePoleMountedSigns/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/ShapeOut_004

#### `/CommercialSigns/AssemblePoleMountedSigns/switch2` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge4`; 3 ← `object_merge8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../SignShapeStyle")`

#### `/CommercialSigns/AssemblePoleMountedSigns/transform1` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/AssemblePoleMountedSigns/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/CommercialSigns/AssemblePoleMountedSigns/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../PoleAttachPtOut

#### `/CommercialSigns/AssemblePoleMountedSigns/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `object_merge6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CommercialSigns/AssemblePoleMountedSigns/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../PoleOut

#### `/CommercialSigns/AssemblePoleMountedSigns/SignShape` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CommercialSigns/AssemblePoleMountedSigns/copy1` — `copyxform`
- inputs: 0 ← `SignShape`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../SignShape", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CommercialSigns/AssemblePoleMountedSigns/switch1` — `switch`
- inputs: 0 ← `SignShape`; 1 ← `copy1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CommercialSigns/AssemblePoleMountedSigns/merge1` — `merge`
- inputs: 0 ← `switch1`; 1 ← `object_merge7`

#### `/CommercialSigns/AssemblePoleMountedSigns/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1005)]: `group` = "@name=SignArrowCasing @name=SignFrame" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_03.Metal_Galvanized_03'

#### `/CommercialSigns/AssemblePoleMountedSigns/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = "@name=*Neon @name=SignBack @name=SignFront" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CommercialSigns/AssemblePoleMountedSigns/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = @name=PoleMetalRound · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalOld_001.MetalOld_001'

#### `/CommercialSigns/AssemblePoleMountedSigns/switch3` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `unreal_material2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CommercialSigns/AssemblePoleMountedSigns/output0` — `output` [display, render]
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1` (2 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns` — `subnet` [display, render]

#### `/CommercialSigns/subnet1/output0` — `output`
- inputs: 0 ← `SideMountedSigns`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns` (50 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/subnet3` — `subnet`

#### `/CommercialSigns/subnet1/SideMountedSigns/edit3` — `edit`
- inputs: 0 ← `subnet3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-1 8" · `grouptype` = "points" · `t` = 0.125 0 0 · `s` = 1 1 1 · `p` = 1.375 1.375 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet4` — `subnet`

#### `/CommercialSigns/subnet1/SideMountedSigns/polybeve5l1` — `polybevel::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=259)]: `group` = 6 · `grouptype` = "points" · `offset` = 0.5 · `filletshape` = "chamfer" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polybeve5l1`
- parms [defaults: consensus(n=259)]: `group` = 3 · `grouptype` = "points" · `offset` = 0.20000000000000001 · `filletshape` = "chamfer" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/fuse1` — `fuse`
- inputs: 0 ← `polybevel2`

#### `/CommercialSigns/subnet1/SideMountedSigns/fuse2` — `fuse`
- inputs: 0 ← `edit3`

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet2` — `subnet`

#### `/CommercialSigns/subnet1/SideMountedSigns/reverse1` — `reverse`
- inputs: 0 ← `subnet2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CommercialSigns/subnet1/SideMountedSigns/fuse3` — `fuse`
- inputs: 0 ← `reverse1`

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet1` — `subnet`

#### `/CommercialSigns/subnet1/SideMountedSigns/reverse2` — `reverse`
- inputs: 0 ← `subnet1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CommercialSigns/subnet1/SideMountedSigns/fuse4` — `fuse`
- inputs: 0 ← `reverse2`

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet5` — `subnet`

#### `/CommercialSigns/subnet1/SideMountedSigns/fuse5` — `fuse`
- inputs: 0 ← `subnet5`

#### `/CommercialSigns/subnet1/SideMountedSigns/merge7` — `merge`
- inputs: 0 ← `fuse1`; 1 ← `fuse2`; 2 ← `fuse3`; 3 ← `fuse4`; 4 ← `fuse5`

#### `/CommercialSigns/subnet1/SideMountedSigns/XformHeight_01` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 3.3159275054931641 2.2957448959350586 1 · `t` = 1.157963752746582 1.8992998600006104 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/transform4` — `xform`
- inputs: 0 ← `XformHeight_01`
- parms [defaults: consensus(n=3618)]: `group` = XformHeight_01 · `t` = 0 2.1000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/foreach_begin1` — `block_begin`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CommercialSigns/subnet1/SideMountedSigns/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/delete3` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0050000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/merge2` — `merge`
- inputs: 0 ← `delete3`; 1 ← `polyextrude3`

#### `/CommercialSigns/subnet1/SideMountedSigns/fuse6` — `fuse`
- inputs: 0 ← `merge2`

#### `/CommercialSigns/subnet1/SideMountedSigns/bev` — `groupcreate`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 22 · `domaxedgeangle` = "on" · `maxedgeangle` = 187

#### `/CommercialSigns/subnet1/SideMountedSigns/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `bev`
- parms [defaults: consensus(n=259)]: `group` = bev · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/reverse3` — `reverse`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CommercialSigns/subnet1/SideMountedSigns/foreach_end1` — `block_end`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides` — `subnet`
- inputs: 0 ← `foreach_end1`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts` — `subnet`
- inputs: 0 ← `foreach_end1`

#### `/CommercialSigns/subnet1/SideMountedSigns/merge8` — `merge`
- inputs: 0 ← `clean_up_sides`; 1 ← `clean_up_fronts`

#### `/CommercialSigns/subnet1/SideMountedSigns/attribdelete8` — `attribdelete`
- inputs: 0 ← `merge8`
- parms: `ptdel` = class

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports` — `subnet` [display, render]

#### `/CommercialSigns/subnet1/SideMountedSigns/transform2` — `xform`
- inputs: 0 ← `create_supports`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.095895566046237946 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/merge6` — `merge`
- inputs: 0 ← `attribdelete8`; 1 ← `transform2`

#### `/CommercialSigns/subnet1/SideMountedSigns/attribdelete6` — `attribdelete`
- inputs: 0 ← `merge6`
- parms: `ptdel` = class · `dtldel` = varmap

#### `/CommercialSigns/subnet1/SideMountedSigns/transform1` — `xform`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon` — `subnet`

#### `/CommercialSigns/subnet1/SideMountedSigns/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `create_neon`
- parms [defaults: consensus(n=301)]: `t` = 0.32580168537292481 0.89887827634811401 0 · `s` = 0.46300000000000002 0.095000000000000001 0.095000000000000001

#### `/CommercialSigns/subnet1/SideMountedSigns/merge4` — `merge`
- inputs: 0 ← `uvlayout4`; 1 ← `uvtransform2`

#### `/CommercialSigns/subnet1/SideMountedSigns/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = "piece* group* extrudeFront bevelprims bev"

#### `/CommercialSigns/subnet1/SideMountedSigns/attribdelete7` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CommercialSigns/subnet1/SideMountedSigns/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CommercialSigns/subnet1/SideMountedSigns/transform3` — `xform`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$CEY` ƒ`$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/sign_wall_001` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `sign_wall_001`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "custom" · `customresolution` = 8192

#### `/CommercialSigns/subnet1/SideMountedSigns/output0` — `output`
- inputs: 0 ← `uvlayout5`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns/subnet3` (2 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/subnet3/curve2` — `curve` [display, render]
- extra files (locked/stashed data?): curve2.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "1.25,1,0 1.25,1.75,0 1.75,1.75,0 1.75,1.5,0 1.625,1.5,0 1.625,1.25,0 1.5,1.25,0 1.5,1,0 1.25,1,0 " · `close` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet3/output0` — `output`
- inputs: 0 ← `curve2`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns/subnet4` (3 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/subnet4/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "-1,0,0 -0.25,0.5,0 -0.25,0.25,0 0.75,0.25,0 0.75,1.75,0 1.25,1.75,0 1.27194,-0.252815,0 -0.25,-0.25,0 -0.25,-0.5,0 -1,0,0 " · `close` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet4/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-2 7-9" · `grouptype` = "points" · `t` = 0.25 0 0 · `s` = 1 1 1 · `p` = 0.125 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet4/output0` — `output` [display, render]
- inputs: 0 ← `edit1`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns/subnet2` (3 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/subnet2/curve3` — `curve`
- extra files (locked/stashed data?): curve3.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "-0.25,1.75,0 2.25,1.75,0 2.25,2.25,0 -0.25,2.25,0 -0.25,1.75,0 " · `close` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet2/edit2` — `edit` [display, render]
- inputs: 0 ← `curve3`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 3-4" · `grouptype` = "points" · `t` = 0.25 0 0 · `s` = 1 1 1 · `p` = -0.25 2 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet2/output0` — `output`
- inputs: 0 ← `edit2`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns/subnet1` (3 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/subnet1/curve4` — `curve`
- extra files (locked/stashed data?): curve4.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0.75,1.75,0 0.25,1.75,0 0.25,1.5,0 0.375,1.5,0 0.375,1.25,0 0.5,1.25,0 0.5,1,0 0.75,1,0 " · `close` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet1/edit4` — `edit` [display, render]
- inputs: 0 ← `curve4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1-6 · `grouptype` = "points" · `t` = 0.125 0 0 · `s` = 1 1 1 · `p` = 0.625 1.375 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet1/output0` — `output`
- inputs: 0 ← `edit4`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns/subnet5` (2 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/subnet5/curve5` — `curve` [display, render]
- extra files (locked/stashed data?): curve5.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0.625,2.25,0 0.625,2.375,0 0.75,2.375,0 0.75,2.5,0 1.75,2.5,0 1.75,2.375,0 1.875,2.375,0 1.875,2.25,0 0.625,2.25,0 " · `close` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/subnet5/output0` — `output`
- inputs: 0 ← `curve5`
- parms: `outputidx` = 0

### Network `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides` (11 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/group2` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p258-265 p258-781-697-212-211-692-391-6 p264-226 p381-382-383-373 p226-738-739-381 p387-373 p387-388-5 p77-74-490-430-4 p77-498-742-227 p263-227-228-229-746-547-110-83-516-426-35 p40-439-552-112-115-559-1010 p979-671-195-198-678-470-67 p8-395-628-163-166-635-777-256-267-808-920-347-350-927-1057 p991-659-183-180-652-458-55 p20-407-616-151-178-647-765-244-279-820-908-335-362-939-1045 p998-571-127-130-578-451-52 p23-414-528-95-98-535-758-241-282-827-870-313-316-877-1038 p1622-1697-1734-1638-1641-1742-1810-1663-1670-1830-1820-1667-1668-1825-1895 p1988-1997 p1989-1996 p1982-1995 p1983-1994 p1984-2001 p1985-2000 p1986-1999 p1987-1998 p1906-1923 p1907-1922 p1908-1921 p1909-1920 p1902-1919 p1903-1918 p1904-1925 p1905-1924 p1623-1634 p1624-1637 p1625-1636 p1622-1635 p1064-1085 p1065-1084 p1066-1083 p1067-1082 p1068-1081 p1069-1080 p1062-1079 p1063-1078 p1155-1142 p1156-1149 p1157-1148 p1158-1147 p1159-1146 p1160-1145 p1161-1144 p1154-1143 p594-595-596-763-764-243 p280-243 p281-242-761-760-599-600-601 p53-22 p54-21 p55-20 p56-19 p57-18 p58-17 p59-16 p60-15 p61-14 p62-13 p63-12 p64-11 p65-10 p66-9 p67-8 p68-7 p69-6 p37-5 p38-4 p39-36 p40-35 p41-34 p42-33 p43-32 p44-31 p45-30 p46-29 p47-28 p48-27 p49-26 p50-25 p51-24 p52-23" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/color4` — `color`
- inputs: 0 ← `group2`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/delete5` — `delete`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/delete6` — `delete`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/merge1` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete6`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/group1` — `groupcreate`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p513-500 p541-548 p692-709 p784-773 p699-710 p791-774 p708-693 p772-785 p698-711 p790-775 p697-712 p789-776 p696-713 p788-777 p695-714 p787-778 p694-715 p786-779 p503-514 p551-542 p502-515 p550-543 p379-390 p471-454 p378-391 p470-455 p377-392 p469-456 p376-393 p468-457 p375-394 p467-458 p372-389 p464-453 p21-54 p280-243 p374-395 p466-459 p388-373 p452-465 p8-67 p267-256 p7-68 p266-257 p6-69 p265-258 p37-5 p226-264 p4-38 p263-227 p36-39 p295-228 p35-40 p294-229 p23-52 p282-241 p564-581 p656-645 p571-582 p663-646 p570-583 p662-647 p569-584 p661-648 p568-585 p660-649 p567-586 p659-650 p566-587 p658-651 p580-565 p644-657 p22-53 p281-242 p512-501 p540-549" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `separatoredges` = group1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/sign_wall_sides` — `groupcreate`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/normal1` — `normal` [display, render]
- inputs: 0 ← `sign_wall_sides`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts` (14 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.029000000000000001 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast1` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = "82-115 134-201 390-485 534-725" · `negate` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast3` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "82-99 288-335" · `negate` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/color1` — `color`
- inputs: 0 ← `blast3`
- parms: `color` = 0 0.90000000000000002 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "82-99 288-335" · `negate` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/color2` — `color`
- inputs: 0 ← `blast4`
- parms: `color` = 0.90000000000000002 0.90000000000000002 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast2` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = "82-115 134-201 390-485 534-725" · `negate` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/color3` — `color`
- inputs: 0 ← `blast2`
- parms: `color` = 0 0.90000000000000002 0.90000000000000002 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/merge5` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`; 2 ← `color3`

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/sign_wall_fronts` — `groupcreate`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/normal1` — `normal` [display, render]
- inputs: 0 ← `sign_wall_fronts`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

### Network `/CommercialSigns/subnet1/SideMountedSigns/create_supports` (41 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 0.050000000000000003 0.050000000000000003 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0 · `inset` = -0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = 0.014520168304443359 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = -0.029999999999999999 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 -0.081634816922832545 0 · `scale` = 3.2999999999999998 5.5999999999999996 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = BoltSide

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = 13 · `dist` = 0.025000035762786865 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform4` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.050000000000000003 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform2` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = -0.5 1.8250000476837158 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform3` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = -0.5 0.75 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/merge6` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 0.050000000000000003 0.050000000000000003 · `t` = 0 0 -0.05000000074505806 · `divrate` = 4 4 4

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform5` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = -0.34999999403953552 1.8999999761581421 0 · `r` = 0 0 34.831731577841175 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform6` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = 0.65000003576278687 0.67500001192092896 0 · `r` = 0 0 34.831731577841175 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform7` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = -0.77500003576278687 1 0 · `r` = 0 0 133.74082062952425 · `s` = 1 1 1 · `scale` = 1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/knife1` — `knife`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -0.55000001192092896 0.77500003576278687 0 · `dir` = 0 1 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/knife2` — `knife`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -0.55000001192092896 0.77500003576278687 0 · `dir` = 0 1 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/knife3` — `knife`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 1.8500000238418579 0 · `dir` = 1 0 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/knife4` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -1.0249999761581421 1.1750000715255737 0 · `dir` = 1 0 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -1.0249999761581421 1.1750000715255737 0 · `dist` = 2.0250000953674316 · `dir` = 1 0 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/knife6` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -0.5 1.8500000238418579 0 · `dir` = 0 1 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/merge8` — `merge` [display, render]
- inputs: 0 ← `knife4`; 1 ← `knife5`; 2 ← `knife6`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/merge9` — `merge` [template]
- inputs: 0 ← `merge8`; 1 ← `merge6`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/bev` — `groupcreate`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 60.799999999999997 · `domaxedgeangle` = "on" · `maxedgeangle` = 115.8

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/fuse1` — `fuse`
- inputs: 0 ← `bev`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = bev · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/sign_wall_supports` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/color1` — `color`
- inputs: 0 ← `sign_wall_supports`
- parms: `color` = 0.90000000000000002 0 0.45000000000000001 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = BoltSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/connectivity1` — `connectivity`
- inputs: 0 ← `delete1`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/group1` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform15` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1.1799999999999999 1 · `scale` = 0.67500000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/foreach_end1` — `block_end`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/normal3` — `normal`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.22 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/foreach_begin2` — `block_begin`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CommercialSigns/subnet1/SideMountedSigns/create_supports/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `foreach_end2`

### Network `/CommercialSigns/subnet1/SideMountedSigns/create_neon` (29 nodes, context Sop)


#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/curve6` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "-0.0450696,-1.34101e-07,0 0.775,0.546713,0 0.775,0.275024,0 0.8,0.275024,0 0.829628,0.276312,0 0.856146,0.2801,0 0.879524,0.286252,0 0.899858,0.294625,0 0.917344,0.305116,0 0.932261,0.317739,0 0.944884,0.332656,0 0.955375,0.350142,0 0.963748,0.370476,0 0.9699,0.393854,0 0.973688,0.420372,0 0.975,0.450543,0 0.974944,0.975128,0 0.85,0.975,0 0.85,1.225,0 0.725,1.225,0 0.725,1.475,0 0.6,1.475,0 0.6,1.775,0 1.9,1.775,0 1.9,1.475,0 1.775,1.475,0 1.775,1.225,0 1.65,1.225,0 1.65,0.975,0 1.52206,0.974804,0 1.525,0.249457,0 1.52145,0.167823,0 1.51066,0.0922567,0 1.4925,0.023274,0 1.46685,-0.0390315,0 1.43359,-0.0944621,0 1.39274,-0.142739,0 1.34446,-0.183589,0 1.28903,-0.216847,0 1.22673,-0.242502,0 1.15774,-0.260656,0 1.08218,-0.271451,0 1.00054,-0.275,0 0.775,-0.275,0 0.775,-0.546713,0 -0.0450696,-1.34101e-07,0 " · `close` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `curve6`
- parms [defaults: consensus(n=160)]: `group` = p22-23

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/polyexpand2d1` — `polyexpand2d`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=1)]: `group` = "" · `planepossrc` = "fitplane" · `planeorigin` = 0 0 0 · `planedist` = 0 · `planenormal` = 0 1 0 · `output` = "curves" · `offset` = 0.02 · `divs` = 1 · `sidedetermination` = "simplereach" · `outputinside` = "off" · `outputoutside` = "on" · `keepinput` = "off" · `omitendcaps` = "on" · `localattribssection` = 0 · `uselocalinsidescale` = "off" · `localinsidescale` = offsetscale · `uselocaloutsidescale` = "off" · `localoutsidescale` = offsetscale · `newg` = "off" · `insidegroup` = inside · `outsidegroup` = outside · `doedgedistattrib` = "off" · `edgedistattrib` = edgedist · `doedgespeedattrib` = "off" · `edgespeedattrib` = edgespeed · `coincidencetol` = 0.0030000000000000001 · `parallelismtol` = 0.01 · `skeletonfailure` = "error" · `cacheskeleton` = "on" · `updatenmls` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/delete5` — `delete`
- inputs: 0 ← `polyexpand2d1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/fuse8` — `fuse`
- inputs: 0 ← `delete5`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/blast1` — `blast`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=1024)]: `group` = 25 · `grouptype` = "points" · `negate` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/group4` — `groupcreate`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "42 41 40 39 38 37 6 5 4 3 2 1 23 22 21 20 24" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/fuse9` — `fuse`
- inputs: 0 ← `group4`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `fuse9`
- parms [defaults: consensus(n=259)]: `group` = group4 · `grouptype` = "points" · `offset` = 0.029999999999999999 · `filletshape` = "chamfer" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit6` — `edit`
- inputs: 0 ← `polybevel3`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 43 · `grouptype` = "points" · `t` = -0.0069337561726570129 0.005547001026570797 0 · `s` = 1 1 1 · `p` = -0.056163609027862549 -0.016641139984130859 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/fuse10` — `fuse`
- inputs: 0 ← `edit6`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `fuse10`
- parms [defaults: consensus(n=160)]: `group` = p0-26

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit7` — `edit`
- inputs: 0 ← `dissolve3`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 26" · `grouptype` = "points" · `t` = 0 -0.097039699554443359 0 · `s` = 1 1 1 · `p` = 1.25 1.7949999570846558 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/fuse1` — `fuse`
- inputs: 0 ← `edit7`

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.01 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/polystitch1` — `polystitch`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2)]: `stitch` = "" · `corners` = "" · `tol3d` = 0.002 · `consolidate` = "on" · `findcorner` = "off" · `angle` = 45

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/convert1` — `convert`
- inputs: 0 ← `polystitch1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/join1` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `join1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/reverse1` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 180 · `origifzero` = "off"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/sign_wall_001_neon` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/color1` — `color`
- inputs: 0 ← `sign_wall_001_neon`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/transform3` — `xform`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.066922383382916451 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CommercialSigns/subnet1/SideMountedSigns/create_neon/OUT` — `null` [display, render]
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateNeonText` (16 nodes, context Sop)


#### `/CreateNeonText/font1` — `font`
- parms: `type` = "poly" · `file` = ƒ`chs("../../font1_file")` · `text` = ƒ`chs("../../font1_text")` · `t` = 0 0 0 · `r` = 0 0 0 · `fontsize` = 1 · `autokern` = "on" · `hole` = "on" · `addattrib` = "off"

#### `/CreateNeonText/straight_skeleton_2D1` — `labs::straight_skeleton_2D`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `font1`
- parms: `threshold` = 0.10000000000000001

#### `/CreateNeonText/convert1` — `convert`
- inputs: 0 ← `straight_skeleton_2D1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateNeonText/refine1` — `refine`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.0001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreateNeonText/uvtexture3` — `texture`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateNeonText/convert6` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateNeonText/polypath1` — `polypath`
- inputs: 0 ← `convert6`
- parms: `connectends` = "on"

#### `/CreateNeonText/connectivity1` — `connectivity`
- inputs: 0 ← `polypath1`

#### `/CreateNeonText/polywire2` — `polywire`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "on" · `maxscale` = 1 · `smooth` = 6 · `maxvalence` = 100 · `div` = 12 · `segs` = 2 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateNeonText/color1` — `color`
- inputs: 0 ← `polywire2`
- parms: `class` = 3 · `color` = 0 0.5 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateNeonText/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_001.Emit_001'

#### `/CreateNeonText/attribdelete1` — `attribdelete`
- inputs: 0 ← `unreal_material`
- parms: `ptdel` = N · `vtxdel` = edgedist · `primdel` = *

#### `/CreateNeonText/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=702)]: `nplanes` = "planes8" · `spacing` = 0

#### `/CreateNeonText/normal1` — `normal` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateNeonText/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = NeonText

#### `/CreateNeonText/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/Arrows` (3 nodes, context Sop)


#### `/Arrows/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SignShapes/ArrowOut

#### `/Arrows/transform1` — `xform` [display, render]
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Arrows/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CurveTypes` (18 nodes, context Sop)


#### `/CurveTypes/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 1 0 · `pt2` = 1 ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt2y")-ch("../../CONTROL/metal_ext_thickness")` 0 · `pt4` = ƒ`ch("../../CONTROL/metal_ext_thickness")` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("../../CONTROL/metal_ext_thickness")` ƒ`ch("../../CONTROL/metal_ext_thickness")` 0 · `pt6` = 1 ƒ`ch("../../CONTROL/metal_ext_thickness")` 0 · `pt7` = 1 0 0

#### `/CurveTypes/add4` — `add`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

#### `/CurveTypes/xform5` — `xform`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CurveTypes/C_CHANNEL_CURVE_OUT` — `null`
- inputs: 0 ← `xform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CurveTypes/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 12 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../CONTROL/metal_ext_thickness")` 0 · `pt2` = ƒ`ch("../add1/pt10x")*.5-.1` ƒ`ch("../add1/pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt5y")-ch("../../CONTROL/metal_ext_thickness")` 0 · `pt4` = 0 ƒ`ch("pt3y")` 0 · `pt5` = 0 1 0 · `pt6` = 1 1 0 · `pt7` = 1 ƒ`ch("pt3y")` 0 · `pt8` = ƒ`ch("pt3x")+.2` ƒ`ch("pt7y")` 0 · `pt9` = ƒ`ch("pt8x")` ƒ`ch("../add1/pt2y")` 0 · `pt10` = 1 ƒ`ch("pt2y")` 0 · `pt11` = ƒ`ch("pt10x")` 0 0

#### `/CurveTypes/add2` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

#### `/CurveTypes/xform3` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CurveTypes/I_BEAM_CURVE_OUT` — `null`
- inputs: 0 ← `xform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CurveTypes/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 1 0 · `pt2` = 1 ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` 0 0

#### `/CurveTypes/add6` — `add`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

#### `/CurveTypes/xform6` — `xform`
- inputs: 0 ← `add6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CurveTypes/SQUARE_CURVE_OUT` — `null`
- inputs: 0 ← `xform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CurveTypes/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`ch("../../CONTROL/chamfer_size")` 0 · `pt1` = 0 ƒ`1-ch("../../CONTROL/chamfer_size")` 0 · `pt2` = ƒ`ch("../../CONTROL/chamfer_size")` 1 0 · `pt3` = ƒ`1-ch("../../CONTROL/chamfer_size")` 1 0 · `pt4` = 1 ƒ`ch("pt1y")` 0 · `pt5` = 1 ƒ`ch("../../CONTROL/chamfer_size")` 0 · `pt6` = ƒ`1-ch("../../CONTROL/chamfer_size")` 0 0 · `pt7` = ƒ`ch("../../CONTROL/chamfer_size")` 0 0

#### `/CurveTypes/add8` — `add`
- inputs: 0 ← `add7`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

#### `/CurveTypes/xform7` — `xform`
- inputs: 0 ← `add8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CurveTypes/CHAMFERED_SQUARE_CURVE_OUT` — `null`
- inputs: 0 ← `xform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CurveTypes/switch1` — `switch`
- inputs: 0 ← `I_BEAM_CURVE_OUT`; 1 ← `C_CHANNEL_CURVE_OUT`; 2 ← `SQUARE_CURVE_OUT`; 3 ← `CHAMFERED_SQUARE_CURVE_OUT`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CurveTypes/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Parts` (2 nodes, context Sop)


#### `/Parts/LightSign_001` — `subnet` [display, render]

#### `/Parts/LightSignOut_001` — `null`
- inputs: 0 ← `LightSign_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/LightSign_001` (32 nodes, context Sop)

- dots: __dot1 ← polybevel1 0 1

#### `/Parts/LightSign_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 0.29999999999999999 0.40000000000000002 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/Parts/LightSign_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 12

#### `/Parts/LightSign_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0050000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/Parts/LightSign_001/polyext_InsetTop` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Parts/LightSign_001/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polyext_InsetTop`
- parms [defaults: consensus(n=385)]: `group` = extrudeBackSeam · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 1

#### `/Parts/LightSign_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.040000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LightTop · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = LightTop

#### `/Parts/LightSign_001/reverse1` — `reverse`
- inputs: 0 ← `(__dot1)`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/LightSign_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/Parts/LightSign_001/CreateTopDetails` — `subnet`
- inputs: 0 ← `polyextrude2`

#### `/Parts/LightSign_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `CreateTopDetails`
- parms [defaults: consensus(n=1061)]: `group1` = "TopMove LightTop extrudeBack extrudeSide group1 extrudeFront EdgeBev1"

#### `/Parts/LightSign_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=385)]: `group` = extrudeBackSeam · `grouptype` = "edges" · `offset` = ƒ`ch("../polybevel3/offset")` · `filletshape` = "round" · `divisions` = 1

#### `/Parts/LightSign_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/LightSign_001/merge1` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `groupdelete3`

#### `/Parts/LightSign_001/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/LightSign_001/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/delete1` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/delete5` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/LightCasing` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/LightSign_001/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `LightCasing`

#### `/Parts/LightSign_001/grouprename1` — `grouprename`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = Emit · `newname1` = LightEmit

#### `/Parts/LightSign_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.025999999999999999 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/LightSign_001/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN+ 0.01` ƒ`-ch("../polyext_InsetTop/inset")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/reverse2` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/LightSign_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.0040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../../ModernBillboard/HorizSupports/polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/LightSign_001/LightPipe` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/LightSign_001/merge3` — `merge`
- inputs: 0 ← `grouprename1`; 1 ← `LightPipe`

#### `/Parts/LightSign_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/LightSign_001/normal1` — `normal` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Parts/LightSign_001/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Parts/LightSign_001/CreateTopDetails` (21 nodes, context Sop)

- dots: __dot1 ← TopMove 0 1; __dot2 ← transform1 0 1

#### `/Parts/LightSign_001/CreateTopDetails/knife1` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.039999999105930328 0 0 · `dir` = 1 0 0

#### `/Parts/LightSign_001/CreateTopDetails/IN` — `null`
- inputs: 0 ← `knife1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/LightSign_001/CreateTopDetails/TopMove` — `groupcreate`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN", D_XSIZE)*0.75` 0.01 1 · `t` = ƒ`bbox("../IN", D_XMAX)` ƒ`bbox("../IN", D_YMAX)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/LightSign_001/CreateTopDetails/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = LightTop · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/delete4` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete4`

#### `/Parts/LightSign_001/CreateTopDetails/delete1` — `delete`
- inputs: 0 ← `TopMove`
- parms [defaults: consensus(n=3347)]: `group` = LightTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Parts/LightSign_001/CreateTopDetails/transform1` — `xform`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=3618)]: `group` = TopMove · `t` = 0 0.02 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/CreateTopDetails/delete3` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/group1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Parts/LightSign_001/CreateTopDetails/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Emit · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/CreateTopDetails/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/divide2` — `divide`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/LightSign_001/CreateTopDetails/delete7` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `delete6`

#### `/Parts/LightSign_001/CreateTopDetails/merge3` — `merge`
- inputs: 0 ← `divide2`; 1 ← `merge1`

#### `/Parts/LightSign_001/CreateTopDetails/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge3`

#### `/Parts/LightSign_001/CreateTopDetails/output0` — `output` [display, render]
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/SignShapes` (12 nodes, context Sop)


#### `/SignShapes/Shape_001` — `subnet`

#### `/SignShapes/ShapeOut_001` — `null`
- inputs: 0 ← `Shape_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Circular_01` — `subnet`

#### `/SignShapes/ShapeOut_002` — `null`
- inputs: 0 ← `Circular_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom` — `subnet`

#### `/SignShapes/ShapeOut_003` — `null`
- inputs: 0 ← `InsetTopBottom`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/CreateArrows` — `subnet`

#### `/SignShapes/ArrowOut` — `null`
- inputs: 0 ← `CreateArrows`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/switch1` — `switch`
- inputs: 0 ← `ShapeOut_001`; 1 ← `ShapeOut_002`; 2 ← `ShapeOut_003`; 3 ← `ArrowOut`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/SignShapes/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/SignShapes/Rectangular` — `subnet` [display, render]

#### `/SignShapes/ShapeOut_004` — `null`
- inputs: 0 ← `Rectangular`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/Shape_001` (163 nodes, context Sop)

- dots: __dot1 ← delete17 0 1; __dot2 ← delete19 0 1; __dot3 ← (__dot4) 0 1; __dot4 ← transform3 0 1; __dot5 ← polyextrude3 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`, `__netbox7`

#### `/SignShapes/Shape_001/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.001 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/SignShapes/Shape_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`(ch("../circle2/scale")*2.1)++ch("../Control/SideExtend")` ƒ`ch("../circle2/scale")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SignShapes/Shape_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../CircleRadius")` · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

#### `/SignShapes/Shape_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse2`; 1 ← `fuse3`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/SignShapes/Shape_001/group4` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Shape_001/group5` — `groupcreate`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/SignShapes/Shape_001/delete9` — `delete`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=3347)]: `group` = "group4 group5" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/polyfill1` — `polyfill`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/SignShapes/Shape_001/group6` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Shape_001/delete10` — `delete`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=3347)]: `group` = group6 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/transform3` — `xform`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/bound1` — `bound`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=101)]: `minsize` = 0 0 1 · `minpad` = -0.10000000000000001 1 -0.10000000000000001 · `maxpad` = -0.10000000000000001 1 -0.10000000000000001

#### `/SignShapes/Shape_001/DelPts1` — `groupcreate`
- inputs: 0 ← `transform3`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/delete8` — `delete`
- inputs: 0 ← `DelPts1`
- parms [defaults: consensus(n=3347)]: `group` = DelPts1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `delete8`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/SignShapes/Shape_001/BevPts1` — `groupcreate`
- inputs: 0 ← `(__dot3)`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `BevPts1`
- parms [defaults: consensus(n=385)]: `group` = BevPts1 · `grouptype` = "points" · `offset` = ƒ`ch("../../../Sign001CornerRadius")` · `filletshape` = "round" · `divisions` = 12

#### `/SignShapes/Shape_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../Sign001Depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../../../Sign001CasingEdge")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/SignShapes/Shape_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`ch("../../../Sign001CasingInset")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/SignAssembledIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignAssembledOut

#### `/SignShapes/Shape_001/AttatchPointsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AttatchPointsOut

#### `/SignShapes/Shape_001/merge3` — `merge`
- inputs: 0 ← `SignAssembledIn1`; 1 ← `AttatchPointsIn1`

#### `/SignShapes/Shape_001/transform4` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Shape_001/output0` — `output` [display, render]
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

#### `/SignShapes/Shape_001/SignToCleanUpIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignToCleanUp

#### `/SignShapes/Shape_001/delete18` — `delete`
- inputs: 0 ← `SignToCleanUpIn1`
- parms [defaults: consensus(n=3347)]: `group` = MainText · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/delete1` — `delete`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/delete14` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = Neon · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/Shape_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "round" · `divisions` = 3 · `convexity` = 3

#### `/SignShapes/Shape_001/delete4` — `delete`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Shape_001/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFront

#### `/SignShapes/Shape_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignBack

#### `/SignShapes/Shape_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFrame

#### `/SignShapes/Shape_001/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../Sign001SignFacer")` ƒ`ch("../../../Sign001SignFaceg")` ƒ`ch("../../../Sign001SignFaceb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Shape_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Shape_001/SignFacesFrontOut` — `null`
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/color2` — `color`
- inputs: 0 ← `attribcreate2`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/SignShapes/Shape_001/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Shape_001/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Shape_001/merge1` — `merge`
- inputs: 0 ← `SignFacesFrontOut`; 1 ← `uvtransform2`

#### `/SignShapes/Shape_001/AttachPointRight` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMIN)` 0 0

#### `/SignShapes/Shape_001/color3` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../Sign001CasingColorr")` ƒ`ch("../../../Sign001CasingColorg")` ƒ`ch("../../../Sign001CasingColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Shape_001/CasingOut` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/font1` — `font`
- parms: `type` = "poly" · `file` = ƒ`chs("../../../MainTextFont")` · `text` = ƒ`chs("../../../SignMainText")` · `t` = 0 0 0 · `r` = 0 0 0 · `fontsize` = 1 · `lod` = ƒ`ch("../../../MainFontLOD")` · `autokern` = "on" · `hole` = "on" · `addattrib` = "off"

#### `/SignShapes/Shape_001/transform8` — `xform`
- inputs: 0 ← `font1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1 · `scale` = 1

#### `/SignShapes/Shape_001/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`centroid("../SignHorizFace", D_Z)` · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`bbox("../SignHorizFace", D_YSIZE)` 1 · `scale` = 1

#### `/SignShapes/Shape_001/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/transform12` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../TextScale")`

#### `/SignShapes/Shape_001/MainText` — `groupcreate`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/BaseSignOut` — `null`
- inputs: 0 ← `polyextrude5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/delete11` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/group1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Shape_001/delete13` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/convert2` — `convert`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/Shape_001/carve2` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/Shape_001/ends2` — `ends`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/SignShapes/Shape_001/resample2` — `resample`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/Shape_001/polywire1` — `polywire`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire2/radius")` · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/Shape_001/transform6` — `xform`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polywire1/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Shape_001/delete12` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/convert1` — `convert`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/Shape_001/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/Shape_001/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/SignShapes/Shape_001/resample1` — `resample`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/Shape_001/polywire2` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/Shape_001/transform5` — `xform`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polywire2/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Shape_001/merge4` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform5`

#### `/SignShapes/Shape_001/Neon` — `groupcreate`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `Neon`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Neon

#### `/SignShapes/Shape_001/merge5` — `merge`
- inputs: 0 ← `BaseSignOut`; 1 ← `attribcreate7`

#### `/SignShapes/Shape_001/merge7` — `merge`
- inputs: 0 ← `MainText`; 1 ← `merge5`

#### `/SignShapes/Shape_001/transform1` — `xform`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/AttachPointRight1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMAX)` 0 0

#### `/SignShapes/Shape_001/AttachPointTop` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../CasingOut", D_YMAX)` 0

#### `/SignShapes/Shape_001/AttachPointBottom` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../CasingOut", D_YMIN)` 0

#### `/SignShapes/Shape_001/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `AttachPointRight`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `AttachPointRight1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `AttachPointTop`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `AttachPointBottom`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/PointRight` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/PointLeft` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/PointTop` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/PointBottom` — `groupcreate`
- inputs: 0 ← `attribwrangle4`; 1 ← `AttachPointBottom`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/merge2` — `merge`
- inputs: 0 ← `PointRight`; 1 ← `PointLeft`; 2 ← `PointTop`; 3 ← `PointBottom`

#### `/SignShapes/Shape_001/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `SideExtend` = ƒ`ch("../../../SideExtend")`
- spare parms: `copyinput`, `cacheinput`, `SideExtend`

#### `/SignShapes/Shape_001/delete15` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = Neon · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/color4` — `color`
- inputs: 0 ← `delete15`
- parms: `class` = 3 · `color` = ƒ`ch("../../../Sign001NeonColorr")` ƒ`ch("../../../Sign001NeonColorg")` ƒ`ch("../../../Sign001NeonColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Shape_001/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Neon

#### `/SignShapes/Shape_001/CasingNeonOut` — `null`
- inputs: 0 ← `attribcreate5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/BaseSignIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseSignOut

#### `/SignShapes/Shape_001/delete16` — `delete`
- inputs: 0 ← `BaseSignIn1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/DeleteFrontFace` — `groupcreate`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Shape_001/delete17` — `delete`
- inputs: 0 ← `DeleteFrontFace`
- parms [defaults: consensus(n=3347)]: `group` = DeleteFrontFace · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/knife1` — `knife`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)-ch("../../../Sign001CasingEdge")` 0 · `dir` = 0 1 0

#### `/SignShapes/Shape_001/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/SignShapes/Shape_001/knife3` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`(ch("../grid1/sizey")*0.5)-ch("../../../Sign001CasingEdge")` 0 · `dir` = 0 1 0

#### `/SignShapes/Shape_001/knife4` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`-ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/SignShapes/Shape_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.059999999999999998 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/fuse4` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/color5` — `color`
- inputs: 0 ← `polyextrude9`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/SignHorizFace` — `null`
- inputs: 0 ← `knife2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/knife5` — `knife`
- inputs: 0 ← `SignHorizFace`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../NeonTextMainOut", D_XMIN)-.1` 0 0 · `dir` = 1 0 0

#### `/SignShapes/Shape_001/knife6` — `knife`
- inputs: 0 ← `SignHorizFace`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../NeonTextMainOut", D_XMAX)+.1` 0 0 · `dir` = 1 0 0

#### `/SignShapes/Shape_001/merge12` — `merge`
- inputs: 0 ← `knife5`; 1 ← `knife6`

#### `/SignShapes/Shape_001/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `merge12`
- comment: Referenced from polyextrude1
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude1/group")` · `splittype` = ƒ`ch("../polyextrude1/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude1/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude1/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude1/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude1/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude1/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = ƒ`ch("../polyextrude1/inset")` · `twist` = ƒ`ch("../polyextrude1/twist")` · `divs` = ƒ`ch("../polyextrude1/divs")` · `spinetype` = ƒ`ch("../polyextrude1/spinetype")` · `xformfront` = ƒ`ch("../polyextrude1/xformfront")` · `xformspace` = ƒ`ch("../polyextrude1/xformspace")` · `rst` = ƒ`ch("../polyextrude1/rst")` · `xyz` = ƒ`ch("../polyextrude1/xyz")` · `translate` = ƒ`ch("../polyextrude1/translatex")` ƒ`ch("../polyextrude1/translatey")` ƒ`ch("../polyextrude1/translatez")` · `rotate` = ƒ`ch("../polyextrude1/rotatex")` ƒ`ch("../polyextrude1/rotatey")` ƒ`ch("../polyextrude1/rotatez")` · `scale` = ƒ`ch("../polyextrude1/scalex")` ƒ`ch("../polyextrude1/scaley")` ƒ`ch("../polyextrude1/scalez")` · `shear` = ƒ`ch("../polyextrude1/shear1")` ƒ`ch("../polyextrude1/shear2")` ƒ`ch("../polyextrude1/shear3")` · `pivot` = ƒ`ch("../polyextrude1/pivotx")` ƒ`ch("../polyextrude1/pivoty")` ƒ`ch("../polyextrude1/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude1/pivotrotatex")` ƒ`ch("../polyextrude1/pivotrotatey")` ƒ`ch("../polyextrude1/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude1/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude1/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude1/prexform_translatex")` ƒ`ch("../polyextrude1/prexform_translatey")` ƒ`ch("../polyextrude1/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude1/prexform_rotatex")` ƒ`ch("../polyextrude1/prexform_rotatey")` ƒ`ch("../polyextrude1/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude1/prexform_scalex")` ƒ`ch("../polyextrude1/prexform_scaley")` ƒ`ch("../polyextrude1/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude1/prexform_shear1")` ƒ`ch("../polyextrude1/prexform_shear2")` ƒ`ch("../polyextrude1/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude1/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude1/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude1/frontgrp")` · `outputback` = ƒ`ch("../polyextrude1/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude1/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude1/backgrp")` · `outputside` = ƒ`ch("../polyextrude1/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude1/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude1/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude1/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude1/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude1/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude1/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude1/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude1/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude1/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude1/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude1/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude1/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude1/cuspback")` · `genuvs` = ƒ`ch("../polyextrude1/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude1/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude1/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude1/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude1/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude1/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude1/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude1/interpolation")` · `spacing` = ƒ`ch("../polyextrude1/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude1/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude1/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude1/frontblend")` · `backblend` = ƒ`ch("../polyextrude1/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude1/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude1/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude1/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude1/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude1/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude1/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude1/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude1/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude1/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude1/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude1/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude1/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude1/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude1/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude1/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude1/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude1/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude1/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude1/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude1/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude1/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude1/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude1/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude1/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude1/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude1/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude1/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude1/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude1/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude1/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude1/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude1/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude1/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude1/twistramp2interp")`

#### `/SignShapes/Shape_001/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `fuse5`
- comment: Referenced from polyextrude9
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude9/group")` · `splittype` = ƒ`ch("../polyextrude9/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude9/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude9/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude9/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude9/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude9/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude9/dist")` · `inset` = ƒ`ch("../polyextrude9/inset")` · `twist` = ƒ`ch("../polyextrude9/twist")` · `divs` = ƒ`ch("../polyextrude9/divs")` · `spinetype` = ƒ`ch("../polyextrude9/spinetype")` · `xformfront` = ƒ`ch("../polyextrude9/xformfront")` · `xformspace` = ƒ`ch("../polyextrude9/xformspace")` · `rst` = ƒ`ch("../polyextrude9/rst")` · `xyz` = ƒ`ch("../polyextrude9/xyz")` · `translate` = ƒ`ch("../polyextrude9/translatex")` ƒ`ch("../polyextrude9/translatey")` ƒ`ch("../polyextrude9/translatez")` · `rotate` = ƒ`ch("../polyextrude9/rotatex")` ƒ`ch("../polyextrude9/rotatey")` ƒ`ch("../polyextrude9/rotatez")` · `scale` = ƒ`ch("../polyextrude9/scalex")` ƒ`ch("../polyextrude9/scaley")` ƒ`ch("../polyextrude9/scalez")` · `shear` = ƒ`ch("../polyextrude9/shear1")` ƒ`ch("../polyextrude9/shear2")` ƒ`ch("../polyextrude9/shear3")` · `pivot` = ƒ`ch("../polyextrude9/pivotx")` ƒ`ch("../polyextrude9/pivoty")` ƒ`ch("../polyextrude9/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude9/pivotrotatex")` ƒ`ch("../polyextrude9/pivotrotatey")` ƒ`ch("../polyextrude9/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude9/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude9/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude9/prexform_translatex")` ƒ`ch("../polyextrude9/prexform_translatey")` ƒ`ch("../polyextrude9/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude9/prexform_rotatex")` ƒ`ch("../polyextrude9/prexform_rotatey")` ƒ`ch("../polyextrude9/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude9/prexform_scalex")` ƒ`ch("../polyextrude9/prexform_scaley")` ƒ`ch("../polyextrude9/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude9/prexform_shear1")` ƒ`ch("../polyextrude9/prexform_shear2")` ƒ`ch("../polyextrude9/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude9/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude9/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude9/frontgrp")` · `outputback` = ƒ`ch("../polyextrude9/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude9/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude9/backgrp")` · `outputside` = ƒ`ch("../polyextrude9/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude9/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude9/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude9/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude9/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude9/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude9/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude9/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude9/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude9/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude9/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude9/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude9/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude9/cuspback")` · `genuvs` = ƒ`ch("../polyextrude9/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude9/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude9/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude9/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude9/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude9/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude9/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude9/interpolation")` · `spacing` = ƒ`ch("../polyextrude9/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude9/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude9/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude9/frontblend")` · `backblend` = ƒ`ch("../polyextrude9/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude9/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude9/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude9/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude9/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude9/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude9/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude9/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude9/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude9/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude9/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude9/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude9/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude9/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude9/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude9/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude9/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude9/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude9/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude9/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude9/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude9/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude9/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude9/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude9/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude9/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude9/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude9/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude9/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude9/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude9/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude9/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude9/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude9/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude9/twistramp2interp")`

#### `/SignShapes/Shape_001/color6` — `color`
- inputs: 0 ← `polyextrude11`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `knife4`
- comment: Referenced from polyextrude1
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude1/group")` · `splittype` = ƒ`ch("../polyextrude1/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude1/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude1/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude1/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude1/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude1/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = ƒ`ch("../polyextrude1/inset")` · `twist` = ƒ`ch("../polyextrude1/twist")` · `divs` = ƒ`ch("../polyextrude1/divs")` · `spinetype` = ƒ`ch("../polyextrude1/spinetype")` · `xformfront` = ƒ`ch("../polyextrude1/xformfront")` · `xformspace` = ƒ`ch("../polyextrude1/xformspace")` · `rst` = ƒ`ch("../polyextrude1/rst")` · `xyz` = ƒ`ch("../polyextrude1/xyz")` · `translate` = ƒ`ch("../polyextrude1/translatex")` ƒ`ch("../polyextrude1/translatey")` ƒ`ch("../polyextrude1/translatez")` · `rotate` = ƒ`ch("../polyextrude1/rotatex")` ƒ`ch("../polyextrude1/rotatey")` ƒ`ch("../polyextrude1/rotatez")` · `scale` = ƒ`ch("../polyextrude1/scalex")` ƒ`ch("../polyextrude1/scaley")` ƒ`ch("../polyextrude1/scalez")` · `shear` = ƒ`ch("../polyextrude1/shear1")` ƒ`ch("../polyextrude1/shear2")` ƒ`ch("../polyextrude1/shear3")` · `pivot` = ƒ`ch("../polyextrude1/pivotx")` ƒ`ch("../polyextrude1/pivoty")` ƒ`ch("../polyextrude1/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude1/pivotrotatex")` ƒ`ch("../polyextrude1/pivotrotatey")` ƒ`ch("../polyextrude1/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude1/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude1/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude1/prexform_translatex")` ƒ`ch("../polyextrude1/prexform_translatey")` ƒ`ch("../polyextrude1/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude1/prexform_rotatex")` ƒ`ch("../polyextrude1/prexform_rotatey")` ƒ`ch("../polyextrude1/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude1/prexform_scalex")` ƒ`ch("../polyextrude1/prexform_scaley")` ƒ`ch("../polyextrude1/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude1/prexform_shear1")` ƒ`ch("../polyextrude1/prexform_shear2")` ƒ`ch("../polyextrude1/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude1/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude1/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude1/frontgrp")` · `outputback` = ƒ`ch("../polyextrude1/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude1/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude1/backgrp")` · `outputside` = ƒ`ch("../polyextrude1/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude1/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude1/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude1/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude1/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude1/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude1/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude1/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude1/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude1/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude1/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude1/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude1/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude1/cuspback")` · `genuvs` = ƒ`ch("../polyextrude1/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude1/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude1/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude1/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude1/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude1/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude1/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude1/interpolation")` · `spacing` = ƒ`ch("../polyextrude1/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude1/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude1/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude1/frontblend")` · `backblend` = ƒ`ch("../polyextrude1/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude1/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude1/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude1/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude1/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude1/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude1/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude1/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude1/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude1/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude1/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude1/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude1/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude1/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude1/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude1/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude1/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude1/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude1/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude1/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude1/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude1/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude1/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude1/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude1/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude1/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude1/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude1/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude1/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude1/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude1/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude1/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude1/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude1/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude1/twistramp2interp")`

#### `/SignShapes/Shape_001/fuse6` — `fuse::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `fuse6`
- comment: Referenced from polyextrude9
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude9/group")` · `splittype` = ƒ`ch("../polyextrude9/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude9/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude9/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude9/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude9/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude9/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude9/dist")` · `inset` = ƒ`ch("../polyextrude9/inset")` · `twist` = ƒ`ch("../polyextrude9/twist")` · `divs` = ƒ`ch("../polyextrude9/divs")` · `spinetype` = ƒ`ch("../polyextrude9/spinetype")` · `xformfront` = ƒ`ch("../polyextrude9/xformfront")` · `xformspace` = ƒ`ch("../polyextrude9/xformspace")` · `rst` = ƒ`ch("../polyextrude9/rst")` · `xyz` = ƒ`ch("../polyextrude9/xyz")` · `translate` = ƒ`ch("../polyextrude9/translatex")` ƒ`ch("../polyextrude9/translatey")` ƒ`ch("../polyextrude9/translatez")` · `rotate` = ƒ`ch("../polyextrude9/rotatex")` ƒ`ch("../polyextrude9/rotatey")` ƒ`ch("../polyextrude9/rotatez")` · `scale` = ƒ`ch("../polyextrude9/scalex")` ƒ`ch("../polyextrude9/scaley")` ƒ`ch("../polyextrude9/scalez")` · `shear` = ƒ`ch("../polyextrude9/shear1")` ƒ`ch("../polyextrude9/shear2")` ƒ`ch("../polyextrude9/shear3")` · `pivot` = ƒ`ch("../polyextrude9/pivotx")` ƒ`ch("../polyextrude9/pivoty")` ƒ`ch("../polyextrude9/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude9/pivotrotatex")` ƒ`ch("../polyextrude9/pivotrotatey")` ƒ`ch("../polyextrude9/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude9/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude9/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude9/prexform_translatex")` ƒ`ch("../polyextrude9/prexform_translatey")` ƒ`ch("../polyextrude9/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude9/prexform_rotatex")` ƒ`ch("../polyextrude9/prexform_rotatey")` ƒ`ch("../polyextrude9/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude9/prexform_scalex")` ƒ`ch("../polyextrude9/prexform_scaley")` ƒ`ch("../polyextrude9/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude9/prexform_shear1")` ƒ`ch("../polyextrude9/prexform_shear2")` ƒ`ch("../polyextrude9/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude9/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude9/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude9/frontgrp")` · `outputback` = ƒ`ch("../polyextrude9/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude9/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude9/backgrp")` · `outputside` = ƒ`ch("../polyextrude9/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude9/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude9/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude9/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude9/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude9/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude9/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude9/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude9/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude9/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude9/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude9/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude9/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude9/cuspback")` · `genuvs` = ƒ`ch("../polyextrude9/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude9/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude9/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude9/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude9/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude9/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude9/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude9/interpolation")` · `spacing` = ƒ`ch("../polyextrude9/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude9/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude9/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude9/frontblend")` · `backblend` = ƒ`ch("../polyextrude9/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude9/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude9/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude9/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude9/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude9/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude9/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude9/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude9/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude9/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude9/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude9/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude9/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude9/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude9/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude9/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude9/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude9/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude9/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude9/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude9/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude9/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude9/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude9/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude9/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude9/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude9/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude9/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude9/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude9/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude9/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude9/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude9/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude9/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude9/twistramp2interp")`

#### `/SignShapes/Shape_001/color7` — `color`
- inputs: 0 ← `polyextrude13`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/TopGraphic` — `null`
- inputs: 0 ← `color5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/BottomGraphic` — `null`
- inputs: 0 ← `color7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/merge6` — `merge`
- inputs: 0 ← `TopGraphic`; 1 ← `color6`; 2 ← `BottomGraphic`

#### `/SignShapes/Shape_001/SignToCleanUpIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignToCleanUp

#### `/SignShapes/Shape_001/delete19` — `delete`
- inputs: 0 ← `SignToCleanUpIn2`
- parms [defaults: consensus(n=3347)]: `group` = MainText · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/divide1` — `divide`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "on"

#### `/SignShapes/Shape_001/polywire3` — `polywire`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=68)]: `radius` = 0.0060000000000000001 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/Shape_001/color9` — `color`
- inputs: 0 ← `(__dot2)`
- parms: `class` = 3 · `color` = ƒ`ch("../../../Sign001NeonColorr")` ƒ`ch("../../../Sign001NeonColorg")` ƒ`ch("../../../Sign001NeonColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Shape_001/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvunwrap6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainText

#### `/SignShapes/Shape_001/color8` — `color`
- inputs: 0 ← `polywire3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../Sign001NeonColorr")` ƒ`ch("../../../Sign001NeonColorg")` ƒ`ch("../../../Sign001NeonColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Shape_001/transform11` — `xform`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Shape_001/merge8` — `merge`
- inputs: 0 ← `uvunwrap5`; 1 ← `transform11`

#### `/SignShapes/Shape_001/groupdelete4` — `groupdelete`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Neon

#### `/SignShapes/Shape_001/switch1` — `switch`
- inputs: 0 ← `attribcreate6`; 1 ← `attribcreate4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../NeonText")`

#### `/SignShapes/Shape_001/NeonTextMainOut` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/SignFacesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignFacesOut

#### `/SignShapes/Shape_001/SignFacesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CasingOut

#### `/SignShapes/Shape_001/merge9` — `merge`
- inputs: 0 ← `SignFacesIn1`; 1 ← `SignFacesIn2`

#### `/SignShapes/Shape_001/SignFacesIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CasingNeonOut

#### `/SignShapes/Shape_001/merge10` — `merge`
- inputs: 0 ← `merge9`; 1 ← `SignFacesIn3`

#### `/SignShapes/Shape_001/switch_AddCasingNeon` — `switch`
- inputs: 0 ← `merge9`; 1 ← `merge10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddCasingNeon")`

#### `/SignShapes/Shape_001/SignFacesOut` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/SignFacesIn4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../NeonTextMainOut

#### `/SignShapes/Shape_001/merge11` — `merge`
- inputs: 0 ← `switch_AddCasingNeon`; 1 ← `SignFacesIn4`

#### `/SignShapes/Shape_001/switch_AddMainText` — `switch`
- inputs: 0 ← `switch_AddCasingNeon`; 1 ← `merge11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddMainText")`

#### `/SignShapes/Shape_001/SignAssembledOut` — `null`
- inputs: 0 ← `switch_AddMainText`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/AttatchPointsOut` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/SignToCleanUp` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/GraphicsOut` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/Circular_01` (105 nodes, context Sop)


#### `/SignShapes/Circular_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../Sign002Scale")` · `order` = 4 · `divs` = ƒ`ch("../../../Sign002Resolution")` · `arc` = "closed" · `angle` = 0 360

#### `/SignShapes/Circular_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../SignCircleThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Circular_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../../../SignCircleCasingEdge")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/SignShapes/Circular_01/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.034000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Circular_01/transform1` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Circular_01/delete4` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Circular_01/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Circular_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFront

#### `/SignShapes/Circular_01/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignRoundFaceColorr")` ƒ`ch("../../../SignRoundFaceColorg")` ƒ`ch("../../../SignRoundFaceColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Circular_01/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Circular_01/SignFrontOut` — `null` [template]
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Circular_01/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Circular_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignBack

#### `/SignShapes/Circular_01/color2` — `color`
- inputs: 0 ← `attribcreate2`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/SignShapes/Circular_01/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Circular_01/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Circular_01/delete1` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/Circular_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "round" · `divisions` = 3 · `convexity` = 3

#### `/SignShapes/Circular_01/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Circular_01/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFrame

#### `/SignShapes/Circular_01/color3` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignRoundCasinColorr")` ƒ`ch("../../../SignRoundCasinColorg")` ƒ`ch("../../../SignRoundCasinColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Circular_01/CasingOut` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Circular_01/merge1` — `merge`
- inputs: 0 ← `SignFrontOut`; 1 ← `uvtransform2`; 2 ← `CasingOut`

#### `/SignShapes/Circular_01/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../Sign002Scale")*.9` · `order` = 2 · `divs` = ƒ`ch("../../../Sign002Resolution")` · `arc` = "closed" · `angle` = 0 360

#### `/SignShapes/Circular_01/transform7` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996

#### `/SignShapes/Circular_01/merge6` — `merge`
- inputs: 0 ← `circle3`; 1 ← `transform7`

#### `/SignShapes/Circular_01/skin1` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/SignShapes/Circular_01/color5` — `color`
- inputs: 0 ← `skin1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignCircleGraphicBand1r")` ƒ`ch("../../../SignCircleGraphicBand1g")` ƒ`ch("../../../SignCircleGraphicBand1b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996

#### `/SignShapes/Circular_01/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996

#### `/SignShapes/Circular_01/merge7` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform9`

#### `/SignShapes/Circular_01/skin2` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/SignShapes/Circular_01/color6` — `color`
- inputs: 0 ← `skin2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignCircleGraphicBand2r")` ƒ`ch("../../../SignCircleGraphicBand2g")` ƒ`ch("../../../SignCircleGraphicBand2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/merge8` — `merge`
- inputs: 0 ← `color5`; 1 ← `color6`

#### `/SignShapes/Circular_01/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996

#### `/SignShapes/Circular_01/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.94999999999999996

#### `/SignShapes/Circular_01/merge9` — `merge`
- inputs: 0 ← `transform10`; 1 ← `transform11`

#### `/SignShapes/Circular_01/skin3` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/SignShapes/Circular_01/color7` — `color`
- inputs: 0 ← `skin3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignCircleGraphicBand3r")` ƒ`ch("../../../SignCircleGraphicBand3g")` ƒ`ch("../../../SignCircleGraphicBand3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/merge10` — `merge`
- inputs: 0 ← `merge8`; 1 ← `color7`

#### `/SignShapes/Circular_01/switch3` — `switch`
- inputs: 0 ← `color5`; 1 ← `merge8`; 2 ← `merge10`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/SignShapes/Circular_01/convert3` — `convert`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SignShapes/Circular_01/knife1` — `knife`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../CenterCutSize")` 0 · `dir` = 0 1 0

#### `/SignShapes/Circular_01/knife2` — `knife`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`-ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/SignShapes/Circular_01/merge11` — `merge`
- inputs: 0 ← `knife1`; 1 ← `knife2`

#### `/SignShapes/Circular_01/knife3` — `knife`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-ch("../knife1/originy")` 0 0 · `dir` = 1 0 0

#### `/SignShapes/Circular_01/knife4` — `knife`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife1/originy")` 0 0 · `dir` = 1 0 0

#### `/SignShapes/Circular_01/merge12` — `merge`
- inputs: 0 ← `knife3`; 1 ← `knife4`

#### `/SignShapes/Circular_01/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `merge12`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../CentruCutsOn")`

#### `/SignShapes/Circular_01/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignGraphics

#### `/SignShapes/Circular_01/transform12` — `xform`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`centroid("../SignFrontOut", D_Z)+.01` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/merge14` — `merge`
- inputs: 0 ← `transform12`; 1 ← `transform13`

#### `/SignShapes/Circular_01/merge13` — `merge`
- inputs: 0 ← `merge14`; 1 ← `merge1`

#### `/SignShapes/Circular_01/switch5` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge13`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/Circular_01/null1` — `null`
- inputs: 0 ← `switch5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Circular_01/delete11` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Circular_01/group1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Circular_01/delete13` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/convert2` — `convert`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/Circular_01/carve2` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/Circular_01/ends2` — `ends`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/SignShapes/Circular_01/resample2` — `resample`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/Circular_01/polywire1` — `polywire`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire2/radius")` · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/Circular_01/transform6` — `xform`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polywire1/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/delete12` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/convert1` — `convert`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/Circular_01/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/Circular_01/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/SignShapes/Circular_01/resample1` — `resample`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/Circular_01/polywire2` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/Circular_01/transform5` — `xform`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polywire2/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/merge4` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform5`

#### `/SignShapes/Circular_01/switch1` — `switch`
- inputs: 0 ← `transform6`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/Circular_01/Neon` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Circular_01/color4` — `color`
- inputs: 0 ← `Neon`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignRoundCasinNeonColorr")` ƒ`ch("../../../SignRoundCasinNeonColorg")` ƒ`ch("../../../SignRoundCasinNeonColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/transform4` — `xform`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/merge5` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform4`

#### `/SignShapes/Circular_01/switch2` — `switch`
- inputs: 0 ← `null1`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddNeon")`

#### `/SignShapes/Circular_01/AttachPointRight` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMIN)` 0 0

#### `/SignShapes/Circular_01/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `AttachPointRight`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Circular_01/PointRight` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Circular_01/AttachPointRight1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMAX)` 0 0

#### `/SignShapes/Circular_01/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `AttachPointRight1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Circular_01/PointLeft` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Circular_01/AttachPointTop` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../CasingOut", D_YMAX)` 0

#### `/SignShapes/Circular_01/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `AttachPointTop`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Circular_01/PointTop` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Circular_01/AttachPointBottom` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../CasingOut", D_YMIN)` 0

#### `/SignShapes/Circular_01/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `AttachPointBottom`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Circular_01/PointBottom` — `groupcreate`
- inputs: 0 ← `attribwrangle4`; 1 ← `AttachPointBottom`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Circular_01/merge2` — `merge`
- inputs: 0 ← `PointRight`; 1 ← `PointLeft`; 2 ← `PointTop`; 3 ← `PointBottom`

#### `/SignShapes/Circular_01/merge3` — `merge`
- inputs: 0 ← `switch2`; 1 ← `merge2`

#### `/SignShapes/Circular_01/transform3` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/output0` — `output` [display, render]
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

#### `/SignShapes/Circular_01/transform2` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../Control/SideExtend")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Circular_01/RoundGraphics` — `cop2net`
- parms [defaults: consensus(n=3)]: `usecoppath` = "off" · `coppath` = "" · `frame` = ƒ`$F` · `planemask` = * · `method` = "mesh" · `plane` = "xy" · `sampling` = "center" · `t` = 0 0 0 · `scale` = 1 · `visualize` = "on" · `visrange` = 0 1

#### `/SignShapes/Circular_01/null2` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/Circular_01/RoundGraphics` (5 nodes, context Cop2)


#### `/SignShapes/Circular_01/RoundGraphics/shape1` — `shape` [display]
- extra files (locked/stashed data?): shape1.cop2
- parms [defaults: consensus(n=2)]: `shape` = "circle" · `numsides` = 3 · `numpoints` = 5 · `innerrad` = 0.38400000333786011 · `cornerangle` = 90 · `openarc` = "off" · `sweepangles` = 0 360 · `keepaspect` = "on" · `fill` = "closed" · `antialias` = 3 3 · `lod` = 2 · `fillout` = "off" · `thickness` = 0.004999999888241291 · `color` = 1 0 0 0 · `translate` = 0 0 · `scale` = 1 1 · `rotate` = 0 · `pivot` = 0.5 0.5 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../color1/size1")` ƒ`ch("../color1/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/SignShapes/Circular_01/RoundGraphics/color1` — `color`
- extra files (locked/stashed data?): color1.cop2
- parms: `color` = 0 0 0 0 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = 4096 4096 · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/SignShapes/Circular_01/RoundGraphics/over1` — `over`
- inputs: 0 ← `shape1`; 1 ← `color1`
- extra files (locked/stashed data?): over1.cop2
- parms [defaults: consensus(n=1)]: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/SignShapes/Circular_01/RoundGraphics/shape2` — `shape` [display, render]
- extra files (locked/stashed data?): shape2.cop2
- parms [defaults: consensus(n=2)]: `shape` = "circle" · `numsides` = 3 · `numpoints` = 5 · `innerrad` = 0.38400000333786011 · `cornerangle` = 90 · `openarc` = "off" · `sweepangles` = 0 360 · `keepaspect` = "on" · `fill` = "hollow" · `antialias` = 3 3 · `lod` = 2 · `fillout` = "on" · `thickness` = 0.081900000000000001 · `color` = 1 1 1 1 · `translate` = 0 0 · `scale` = 0.69999999999999996 0.69999999999999996 · `rotate` = 0 · `pivot` = 0.5 0.5 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../color1/size1")` ƒ`ch("../color1/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/SignShapes/Circular_01/RoundGraphics/multiply1` — `multiply`
- inputs: 0 ← `over1`; 1 ← `shape2`
- extra files (locked/stashed data?): multiply1.cop2
- parms: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

### Network `/SignShapes/InsetTopBottom` (113 nodes, context Sop)

- dots: __dot1 ← transform7 0 1; __dot2 ← delete19 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/SignShapes/InsetTopBottom/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 2 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 3

#### `/SignShapes/InsetTopBottom/transform3` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`ch("../../../TransformBottomSign003")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `group` = 4 · `grouptype` = "points" · `t` = 0 ƒ`ch("../../../TransformTopSign003")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/InsetTopBottom/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/InsetTopBottom/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/SignShapes/InsetTopBottom/group1` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/InsetTopBottom/delete8` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/transform5` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/InsetTopBottom/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.13 · `filletshape` = "round" · `divisions` = 12

#### `/SignShapes/InsetTopBottom/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../SignThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/InsetTopBottom/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/SignShapes/InsetTopBottom/SignBaseIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignBaseOut

#### `/SignShapes/InsetTopBottom/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `SignBaseIn2`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.034000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/InsetTopBottom/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignOut

#### `/SignShapes/InsetTopBottom/AttachPointRight` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMIN)` 0 0

#### `/SignShapes/InsetTopBottom/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `AttachPointRight`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/InsetTopBottom/PointRight` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/InsetTopBottom/AttachPointRight1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMAX)` 0 0

#### `/SignShapes/InsetTopBottom/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `AttachPointRight1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/InsetTopBottom/PointLeft` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/InsetTopBottom/merge2` — `merge`
- inputs: 0 ← `PointRight`; 1 ← `PointLeft`

#### `/SignShapes/InsetTopBottom/merge3` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `merge2`

#### `/SignShapes/InsetTopBottom/transform6` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/output0` — `output` [display, render]
- inputs: 0 ← `transform6`
- parms: `outputidx` = 0

#### `/SignShapes/InsetTopBottom/delete1` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/InsetTopBottom/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "round" · `divisions` = 3 · `convexity` = 3

#### `/SignShapes/InsetTopBottom/delete4` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/InsetTopBottom/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFront

#### `/SignShapes/InsetTopBottom/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignBack

#### `/SignShapes/InsetTopBottom/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFrame

#### `/SignShapes/InsetTopBottom/font1` — `font`
- parms: `type` = "poly" · `file` = "Lato Bold" · `text` = `chs("../../../SignMainText")` · `t` = 0 0 0 · `r` = 0 0 0 · `fontsize` = 1 · `lod` = ƒ`ch("../../../MainFontLOD")` · `autokern` = "on" · `hole` = "on" · `addattrib` = "off"

#### `/SignShapes/InsetTopBottom/transform10` — `xform`
- inputs: 0 ← `font1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`bbox("../FrontFaceOut", D_XSIZE)*.8` ƒ`ch("sx")` 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/transform13` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../FrontFaceOut", D_ZMAX)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../TextScale")`

#### `/SignShapes/InsetTopBottom/MainText` — `groupcreate`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/InsetTopBottom/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignChevronFaceColorr")` ƒ`ch("../../../SignChevronFaceColorg")` ƒ`ch("../../../SignChevronFaceColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/InsetTopBottom/fuse3` — `fuse::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/InsetTopBottom/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/InsetTopBottom/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/InsetTopBottom/FrontFaceOut` — `null`
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/color2` — `color`
- inputs: 0 ← `attribcreate2`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/SignShapes/InsetTopBottom/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/InsetTopBottom/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/InsetTopBottom/BackFaceOut` — `null`
- inputs: 0 ← `uvtransform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/color3` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignChevronCasingColorr")` ƒ`ch("../../../SignChevronCasingColorg")` ƒ`ch("../../../SignChevronCasingColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/InsetTopBottom/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/InsetTopBottom/CasingOut` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/merge1` — `merge`
- inputs: 0 ← `MainText`; 1 ← `FrontFaceOut`; 2 ← `BackFaceOut`; 3 ← `CasingOut`

#### `/SignShapes/InsetTopBottom/transform2` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../Control/SideExtend")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/SignBaseIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignBaseOut

#### `/SignShapes/InsetTopBottom/delete11` — `delete`
- inputs: 0 ← `SignBaseIn1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/InsetTopBottom/group4` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/InsetTopBottom/delete12` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/convert1` — `convert`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/InsetTopBottom/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/InsetTopBottom/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/SignShapes/InsetTopBottom/resample1` — `resample`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/InsetTopBottom/delete13` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/convert2` — `convert`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/InsetTopBottom/carve2` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/InsetTopBottom/ends2` — `ends`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/SignShapes/InsetTopBottom/resample2` — `resample`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/InsetTopBottom/polywire1` — `polywire`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../polywire2/radius")` · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/InsetTopBottom/fuse4` — `fuse::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/InsetTopBottom/transform7` — `xform`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polywire1/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/fuse5` — `fuse::2.0`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/InsetTopBottom/polywire2` — `polywire`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/InsetTopBottom/transform8` — `xform`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polywire2/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/merge4` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`

#### `/SignShapes/InsetTopBottom/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/InsetTopBottom/Neon` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/InsetTopBottom/SignToCleanUpIn4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignToCleanUp

#### `/SignShapes/InsetTopBottom/delete17` — `delete`
- inputs: 0 ← `SignToCleanUpIn4`
- parms [defaults: consensus(n=3347)]: `group` = MainText · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/CasingNeonIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CasingNeonOut

#### `/SignShapes/InsetTopBottom/merge5` — `merge`
- inputs: 0 ← `delete17`; 1 ← `CasingNeonIn1`

#### `/SignShapes/InsetTopBottom/switch2` — `switch`
- inputs: 0 ← `delete17`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddNeon")`

#### `/SignShapes/InsetTopBottom/SignToCleanUpIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignToCleanUp

#### `/SignShapes/InsetTopBottom/delete19` — `delete`
- inputs: 0 ← `SignToCleanUpIn2`
- parms [defaults: consensus(n=3347)]: `group` = MainText · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/divide1` — `divide`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "on"

#### `/SignShapes/InsetTopBottom/polywire3` — `polywire`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=68)]: `radius` = 0.0050000000000000001 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/InsetTopBottom/transform1` — `xform`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/divide2` — `divide`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 34 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "on" · `size` = 0.10000000000000001 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/SignShapes/InsetTopBottom/divide3` — `divide`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "on" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/SignShapes/InsetTopBottom/color9` — `color`
- inputs: 0 ← `divide3`
- parms: `color` = ƒ`ch("../../../SignTextSolidColorr")` ƒ`ch("../../../SignTextSolidColorg")` ƒ`ch("../../../SignTextSolidColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/InsetTopBottom/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/InsetTopBottom/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvunwrap6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainText

#### `/SignShapes/InsetTopBottom/color8` — `color`
- inputs: 0 ← `polywire3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignTextNeonColorr")` ƒ`ch("../../../SignTextNeonColorg")` ƒ`ch("../../../SignTextNeonColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/InsetTopBottom/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/InsetTopBottom/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignMainTextNeon

#### `/SignShapes/InsetTopBottom/switch3` — `switch`
- inputs: 0 ← `attribcreate6`; 1 ← `attribcreate4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../NeonText")`

#### `/SignShapes/InsetTopBottom/NeonTextMainOut` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/SignToCleanUp` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/SignBaseOut` — `null`
- inputs: 0 ← `polyextrude3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `Neon`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignCasingNeon

#### `/SignShapes/InsetTopBottom/CasingNeonOut` — `null`
- inputs: 0 ← `attribcreate7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../NeonTextMainOut

#### `/SignShapes/InsetTopBottom/transform15` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/InsetTopBottom/transform14` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/merge10` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `transform14`

#### `/SignShapes/InsetTopBottom/merge9` — `merge`
- inputs: 0 ← `transform15`; 1 ← `merge10`

#### `/SignShapes/InsetTopBottom/switch4` — `switch`
- inputs: 0 ← `transform15`; 1 ← `merge9`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/InsetTopBottom/SignOut` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/CreateArrows` (92 nodes, context Sop)

- dots: __dot1 ← polyextrude3 0 1; __dot2 ← polyextrude10 0 1
- network boxes: `__netbox1`, `__netbox2`

#### `/SignShapes/CreateArrows/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 9 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../Control/ArrowHeadDepth")` ƒ`ch("../Control/ArrowLegWidth")` 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")*0.5` 0 · `pt3` = ƒ`ch("pt2x")+ch("../Control/ArrowLegDepth")` ƒ`ch("pt2y")` 0 · `pt4` = ƒ`ch("pt3x")` ƒ`ch("pt3y")+ch("../Control/ArrowLegHeight")` 0 · `pt5` = ƒ`ch("pt4x")+ch("../Control/ArrowLegWidth")` ƒ`ch("pt4y")` 0 · `pt6` = ƒ`ch("pt5x")` ƒ`-ch("pt2y")` 0 · `pt7` = ƒ`ch("pt2x")` ƒ`ch("pt6y")` 0 · `pt8` = ƒ`ch("pt7x")` ƒ`-ch("pt1y")` 0

#### `/SignShapes/CreateArrows/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `ArrowLegHeight` = ƒ`ch("../../../ArrowLegHeight")` · `ArrowLegDepth` = ƒ`ch("../../../ArrowLegDepth")` · `ArrowLegWidth` = ƒ`ch("../../../ArrowLegWidth")` · `ArrowHeadDepth` = ƒ`ch("../../../ArrowHeadDepth")` · `NeonDiam` = ƒ`ch("../../../NeonDiam")` · `InnerRadius` = ƒ`ch("../../../ArrowInnerRadius")` · `RadiusDivs` = ƒ`ch("../../../ArrowRadiusDivs")`
- spare parms: `copyinput`, `cacheinput`, `ArrowLegHeight`, `ArrowLegDepth`, `ArrowLegWidth`, `ArrowHeadDepth`, `NeonDiam`, `InnerRadius`, `RadiusDivs`

#### `/SignShapes/CreateArrows/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ArrowOut_01

#### `/SignShapes/CreateArrows/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ArrowOut_02

#### `/SignShapes/CreateArrows/switch3` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../ArrowStyle")`

#### `/SignShapes/CreateArrows/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

#### `/SignShapes/CreateArrows/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=385)]: `group` = 3 · `grouptype` = "points" · `offset` = ƒ`ch("../Control/InnerRadius")` · `filletshape` = "round" · `divisions` = ƒ`ch("../../../ArrowRadiusDivs")`

#### `/SignShapes/CreateArrows/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = 6 · `grouptype` = "points" · `offset` = ƒ`ch("../polybevel1/offset")*2` · `filletshape` = "round" · `divisions` = ƒ`ch("../Control/RadiusDivs")`

#### `/SignShapes/CreateArrows/transform5` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = ƒ`-ch("../../../ArrowSheer")` 0 0 · `scale` = 1

#### `/SignShapes/CreateArrows/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../MainSignDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../../../ArrowCasingEdge")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`-ch("../Control/NeonDiam")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.064000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/CreateArrows/convert1` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/CreateArrows/group1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/CreateArrows/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/carve2` — `carve`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/CreateArrows/ends1` — `ends`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/SignShapes/CreateArrows/carve3` — `carve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/CreateArrows/ends2` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/SignShapes/CreateArrows/transform1` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../Control/NeonDiam")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/CreateArrows/transform2` — `xform`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../Control/NeonDiam")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/CreateArrows/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/SignShapes/CreateArrows/convert2` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SignShapes/CreateArrows/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/CreateArrows/polywire1` — `polywire`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/CreateArrows/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/CreateArrows/EdgeBev1` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/CreateArrows/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../../CasingBevelDist")` · `filletshape` = ƒ`ch("../../../CasingBevelShape")` · `divisions` = ƒ`ch("../../../CasingBevelsDivisions")`

#### `/SignShapes/CreateArrows/switch1` — `switch`
- inputs: 0 ← `EdgeBev1`; 1 ← `polybevel3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddCasingBevels")`

#### `/SignShapes/CreateArrows/color1` — `color`
- inputs: 0 ← `switch1`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/CreateArrows/SignArrowCasing` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/SignShapes/CreateArrows/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/CreateArrows/SignArrows` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/SignShapes/CreateArrows/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `SignArrows`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/CreateArrows/color3` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = 0.99000000953674316 0.42471000552177429 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/CreateArrows/merge2` — `merge`
- inputs: 0 ← `SignArrowCasing`; 1 ← `color3`

#### `/SignShapes/CreateArrows/SignArrowNeon` — `attribcreate::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/SignShapes/CreateArrows/color2` — `color`
- inputs: 0 ← `SignArrowNeon`
- parms: `class` = 3 · `color` = ƒ`ch("../../../ArrowNeonColorr")` ƒ`ch("../../../ArrowNeonColorg")` ƒ`ch("../../../ArrowNeonColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/CreateArrows/merge3` — `merge`
- inputs: 0 ← `merge2`; 1 ← `color2`

#### `/SignShapes/CreateArrows/switch2` — `switch`
- inputs: 0 ← `merge2`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddNeon2")`

#### `/SignShapes/CreateArrows/transform3` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../add1/pt4x")` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/CreateArrows/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/CreateArrows/groupdelete2` — `groupdelete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/CreateArrows/normal1` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SignShapes/CreateArrows/ArrowOut_01` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/CreateArrows/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 7 · `closedall` = "off" · `usept0` = "on" · `pt1` = ƒ`-(ch("pt3x")*2)` 0 ƒ`ch("pt1x")` · `pt2` = 0 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")+ch("../../../ArrowFinHeight")` 0 ƒ`-ch("pt3x")` · `pt4` = ƒ`ch("pt3x")+ch("../../../ArrowStraightMidLength")` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("pt4x")` 0 ƒ`ch("pt4z")-.4` · `pt6` = ƒ`ch("pt5x")+ch("../../../ArrowHeadLength")` 0 0

#### `/SignShapes/CreateArrows/mirror1` — `mirror`
- inputs: 0 ← `add2`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/SignShapes/CreateArrows/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt1` = ƒ`ch("../add2/pt1x")` 0 ƒ`ch("pt1x")`

#### `/SignShapes/CreateArrows/transform6` — `xform`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=3618)]: `t` = -0.10000000000000001 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/CreateArrows/mirror2` — `mirror`
- inputs: 0 ← `transform6`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/SignShapes/CreateArrows/fuse3` — `fuse::2.0`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/CreateArrows/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.59999999999999998 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyfill2` — `polyfill`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/SignShapes/CreateArrows/group3` — `groupcreate`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/SignShapes/CreateArrows/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/transform8` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/CreateArrows/copy1` — `copyxform`
- inputs: 0 ← `transform8`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`ch("../polyextrude5/translatex")-.1` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/SignShapes/CreateArrows/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyfill1` — `polyfill`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/SignShapes/CreateArrows/group2` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/SignShapes/CreateArrows/delete6` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/transform7` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/CreateArrows/merge4` — `merge`
- inputs: 0 ← `transform7`; 1 ← `copy1`

#### `/SignShapes/CreateArrows/reverse1` — `reverse`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/SignShapes/CreateArrows/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/delete8` — `delete`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/delete9` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/uvtexture1` — `texture`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/SignShapes/CreateArrows/attribvop1` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../../../StraightArrowColor")` · `ramp1pos` = ƒ`ch("../../../StraightArrowColor1pos")` · `ramp1c` = ƒ`ch("../../../StraightArrowColor1cr")` ƒ`ch("../../../StraightArrowColor1cg")` ƒ`ch("../../../StraightArrowColor1cb")` · `ramp1interp` = ƒ`ch("../../../StraightArrowColor1interp")` · `ramp2pos` = ƒ`ch("../../../StraightArrowColor2pos")` · `ramp2c` = ƒ`ch("../../../StraightArrowColor2cr")` ƒ`ch("../../../StraightArrowColor2cg")` ƒ`ch("../../../StraightArrowColor2cb")` · `ramp2interp` = ƒ`ch("../../../StraightArrowColor2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`

#### `/SignShapes/CreateArrows/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/SignShapes/CreateArrows/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/SignShapes/CreateArrows/color4` — `color`
- inputs: 0 ← `delete9`
- parms: `class` = 3 · `color` = ƒ`ch("../../../ArrowStraightCasingColorr")` ƒ`ch("../../../ArrowStraightCasingColorg")` ƒ`ch("../../../ArrowStraightCasingColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/CreateArrows/attribpromote3` — `attribpromote`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/SignShapes/CreateArrows/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/CreateArrows/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = ArrowFaces

#### `/SignShapes/CreateArrows/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/CreateArrows/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = ArrowCasing

#### `/SignShapes/CreateArrows/merge5` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/SignShapes/CreateArrows/normal2` — `normal`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/SignShapes/CreateArrows/transform9` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/CreateArrows/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/CreateArrows/ArrowOut_02` — `null` [display, render]
- inputs: 0 ← `transform10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/CreateArrows/transform11` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../ArrowStraightMidLength")` 0 0 · `r` = ƒ`ch("../../../ArrowFinHeight")` 0 0 · `s` = ƒ`ch("../../../ArrowHeadLength")` 1 1 · `scale` = 1

### Network `/SignShapes/CreateArrows/attribvop1` (4 nodes, context Vop)


#### `/SignShapes/CreateArrows/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/SignShapes/CreateArrows/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/SignShapes/CreateArrows/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/SignShapes/CreateArrows/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/SignShapes/Rectangular` (160 nodes, context Sop)

- dots: __dot1 ← transform8 0 1; __dot2 ← transform7 0 1; __dot3 ← MainSignBaseOut 0 1; __dot4 ← MainSignBaseOut1 0 1; __dot5 ← MainSignBaseOut2 0 1; __dot6 ← MainSignBaseOut3 0 1
- network boxes: `__netbox1`

#### `/SignShapes/Rectangular/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 2 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SignShapes/Rectangular/transform1` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 0.5 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SignShapes/Rectangular/transform2` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 8 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../grid2/sizey")*0.8` 0 · `pt2` = 0.10000000000000001 ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt1y")*.66` 0 · `pt4` = ƒ`ch("pt3x")*2` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("pt4x")` ƒ`ch("pt1y")*.33` 0 · `pt6` = ƒ`ch("pt5x")+ch("../add1/pt2x")` ƒ`ch("pt5y")` 0 · `pt7` = ƒ`ch("pt6x")` 0 0

#### `/SignShapes/Rectangular/SignMainFace` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/SignTopFace` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/SignTopBase` — `null`
- inputs: 0 ← `SignTopFace`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/transform4` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../SignTopBase", D_XMAX)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/PointBev1` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "2 4 6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `PointBev1`
- parms [defaults: consensus(n=385)]: `group` = PointBev1 · `grouptype` = "points" · `offset` = 0.040000000000000001 · `filletshape` = "round" · `divisions` = 12

#### `/SignShapes/Rectangular/mirror1` — `mirror`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/SignShapes/Rectangular/SignTopDetail_01` — `groupcreate`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/merge1` — `merge`
- inputs: 0 ← `SignMainFace`; 1 ← `SignTopBase`; 2 ← `SignTopDetail_01`

#### `/SignShapes/Rectangular/transform5` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../grid1/sizex")*.75` 0.20000000000000001 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SignShapes/Rectangular/transform6` — `xform`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/SignBottomFace` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/SignTopBase1` — `null`
- inputs: 0 ← `SignBottomFace`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/SignTopBase2` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/merge2` — `merge`
- inputs: 0 ← `SignTopBase2`; 1 ← `SignTopBase1`

#### `/SignShapes/Rectangular/delete1` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = SignMainFace · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "SignMainFace extrudeBack" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/MainSignBaseOut` — `null`
- inputs: 0 ← `polyextrude3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete6` — `delete`
- inputs: 0 ← `MainSignBaseOut`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/delete7` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/delete8` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/merge7` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvunwrap3`

#### `/SignShapes/Rectangular/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Rectangular/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFaceMain

#### `/SignShapes/Rectangular/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = 0.27399998903274536 0.63699996471405029 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/material1` — `material` [display, render]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/Sign_RectangularMainSign

#### `/SignShapes/Rectangular/MainSignFrontFaces` — `null`
- inputs: 0 ← `material1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete5` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/SignShapes/Rectangular/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 1

#### `/SignShapes/Rectangular/groupdelete2` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Rectangular/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignCasing

#### `/SignShapes/Rectangular/material2` — `material`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/SignMetal

#### `/SignShapes/Rectangular/color2` — `color`
- inputs: 0 ← `material2`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/merge8` — `merge`
- inputs: 0 ← `MainSignFrontFaces`; 1 ← `color2`

#### `/SignShapes/Rectangular/transform10` — `xform`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/MainSignOut` — `null`
- inputs: 0 ← `transform10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete2` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = SignTopFace · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude2/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`ch("../polyextrude3/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/MainSignBaseOut1` — `null`
- inputs: 0 ← `polyextrude4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete12` — `delete`
- inputs: 0 ← `MainSignBaseOut1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/delete11` — `delete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/delete10` — `delete`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/merge10` — `merge`
- inputs: 0 ← `uvunwrap5`; 1 ← `uvunwrap6`

#### `/SignShapes/Rectangular/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Rectangular/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFaceMain

#### `/SignShapes/Rectangular/color3` — `color`
- inputs: 0 ← `attribcreate4`
- parms: `class` = 3 · `color` = 0.27399998903274536 0.63699996471405029 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/material3` — `material`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/Sign_RectangularTopSign

#### `/SignShapes/Rectangular/MainSignTopFaces` — `null`
- inputs: 0 ← `material3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete9` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/EdgeBev2` — `groupcreate`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/SignShapes/Rectangular/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 1

#### `/SignShapes/Rectangular/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Rectangular/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignCasing

#### `/SignShapes/Rectangular/color4` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/material6` — `material`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/SignMetal

#### `/SignShapes/Rectangular/merge9` — `merge`
- inputs: 0 ← `MainSignTopFaces`; 1 ← `material6`

#### `/SignShapes/Rectangular/transform11` — `xform`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/MainSignOut1` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/transform9` — `xform`
- inputs: 0 ← `MainSignOut1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/merge3` — `merge`
- inputs: 0 ← `MainSignOut`; 1 ← `transform9`

#### `/SignShapes/Rectangular/switch1` — `switch`
- inputs: 0 ← `MainSignOut`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/Rectangular/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `(__dot2)`

#### `/SignShapes/Rectangular/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/Rectangular/merge5` — `merge`
- inputs: 0 ← `switch2`; 1 ← `(__dot1)`

#### `/SignShapes/Rectangular/switch3` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SignShapes/Rectangular/SignAssembled` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/AttatchPointsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AttatchPointsOut

#### `/SignShapes/Rectangular/merge15` — `merge`
- inputs: 0 ← `SignAssembled`; 1 ← `AttatchPointsIn`

#### `/SignShapes/Rectangular/transform14` — `xform`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/output0` — `output`
- inputs: 0 ← `transform14`
- parms: `outputidx` = 0

#### `/SignShapes/Rectangular/delete3` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = SignTopDetail_01 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/dist")*0.8` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude2/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`ch("../polyextrude3/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/delete4` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = SignBottomFace · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude2/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`ch("../polyextrude3/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Rectangular/MainSignBaseOut2` — `null`
- inputs: 0 ← `polyextrude7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete14` — `delete`
- inputs: 0 ← `MainSignBaseOut2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/delete15` — `delete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/delete16` — `delete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap7` — `uvunwrap`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/merge11` — `merge`
- inputs: 0 ← `uvunwrap8`; 1 ← `uvunwrap7`

#### `/SignShapes/Rectangular/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Rectangular/groupdelete5` — `groupdelete`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFaceMain

#### `/SignShapes/Rectangular/color6` — `color`
- inputs: 0 ← `attribcreate5`
- parms: `class` = 3 · `color` = 0.27399998903274536 0.63699996471405029 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/uvtexture1` — `texture`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/SignShapes/Rectangular/material4` — `material`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/Sign_RectangularTopDetailFaces

#### `/SignShapes/Rectangular/delete13` — `delete`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/EdgeBev3` — `groupcreate`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/SignShapes/Rectangular/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 1

#### `/SignShapes/Rectangular/groupdelete6` — `groupdelete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/uvunwrap9` — `uvunwrap`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Rectangular/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignCasing

#### `/SignShapes/Rectangular/color5` — `color`
- inputs: 0 ← `attribcreate6`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/material7` — `material`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/SignMetal

#### `/SignShapes/Rectangular/merge12` — `merge`
- inputs: 0 ← `material4`; 1 ← `material7`

#### `/SignShapes/Rectangular/transform12` — `xform`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/MainSignOut2` — `null`
- inputs: 0 ← `transform12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/transform7` — `xform`
- inputs: 0 ← `MainSignOut2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/MainSignBaseOut3` — `null`
- inputs: 0 ← `polyextrude10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete19` — `delete`
- inputs: 0 ← `MainSignBaseOut3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/delete17` — `delete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap12` — `uvunwrap`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/delete18` — `delete`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/uvunwrap11` — `uvunwrap`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/SignShapes/Rectangular/merge13` — `merge`
- inputs: 0 ← `uvunwrap12`; 1 ← `uvunwrap11`

#### `/SignShapes/Rectangular/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+.5` 0 · `s` = 1 1 1

#### `/SignShapes/Rectangular/groupdelete8` — `groupdelete`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFaceMain

#### `/SignShapes/Rectangular/color7` — `color`
- inputs: 0 ← `attribcreate7`
- parms: `class` = 3 · `color` = 0.27399998903274536 0.63699996471405029 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/material5` — `material`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/Sign_RectangularBottomSign

#### `/SignShapes/Rectangular/BottomFaces` — `null`
- inputs: 0 ← `material5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/delete20` — `delete`
- inputs: 0 ← `(__dot6)`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Rectangular/EdgeBev4` — `groupcreate`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/SignShapes/Rectangular/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 1

#### `/SignShapes/Rectangular/groupdelete7` — `groupdelete`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Rectangular/uvunwrap10` — `uvunwrap`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Rectangular/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap10`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignCasing

#### `/SignShapes/Rectangular/color8` — `color`
- inputs: 0 ← `attribcreate8`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Rectangular/material8` — `material`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../../mats/SignMetal

#### `/SignShapes/Rectangular/merge14` — `merge`
- inputs: 0 ← `BottomFaces`; 1 ← `material8`

#### `/SignShapes/Rectangular/transform13` — `xform`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/MainSignOut3` — `null`
- inputs: 0 ← `transform13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/transform8` — `xform`
- inputs: 0 ← `MainSignOut3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Rectangular/AttachPointRight` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../MainSignOut", D_XMIN)` ƒ`centroid("../MainSignOut", D_Y)` 0

#### `/SignShapes/Rectangular/AttachPointRight1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../MainSignOut", D_XMAX)` ƒ`centroid("../MainSignOut", D_Y)` 0

#### `/SignShapes/Rectangular/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `AttachPointRight`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Rectangular/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `AttachPointRight1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Rectangular/PointRight` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/PointLeft` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/AttachPointRight2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`centroid("../MainSignOut", D_X)` ƒ`bbox("../SignAssembled", D_YMIN)` 0

#### `/SignShapes/Rectangular/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `AttachPointRight2`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Rectangular/PointBottom` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Rectangular/merge6` — `merge`
- inputs: 0 ← `PointRight`; 1 ← `PointLeft`; 2 ← `PointBottom`

#### `/SignShapes/Rectangular/AttatchPointsOut` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Rectangular/attribvop1` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`

#### `/SignShapes/Rectangular/TopDetailFaces` — `null`
- inputs: 0 ← `attribvop1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/Rectangular/attribvop1` (3 nodes, context Vop)


#### `/SignShapes/Rectangular/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/SignShapes/Rectangular/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/SignShapes/Rectangular/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `uvcoords1`

### Network `/CreatePoles` (52 nodes, context Sop)


#### `/CreatePoles/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = 0.5 0.5 · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../PoleSize")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreatePoles/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt0` = 1 0 0 · `pt1` = ƒ`ch("pt0x")` 0 ƒ`ch("pt0x")` · `pt2` = 0 0 ƒ`ch("pt0x")` · `pt3` = 0 0 0

#### `/CreatePoles/convert1` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreatePoles/transform3` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/transform2` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../Control/MainPoleSize")`

#### `/CreatePoles/reverse1` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreatePoles/switch1` — `switch`
- inputs: 0 ← `transform2`; 1 ← `reverse1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreatePoles/CreateRoundPole` — `subnet`

#### `/CreatePoles/PoleGeoOut_01` — `null`
- inputs: 0 ← `CreateRoundPole`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePoles/CreateSquarePole` — `subnet`

#### `/CreatePoles/switch4` — `switch`
- inputs: 0 ← `PoleGeoOut_01`; 1 ← `CreateSquarePole`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreatePoles/output0` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

#### `/CreatePoles/ends1` — `ends`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/CreatePoles/transform1` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../Control/SignHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/merge1` — `merge`
- inputs: 0 ← `ends1`; 1 ← `transform1`

#### `/CreatePoles/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/transform4` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 5

#### `/CreatePoles/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.10000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/merge2` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform5`; 2 ← `transform4`

#### `/CreatePoles/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/transform7` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.24 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.20000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/merge5` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform7`; 2 ← `transform8`

#### `/CreatePoles/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/merge6` — `merge`
- inputs: 0 ← `skin4`; 1 ← `transform8`

#### `/CreatePoles/merge3` — `merge`
- inputs: 0 ← `skin2`; 1 ← `skin1`; 2 ← `merge6`

#### `/CreatePoles/merge4` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`

#### `/CreatePoles/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/carve1` — `carve`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePoles/resample1` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 6

#### `/CreatePoles/switch2` — `switch`
- inputs: 0 ← `carve1`; 1 ← `resample1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/CreatePoles/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `switch2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePoles/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CreatePoles/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreatePoles/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreatePoles/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreatePoles/convert2` — `convert`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreatePoles/carve2` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.75 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePoles/carve3` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePoles/delete1` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreatePoles/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePoles/AttatchPointSide` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePoles/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on"

#### `/CreatePoles/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePoles/AttatchPointTop` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePoles/switch3` — `switch`
- inputs: 0 ← `AttatchPointSide`; 1 ← `AttatchPointTop`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreatePoles/merge7` — `merge` [display, render]
- inputs: 0 ← `foreach_end1`; 1 ← `convert2`; 2 ← `switch3`

#### `/CreatePoles/PoleAttachPt_01` — `null`
- inputs: 0 ← `CreateRoundPole` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePoles/switch5` — `switch`
- inputs: 0 ← `PoleAttachPt_01`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreatePoles/output1` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 1

### Network `/CreatePoles/CreateRoundPole` (33 nodes, context Sop)


#### `/CreatePoles/CreateRoundPole/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`ch("../../../PoleSize")` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreatePoles/CreateRoundPole/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../PoleHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/merge1` — `merge`
- inputs: 0 ← `circle2`; 1 ← `transform1`

#### `/CreatePoles/CreateRoundPole/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.20000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/merge2` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform4`

#### `/CreatePoles/CreateRoundPole/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/CreateRoundPole/skin2` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/CreateRoundPole/convert1` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/CreatePoles/CreateRoundPole/Seam1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreatePoles/CreateRoundPole/reverse1` — `reverse`
- inputs: 0 ← `Seam1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreatePoles/CreateRoundPole/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/CreatePoles/CreateRoundPole/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = 0 · `orderu` = 4

#### `/CreatePoles/CreateRoundPole/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreatePoles/CreateRoundPole/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreatePoles/CreateRoundPole/merge3` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvflatten2`

#### `/CreatePoles/CreateRoundPole/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePoles/CreateRoundPole/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 45 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreatePoles/CreateRoundPole/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 3

#### `/CreatePoles/CreateRoundPole/switch1` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreatePoles/CreateRoundPole/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreatePoles/CreateRoundPole/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePoles/CreateRoundPole/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalRound

#### `/CreatePoles/CreateRoundPole/material1` — `material`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=PoleMetalRound · `shop_materialpath1` = ../../../mats/Metal_Galvanized_01

#### `/CreatePoles/CreateRoundPole/RoundPoleOut` — `null`
- inputs: 0 ← `material1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePoles/CreateRoundPole/group1` — `groupcreate`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreatePoles/CreateRoundPole/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePoles/CreateRoundPole/transform5` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/CreateRoundPole/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreatePoles/CreateRoundPole/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePoles/CreateRoundPole/output0` — `output`
- inputs: 0 ← `RoundPoleOut`
- parms: `outputidx` = 0

#### `/CreatePoles/CreateRoundPole/output1` — `output` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `outputidx` = 1

### Network `/CreatePoles/CreateSquarePole` (49 nodes, context Sop)


#### `/CreatePoles/CreateSquarePole/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 0.10000000000000001 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreatePoles/CreateSquarePole/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "points" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/CreatePoles/CreateSquarePole/switch1` — `switch`
- inputs: 0 ← `grid2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreatePoles/CreateSquarePole/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePoles/CreateSquarePole/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateSquarePole/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 15 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePoles/CreateSquarePole/transform2` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateSquarePole/fuse1` — `fuse`
- inputs: 0 ← `polyextrude1`

#### `/CreatePoles/CreateSquarePole/fuse2` — `fuse`
- inputs: 0 ← `transform2`

#### `/CreatePoles/CreateSquarePole/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePoles/CreateSquarePole/SquarePoleOut` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePoles/CreateSquarePole/boolean1` — `boolean::2.0`
- inputs: 0 ← `SquarePoleOut`; 1 ← `fuse2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePoles/CreateSquarePole/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 3 · `points` = 2 · `order` = 4

#### `/CreatePoles/CreateSquarePole/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.94999999999999996 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateSquarePole/resample1` — `resample`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 32

#### `/CreatePoles/CreateSquarePole/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.02 · `height` = 1 · `cols` = 24

#### `/CreatePoles/CreateSquarePole/copytopoints1` — `copytopoints`
- inputs: 0 ← `tube1`; 1 ← `resample1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreatePoles/CreateSquarePole/transform4` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/CreateSquarePole/SquarePoleHollowOut` — `null`
- inputs: 0 ← `boolean1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePoles/CreateSquarePole/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/CreatePoles/CreateSquarePole/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreatePoles/CreateSquarePole/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `grouprange1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePoles/CreateSquarePole/null1` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"
- spare parms: `copyinput`, `cacheinput`, `newparameter`

#### `/CreatePoles/CreateSquarePole/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`point("../null1", 0, "distance", 0)*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/CreateSquarePole/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `grid1`; 1 ← `transform5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreatePoles/CreateSquarePole/boolean4` — `boolean::2.0`
- inputs: 0 ← `SquarePoleHollowOut`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=97)]: `booleanop` = "shatter" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePoles/CreateSquarePole/boolean5` — `boolean::2.0`
- inputs: 0 ← `boolean4`; 1 ← `boolean4`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePoles/CreateSquarePole/fuse4` — `fuse::2.0`
- inputs: 0 ← `boolean5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePoles/CreateSquarePole/boolean3` — `boolean::2.0`
- inputs: 0 ← `transform4`; 1 ← `fuse4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `subtractchoices` = "bminusa" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePoles/CreateSquarePole/divide1` — `divide`
- inputs: 0 ← `boolean3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreatePoles/CreateSquarePole/fuse5` — `fuse::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePoles/CreateSquarePole/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreatePoles/CreateSquarePole/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 1

#### `/CreatePoles/CreateSquarePole/switch2` — `switch`
- inputs: 0 ← `divide1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreatePoles/CreateSquarePole/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = distance

#### `/CreatePoles/CreateSquarePole/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePoles/CreateSquarePole/SquarePoleHollowHoles` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePoles/CreateSquarePole/SquarePoleIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquarePoleOut

#### `/CreatePoles/CreateSquarePole/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `SquarePoleIn`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePoles/CreateSquarePole/SquarePoleHollowIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquarePoleHollowOut

#### `/CreatePoles/CreateSquarePole/SquarePoleHollowIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquarePoleHollowHoles

#### `/CreatePoles/CreateSquarePole/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `SquarePoleHollowIn`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePoles/CreateSquarePole/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `SquarePoleHollowIn1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePoles/CreateSquarePole/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalSquare

#### `/CreatePoles/CreateSquarePole/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalSquare

#### `/CreatePoles/CreateSquarePole/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalSquare

#### `/CreatePoles/CreateSquarePole/switch3` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate3`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/CreatePoles/CreateSquarePole/normal1` — `normal`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreatePoles/CreateSquarePole/PoleSquareOut` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ImageProcessing` (49 nodes, context Cop2)


#### `/ImageProcessing/CommercialSignMaker__4_8_Metal_Galvanized_01_basecolor_png` — `file`
- extra files (locked/stashed data?): CommercialSignMaker__4_8_Metal_Galvanized_01_basecolor_png.cop2
- parms [defaults: consensus(n=2)]: `filename` = $AB_TEX/Metal_Galvanized_01_basecolor.png "cinspace lin cinlut "" cinwhite 685 cingamma 0.6" · `nodename` = "fileext" · `reload` = 0 · `subframes` = "off" · `overridesize` = "natural" · `size` = 4096 4096 · `sizemenu` = 0 · `filter` = box · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `flipy` = "off" · `overridedepth` = "natural" · `linearize` = "on" · `colorspace` = "auto" · `depth` = "float16" · `depthmenu` = 0 · `usebwpoints` = "off" · `bwpoints` = 0 1 · `detectrange` = "off" · `manualdetect` = 0 · `singleimage` = "on" · `startframe` = 1 · `start` = 1 · `length` = 240 · `missingfr` = "closest" · `warnmissing` = "on" · `proxyenable` = "on" · `proxy2` = "" · `proxy4` = "" · `proxy8` = "" · `customprx1` = "z16" · `customfile1` = "" · `customprx2` = "z32" · `customfile2` = "" · `customprx3` = "z3" · `customfile3` = "" · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0 · `projdepth` = 0

#### `/ImageProcessing/geometry1` — `geometry`
- extra files (locked/stashed data?): geometry1.cop2
- parms [defaults: unknown]: `soppath` = ../../SignShapes/Shape_001/SignFacesFrontOut · `axis` = "z" · `fit` = "on" · `preserveaspect` = "on" · `detail` = 2 · `antialias` = 3 3 · `color` = 1 1 1 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `uniform` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../color1/size1")` ƒ`ch("../color1/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color1` — `color`
- extra files (locked/stashed data?): color1.cop2
- parms: `color` = 1 1 1 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = 4096 ƒ`ch("size1")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color2` — `color`
- extra files (locked/stashed data?): color2.cop2
- parms: `color` = 0 0 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../color1/size1")` ƒ`ch("../color1/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/composite1` — `composite`
- inputs: 0 ← `color1`; 1 ← `color2`; 2 ← `geometry1`
- extra files (locked/stashed data?): composite1.cop2
- parms [defaults: unknown]: `op` = "over" · `alphaop` = "usemain" · `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/blur1` — `blur`
- inputs: 0 ← `composite1`
- extra files (locked/stashed data?): blur1.cop2
- parms [defaults: unknown]: `xfilter` = catrom · `yfilter` = xfilter · `blursize` = 200 · `useindepy` = "off" · `blursizey` = 200 · `units` = "pixel" · `accurate` = "off" · `tolerance` = 0.10000000149011612 · `approximate` = "on" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 240

#### `/ImageProcessing/color3` — `color`
- extra files (locked/stashed data?): color3.cop2
- parms: `color` = 0.075000002980232239 0.30000001192092896 0.1875 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../color1/size1")` ƒ`ch("../color1/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/multiply1` — `multiply`
- inputs: 0 ← `color3`; 1 ← `blur1`
- extra files (locked/stashed data?): multiply1.cop2
- parms: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/font1` — `font`
- extra files (locked/stashed data?): font1.cop2
- parms: `font` = "Raleway Black Regular" · `usefile` = "off" · `text` = "HALS LIQUOR" · `file` = $HIP/slate.txt · `reload` = 0 · `textline` = 1 · `limitnum` = "off" · `numlines` = 1 · `textsize` = 400 · `tracking` = 0.20000000000000001 0 · `oblique` = 1 · `antialias` = 3 3 · `detail` = 0.5 · `autokern` = "on" · `units` = "uv" · `translate` = 0 0 · `scale` = 1 1 · `rotation` = 0 · `pivot` = 0.5 0.5 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = 4096 4096 · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/over1` — `over`
- inputs: 0 ← `font1`; 1 ← `multiply1`
- extra files (locked/stashed data?): over1.cop2
- parms [defaults: consensus(n=1)]: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/SignShape_001` — `null`
- inputs: 0 ← `over1`
- extra files (locked/stashed data?): SignShape_001.cop2

#### `/ImageProcessing/edge1` — `edge`
- inputs: 0 ← `geometry1`
- extra files (locked/stashed data?): edge1.cop2
- parms [defaults: unknown]: `type` = "prewitt" · `size` = 5 5 · `units` = "pixel" · `featuresize` = 0.25 · `noisethresh` = 0.05000000074505806 · `connectpass` = 1 · `connectthresh` = 0.0099999997764825821 · `antialias` = "on" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 240

#### `/ImageProcessing/dilateerode1` — `dilateerode`
- inputs: 0 ← `edge1`
- extra files (locked/stashed data?): dilateerode1.cop2
- parms: `size` = 20 · `useindepy` = "off" · `sizey` = 20 · `units` = "pixel" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 240

#### `/ImageProcessing/SignMetalBaseColor` — `null`
- inputs: 0 ← `CommercialSignMaker__4_8_Metal_Galvanized_01_basecolor_png`
- extra files (locked/stashed data?): SignMetalBaseColor.cop2

#### `/ImageProcessing/CommercialSignMaker__4_8_Galvanized_Metal_roughness1_png` — `file`
- extra files (locked/stashed data?): CommercialSignMaker__4_8_Galvanized_Metal_roughness1_png.cop2
- parms [defaults: consensus(n=2)]: `filename` = $AB_TEX/Galvanized_Metal_roughness1.png "cinspace lin cinlut "" cinwhite 685 cingamma 0.6" · `nodename` = "fileext" · `reload` = 0 · `subframes` = "off" · `overridesize` = "natural" · `size` = 4096 4096 · `sizemenu` = 0 · `filter` = box · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `flipy` = "off" · `overridedepth` = "natural" · `linearize` = "on" · `colorspace` = "auto" · `depth` = "float16" · `depthmenu` = 0 · `usebwpoints` = "off" · `bwpoints` = 0 1 · `detectrange` = "off" · `manualdetect` = 0 · `singleimage` = "on" · `startframe` = 1 · `start` = 1 · `length` = 240 · `missingfr` = "closest" · `warnmissing` = "on" · `proxyenable` = "on" · `proxy2` = "" · `proxy4` = "" · `proxy8` = "" · `customprx1` = "z16" · `customfile1` = "" · `customprx2` = "z32" · `customfile2` = "" · `customprx3` = "z3" · `customfile3` = "" · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0 · `projdepth` = 0

#### `/ImageProcessing/SignMetalRoughness` — `null`
- inputs: 0 ← `CommercialSignMaker__4_8_Galvanized_Metal_roughness1_png`
- extra files (locked/stashed data?): SignMetalRoughness.cop2

#### `/ImageProcessing/CommercialSignMaker__4_8_Metal_Galvanized_01_normal_png` — `file` [render]
- extra files (locked/stashed data?): CommercialSignMaker__4_8_Metal_Galvanized_01_normal_png.cop2
- parms [defaults: consensus(n=2)]: `filename` = $AB_TEX/Metal_Galvanized_01_normal.png "cinspace lin cinlut "" cinwhite 685 cingamma 0.6" · `nodename` = "fileext" · `reload` = 0 · `subframes` = "off" · `overridesize` = "natural" · `size` = 4096 4096 · `sizemenu` = 0 · `filter` = box · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `flipy` = "off" · `overridedepth` = "natural" · `linearize` = "on" · `colorspace` = "auto" · `depth` = "float16" · `depthmenu` = 0 · `usebwpoints` = "off" · `bwpoints` = 0 1 · `detectrange` = "off" · `manualdetect` = 0 · `singleimage` = "on" · `startframe` = 1 · `start` = 1 · `length` = 240 · `missingfr` = "closest" · `warnmissing` = "on" · `proxyenable` = "on" · `proxy2` = "" · `proxy4` = "" · `proxy8` = "" · `customprx1` = "z16" · `customfile1` = "" · `customprx2` = "z32" · `customfile2` = "" · `customprx3` = "z3" · `customfile3` = "" · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0 · `projdepth` = 0

#### `/ImageProcessing/SignMetalNormals` — `null`
- inputs: 0 ← `CommercialSignMaker__4_8_Metal_Galvanized_01_normal_png`
- extra files (locked/stashed data?): SignMetalNormals.cop2

#### `/ImageProcessing/geometry2` — `geometry`
- extra files (locked/stashed data?): geometry2.cop2
- parms [defaults: unknown]: `soppath` = ../../SignShapes/Rectangular/MainSignFrontFaces · `axis` = "z" · `fit` = "on" · `preserveaspect` = "on" · `detail` = 2 · `antialias` = 3 3 · `color` = 1 1 1 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `uniform` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color4` — `color`
- extra files (locked/stashed data?): color4.cop2
- parms: `color` = 0.25 0.5 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color5` — `color`
- extra files (locked/stashed data?): color5.cop2
- parms: `color` = 0 0 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/composite2` — `composite`
- inputs: 0 ← `color4`; 1 ← `color5`; 2 ← `geometry2`
- extra files (locked/stashed data?): composite2.cop2
- parms [defaults: unknown]: `op` = "over" · `alphaop` = "usemain" · `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = C.r · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/CONTROL` — `color`
- extra files (locked/stashed data?): CONTROL.cop2
- parms: `color` = 1 1 1 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = 4096 4096 · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/font2` — `font`
- extra files (locked/stashed data?): font2.cop2
- parms: `font` = Impact · `usefile` = "off" · `text` = "Happy's Liquor" · `file` = $HIP/slate.txt · `reload` = 0 · `textline` = 1 · `limitnum` = "off" · `numlines` = 1 · `textsize` = 600 · `antialias` = 3 3 · `detail` = 0.5 · `autokern` = "on" · `units` = "uv" · `translate` = 0 0 · `scale` = 1 1 · `rotation` = 0 · `pivot` = 0.5 0.5 · `color` = 0 0 0 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/over2` — `over`
- inputs: 0 ← `font2`; 1 ← `composite2`
- extra files (locked/stashed data?): over2.cop2
- parms [defaults: consensus(n=1)]: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/color12` — `color`
- extra files (locked/stashed data?): color12.cop2
- parms: `color` = 1 0 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")*.02` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/xform1` — `xform`
- inputs: 0 ← `color12`
- extra files (locked/stashed data?): xform1.cop2
- parms [defaults: unknown]: `units` = "pixel" · `t` = 0 1000 · `rz` = 0 · `s` = 1 1 · `p` = 0 0 · `xfilter` = box · `yfilter` = xfilter · `size` = 1 1 · `wrap` = "decal" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 240

#### `/ImageProcessing/over5` — `over`
- inputs: 0 ← `xform1`; 1 ← `over2`
- extra files (locked/stashed data?): over5.cop2
- parms [defaults: consensus(n=1)]: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/MainSignOut` — `null` [display]
- inputs: 0 ← `over5`
- extra files (locked/stashed data?): MainSignOut.cop2

#### `/ImageProcessing/font3` — `font`
- extra files (locked/stashed data?): font3.cop2
- parms: `font` = Impact · `usefile` = "off" · `text` = BEER-WINE-EBT · `file` = $HIP/slate.txt · `reload` = 0 · `textline` = 1 · `limitnum` = "off" · `numlines` = 1 · `textsize` = 500 · `antialias` = 3 3 · `detail` = 0.5 · `autokern` = "on" · `units` = "uv" · `translate` = 0 0 · `scale` = 1 1 · `rotation` = 0 · `pivot` = 0.5 0.5 · `color` = 0 0 0 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color6` — `color`
- extra files (locked/stashed data?): color6.cop2
- parms: `color` = 0.25 0.5 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color7` — `color`
- extra files (locked/stashed data?): color7.cop2
- parms: `color` = 0 0 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/geometry3` — `geometry`
- extra files (locked/stashed data?): geometry3.cop2
- parms [defaults: unknown]: `soppath` = ../../SignShapes/Rectangular/MainSignTopFaces · `axis` = "z" · `fit` = "on" · `preserveaspect` = "on" · `detail` = 2 · `antialias` = 3 3 · `color` = 1 1 1 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `uniform` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/composite3` — `composite`
- inputs: 0 ← `color6`; 1 ← `color7`; 2 ← `geometry3`
- extra files (locked/stashed data?): composite3.cop2
- parms [defaults: unknown]: `op` = "over" · `alphaop` = "usemain" · `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = C.r · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/over3` — `over`
- inputs: 0 ← `font3`; 1 ← `composite3`
- extra files (locked/stashed data?): over3.cop2
- parms [defaults: consensus(n=1)]: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/TopSignOut` — `null`
- inputs: 0 ← `over3`
- extra files (locked/stashed data?): TopSignOut.cop2

#### `/ImageProcessing/cornerramp1` — `cornerramp`
- extra files (locked/stashed data?): cornerramp1.cop2
- parms [defaults: unknown]: `distance` = "radial" · `keepaspect` = "on" · `points` = 4 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0 · `p1pos` = 0 0 · `p1color` = 0.5 1 0 1 · `p1weight` = 1 · `p2pos` = 1 0 · `p2color` = 0 0.5 1 1 · `p2weight` = 1 · `p3pos` = 0 1 · `p3color` = 0 1 0 1 · `p3weight` = 1 · `p4pos` = 1 1 · `p4color` = 0 1 1 1 · `p4weight` = 1

#### `/ImageProcessing/color9` — `color`
- extra files (locked/stashed data?): color9.cop2
- parms: `color` = 0 0 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/geometry4` — `geometry`
- extra files (locked/stashed data?): geometry4.cop2
- parms [defaults: unknown]: `soppath` = ../../SignShapes/Rectangular/TopDetailFaces · `axis` = "z" · `fit` = "on" · `preserveaspect` = "on" · `detail` = 2 · `antialias` = 3 3 · `color` = 1 1 1 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `uniform` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/composite4` — `composite`
- inputs: 0 ← `cornerramp1`; 1 ← `color9`; 2 ← `geometry4`
- extra files (locked/stashed data?): composite4.cop2
- parms [defaults: unknown]: `op` = "over" · `alphaop` = "usemain" · `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = C.r · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/color8` — `color`
- extra files (locked/stashed data?): color8.cop2
- parms: `color` = 0.25 0.5 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/TopDetailFacesOut` — `null`
- inputs: 0 ← `composite4`
- extra files (locked/stashed data?): TopDetailFacesOut.cop2

#### `/ImageProcessing/font4` — `font`
- extra files (locked/stashed data?): font4.cop2
- parms: `font` = Impact · `usefile` = "off" · `text` = "OPEN 24 HOURS" · `file` = $HIP/slate.txt · `reload` = 0 · `textline` = 1 · `limitnum` = "off" · `numlines` = 1 · `textsize` = 300 · `tracking` = 0.10000000000000001 0 · `antialias` = 3 3 · `detail` = 0.5 · `autokern` = "on" · `units` = "uv" · `translate` = 0 0 · `scale` = 1 1 · `rotation` = 0 · `pivot` = 0.5 0.5 · `color` = 0 0 0 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color10` — `color`
- extra files (locked/stashed data?): color10.cop2
- parms: `color` = 0.25 0.5 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/color11` — `color`
- extra files (locked/stashed data?): color11.cop2
- parms: `color` = 0 0 0 1 · `comp4` = 1 · `scalar` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/geometry5` — `geometry`
- extra files (locked/stashed data?): geometry5.cop2
- parms [defaults: unknown]: `soppath` = ../../SignShapes/Rectangular/BottomFaces · `axis` = "z" · `fit` = "on" · `preserveaspect` = "on" · `detail` = 2 · `antialias` = 3 3 · `color` = 1 1 1 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `uniform` = 1 · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `overridesize` = "on" · `size` = ƒ`ch("../CONTROL/size1")` ƒ`ch("../CONTROL/size2")` · `sizemenu` = 0 · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `planes` = "rgba" · `addplanes` = "m" · `addplaneop` = "replace" · `customplanes` = "" · `depth` = "default" · `depthmenu` = 0 · `depthglobal` = ƒ`$CDEPTH` · `usebwpoints` = "off" · `bwpoints` = ƒ`$CBP` ƒ`$CWP` · `interlace` = "none" · `idominance` = "odd" · `overriderange` = "off" · `singleimage` = "off" · `start` = ƒ`$FSTART` · `length` = ƒ`$NFRAMES` · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0

#### `/ImageProcessing/composite5` — `composite`
- inputs: 0 ← `color10`; 1 ← `color11`; 2 ← `geometry5`
- extra files (locked/stashed data?): composite5.cop2
- parms [defaults: unknown]: `op` = "over" · `alphaop` = "usemain" · `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = C.r · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/over4` — `over`
- inputs: 0 ← `font4`; 1 ← `composite5`
- extra files (locked/stashed data?): over4.cop2
- parms [defaults: consensus(n=1)]: `units` = "uv" · `t` = 0 0 · `rz` = 0 · `s` = 1 1 · `p` = 0.5 0.5 · `filter` = box · `wrap` = "decal" · `fgweight` = 1 · `bgweight` = 1 · `spacer` = "" · `useblur` = "off" · `mblur` = 1 · `mbias` = 0 · `mseg` = 10 · `mtype` = "velocity" · `planemerge` = "keepall" · `depthmatch` = "promote" · `rangematch` = "extend" · `ratematch` = "first" · `framematch` = "nearest" · `effectamount` = 1 · `maskinput` = "mask" · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `scopergba` = 15 · `pscope` = * · `fscope` = "all" · `frange` = 1 1 · `fdropoff` = 0 0 · `fdropfunc` = "linear" · `foutside` = 0 · `flist` = * · `fmenu` = "scopeall" · `fautoadjust` = "on" · `currange` = 1

#### `/ImageProcessing/BottomSignOut` — `null`
- inputs: 0 ← `over4`
- extra files (locked/stashed data?): BottomSignOut.cop2

### Network `/mats` (8 nodes, context Vop)

- network boxes: `__netbox1`

#### `/mats/SignFaces` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.80000000000000004 0.80000000000000004 0.80000000000000004 · `albedomult` = 0.10000000000000001 · `rough` = 0.10000000000000001 · `reflect` = 0.10000000000000001 · `emitint` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = op:`opfullpath('../../ImageProcessing/SignShape_001')` · `diffuse_folder_14_3` = 0 · `emitcolor_useTexture` = "on" · `emitcolor_texture` = op:`opfullpath('../../ImageProcessing/SignShape_001')` · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/SignMetal` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `metallic` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Galvanized_01_basecolor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Metal_Galvanized_01_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Galvanized_01_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/surfacecolor1` — `surfacecolor::3.0` [display, render]
- parms: `usePointColor` = "on"

#### `/mats/Emits` — `principledshader::2.0`
- inputs: 27 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0 0 0 · `basecolor_usePointColor` = "off" · `ior` = 1.74 · `rough` = 0 · `emitint` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Sign_RectangularMainSign` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePointColor` = "off" · `ior` = 1.1000000000000001 · `emitint` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = op:`opfullpath('../../ImageProcessing/MainSignOut')` · `diffuse_folder_14_3` = 0 · `emitcolor_useTexture` = "on" · `emitcolor_texture` = op:`opfullpath('../../ImageProcessing/MainSignOut')` · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Sign_RectangularTopSign` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePointColor` = "off" · `ior` = 1.1000000000000001 · `basecolor_useTexture` = "on" · `basecolor_texture` = op:`opfullpath('../../ImageProcessing/TopSignOut')` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Sign_RectangularTopDetailFaces` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `ior` = 1.1000000000000001 · `basecolor_useTexture` = "on" · `basecolor_texture` = op:`opfullpath('../../ImageProcessing/TopDetailFacesOut')` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Sign_RectangularBottomSign` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `ior` = 1.1000000000000001 · `basecolor_useTexture` = "on" · `basecolor_texture` = op:`opfullpath('../../ImageProcessing/BottomSignOut')` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateSideMount` (4 nodes, context Sop)


#### `/CreateSideMount/subnet1` — `subnet`

#### `/CreateSideMount/subnet2` — `subnet`

#### `/CreateSideMount/switch1` — `switch`
- inputs: 0 ← `subnet1`; 1 ← `subnet2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateSideMount/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreateSideMount/subnet1` (34 nodes, context Sop)

- dots: __dot1 ← transform3 0 1; __dot2 ← transform1 0 1; __dot4 ← transform1 0 1

#### `/CreateSideMount/subnet1/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../SideSupportLength")` ƒ`ch("../../../SideSupportSize")` ƒ`ch("sizey")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateSideMount/subnet1/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSideMount/subnet1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = -0.10000000000000001 0 0 · `r` = 0 0 26.551296798185732 · `s` = 100 1 0.90000000000000002 · `scale` = 1 · `p` = ƒ`$XMAX` 0 ƒ`$CEZ`

#### `/CreateSideMount/subnet1/knife1` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateSideMount/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateSideMount/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateSideMount/subnet1/merge1` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `polyfill1`

#### `/CreateSideMount/subnet1/bound1` — `bound`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateSideMount/subnet1/group1` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateSideMount/subnet1/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateSideMount/subnet1/transform3` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1.3999999999999999 4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSideMount/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateSideMount/subnet1/transform4` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.84999999999999998 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSideMount/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateSideMount/subnet1/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSideMount/subnet1/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CreateSideMount/subnet1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateSideMount/subnet1/group2` — `groupcreate`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateSideMount/subnet1/delete2` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateSideMount/subnet1/transform6` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSideMount/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.059999999999999998 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateSideMount/subnet1/merge2` — `merge`
- inputs: 0 ← `polyextrude2`; 1 ← `merge1`; 2 ← `polyextrude1`

#### `/CreateSideMount/subnet1/EdgeBev1` — `groupcreate`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateSideMount/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.0070000000000000001 · `filletshape` = "round" · `divisions` = 1

#### `/CreateSideMount/subnet1/color1` — `color`
- inputs: 0 ← `polybevel1`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateSideMount/subnet1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateSideMount/subnet1/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateSideMount/subnet1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideMountStructure

#### `/CreateSideMount/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateSideMount/subnet1/merge3` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `copytopoints1`

#### `/CreateSideMount/subnet1/switch1` — `switch`
- inputs: 0 ← `groupdelete1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddBracketBolts")`

#### `/CreateSideMount/subnet1/transform5` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSideMount/subnet1/transform7` — `xform` [display, render]
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSideMount/subnet1/output0` — `output`
- inputs: 0 ← `transform7`
- parms: `outputidx` = 0

### Network `/CreateSideMount/subnet2` (46 nodes, context Sop)


#### `/CreateSideMount/subnet2/box4` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.038678482174873352 0.99906444549560547 0.076804216951131821 · `t` = 0.23066075146198273 9.299532413482666 0.0005114581435918808 · `divrate` = 4 4 4

#### `/CreateSideMount/subnet2/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.45000003278255463 0.13554286956787109 0.10000000149011612 · `t` = 0.42500001937150955 9.625 0 · `divrate` = 4 4 4

#### `/CreateSideMount/subnet2/edit1` — `edit`
- inputs: 0 ← `box2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.40000000596046448 9.7552719116210938 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateSideMount/subnet2/blast1` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 5 · `negate` = "on"

#### `/CreateSideMount/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateSideMount/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.14999999999999999 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateSideMount/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `box4`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.902115 · `pathtype` = "quadcut"

#### `/CreateSideMount/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 8e2:0.111391 · `pathtype` = "quadcut"

#### `/CreateSideMount/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 13e1:0.733423 · `pathtype` = "quadcut"

#### `/CreateSideMount/subnet2/knife3` — `knife`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.25 9.680272102355957 0 · `dir` = 1 -6.1232342629258393e-17 0

#### `/CreateSideMount/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = "11 20" · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateSideMount/subnet2/box3` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.14999993145465851 0.10000038146972656 0.05000000074505806 · `t` = 0.67500001192092896 9.7499995231628418 0 · `divrate` = 4 4 4

#### `/CreateSideMount/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `box3`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.165419 · `pathtype` = "quadcut"

#### `/CreateSideMount/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e0:0.826328 · `pathtype` = "quadcut"

#### `/CreateSideMount/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e1:0.046062 · `pathtype` = "quadcut"

#### `/CreateSideMount/subnet2/blast2` — `blast`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=1024)]: `group` = "2 13 21" · `negate` = "off"

#### `/CreateSideMount/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p8-16-23-12 · `dstgroup` = "p19-9 p20-19 p13-20"

#### `/CreateSideMount/subnet2/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=259)]: `group` = "p3-7 p4-0" · `grouptype` = "edges" · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/CreateSideMount/subnet2/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=259)]: `group` = "p6-22-26-34-7-35-27-15-11-28-36-4-37-29-17-5-8-16-23-12-6 p2-21-25-33-3-32-24-14-10-31-39-0-38-30-18-1-9-19-20-13-2 p6-2 p13-12 p8-9 p1-5" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/CreateSideMount/subnet2/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/CreateSideMount/subnet2/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0.69999998807907104 9.75 0 · `rad` = 1 1 · `radscale` = 0.027 · `height` = 1 · `cols` = 20

#### `/CreateSideMount/subnet2/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `tube2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "on" · `usebbseamedges` = "on" · `useabseamedges` = "on"

#### `/CreateSideMount/subnet2/fuse4` — `fuse`
- inputs: 0 ← `boolean1`

#### `/CreateSideMount/subnet2/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = abseams · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateSideMount/subnet2/divide1` — `divide`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateSideMount/subnet2/switch_HR` — `switch`
- inputs: 0 ← `polybridge1`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateSideMount/subnet2/null1` — `null`
- inputs: 0 ← `switch_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSideMount/subnet2/blast3` — `blast`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=1024)]: `group` = "3 12 20" · `negate` = "off"

#### `/CreateSideMount/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p16-8 p23-16 p12-23" · `dstgroup` = p9-19-20-13

#### `/CreateSideMount/subnet2/reverse1` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSideMount/subnet2/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=259)]: `group` = "p2-9 p1-8" · `grouptype` = "edges" · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "off"

#### `/CreateSideMount/subnet2/fuse5` — `fuse`
- inputs: 0 ← `polybevel6`

#### `/CreateSideMount/subnet2/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=259)]: `group` = "p32-14-21-20-0-1-25-24-12-29 p28-33-47-45-44-46-32 p29-39-37-36-38-28 p2-15-5-4-13-3-2 p16-30-41-40-42-43-31-34-49-48-50-51-35-18-22-23-10-8-26-27-24 p26-25 p21-22 p23-20 p17-6-7-19-15 p5-0 p10-11-9-17" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/CreateSideMount/subnet2/fuse2` — `fuse`
- inputs: 0 ← `polybevel2`

#### `/CreateSideMount/subnet2/switch2` — `switch`
- inputs: 0 ← `reverse1`; 1 ← `fuse2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateSideMount/subnet2/merge4` — `merge`
- inputs: 0 ← `null1`; 1 ← `polybridge2`; 2 ← `switch2`

#### `/CreateSideMount/subnet2/mirror1` — `mirror`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `origin` = 0 9.3499999999999996 0 · `dist` = 0 · `dir` = 0 1 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateSideMount/subnet2/normal2` — `normal`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateSideMount/subnet2/transform8` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = -0.016090776771306992 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSideMount/subnet2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateSideMount/subnet2/groupdelete2` — `groupdelete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateSideMount/subnet2/util_pole_bracket` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSideMount/subnet2/transform10` — `xform`
- inputs: 0 ← `util_pole_bracket`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSideMount/subnet2/transform9` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateSideMount/subnet2/OUT` — `null` [display, render]
- inputs: 0 ← `transform9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSideMount/subnet2/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/CreatePoles/CreateSquarePole/attribwrangle1` · `snippet` (attribwrangle)
```c
vector one = point(0,'P', 0);
vector two = point(0,'P', 1);

f@distance = distance(one, two);
```
