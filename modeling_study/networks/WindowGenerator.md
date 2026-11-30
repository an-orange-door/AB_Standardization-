# WindowGenerator 3.1 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.WindowGenerator.3.1.hda`
- extracted: `C:/abtmp/mx/WindowGenerator_3.1/AB_8_8Sop_1WindowGenerator_8_83.1`
- operator: `AB::WindowGenerator::3.1` label "AB Window Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 1025
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `WindowShape` "Window Shape" ordinal · default `0` · menu: 0 `0` Rectangle, 1 `1` Round Top, 2 `2` Bay
- `WIN_MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Pricipled, 1 `1` Unreal, 2 `2` Unity
- `UV_layout` "UV Layout" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `ToolModeOn` "Tool Mode" toggle · default `0`
- `WidowBaseOptions` "Widow Base Options" label · default `Widow Base Options` · hidewhen `{ WindowShape == 2 }`
- `WindowWidth` "Window Width" float · default `0.9` · range `0.01 10` · hidewhen `{ WindowShape == 2 }`
- `WindowHeight` "Window Height" float · default `1.5` · range `0.01 10` · hidewhen `{ WindowShape == 2 }`
- `CasingDepth` "Wall Opening Depth" float · default `0.3` · range `0.01 1` · hidewhen `{ WindowShape == 2 }`
- `sepparm` "" separator · default ``
- `WidowCasingOptions` "Widow Casing Options" label · default `Widow Casing Options` · hidewhen `{ WindowShape == 2 }`
- `CasingWidth` "Casing Width" float · default `0.02` · range `0.01! 0.05` · hidewhen `{ WindowShape != 0 }`
- `WidowFrameOptions` "Widow Frame Options" label · default `Widow Frame Options` · hidewhen `{ WindowShape != 0 }`
- `WinFrameWidthRect` "Frame Width" float · default `0.08` · range `0.0001 0.2` · hidewhen `{ WindowShape != 0 }`
- `SK_WinFrameDepthRect` "Frame Depth" float · default `0.1` · range `0.0001! 0.2` · hidewhen `{ WindowShape != 0 }`
- `WinFrameWidthRound` "Frame Width" float · default `0.02` · range `0.0001 0.2` · hidewhen `{ WindowShape != 1 }`
- `SK_WinFrameDepthRound` "Frame Depth" float · default `0.1` · range `0.0001! 0.2` · hidewhen `{ WindowShape != 1 }`
- `sepparm3` "" separator · default ``
- `TrimOptions` "Trim Options" label · default `Trim Options` · hidewhen `{ WindowShape == 2 }`
- `AddExtWindowTrim` "Add Exterior Trim" toggle · default `1` · hidewhen `{ WindowShape == 2 }`
- `WindowTrimStyle` "Trim Style" integer · default `0` · range `0 1!` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `ExteriorTrimWidth` "Exterior Trim Width" float · default `0.1` · range `0.001 1` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `ExteriorTrimDepth` "Exterior Trim Depth" float · default `0.05` · range `0.001 1` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `TopTrimDetailDepth` "Top Trim Detail Depth" float · default `0.02` · range `0.001! 0.1` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `SillThickness` "Sill Thickness" float · default `0.1` · range `0.001! 1` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `SillExtrusion` "Sill Extrusion" float · default `0.2` · range `0.001! 0.4` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `AdjustLowerTrimHeight` "Adjust Lower Trim Height" float · default `0` · range `0! 1` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- `sepparm2` "" separator · default ``
- `RectangularWindowOptions` "Rectangular Window Options" label · default `Rectangular Window Options` · hidewhen `{ WindowShape != 0 }`
- `RectangularWindowType` "Window Type" ordinal · default `2` · hidewhen `{ WindowShape != 0 }` · menu: 0 `0` Single, 1 `1` Split Vert, 2 `2` Split Horiz, 3 `3` 1 left 2 right, 4 `4` 2 Left 1 Right
- `MullionDFoubleSided` "Double Sided" toggle · default `1` · hidewhen `{ WindowShape != 0 }`
- `WindowStyleSingle` "Window Style" ordinal · default `0` · hidewhen `{ RectangularWindowType != 0 } { WindowShape != 0 }` · menu: 0 `0` Casement, 1 `1` Mullioned, 2 `2` Awning, 3 `3` Jalousie
- `MulliuonStyle` "Mullion Style" ordinal · default `0` · hidewhen `{ WindowStyleSingle != 1 } { WindowShape != 0 }` · menu: 0 `0` Even, 1 `1` Edge
- `HorizMullions` "Horiz Mullions" integer · default `2` · range `1! 6!` · hidewhen `{ MulliuonStyle != 0 } { WindowStyleSingle != 1 } { WindowShape != 0 }`
- `VertMullions` "Vert Mullions" integer · default `4` · range `1! 6` · hidewhen `{ MulliuonStyle != 0 } { WindowStyleSingle != 1 } { WindowShape != 0 }`
- `MullionSize` "Mullion Size" float · default `0.02` · range `0.0001 0.1` · hidewhen `{ MulliuonStyle != 0 } { WindowStyleSingle != 1 } { WindowShape != 0 }`
- `AddMullionBevels` "Add Bevels" toggle · default `0` · hidewhen `{ WindowShape != 0 }`
- `offset` "Distance" float · default `0.002` · range `0! 1` · hidewhen `{ AddMullionBevels != 1 }`
- `filletshape` "Shape" ordinal · default `chamfer` · hidewhen `{ AddMullionBevels != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `divisions` "Divisions" integer · default `1` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ AddMullionBevels != 1 }`
- `JalNumberOfPanes` "Number of Panes" integer · default `16` · range `1! 50` · hidewhen `{ WindowStyleSingle != 3 }`
- `RotateOpen` "Open Amount" float · default `0` · range `2.5! 90` · hidewhen `{ WindowStyleSingle != 3 }`
- `sepparm4` "" separator · default `` · hidewhen `{ RectangularWindowType != 1 } { WindowShape != 0 }`
- `WindowStyleSplitV` "Window Style" ordinal · default `0` · hidewhen `{ RectangularWindowType != 1 } { WindowShape != 0 }` · menu: 0 `0` Gliding, 1 `1` Passthrough
- `WindowGlideOpening` "Window Open" float · default `0` · range `0! 0.2` · hidewhen `{ RectangularWindowType != 1 } { WindowShape != 0 }`
- `WindowSplitLeftOpen` "Left Opening" float · default `0` · range `0! 90!` · hidewhen `{ WindowStyleSplitV != 1 } { RectangularWindowType != 1 }`
- `WindowSplitRioghtOpen` "Right Opening" float · default `0` · range `0! 90!` · hidewhen `{ WindowStyleSplitV != 1 } { RectangularWindowType != 1 }`
- `sepparm5` "" separator · default `` · hidewhen `{ RectangularWindowType != 2 } { WindowShape != 0 }`
- `WindowStyleSplitH` "Window Style" ordinal · default `0` · hidewhen `{ RectangularWindowType != 2 }` · menu: 0 `0` Double Hung, 1 `1` Awning Top , 2 `2` Awning Bottom
- `SK_HorizAdjustement_01` "Horiz Adj" float · default `0` · range `-0.5 0.5` · hidewhen `{ RectangularWindowType != 2 }`
- `AwningTopOpen` "Awning Top Open" float · default `0` · range `0 90` · hidewhen `{ WindowStyleSplitH != 1 } { RectangularWindowType != 2 }`
- `AwningBottomOpen` "Awning Bottom Open" float · default `0` · range `0 90` · hidewhen `{ WindowStyleSplitH != 2 } { RectangularWindowType != 2 }`
- `sepparm8` "" separator · default `` · hidewhen `{ WindowShape != 0 }`
- `SK_VertAdjustement_02` "Vert Adj" float · default `0` · range `-0.5 0.5` · hidewhen `{ RectangularWindowType != 3 } { WindowShape != 0 }`
- `SK_HorizAdjustement_02` "Horiz Adj" float · default `0` · range `-0.5 0.5` · hidewhen `{ RectangularWindowType != 3 } { WindowShape != 0 }`
- `sepparm9` "" separator · default `` · hidewhen `{ WindowShape != 0 }`
- `SK_VertAdjustement_03` "Vert Adj" float · default `0` · range `-0.5 0.5` · hidewhen `{ RectangularWindowType != 4 } { WindowShape != 0 }`
- `SK_HorizAdjustement_03` "Horiz Adj" float · default `0` · range `-0.5 0.5` · hidewhen `{ RectangularWindowType != 4 } { WindowShape != 0 }`
- `RoundTopWindowOptions` "Round Top Window Options" label · default `Round Top Window Options` · hidewhen `{ WindowShape != 1 }`
- `SK_WinStyleSkyscraperRound` "Window Style" ordinal · default `0` · hidewhen `{ WindowShape != 1 }` · menu: 0 `0` Single, 1 `1` Double
- `SK_WallBorder` "Wall Boarder" float · default `0.1` · range `0.02! 0.2` · hidewhen `{ WindowShape != 1 }`
- `WindowDepth` "Window Depth" float · default `0.1` · range `0.01 0.4` · hidewhen `{ WindowShape != 1 }`
- `RoundTopRes` "Arc Divs" integer · default `44` · range `4! 100` · hidewhen `{ WindowShape != 1 }`
- `AddWallBevels` "Add Wall Bevels" toggle · default `1` · hidewhen `{ WindowShape != 1 }`
- `RndWallBevel` "Wall Bevel " float · default `0.02` · range `0.0001! 0.1` · hidewhen `{ AddWallBevels != 1 } { WindowShape != 1 }`
- `RndWallfilletshape` "Shape" ordinal · default `round` · hidewhen `{ AddWallBevels != 1 } { WindowShape != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `RndWallDivs` "Divisions" integer · default `4` · range `1! 20` · disablewhen `{ RndWallfilletshape == none }` · hidewhen `{ AddWallBevels != 1 } { WindowShape != 1 }`
- `AddFrameBevels` "Add Frame Bevels" toggle · default `1` · hidewhen `{ WindowShape != 1 } { WindowShape != 1 }`
- `RndFrameBev` "Frame Bevel" float · default `0.006` · range `0! 1` · hidewhen `{ AddFrameBevels != 1 } { WindowShape != 1 }`
- `RndFrameFilletshape` "Shape" ordinal · default `round` · hidewhen `{ AddFrameBevels != 1 } { WindowShape != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `RndFrameDivisions` "Divisions" integer · default `4` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ AddFrameBevels != 1 } { WindowShape != 1 }`
- `sepparm7` "" separator · default ``
- `BayWindowOptions` "Bay Window Options" label · default `Bay Window Options` · hidewhen `{ WindowShape != 2 }`
- `NumberOfWindowSides` "Window Sides" integer · default `0` · range `3! 6!`
- `BayWallOpeningWidth` "Wall Opening Width" float · default `2` · range `0 10` · hidewhen `{ WindowShape != 2 }`
- `BayWallOpeningHeight` "Wall Opening Height" float · default `2` · range `0 10` · hidewhen `{ WindowShape != 2 }`
- `LowerTrimHeight` "Lower Trim Height" float · default `0.2` · range `0 10` · hidewhen `{ WindowShape != 2 }`
- `LowerDetailHeight` "Lower Detail Height" float · default `1` · range `0 2` · hidewhen `{ WindowShape != 2 }`
- `LowerDetailScaleAdjust` "Lower Detail Scale Adj" float · default `0.2` · range `0! 1`
- `UpperTrimHeight` "Upper Trim Height" float · default `0.1` · range `0 10` · hidewhen `{ WindowShape != 2 }`
- `UpperDetailHeight` "Upper Detail Height" float · default `0.5` · range `0 10` · hidewhen `{ WindowShape != 2 }`
- `UpperDetailScaleAdjust` "Upper Detail Scale Adj" float · default `0.4` · range `0! 1`
- `ColorOptions` "Color Options" label · default `Color Options`
- `CasementColor` "Casement" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ WindowShape == 2 }`
- `FrameColor` "Frame" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ WindowShape == 2 }`
- `GlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1` · hidewhen `{ WindowShape == 2 }`
- `WindowTrimColor` "Window Trim" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ AddExtWindowTrim != 1 } { WindowShape == 2 }`
- **[group] Tool Options** (`folder6_1`)
  - `labelparm` "Skyscraper" label · default ``
  - `WindowSkyStyleSwitch` "Sky Com Switch" integer · default `0` · range `0 10`
  - `WindowCommercialCasementOn` "Win Sky Casement On" integer · default `0` · range `0 10`

## Node type census

`xform` 113, `object_merge` 74, `merge` 74, `delete` 67, `null` 64, `knife` 58, `groupcreate` 56, `polyextrude::2.0` 51, `switch` 45, `subnet` 36, `output` 35, `attribcreate::2.0` 30, `normal` 27, `block_begin` 26, `groupdelete` 24, `block_end` 22, `reverse` 19, `uvunwrap` 19, `attribdelete` 14, `box` 12, `fuse::2.0` 12, `polybevel::3.0` 12, `color` 12, `AB::GroupWalls::2.0` 9, `convert` 9, `xformbyattrib` 8, `polysplit::2.0` 8, `mirror` 7, `uvlayout::3.0` 7, `attribwrangle` 7, `grid` 6, `blast` 6, `copytopoints::2.0` 5, `edit` 5, `skin` 5, `partition` 4, `bound` 4, `grouprange` 3, `boolean::2.0` 3, `texture` 3, `fuse` 3, `attribpromote` 3, `line` 2, `polybevel::2.0` 2, `circle` 2, `add` 2, `uvflatten::3.0` 2, `uvtransform::2.0` 1, `uvlayout::2.0` 1, `hole` 1, `polyfill` 1, `carve` 1, `polywire` 1, `name` 1

## Nested HDA types used

- `AB::GroupWalls::2.0` ×9

## Networks

### Network `/ (asset root)` (11 nodes, context Sop)


#### `/CreateWinPane` — `subnet`

#### `/WindowPlaneOut` — `null`
- inputs: 0 ← `CreateWinPane`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCasement` — `subnet`

#### `/WindowCasingOut` — `null`
- inputs: 0 ← `CreateCasement`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows` — `subnet` [display, render]

#### `/CreateRoundTopWindows` — `subnet`

#### `/CreateBayWindows` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `CreateRectangularWindows`; 1 ← `CreateRoundTopWindows`; 2 ← `CreateBayWindows`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../WindowShape")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CreateWindowBase` — `subnet`

#### `/WindowBaseOut` — `null`
- inputs: 0 ← `CreateWindowBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateWinPane` (5 nodes, context Sop)


#### `/CreateWinPane/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowBaseOut

#### `/CreateWinPane/reverse1` — `reverse` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateWinPane/delete2` — `delete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWinPane/switch1` — `switch`
- inputs: 0 ← `reverse1`; 1 ← `delete2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateWinPane/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreateCasement` (11 nodes, context Sop)


#### `/CreateCasement/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowBaseOut

#### `/CreateCasement/delete3` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCasement/reverse1` — `reverse`
- inputs: 0 ← `delete3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCasement/reverse2` — `reverse`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCasement/polyext_CasementDepth` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../CasingDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateCasement/transform1` — `xform`
- inputs: 0 ← `polyext_CasementDepth`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCasement/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCasement/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateCasement/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateCasement/WinCasement` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateCasement/output0` — `output` [display, render]
- inputs: 0 ← `WinCasement`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows` (23 nodes, context Sop)


#### `/CreateRectangularWindows/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowOut

#### `/CreateRectangularWindows/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowCasingOut

#### `/CreateRectangularWindows/merge1` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge2`

#### `/CreateRectangularWindows/switch8` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/switch12` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WindowCommercialCasementOn")`

#### `/CreateRectangularWindows/switch11` — `switch`
- inputs: 0 ← `switch8`; 1 ← `switch12`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/CreateRectangularWindows/color_WinCasement` — `color`
- inputs: 0 ← `switch11`
- parms: `group` = @name=WinCasement · `class` = 3 · `color` = ƒ`ch("../../CasementColorr")` ƒ`ch("../../CasementColorg")` ƒ`ch("../../CasementColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRectangularWindows/colorWindowFrame` — `color`
- inputs: 0 ← `color_WinCasement`
- parms: `group` = @name=WindowFrame · `class` = 3 · `color` = ƒ`ch("../../FrameColorr")` ƒ`ch("../../FrameColorg")` ƒ`ch("../../FrameColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRectangularWindows/colorWindowGlass` — `color`
- inputs: 0 ← `colorWindowFrame`
- parms: `group` = @name=WindowGlass · `class` = 3 · `color` = ƒ`ch("../../GlassColorr")` ƒ`ch("../../GlassColorg")` ƒ`ch("../../GlassColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRectangularWindows/WindowTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowTrim

#### `/CreateRectangularWindows/colorWindowTrim` — `color`
- inputs: 0 ← `WindowTrimIn`
- parms: `group` = @name=WindowTrim · `class` = 3 · `color` = ƒ`ch("../../WindowTrimColorr")` ƒ`ch("../../WindowTrimColorg")` ƒ`ch("../../WindowTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRectangularWindows/merge2` — `merge`
- inputs: 0 ← `colorWindowGlass`; 1 ← `colorWindowTrim`

#### `/CreateRectangularWindows/switch_AddTrim` — `switch` [display, render]
- inputs: 0 ← `colorWindowGlass`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddExtWindowTrim")`

#### `/CreateRectangularWindows/normal2` — `normal`
- inputs: 0 ← `switch_AddTrim`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRectangularWindows/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = *

#### `/CreateRectangularWindows/OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/attribdel_CD` — `attribdelete`
- inputs: 0 ← `OUT`
- parms: `vtxdel` = Cd

#### `/CreateRectangularWindows/switch_ColorOff` — `switch`
- inputs: 0 ← `attribdel_CD`; 1 ← `OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../use_color")`

#### `/CreateRectangularWindows/output0` — `output`
- inputs: 0 ← `switch_ColorOff`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows` — `subnet`

#### `/CreateRectangularWindows/WindowOut` — `null`
- inputs: 0 ← `CreateRectWindows`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim` — `subnet`

#### `/CreateRectangularWindows/WindowTrim` — `null`
- inputs: 0 ← `CreateWindowTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows` (37 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow` — `subnet` [display, render]

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/switch4` — `switch`
- inputs: 0 ← `SingleWindow`; 1 ← `SplitVertWindow`; 2 ← `SpliHorizWindow`; 3 ← `SpitVertTwoRight`; 4 ← `SplitVertTwoLeft`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../RectangularWindowType")`

#### `/CreateRectangularWindows/CreateRectWindows/switch5` — `switch`
- inputs: 0 ← `SingleWindow`; 1 ← `SplitVertWindow`; 2 ← `SpliHorizWindow`; 3 ← `SpitVertTwoRight`; 4 ← `SplitVertTwoLeft`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../WindowSkyStyleSwitch")`

#### `/CreateRectangularWindows/CreateRectWindows/switch6` — `switch`
- inputs: 0 ← `switch4`; 1 ← `switch5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../ToolModeOn")`

#### `/CreateRectangularWindows/CreateRectWindows/output0` — `output`
- inputs: 0 ← `switch6`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.8875073194503784 1.7801028490066528 · `t` = 3.22245591878891 1.8303527235984802 -15.03152847290039 · `r` = 0 0 0 · `rows` = 2 · `cols` = 3

#### `/CreateRectangularWindows/CreateRectWindows/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude13/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront3 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront3 · `dist` = 0.013 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/delete4` — `delete`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = p11-10-9-7-5-3-0-1-2-4-6-8-11 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.023052215576171875 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/edit1` — `edit`
- inputs: 0 ← `polyextrude16`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 123-166 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 0 · `p` = 3.213099956512451 1.8287999629974365 -15.054553985595703 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/CreateRectangularWindows/CreateRectWindows/reverse1` — `reverse`
- inputs: 0 ← `edit1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRectangularWindows/CreateRectWindows/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 -1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRectangularWindows/CreateRectWindows/merge5` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `transform3`

#### `/CreateRectangularWindows/CreateRectWindows/fuse1` — `fuse`
- inputs: 0 ← `merge5`

#### `/CreateRectangularWindows/CreateRectWindows/group1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p75-78-77-76-75 p74-73-72-71-74 p67-70-69-68-67 p66-65-64-63-66 p59-62-61-60-59 p58-57-56-55-58 p51-52-53-54-51 p48-47-50-49-48" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=259)]: `group` = group1 · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/window_frame_01` — `groupcreate`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/delete6` — `delete`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/reverse5` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRectangularWindows/CreateRectWindows/merge3` — `merge`
- inputs: 0 ← `window_frame_01`; 1 ← `reverse5`

#### `/CreateRectangularWindows/CreateRectWindows/mirror4` — `mirror`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 2.7779 2.5399999618530273 2.1335999965667725 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRectangularWindows/CreateRectWindows/subnet3` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/window_frame_02` — `groupcreate`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/merge4` — `merge`
- inputs: 0 ← `mirror4`; 1 ← `window_frame_02`

#### `/CreateRectangularWindows/CreateRectWindows/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateRectangularWindows/CreateRectWindows/uvlayout4` — `uvlayout::2.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "on" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res5" · `uvtolerance` = 1e-5 · `scaletolerance` = 0.005

#### `/CreateRectangularWindows/CreateRectWindows/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront extrudeFront1 extrudeFront2 extrudeFront3 group1 group3"

#### `/CreateRectangularWindows/CreateRectWindows/normal4` — `normal`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `method` = 2 · `origifzero` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/WIN_OUT_01` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow` (18 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Casement` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Awning` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/switch_WindowStyle` — `switch`
- inputs: 0 ← `Casement`; 1 ← `CreateMullions`; 2 ← `Awning`; 3 ← `Jalousie`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../WindowStyleSingle")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/merge1` — `merge`
- inputs: 0 ← `switch_WindowStyle`; 1 ← `CreatWindowFrame`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `dtldel` = *

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/transform12` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../../CasingDepth")*0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/output0` — `output` [display, render]
- inputs: 0 ← `transform13`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../WinFrameWidthRect")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = WindowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = WindowFrame

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass` — `subnet`
- inputs: 0 ← `polyextrude1`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/WindowGlass` — `null`
- inputs: 0 ← `ProcessGlass`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessFrame` — `subnet`
- inputs: 0 ← `polyextrude1`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/WindowFrame` — `null`
- inputs: 0 ← `ProcessFrame`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Casement` (3 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Casement/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowGlass

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Casement/normal1` — `normal`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Casement/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions` (66 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0 ƒ`-ch("dist")*0.5` 0 · `dir` = 0 1 0 · `dist` = ƒ`bbox("../../WindowGlass", D_YSIZE)` · `points` = ƒ`ch("../../../../../HorizMullions")+2` · `order` = 4

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`bbox("../../WindowGlass", D_XSIZE)` ƒ`ch("../../../../../MullionSize")` ƒ`ch("../../../../../MullionSize")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizMullionOut

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HMullionPts` — `grouprange`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge2`; 1 ← `HMullionPts`
- parms [defaults: consensus(n=335)]: `targetgroup` = HMullionPts · `idattrib` = variant

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = ƒ`bbox("../../WindowGlass", D_XSIZE)` · `points` = ƒ`ch("../../../../../VertMullions")+2` · `order` = 4

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../../../MullionSize")` ƒ`bbox("../../WindowGlass", D_YSIZE)` ƒ`ch("../../../../../MullionSize")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VertMullionOut

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/VMullionPts` — `grouprange`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `object_merge3`; 1 ← `VMullionPts`
- parms [defaults: consensus(n=335)]: `targetgroup` = VMullionPts · `idattrib` = variant

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullionIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VertMullOutToBool

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform1` — `xform`
- inputs: 0 ← `HorizMullionIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 10 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullionIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizMullOutToBool

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/boolean1` — `boolean::2.0`
- inputs: 0 ← `HorizMullionIn`; 1 ← `transform1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform2` — `xform`
- inputs: 0 ← `HorizMullionIn`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 10 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/boolean2` — `boolean::2.0`
- inputs: 0 ← `HorizMullionIn1`; 1 ← `transform2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/boolean3` — `boolean::2.0`
- inputs: 0 ← `HorizMullionIn1`; 1 ← `transform2`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `boolean1`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = x* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `boolean3`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/delete2` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = "x* y*" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/GroupWalls3` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `boolean2`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/delete3` — `delete`
- inputs: 0 ← `GroupWalls3`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `delete2`; 2 ← `delete3`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/groupdelete1` — `groupdelete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowGlass

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/groupdelete2` — `groupdelete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1061)]: `group1` = WindowPlane

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/EdgeBev1` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../../../../offset")` · `filletshape` = ƒ`ch("../../../../../filletshape")` · `divisions` = ƒ`ch("../../../../../divisions")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/switch_AddBevels` — `switch`
- inputs: 0 ← `groupdelete1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../AddMullionBevels")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/knife1` — `knife`
- inputs: 0 ← `switch_AddBevels`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/null1` — `null`
- inputs: 0 ← `switch_AddBevels`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/switch_DoubleSided1` — `switch`
- inputs: 0 ← `knife1`; 1 ← `null1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../MullionDFoubleSided")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/Mullions` — `attribcreate::2.0`
- inputs: 0 ← `switch_DoubleSided1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `Mullions`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../MullionSize")*.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = WindowGlass · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = WindowGlass · `outputside` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform3` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/switch_DoubleSided2` — `switch`
- inputs: 0 ← `groupdelete2`; 1 ← `transform3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../MullionDFoubleSided")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/merge2` — `merge`
- inputs: 0 ← `uvlayout1`; 1 ← `switch_DoubleSided2`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/normal1` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform6` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-(ch("../../../../../SK_WinFrameDepthRect")*0.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform7`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/VertMullionOut` — `null`
- inputs: 0 ← `box2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullionOut` — `null`
- inputs: 0 ← `box1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizMullionOut

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform4` — `xform`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(bbox("../../WindowGlass", D_YSIZE)*0.5)-.15` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/mirror1` — `mirror`
- inputs: 0 ← `transform4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VertMullionOut

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform5` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(bbox("../../WindowGlass", D_XSIZE)*0.5)-0.15` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/mirror2` — `mirror`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullOut_01` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/VertMullOut_01` — `null`
- inputs: 0 ← `copytopoints2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizMullOut_01

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizMullOut_02

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullOut_02` — `null`
- inputs: 0 ← `mirror1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/switch2` — `switch`
- inputs: 0 ← `object_merge6`; 1 ← `object_merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../MulliuonStyle")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullOutToBool` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/VertMullOut_02` — `null`
- inputs: 0 ← `mirror2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VertMullOut_01

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VertMullOut_02

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/switch3` — `switch`
- inputs: 0 ← `object_merge8`; 1 ← `object_merge9`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch2/input")`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/VertMullOutToBool` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Awning` (3 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Awning/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowGlass

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Awning/normal1` — `normal`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Awning/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie` (17 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowGlass

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../IN", D_XSIZE)` ƒ`bbox("../IN", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../../../JalNumberOfPanes")+1` · `cols` = 2

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/foreach_begin1` — `block_begin`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/transform2` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1.05 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.005 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/transform3` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = ƒ`ch("../../../../../RotateOpen")` 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/foreach_end1` — `block_end`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/transform1` — `xform`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-(ch("../../../../../SK_WinFrameDepthRect")*0.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/normal1` — `normal`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/attribdelete1` — `attribdelete`
- inputs: 0 ← `WindowGlass`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/IN` — `null`
- inputs: 0 ← `object_merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame` (8 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowFrame

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../SK_WinFrameDepthRect")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/transform1` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/WindowFrame` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/output0` — `output`
- inputs: 0 ← `WindowFrame`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass` (5 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = WindowGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass/uvtexture1` — `texture`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX + 0.5` ƒ`-$CEY + 0.5` 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessGlass/output0` — `output` [display, render]
- inputs: 0 ← `WindowGlass`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessFrame` (2 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessFrame/delete2` — `delete` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = WindowGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SingleWindow/ProcessFrame/output0` — `output`
- inputs: 0 ← `delete2`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow` (50 nodes, context Sop)

- dots: __dot1 ← IN 0 1; __dot2 ← partition1 0 1; __dot3 ← partition1 0 1; __dot4 ← partition1 0 1
- network boxes: `__netbox1`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife2` — `knife`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/delete5` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = Window0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife1` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife3` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife5` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/merge3` — `merge`
- inputs: 0 ← `knife1`; 1 ← `knife4`; 2 ← `knife6`; 3 ← `knife8`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/foreach_begin2` — `block_begin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SK_WinFrameDepthRect")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/switch1` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/foreach_end2` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform6` — `xform`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/WindowFrame` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife9` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude3/dist")*0.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform7` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/WindowGlass` — `groupcreate`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/merge4` — `merge`
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `merge4`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transformbyattrib1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform1` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/partition1` — `partition`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=51)]: `rule` = Window`@id

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/knife10` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../delete6", D_X)` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/bound1` — `bound`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 1 1 · `maxpad` = 0 1 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/MovePts1` — `groupcreate`
- inputs: 0 ← `delete6`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform9` — `xform`
- inputs: 0 ← `MovePts1`
- parms [defaults: consensus(n=3618)]: `group` = MovePts1 · `t` = ƒ`-ch("../../../../WinFrameWidthRect")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../../SK_WinFrameDepthRect")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../WindowGlideOpening")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/merge1` — `merge`
- inputs: 0 ← `delete5`; 1 ← `transform11`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/delete3` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = Window0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform3` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`-ch("../../../../WindowSplitLeftOpen")` 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` 0 ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/delete4` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = Window1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform4` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`ch("../../../../WindowSplitRioghtOpen")` 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/switch2` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../WindowStyleSplitV")`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp` — `subnet`
- inputs: 0 ← `switch2`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform12` — `xform`
- inputs: 0 ← `FinalCleanUp`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../../CasingDepth")*0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/output0` — `output` [display, render]
- inputs: 0 ← `transform13`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/foreach_begin1` — `block_begin`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/transform5` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/IN` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp` (17 nodes, context Sop)

- dots: __dot1 ← IN1 0 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/delete1` — `delete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/WindowFrame` — `attribcreate::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/IN1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/delete7` — `delete`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/group1` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/delete8` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/uvtexture1` — `texture`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/merge5` — `merge` [display, render]
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge5`
- parms: `ptdel` = id · `dtldel` = "coverage numnonpacked"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/FinalCleanUp/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow` (51 nodes, context Sop)

- dots: __dot1 ← IN 0 1; __dot2 ← partition1 0 1; __dot3 ← partition1 0 1; __dot4 ← partition1 0 1
- network boxes: `__netbox1`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../../../SK_HorizAdjustement_01")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/delete5` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = Window0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife11` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife3` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife5` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/merge3` — `merge`
- inputs: 0 ← `knife11`; 1 ← `knife4`; 2 ← `knife6`; 3 ← `knife8`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/foreach_begin2` — `block_begin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SK_WinFrameDepthRect")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/switch1` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/foreach_end2` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform6` — `xform`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/WindowFrame` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife9` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude3/dist")*0.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform7` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/WindowGlass` — `groupcreate`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/merge4` — `merge`
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `merge4`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transformbyattrib2`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform14` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/partition1` — `partition`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=51)]: `rule` = Window`@id

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/knife10` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`centroid("../delete6", D_Y)` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/bound1` — `bound`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=101)]: `minpad` = 1 0.1 1 · `maxpad` = 1 0.1 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/MovePts1` — `groupcreate`
- inputs: 0 ← `delete6`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform9` — `xform`
- inputs: 0 ← `MovePts1`
- parms [defaults: consensus(n=3618)]: `group` = MovePts1 · `t` = 0 ƒ`-ch("../../../../WinFrameWidthRect")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../../SK_WinFrameDepthRect")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../WindowGlideOpening")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/merge1` — `merge`
- inputs: 0 ← `delete5`; 1 ← `transform11`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/delete3` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = Window0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform3` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`-ch("../../../../WindowSplitLeftOpen")` 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` 0 ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/delete4` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = Window1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform4` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`ch("../../../../WindowSplitRioghtOpen")` 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/switch2` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../WindowStyleSplitV")`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp` — `subnet` [display, render]
- inputs: 0 ← `switch2`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform12` — `xform`
- inputs: 0 ← `FinalCleanUp`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../../CasingDepth")*0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/output0` — `output`
- inputs: 0 ← `transform13`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/foreach_begin1` — `block_begin`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/transform5` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/IN` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp` (17 nodes, context Sop)

- dots: __dot1 ← IN1 0 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/WindowFrame` — `attribcreate::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/IN1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/delete7` — `delete`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/group1` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/delete8` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/uvtexture1` — `texture`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/groupdelete3` — `groupdelete`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/merge5` — `merge` [display, render]
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge5`
- parms: `ptdel` = id · `dtldel` = *

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/FinalCleanUp/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight` (44 nodes, context Sop)

- dots: __dot1 ← IN 0 1
- network boxes: `__netbox1`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../../../../SK_VertAdjustement_02")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife11` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife12` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife4` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife5` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/merge3` — `merge`
- inputs: 0 ← `knife11`; 1 ← `knife4`; 2 ← `knife6`; 3 ← `knife8`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/foreach_begin2` — `block_begin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SK_WinFrameDepthRect")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/switch1` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/foreach_end2` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform6` — `xform`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/WindowFrame` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife9` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude3/dist")*0.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform7` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/WindowGlass` — `groupcreate`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/merge4` — `merge`
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `merge4`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transformbyattrib2`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform14` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/partition1` — `partition`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=51)]: `rule` = Window`@id

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/delete5` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/delete7` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/merge5` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete6`; 2 ← `delete7`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp` — `subnet`
- inputs: 0 ← `merge5`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform12` — `xform`
- inputs: 0 ← `FinalCleanUp`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../../CasingDepth")*0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/output0` — `output` [display, render]
- inputs: 0 ← `transform13`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../../../SK_HorizAdjustement_02")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `knife3`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `merge1`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/foreach_begin1` — `block_begin`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/transform5` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/IN` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp` (20 nodes, context Sop)

- dots: __dot1 ← IN1 0 1

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/IN1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/delete7` — `delete`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `ptdel` = id

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/WindowFrame` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/group1` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/delete8` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/bound1` — `bound`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound1`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/delete2` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/merge5` — `merge` [display, render]
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/normal1` — `normal`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/FinalCleanUp/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft` (44 nodes, context Sop)

- dots: __dot1 ← IN 0 1
- network boxes: `__netbox1`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../../../../SK_VertAdjustement_03")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife11` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife12` — `knife`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife4` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife5` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../IN", D_YSIZE)-ch("../../../../WinFrameWidthRect")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMIN)+ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/merge3` — `merge`
- inputs: 0 ← `knife11`; 1 ← `knife4`; 2 ← `knife6`; 3 ← `knife8`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/foreach_begin2` — `block_begin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SK_WinFrameDepthRect")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/switch1` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/foreach_end2` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform6` — `xform`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/WindowFrame` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife9` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../IN", D_XMAX)-ch("../../../../WinFrameWidthRect")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude3/dist")*0.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform7` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/WindowGlass` — `groupcreate`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/merge4` — `merge`
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `merge4`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transformbyattrib2`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform14` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/partition1` — `partition`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=51)]: `rule` = Window`@id

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/delete5` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/delete6` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/delete7` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = Window2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/merge5` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete6`; 2 ← `delete7`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp` — `subnet`
- inputs: 0 ← `merge5`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform12` — `xform`
- inputs: 0 ← `FinalCleanUp`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform13` — `xform` [display, render]
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../../CasingDepth")*0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/output0` — `output`
- inputs: 0 ← `transform13`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../../../SK_HorizAdjustement_03")` 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `knife3`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transformbyattrib0` — `xformbyattrib`
- inputs: 0 ← `merge1`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/foreach_begin1` — `block_begin`
- inputs: 0 ← `transformbyattrib0`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/transform5` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `addattrib` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/IN` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp` (20 nodes, context Sop)

- dots: __dot1 ← IN1 0 1

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `ptdel` = id · `dtldel` = *

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/WindowFrame` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/IN1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/delete7` — `delete`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=3347)]: `group` = WindowFrame · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/group1` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/delete8` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/bound1` — `bound`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound1`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/delete2` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/WindowGlass` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/merge5` — `merge`
- inputs: 0 ← `WindowFrame`; 1 ← `WindowGlass`

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/normal1` — `normal`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/FinalCleanUp/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateRectWindows/subnet3` (5 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2` — `subnet`

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/group3` — `groupcreate`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p27-28 p12-8-27 p38-37-48 p56-32-35 p38-23-16-17 p18-19-20-21-22-39-38 p54-66-64-62 p61-65-67-53 p28-23 p44-28 p54-44 p53-54 p29-40 p53-40 p35-34 p35-15-11-7-4-10-14-0-3-34-33-57 p49-36-39 p0-1-59 p51-30-21 p12-45-41-13-14 p15-12 p45-62-61 p52-60 p51-59 p49-57 p48-56 p13-60 p52-29 p26-29 p9-26 p18-17 p24-17 p6-24 p7-6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/blast1` — `blast`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=1024)]: `group` = 67 · `negate` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 63 · `negate` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/polybevel4` — `polybevel::2.0` [display, render]
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=259)]: `group` = group3 · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

### Network `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2` (23 nodes, context Sop)


#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.02540004253387451 1.828973114490509 0.1262359619140625 · `t` = 1.8766086101531982 1.8302819430828094 -15.05449390411377 · `divrate` = 4 4 4

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e2:0.013740 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e0:0.985522 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=2149)]: `group` = "2 7" · `dist` = 1.8033188581466675 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=744)]: `splitloc` = 14e1:0.985792 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 16e1:0.986033 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=2149)]: `group` = 23 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0.5 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit2` — `edit`
- inputs: 0 ← `polyextrude18`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.679816722869873 2.7196385860443115 -15.05449390411377 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast1` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = 19 · `negate` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 28 · `negate` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit3` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 35 · `grouptype` = "points" · `t` = -0.00043451786041259766 0.025392532348632813 0 · `s` = 1 1 1 · `p` = 3.66744065284729 2.6942460536956787 -14.991375923156738 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/fuse3` — `fuse`
- inputs: 0 ← `edit3`

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2149)]: `group` = "11 26-27" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0.039 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit4` — `edit`
- inputs: 0 ← `polyextrude19`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p32-35 p37-32 p37-38" · `grouptype` = "edges" · `t` = 0 -0.009863018989562988 0 · `s` = 1 1 1 · `p` = 2.778268337249756 0.9419113993644714 -14.952375411987305 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 28e0:0.293826 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 42e2:0.726175 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 31e2:0.007253 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 55e0:0.995118 · `pathtype` = "quadcut"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast3` — `blast`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=1024)]: `group` = 59 · `negate` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 45 · `negate` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude20` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = "35 37 39" · `dist` = 0.008 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit5` — `edit`
- inputs: 0 ← `polyextrude20`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 53 · `grouptype` = "points" · `t` = 0.004896759986877441 0 0 · `s` = 1 1 1 · `p` = 3.654543876647949 0.9419114589691162 -15.028467178344727 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/fuse4` — `fuse` [display, render]
- inputs: 0 ← `edit5`

### Network `/CreateRectangularWindows/CreateWindowTrim` (4 nodes, context Sop)


#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01` — `subnet`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02` — `subnet`

#### `/CreateRectangularWindows/CreateWindowTrim/switch1` — `switch`
- inputs: 0 ← `TrimStyle_01`; 1 ← `TrimStyle_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../WindowTrimStyle")`

#### `/CreateRectangularWindows/CreateWindowTrim/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01` (58 nodes, context Sop)

- dots: __dot1 ← group1 0 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../../ExteriorTrimWidth")` ƒ`ch("../../../../WindowHeight")-(ch("../../../../CasingWidth")*0.5)` ƒ`ch("../../../../ExteriorTrimDepth")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform2` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(ch("../../../../WindowWidth")*0.5)-(ch("../../../../CasingWidth")*0.5)` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/mirror1` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/merge2` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `transform3`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/box2` — `box`
- inputs: 0 ← `TrimSidesIn1`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `box2`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../box1/sizex")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/merge3` — `merge`
- inputs: 0 ← `TrimSidesIn3`; 1 ← `TrimTopIn2`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimDetails1In1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimDetails1Out

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/merge5` — `merge`
- inputs: 0 ← `TrimSidesIn2`; 1 ← `TrimDetails1In1`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 2

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/knife1` — `knife`
- inputs: 0 ← `TrimTopIn3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/knife2` — `knife`
- inputs: 0 ← `TrimTopIn1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/group1` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SillThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/group2` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = ƒ`ch("../../../../SillExtrusion")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `pivotxformsection` = 1 · `pivot` = 0 -0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.8 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/WindowSill` — `attribcreate::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform4` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../polyextrude2/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/BottomAdjustPoints` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 4-7 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform8` — `xform`
- inputs: 0 ← `BottomAdjustPoints`
- parms [defaults: consensus(n=3618)]: `group` = BottomAdjustPoints · `t` = 0 ƒ`-ch("../../../../AdjustLowerTrimHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/WindowTrimLower` — `attribcreate::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/merge1` — `merge`
- inputs: 0 ← `WindowSill`; 1 ← `WindowTrimLower`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/group3` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/delete3` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform7` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../TopTrimDetailDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform6` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude4/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/merge6` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `transform6`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/WindowTrimTop_01` — `attribcreate::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/merge4` — `merge`
- inputs: 0 ← `WindowTrimTop_01`; 1 ← `merge1`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/WindowTrimSides` — `attribcreate::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesOut` — `null`
- inputs: 0 ← `WindowTrimSides`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/WindowTrimTopBase` — `attribcreate::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopOut` — `null`
- inputs: 0 ← `WindowTrimTopBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimDetails1Out` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02` (54 nodes, context Sop)

- dots: __dot1 ← group1 0 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../../ExteriorTrimWidth")` ƒ`ch("../../../../WindowHeight")-(ch("../../../../CasingWidth")*0.5)` ƒ`ch("../../../../ExteriorTrimDepth")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform2` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(ch("../../../../WindowWidth")*0.5)-(ch("../../../../CasingWidth")*0.5)` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/mirror1` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/merge2` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `transform3`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/box2` — `box`
- inputs: 0 ← `TrimSidesIn1`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `box2`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../box1/sizex")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/merge3` — `merge` [display, render]
- inputs: 0 ← `TrimSidesIn3`; 1 ← `TrimTopIn2`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimDetails1In1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimDetails1Out

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/merge5` — `merge`
- inputs: 0 ← `TrimSidesIn2`; 1 ← `TrimDetails1In1`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 2

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowTrim

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/knife1` — `knife`
- inputs: 0 ← `TrimTopIn3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/knife2` — `knife`
- inputs: 0 ← `TrimTopIn1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/group1` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SillThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/group2` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = ƒ`ch("../../../../SillExtrusion")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `pivotxformsection` = 1 · `pivot` = 0 -0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.8 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform4` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../polyextrude2/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/BottomAdjustPoints` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 4-7 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform8` — `xform`
- inputs: 0 ← `BottomAdjustPoints`
- parms [defaults: consensus(n=3618)]: `group` = BottomAdjustPoints · `t` = 0 ƒ`-ch("../../../../AdjustLowerTrimHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/merge1` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform8`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/group3` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/delete3` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform7` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../TopTrimDetailDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform6` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude4/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/merge6` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `transform6`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/merge4` — `merge`
- inputs: 0 ← `merge6`; 1 ← `merge1`

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesOut` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopOut` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimDetails1Out` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoundTopWindows` (23 nodes, context Sop)


#### `/CreateRoundTopWindows/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowOut

#### `/CreateRoundTopWindows/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WindowCasingOut

#### `/CreateRoundTopWindows/merge1` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge2`

#### `/CreateRoundTopWindows/switch8` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoundTopWindows/switch12` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WindowCommercialCasementOn")`

#### `/CreateRoundTopWindows/switch11` — `switch`
- inputs: 0 ← `switch8`; 1 ← `switch12`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/CreateRoundTopWindows/color_WinCasement` — `color`
- inputs: 0 ← `switch11`
- parms: `group` = @name=WinCasement · `class` = 3 · `color` = ƒ`ch("../../CasementColorr")` ƒ`ch("../../CasementColorg")` ƒ`ch("../../CasementColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoundTopWindows/colorWindowFrame` — `color`
- inputs: 0 ← `color_WinCasement`
- parms: `group` = @name=WindowFrame · `class` = 3 · `color` = ƒ`ch("../../FrameColorr")` ƒ`ch("../../FrameColorg")` ƒ`ch("../../FrameColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoundTopWindows/colorWindowGlass` — `color`
- inputs: 0 ← `colorWindowFrame`
- parms: `group` = @name=WindowGlass · `class` = 3 · `color` = ƒ`ch("../../GlassColorr")` ƒ`ch("../../GlassColorg")` ƒ`ch("../../GlassColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoundTopWindows/WindowTrimIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowTrim

#### `/CreateRoundTopWindows/colorWindowTrim` — `color`
- inputs: 0 ← `WindowTrimIn`
- parms: `group` = @name=WindowTrim · `class` = 3 · `color` = ƒ`ch("../../WindowTrimColorr")` ƒ`ch("../../WindowTrimColorg")` ƒ`ch("../../WindowTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoundTopWindows/merge2` — `merge`
- inputs: 0 ← `colorWindowGlass`; 1 ← `colorWindowTrim`

#### `/CreateRoundTopWindows/switch_AddTrim` — `switch`
- inputs: 0 ← `colorWindowGlass`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddExtWindowTrim")`

#### `/CreateRoundTopWindows/normal2` — `normal`
- inputs: 0 ← `switch_AddTrim`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRoundTopWindows/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = *

#### `/CreateRoundTopWindows/OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/attribdel_CD` — `attribdelete`
- inputs: 0 ← `OUT`
- parms: `vtxdel` = Cd

#### `/CreateRoundTopWindows/switch_ColorOff` — `switch`
- inputs: 0 ← `attribdel_CD`; 1 ← `OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../use_color")`

#### `/CreateRoundTopWindows/output0` — `output` [display, render]
- inputs: 0 ← `switch_ColorOff`
- parms: `outputidx` = 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows` — `subnet`

#### `/CreateRoundTopWindows/WindowOut` — `null`
- inputs: 0 ← `CreateRoundTopWindows`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim` — `subnet`

#### `/CreateRoundTopWindows/WindowTrim` — `null`
- inputs: 0 ← `CreateWindowTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoundTopWindows/CreateRoundTopWindows` (64 nodes, context Sop)

- dots: __dot1 ← (__dot2) 0 1; __dot2 ← RoundPlane 0 1; __dot3 ← switch1 0 1; __dot4 ← foreach_end2 0 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/SingleWindow` — `subnet`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/SplitVertWindow` — `subnet`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch4` — `switch`
- inputs: 0 ← `SingleWindow`; 1 ← `SplitVertWindow`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../SK_WinStyleSkyscraperRound")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch5` — `switch`
- inputs: 0 ← `SingleWindow`; 1 ← `SplitVertWindow`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../WindowSkyStyleSwitch")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch6` — `switch`
- inputs: 0 ← `switch4`; 1 ← `switch5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../ToolModeOn")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/delete3` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/reverse2` — `reverse`
- inputs: 0 ← `delete3`
- parms: `group` = extrudeSide · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/fuse1` — `fuse::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../RndWallBevel")` · `filletshape` = ƒ`ch("../../../RndWallfilletshape")` · `divisions` = ƒ`ch("../../../RndWallDivs")` · `outputgroupssection` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch_AddEdgeBevWall` — `switch`
- inputs: 0 ← `EdgeBev1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddWallBevels")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/groupdelete4` — `groupdelete`
- inputs: 0 ← `switch_AddEdgeBevWall`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateRoundTopWindows/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowWall

#### `/CreateRoundTopWindows/CreateRoundTopWindows/foreach_begin1` — `block_begin`
- inputs: 0 ← `switch6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/transform3` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/group3` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "1 3" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateRoundTopWindows/IN` — `null`
- inputs: 0 ← `group3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1` — `subnet`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/RoundPlane` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/merge1` — `merge`
- inputs: 0 ← `IN`; 1 ← `RoundPlane`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/hole1` — `hole`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3)]: `group` = "" · `break` = "off" · `dist` = 0.001 · `angle` = 1 · `snap` = "off" · `removeunusedpoints` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/groupdelete1` — `groupdelete`
- inputs: 0 ← `hole1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateRoundTopWindows/WindowWall` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateRoundTopWindows/merge3` — `merge`
- inputs: 0 ← `WindowWall`; 1 ← `(__dot1)`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=38)]: `invertxform` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/foreach_end1` — `block_end`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = WindowPlane · `dist` = ƒ`ch("../../../WindowDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch1` — `switch`
- inputs: 0 ← `foreach_end1`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/delete1` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRoundTopWindows/CreateRoundTopWindows/transform1` — `xform`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/IN1` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/knife1` — `knife`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`bbox("../IN1", D_YMAX)-ch("../subnet1/circle1/radx")` 0 · `dir` = 0 1 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../WinFrameWidthRound")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = WindowPlane · `dist` = ƒ`-ch("../../../SK_WinFrameDepthRound")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch7` — `switch`
- inputs: 0 ← `knife1`; 1 ← `polyextrude2`; 2 ← `polyextrude4`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/CreateRoundTopWindows/CreateRoundTopWindows/RndWinTop` — `groupcreate`
- inputs: 0 ← `switch7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateRoundTopWindows/knife2` — `knife`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`bbox("../IN1", D_YMAX)-ch("../subnet1/circle1/radx")` 0 · `dir` = 0 1 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude2/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = WindowPlane · `dist` = ƒ`ch("../polyextrude4/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch8` — `switch`
- inputs: 0 ← `knife2`; 1 ← `polyextrude3`; 2 ← `polyextrude5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch7/input")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/RndWinBottom` — `groupcreate`
- inputs: 0 ← `switch8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateRoundTopWindows/merge4` — `merge`
- inputs: 0 ← `RndWinTop`; 1 ← `RndWinBottom`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `merge4`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/foreach_end2` — `block_end`
- inputs: 0 ← `transformbyattrib2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRoundTopWindows/CreateRoundTopWindows/delete4` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/EdgeBev2` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoundTopWindows/CreateRoundTopWindows/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../RndFrameBev")` · `filletshape` = ƒ`ch("../../../RndFrameFilletshape")` · `divisions` = ƒ`ch("../../../RndFrameDivisions")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/switch9` — `switch`
- inputs: 0 ← `EdgeBev2`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddFrameBevels")`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/delete5` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/merge6` — `merge`
- inputs: 0 ← `switch9`; 1 ← `delete5`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/delete6` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateRoundTopWindows/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowFrame

#### `/CreateRoundTopWindows/CreateRoundTopWindows/delete7` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = WindowPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateRoundTopWindows/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlass

#### `/CreateRoundTopWindows/CreateRoundTopWindows/merge7` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `attribcreate3`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/merge5` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `merge7`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoundTopWindows/CreateRoundTopWindows/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRoundTopWindows/CreateRoundTopWindows/SingleWindow` (2 nodes, context Sop)


#### `/CreateRoundTopWindows/CreateRoundTopWindows/SingleWindow/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRoundTopWindows/CreateRoundTopWindows/SingleWindow/output0` — `output` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `outputidx` = 0

### Network `/CreateRoundTopWindows/CreateRoundTopWindows/SplitVertWindow` (3 nodes, context Sop)


#### `/CreateRoundTopWindows/CreateRoundTopWindows/SplitVertWindow/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../WindowPlaneOut

#### `/CreateRoundTopWindows/CreateRoundTopWindows/SplitVertWindow/knife2` — `knife`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/SplitVertWindow/output0` — `output`
- inputs: 0 ← `knife2`
- parms: `outputidx` = 0

### Network `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1` (27 nodes, context Sop)


#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`(bbox("../../IN", D_XSIZE)*0.5)-ch("../../../../SK_WallBorder")` ƒ`ch("radx")` · `t` = ƒ`centroid("../../IN", D_X)` ƒ`-ch("radx")` 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = ƒ`ch("../../../../RoundTopRes")` · `arc` = "openarc" · `angle` = 0 180

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/convert1` — `convert`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/FirstLast` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/transform1` — `xform`
- inputs: 0 ← `FirstLast`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../IN", D_YMAX)-ch("../../../../SK_WallBorder")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete1` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = FirstLast · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/transform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `group` = FirstLast · `t` = 0 ƒ`(-bbox("../../IN", D_YSIZE))+ch("../circle1/radx")+0.05` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/transform7` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../SK_WallBorder")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete3` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete3`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/add1` — `add`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete5` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete4` — `delete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/merge3` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete4`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/add2` — `add`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/merge4` — `merge`
- inputs: 0 ← `add2`; 1 ← `transform1`; 2 ← `add1`; 3 ← `transform7`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/group1` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/transform5` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/reverse1` — `reverse`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/WindowPlane` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `WindowPlane`
- parms: `outputidx` = 0

### Network `/CreateRoundTopWindows/CreateWindowTrim` (4 nodes, context Sop)


#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01` — `subnet`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02` — `subnet`

#### `/CreateRoundTopWindows/CreateWindowTrim/switch1` — `switch`
- inputs: 0 ← `TrimStyle_01`; 1 ← `TrimStyle_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../WindowTrimStyle")`

#### `/CreateRoundTopWindows/CreateWindowTrim/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01` (54 nodes, context Sop)

- dots: __dot1 ← group1 0 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../../ExteriorTrimWidth")` ƒ`ch("../../../../WindowHeight")-(ch("../../../../CasingWidth")*0.5)` ƒ`ch("../../../../ExteriorTrimDepth")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform2` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(ch("../../../../WindowWidth")*0.5)-(ch("../../../../CasingWidth")*0.5)` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/mirror1` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/merge2` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `transform3`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/box2` — `box`
- inputs: 0 ← `TrimSidesIn1`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `box2`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../box1/sizex")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/merge3` — `merge` [display, render]
- inputs: 0 ← `TrimSidesIn3`; 1 ← `TrimTopIn2`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimDetails1In1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimDetails1Out

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/merge5` — `merge`
- inputs: 0 ← `TrimSidesIn2`; 1 ← `TrimDetails1In1`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 2

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowTrim

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/knife1` — `knife`
- inputs: 0 ← `TrimTopIn3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/knife2` — `knife`
- inputs: 0 ← `TrimTopIn1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/group1` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SillThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/group2` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = ƒ`ch("../../../../SillExtrusion")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `pivotxformsection` = 1 · `pivot` = 0 -0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.8 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform4` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../polyextrude2/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/BottomAdjustPoints` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 4-7 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform8` — `xform`
- inputs: 0 ← `BottomAdjustPoints`
- parms [defaults: consensus(n=3618)]: `group` = BottomAdjustPoints · `t` = 0 ƒ`-ch("../../../../AdjustLowerTrimHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/merge1` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform8`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/group3` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/delete3` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform7` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../TopTrimDetailDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform6` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude4/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/merge6` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `transform6`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/merge4` — `merge`
- inputs: 0 ← `merge6`; 1 ← `merge1`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesOut` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopOut` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimDetails1Out` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02` (54 nodes, context Sop)

- dots: __dot1 ← group1 0 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../../../ExteriorTrimWidth")` ƒ`ch("../../../../WindowHeight")-(ch("../../../../CasingWidth")*0.5)` ƒ`ch("../../../../ExteriorTrimDepth")` · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform2` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(ch("../../../../WindowWidth")*0.5)-(ch("../../../../CasingWidth")*0.5)` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/mirror1` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/merge2` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `transform3`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/box2` — `box`
- inputs: 0 ← `TrimSidesIn1`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `box2`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../box1/sizex")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/merge3` — `merge` [display, render]
- inputs: 0 ← `TrimSidesIn3`; 1 ← `TrimTopIn2`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimSidesOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimDetails1In1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimDetails1Out

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/merge5` — `merge`
- inputs: 0 ← `TrimSidesIn2`; 1 ← `TrimDetails1In1`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 2

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowTrim

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/knife1` — `knife`
- inputs: 0 ← `TrimTopIn3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrimTopOut

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/knife2` — `knife`
- inputs: 0 ← `TrimTopIn1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/group1` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../SillThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/group2` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = ƒ`ch("../../../../SillExtrusion")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `pivotxformsection` = 1 · `pivot` = 0 -0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.8 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform4` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../polyextrude2/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/BottomAdjustPoints` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 4-7 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform8` — `xform`
- inputs: 0 ← `BottomAdjustPoints`
- parms [defaults: consensus(n=3618)]: `group` = BottomAdjustPoints · `t` = 0 ƒ`-ch("../../../../AdjustLowerTrimHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/merge1` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform8`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/group3` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/delete3` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform7` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1 1 1.4 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../TopTrimDetailDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform6` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude4/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/merge6` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `transform6`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/merge4` — `merge`
- inputs: 0 ← `merge6`; 1 ← `merge1`

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../WindowTrimColorr")` ƒ`ch("../../../../WindowTrimColorg")` ƒ`ch("../../../../WindowTrimColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesOut` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopOut` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimDetails1Out` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBayWindows` (169 nodes, context Sop)

- dots: __dot1 ← MainCircleIn1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`, `__netbox7`, `__netbox8`

#### `/CreateBayWindows/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowWallOut

#### `/CreateBayWindows/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerTrimDetailedOut

#### `/CreateBayWindows/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerDetailOut

#### `/CreateBayWindows/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperTrimDetailedOut

#### `/CreateBayWindows/merge9` — `merge`
- inputs: 0 ← `object_merge4`; 1 ← `object_merge2`; 2 ← `object_merge3`; 3 ← `object_merge8`

#### `/CreateBayWindows/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperDetailOut1

#### `/CreateBayWindows/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperDetailOut2

#### `/CreateBayWindows/merge10` — `merge`
- inputs: 0 ← `object_merge9`; 1 ← `object_merge12`

#### `/CreateBayWindows/merge12` — `merge`
- inputs: 0 ← `merge9`; 1 ← `merge10`

#### `/CreateBayWindows/transform15` — `xform`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/output0` — `output` [display, render]
- inputs: 0 ← `transform15`
- parms: `outputidx` = 0

#### `/CreateBayWindows/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`ch("../../BayWallOpeningWidth")*0.5` ƒ`ch("../../BayWallOpeningWidth")*0.5` · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 2 · `divs` = ƒ`ch("../../NumberOfWindowSides")` · `arc` = "openarc" · `angle` = 0 180

#### `/CreateBayWindows/MainCircleIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCircleOut

#### `/CreateBayWindows/transform1` — `xform`
- inputs: 0 ← `MainCircleIn2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../BayWallOpeningHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/LastCurveOut1` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/merge3` — `merge`
- inputs: 0 ← `MainCircleIn2`; 1 ← `LastCurveOut1`

#### `/CreateBayWindows/skin1` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateBayWindows/LastCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LastCurveOut1

#### `/CreateBayWindows/transform2` — `xform`
- inputs: 0 ← `LastCurveIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.04 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../CONTROL/UpperTrimHeight")0000000000000001` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/LastCurveOut2` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/merge4` — `merge`
- inputs: 0 ← `LastCurveIn1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `LastCurveOut2`

#### `/CreateBayWindows/LastCurveIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LastCurveOut2

#### `/CreateBayWindows/transform5` — `xform`
- inputs: 0 ← `LastCurveIn2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../CONTROL/UpperDetailHeight")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../UpperDetailScaleAdjust")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../CONTROL/UpperDetailHeight")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/merge5` — `merge`
- inputs: 0 ← `LastCurveIn2`; 1 ← `transform5`; 2 ← `transform6`

#### `/CreateBayWindows/skin2` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateBayWindows/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateBayWindows/MainCircleIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCircleOut

#### `/CreateBayWindows/transform7` — `xform`
- inputs: 0 ← `MainCircleIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.04 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/MainCircleOut` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../CONTROL/LowerTrimHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/LastCurveOut3` — `null`
- inputs: 0 ← `transform9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/merge6` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `transform7`; 2 ← `transform8`; 3 ← `LastCurveOut3`

#### `/CreateBayWindows/skin4` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateBayWindows/LastCurveIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LastCurveOut3

#### `/CreateBayWindows/transform10` — `xform`
- inputs: 0 ← `LastCurveIn3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../CONTROL/LowerDetailHeight")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../LowerDetailScaleAdjust")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../CONTROL/LowerDetailHeight")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBayWindows/merge7` — `merge`
- inputs: 0 ← `LastCurveIn3`; 1 ← `transform10`; 2 ← `transform11`

#### `/CreateBayWindows/skin5` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/CreateBayWindows/WindowBaseOut` — `null`
- inputs: 0 ← `skin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WindowBaseOut

#### `/CreateBayWindows/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBayWindows/foreach_begin1` — `block_begin`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateBayWindows/magic` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/CreateBayWindows/foreach_end1` — `block_end`
- inputs: 0 ← `magic`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateBayWindows/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/CreateBayWindows/transform12` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/foreach_begin4` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/CreateBayWindows/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/CreateBayWindows/normal6` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateBayWindows/transform13` — `xform`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateBayWindows/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateBayWindows/foreach_end6` — `block_end`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreateBayWindows/WinBase` — `null`
- inputs: 0 ← `transform12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/knife1` — `knife`
- inputs: 0 ← `WinBase`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`bbox("../WinBase", D_YMAX)-.1` 0 · `dir` = 0 1 0

#### `/CreateBayWindows/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.1 0 · `dir` = 0 1 0

#### `/CreateBayWindows/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`bbox("../WinBase", D_XMIN)+.1` 0 0 · `dir` = 1 0 0

#### `/CreateBayWindows/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`bbox("../WinBase", D_XMAX)-.1` 0 0 · `dir` = 1 0 0

#### `/CreateBayWindows/WindowPlane` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../WinBase", D_XSIZE)-.05` ƒ`bbox("../WinBase", D_YMAX)-.1` 1 · `t` = 0 ƒ`centroid("../WinBase", D_Y)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBayWindows/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `WindowPlane`
- parms [defaults: consensus(n=2149)]: `group` = WindowPlane · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = WindowPlane · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = WindowWall

#### `/CreateBayWindows/delete5` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = "WindowPlane WindowWall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBayWindows/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowWall

#### `/CreateBayWindows/delete6` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = "WindowPlane WindowWall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBayWindows/name1` — `name`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = WindowPlane · `name1` = WindowPlane

#### `/CreateBayWindows/merge11` — `merge`
- inputs: 0 ← `attribcreate6`; 1 ← `name1`

#### `/CreateBayWindows/transform14` — `xform`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/foreach_WindowPlaneCreate` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/CreateBayWindows/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform14`; 1 ← `foreach_WindowPlaneCreate`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBayWindows/foreach_end7` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate · `templatepath` = ../foreach_WindowPlaneCreate

#### `/CreateBayWindows/convert3` — `convert`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/CreateBayWindows/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateBayWindows/normal10` — `normal`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBayWindows/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `normal10`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LowerDetail

#### `/CreateBayWindows/LowerDetailOut` — `null`
- inputs: 0 ← `attribcreate5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/convert2` — `convert`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBayWindows/convert4` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBayWindows/convert5` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/CreateBayWindows/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `LowerTrimHeight` = ƒ`ch("../../LowerTrimHeight")` · `LowerDetailHeight` = ƒ`ch("../../LowerDetailHeight")` · `UpperTrimHeight` = ƒ`ch("../../UpperTrimHeight")` · `UpperDetailHeight` = ƒ`ch("../../UpperDetailHeight")`
- spare parms: `copyinput`, `cacheinput`, `LowerTrimHeight`, `LowerDetailHeight`, `UpperTrimHeight`, `UpperDetailHeight`

#### `/CreateBayWindows/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_end7`
- parms: `ptdel` = "height width"

#### `/CreateBayWindows/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBayWindows/reverse1` — `reverse`
- inputs: 0 ← `groupdelete3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBayWindows/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBayWindows/normal4` — `normal`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBayWindows/WindowWallOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/group3` — `groupcreate`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBayWindows/group4` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateBayWindows/delete4` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBayWindows/UpperTrimOut` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateBayWindows/reverse3` — `reverse`
- inputs: 0 ← `uvflatten1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBayWindows/normal3` — `normal`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBayWindows/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UpperRoof

#### `/CreateBayWindows/UpperDetailOut1` — `null`
- inputs: 0 ← `attribcreate3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerTrimOut1

#### `/CreateBayWindows/convert6` — `convert`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBayWindows/foreach_begin6` — `block_begin`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateBayWindows/magic1` — `attribwrangle`
- inputs: 0 ← `foreach_begin6`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/CreateBayWindows/foreach_end2` — `block_end`
- inputs: 0 ← `magic1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/CreateBayWindows/foreach_begin5` — `block_begin`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/CreateBayWindows/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate1", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate1", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 4

#### `/CreateBayWindows/foreach_begin7` — `block_begin`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateBayWindows/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBayWindows/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBayWindows/transform18` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/transform16` — `xform`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/foreach_end3` — `block_end`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/CreateBayWindows/attribpromote3` — `attribpromote`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/CreateBayWindows/normal7` — `normal`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateBayWindows/transform17` — `xform`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateBayWindows/fuse5` — `fuse::2.0`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateBayWindows/foreach_end9` — `block_end`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreateBayWindows/foreach_WindowPlaneCreate1` — `block_begin`
- inputs: 0 ← `foreach_end9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/CreateBayWindows/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `foreach_end3`; 1 ← `foreach_WindowPlaneCreate1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBayWindows/foreach_end8` — `block_end`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate1 · `templatepath` = ../foreach_WindowPlaneCreate1

#### `/CreateBayWindows/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerTrimOut

#### `/CreateBayWindows/merge1` — `merge`
- inputs: 0 ← `foreach_end8`; 1 ← `object_merge5`

#### `/CreateBayWindows/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = "height width"

#### `/CreateBayWindows/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBayWindows/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBayWindows/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBayWindows/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LowerTrim

#### `/CreateBayWindows/LowerTrimDetailedOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/group1` — `groupcreate`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBayWindows/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateBayWindows/delete2` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBayWindows/LowerTrimOut` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/delete1` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBayWindows/LowerTrimOut1` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/delete3` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBayWindows/UpperTrimOut1` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperTrimOut1

#### `/CreateBayWindows/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_WindowPlaneCreate2", 0, "width", 0)` ƒ`point("../foreach_WindowPlaneCreate2", 0, "height", 0)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 4

#### `/CreateBayWindows/foreach_begin9` — `block_begin`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/CreateBayWindows/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBayWindows/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBayWindows/transform19` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperTrimOut

#### `/CreateBayWindows/convert7` — `convert`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBayWindows/foreach_begin8` — `block_begin`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreateBayWindows/transform20` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBayWindows/foreach_end10` — `block_end`
- inputs: 0 ← `transform20`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin9 · `templatepath` = ../foreach_begin9

#### `/CreateBayWindows/magic2` — `attribwrangle`
- inputs: 0 ← `foreach_begin8`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `e` = 0.01 · `Up` = 0 1 0 · `dot_range` = 0.01
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `e`, `Up`, `dot_range`, `vex_strictvariables`

#### `/CreateBayWindows/foreach_end4` — `block_end`
- inputs: 0 ← `magic2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin8 · `templatepath` = ../foreach_begin8

#### `/CreateBayWindows/foreach_begin10` — `block_begin`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end12

#### `/CreateBayWindows/attribpromote4` — `attribpromote`
- inputs: 0 ← `foreach_begin10`
- parms [defaults: consensus(n=179)]: `inname` = "height width" · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/CreateBayWindows/normal8` — `normal`
- inputs: 0 ← `attribpromote4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateBayWindows/transform21` — `xform`
- inputs: 0 ← `normal8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateBayWindows/fuse6` — `fuse::2.0`
- inputs: 0 ← `transform21`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateBayWindows/foreach_end12` — `block_end`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin10 · `templatepath` = ../foreach_begin10

#### `/CreateBayWindows/foreach_WindowPlaneCreate2` — `block_begin`
- inputs: 0 ← `foreach_end12`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end11

#### `/CreateBayWindows/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `foreach_end10`; 1 ← `foreach_WindowPlaneCreate2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBayWindows/foreach_end11` — `block_end`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_WindowPlaneCreate2 · `templatepath` = ../foreach_WindowPlaneCreate2

#### `/CreateBayWindows/merge8` — `merge`
- inputs: 0 ← `foreach_end11`; 1 ← `object_merge11`

#### `/CreateBayWindows/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge8`
- parms: `ptdel` = "height width"

#### `/CreateBayWindows/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBayWindows/reverse2` — `reverse`
- inputs: 0 ← `groupdelete2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBayWindows/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBayWindows/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBayWindows/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UpperTrim

#### `/CreateBayWindows/UpperTrimDetailedOut` — `null`
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBayWindows/carve1` — `carve`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/CreateBayWindows/convert8` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert5/divv")` · `divv` = 1 · `orderu` = 4

#### `/CreateBayWindows/polywire1` — `polywire`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=68)]: `radius` = 0.01 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateBayWindows/normal9` — `normal`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBayWindows/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `normal9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UpperRoofDetail

#### `/CreateBayWindows/UpperDetailOut2` — `null`
- inputs: 0 ← `attribcreate4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateWindowBase` (6 nodes, context Sop)


#### `/CreateWindowBase/BOX_set_window_opening` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../WindowWidth")` ƒ`ch("../../WindowHeight")` ƒ`ch("../../WindowDepth")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateWindowBase/WIN_OPENING_MASTER` — `null`
- inputs: 0 ← `BOX_set_window_opening`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWindowBase/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../WIN_OPENING_MASTER", D_XSIZE)` ƒ`bbox("../WIN_OPENING_MASTER", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateWindowBase/WindowPlaneMaster` — `null`
- inputs: 0 ← `grid4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWindowBase/ExtCasement` — `subnet` [display, render]
- inputs: 0 ← `WindowPlaneMaster`

#### `/CreateWindowBase/output0` — `output`
- inputs: 0 ← `ExtCasement`
- parms: `outputidx` = 0

### Network `/CreateWindowBase/ExtCasement` (2 nodes, context Sop)


#### `/CreateWindowBase/ExtCasement/polyext_Casement` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../CasingWidth")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = WindowPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWindowBase/ExtCasement/output0` — `output` [display, render]
- inputs: 0 ← `polyext_Casement`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateBayWindows/magic` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/CreateBayWindows/magic1` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```

### `/CreateBayWindows/magic2` · `snippet` (attribwrangle)
```c
// a very small value for compensating 
// floating point calculation offsets"
float elipson = chf("e"); 
vector up = chv("Up");
float range = chf("dot_range");

vector p0 = point(geoself(), "P", 0);
vector p1 = point(geoself(), "P", 1);
vector p2 = point(geoself(), "P", 2);
vector p3 = point(geoself(), "P", 3);

float l1 = distance(p0, p1);
vector v1 = abs(normalize(p0 - p1));
float l2 = distance(p0, p2);
vector v2 = abs(normalize(p0 - p2));
float l3 = distance(p0, p3);
vector v3 = abs(normalize(p0 - p3));

// reverse(sort(2, 5, 1)) = {5, 2, 1};
float larray[] = array(l1, l2, l3);
float slarray[] = reverse(sort(larray)); 
float diag = slarray[0];

float w, h;
if(l1 == diag)
{
    // smaller value is the width
    if(dot(up, v2) < dot(up, v3))
    {
        w = l2;
        h = l3;
    }else{
        w = l3;
        h = l2;
    }
}else if (l2 == diag){
    if(dot(up, v1) < dot(up, v3))
    {
        w = l1;
        h = l3;
    }else{
    
        w = l3;
        h = l1;
    }
    
    
}else{
    if(dot(up, v1) < dot(up, v2))
    {
        w = l1;
        h = l2;
    }else{
        w = l2;
        h = l1;
    }
    
}

if( abs(w - h) < elipson)
{
    setprimgroup(0, "square", @primnum, 1, "set");
}

f@width = w;
f@height = h;
if(w > h) 
{
    setprimgroup(0, "horizontal", @primnum, 1, "set");
}else{
    setprimgroup(0, "vertical", @primnum, 1, "set");
}
```
