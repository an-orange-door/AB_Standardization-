# RooftopMechanicals 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.RooftopMechanicals.3.0.hda`
- extracted: `C:/abtmp/mx/RooftopMechanicals_3.0/AB_8_8Sop_1RooftopMechanicals_8_83.0`
- operator: `AB::RooftopMechanicals::3.0` label "AB Rooftop Mechanicals"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 231
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `AB_RooftopMechanicals` "Rooftop Mechanicals" label · default `Rooftop Mechanicals`
- `PropTypeToolMode` "Prop Type" integer · default `0` · range `0! 10` · hidewhen `{ ToolModeOn != 1 }`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `uv_layout_on` "UV Layout" toggle · default `0`
- `light_map_uvs` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `sepparm3` "Spacer" separator · default ``
- `GeometryOptions` "Geometry Options" label · default `Geometry Options`
- `sepparm4` "Spacer" separator · default ``
- `ACMainBodyWidth` "Main Body Width" float · default `3` · range `0.01 10`
- `ACMainBodyHeight` "Main Body Height" float · default `2` · range `0.01 10`
- `ACMainBodyLength` "Main Body Length" float · default `6` · range `0.01 10`
- `PipesLengthMin` "Pipes Length Min" float · default `1` · range `0.001! 10`
- `PipesLengthMax` "Pipes Length Max" float · default `3` · range `0.001! 10`
- `PipesSizeMin` "Pipes Size Min" float · default `0.1` · range `0.001! 1`
- `PipesSizeMax` "Pipes Size Max" float · default `0.2` · range `0.001! 1`
- `PipePlacementSeed` "Pipe Seed" integer · default `96` · range `0 200`
- `sepparm` "Spacer" separator · default ``
- `ColorOptions` "Color Options" label · default `Color Options`
- `sepparm2` "Spacer" separator · default ``
- `PipesRandomColor` "Pipes Color Ramp" ramp_rgb · default `6` · range `1! 10`
- `Pipe_Ends_Color` "Pipe Ends Color" ramp_rgb · default `2` · range `1! 10`
- `Nuts_Bolts_Color` "Nuts Bolts Color" ramp_rgb · default `2` · range `1! 10`
- `MainBodyColor` "Main Body" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `FanGrateColor` "Fan Grate" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `FanBezelColor` "Fan Bezel" color size 3 · default `0.333 0.333 0.333` · range `0 1`

## Node type census

`delete` 15, `output` 13, `xform` 12, `null` 10, `knife` 10, `object_merge` 9, `subnet` 8, `groupcreate` 8, `attribcreate::2.0` 8, `attribdelete` 8, `merge` 6, `groupdelete` 6, `normal` 5, `attribwrangle` 5, `polyextrude::2.0` 5, `color` 5, `fit` 5, `parameter` 5, `polybevel::2.0` 4, `uvunwrap` 4, `fuse::2.0` 4, `block_begin` 4, `uvlayout::3.0` 3, `block_end` 3, `resample` 3, `switch` 3, `global` 3, `aanoise` 3, `copytopoints::2.0` 2, `fuse` 2, `attribrandomize` 2, `polywire` 2, `materialbuilder` 2, `collect` 2, `principledshader::2.0` 2, `uvcoords::2.0` 2, `box` 1, `circle` 1, `boolean::2.0` 1, `divide` 1, `measure::2.0` 1, `groupexpression` 1, `grouprange` 1, `sort` 1, `connectivity` 1, `primitive` 1, `AB::GroupWalls::2.0` 1, `line` 1, `add` 1, `polybevel::3.0` 1, `attribpromote` 1, `AB::PipesAndEnds::1.0` 1, `uvflatten::3.0` 1, `reverse` 1, `skin` 1, `carve` 1, `copyxform` 1, `convert` 1, `material` 1, `matnet` 1, `rampparm` 1, `surfacecolor::3.0` 1, `multiply` 1, `bind` 1, `colormix` 1, `surfaceexports` 1, `displaceexports` 1, `properties` 1, `layermix` 1, `pow` 1, `luminance` 1, `texture` 1, `labs::measure_curvature::3.0` 1

## Nested HDA types used

- `labs::measure_curvature::3.0` ×1
- `AB::PipesAndEnds::1.0` ×1
- `AB::GroupWalls::2.0` ×1

## Networks

### Network `/ (asset root)` (26 nodes, context Sop)


#### `/BodyIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BodyOut

#### `/PipesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PipesOut

#### `/FanGrateIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FanGrateOut

#### `/FanBezelIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FanBezelOut

#### `/merge2` — `merge`
- inputs: 0 ← `BodyIn`; 1 ← `PipesIn`; 2 ← `FanGrateIn`; 3 ← `FanBezelIn`

#### `/CreateFanGrate` — `subnet`

#### `/FanGrateOut` — `null`
- inputs: 0 ← `CreateFanGrate`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePipes` — `subnet`

#### `/PipesOut` — `null`
- inputs: 0 ← `CreatePipes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFanBezel` — `subnet`

#### `/FanBezelOut` — `null`
- inputs: 0 ← `CreateFanBezel`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateMainBody` — `subnet`

#### `/BodyOut` — `null`
- inputs: 0 ← `CreateMainBody`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `merge2`
- parms: `fd_curvaturevalues` = 0 · `viscolor` = "off" · `fd_convexadjustment` = 0 · `fd_concaveadjustment` = 0 · `concaveintensity` = 10 · `concaveblur` = 3 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

#### `/uvtexture1` — `texture`
- inputs: 0 ← `measure_curvature1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/null1` — `null`
- inputs: 0 ← `uvtexture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch_UV_Layout` — `switch`
- inputs: 0 ← `null1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../uv_layout_on")`

#### `/material1` — `material`
- inputs: 0 ← `switch_UV_Layout`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/Metal_GalvanizedRusty_01

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_UV_Layout`
- parms: `primdel` = name

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/switch2` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = "concavity convexity"

#### `/switch_CurvatureAttrsOff` — `switch`
- inputs: 0 ← `switch2`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch_CurvatureAttrsOff`
- parms: `outputidx` = 0

#### `/mats` — `matnet`

### Network `/CreateFanGrate` (28 nodes, context Sop)


#### `/CreateFanGrate/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainBody/FanBaseOut

#### `/CreateFanGrate/convert1` — `convert`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFanGrate/transform1` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFanGrate/transform11` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFanGrate/merge4` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform11`

#### `/CreateFanGrate/skin1` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/CreateFanGrate/carve1` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 8 · `allubreakpoints` = "off"

#### `/CreateFanGrate/delete3` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1 8" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFanGrate/resample1` — `resample`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 60

#### `/CreateFanGrate/polywire1` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = 0.015 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateFanGrate/delete4` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 8 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFanGrate/resample2` — `resample`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 60

#### `/CreateFanGrate/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFanGrate/transform12` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude4/dist")/2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFanGrate/delete5` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFanGrate/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateFanGrate/resample3` — `resample`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 1

#### `/CreateFanGrate/polywire2` — `polywire`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=68)]: `radius` = 0.015 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateFanGrate/copy1` — `copyxform`
- inputs: 0 ← `polywire2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 12 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 ƒ`360/ch("ncy")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateFanGrate/merge5` — `merge`
- inputs: 0 ← `polywire1`; 1 ← `uvunwrap2`; 2 ← `copy1`

#### `/CreateFanGrate/transform2` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../CreateFanBezel/polyextrude5/dist")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFanGrate/normal3` — `normal`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateFanGrate/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateFanGrate/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateFanGrate/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `ptdel` = "TopDepth TopWidth" · `dtldel` = "numnonpacked coverage"

#### `/CreateFanGrate/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FanGrate

#### `/CreateFanGrate/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../FanGrateColorr")` ƒ`ch("../../FanGrateColorg")` ƒ`ch("../../FanGrateColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFanGrate/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CreatePipes` (32 nodes, context Sop)

- dots: __dot1 ← foreach_end2 0 1

#### `/CreatePipes/CreatePipePoints` — `subnet`

#### `/CreatePipes/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`point("../foreach_begin2", 0, "Length", 0)` · `points` = 2 · `order` = 4

#### `/CreatePipes/foreach_begin2` — `block_begin`
- inputs: 0 ← `CreatePipePoints`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreatePipes/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `line1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreatePipes/delete10` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreatePipes/delete8` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreatePipes/transform13` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePipes/merge6` — `merge`
- inputs: 0 ← `delete10`; 1 ← `delete8`; 2 ← `transform13`

#### `/CreatePipes/add1` — `add`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreatePipes/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=385)]: `group` = 1 · `grouptype` = "points" · `offset` = ƒ`point("../foreach_begin2", 0, "Length", 0) * 0.3` · `filletshape` = "round" · `divisions` = 12

#### `/CreatePipes/PipesAndEnds1` — `AB::PipesAndEnds::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polybevel3`
- parms: `main_rad` = ƒ`point("../foreach_begin2", 0, "Size", 0)`

#### `/CreatePipes/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreatePipes/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `PipesAndEnds1`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePipes/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreatePipes/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = Hose · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePipes/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePipes/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Pipes

#### `/CreatePipes/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribcreate1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../../PipesRandomColor")` · `Ramp_Color1pos` = ƒ`ch("../../PipesRandomColor1pos")` · `Ramp_Color1c` = ƒ`ch("../../PipesRandomColor1cr")` ƒ`ch("../../PipesRandomColor1cg")` ƒ`ch("../../PipesRandomColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../../PipesRandomColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../../PipesRandomColor2pos")` · `Ramp_Color2c` = ƒ`ch("../../PipesRandomColor2cr")` ƒ`ch("../../PipesRandomColor2cg")` ƒ`ch("../../PipesRandomColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../../PipesRandomColor2interp")` · `Ramp_Color3pos` = ƒ`ch("../../PipesRandomColor3pos")` · `Ramp_Color3c` = ƒ`ch("../../PipesRandomColor3cr")` ƒ`ch("../../PipesRandomColor3cg")` ƒ`ch("../../PipesRandomColor3cb")` · `Ramp_Color3interp` = ƒ`ch("../../PipesRandomColor3interp")` · `Ramp_Color4pos` = ƒ`ch("../../PipesRandomColor4pos")` · `Ramp_Color4c` = ƒ`ch("../../PipesRandomColor4cr")` ƒ`ch("../../PipesRandomColor4cg")` ƒ`ch("../../PipesRandomColor4cb")` · `Ramp_Color4interp` = ƒ`ch("../../PipesRandomColor4interp")` · `Ramp_Color5pos` = ƒ`ch("../../PipesRandomColor5pos")` · `Ramp_Color5c` = ƒ`ch("../../PipesRandomColor5cr")` ƒ`ch("../../PipesRandomColor5cg")` ƒ`ch("../../PipesRandomColor5cb")` · `Ramp_Color5interp` = ƒ`ch("../../PipesRandomColor5interp")` · `Ramp_Color6pos` = ƒ`ch("../../PipesRandomColor6pos")` · `Ramp_Color6c` = ƒ`ch("../../PipesRandomColor6cr")` ƒ`ch("../../PipesRandomColor6cg")` ƒ`ch("../../PipesRandomColor6cb")` · `Ramp_Color6interp` = ƒ`ch("../../PipesRandomColor6interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/CreatePipes/delete2` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = HoseEnd · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePipes/delete3` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePipes/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PipeEnds

#### `/CreatePipes/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribcreate2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Pipe_Ends_Color` = ƒ`ch("../../Pipe_Ends_Color")` · `Pipe_Ends_Color1pos` = ƒ`ch("../../Pipe_Ends_Color1pos")` · `Pipe_Ends_Color1c` = ƒ`ch("../../Pipe_Ends_Color1cr")` ƒ`ch("../../Pipe_Ends_Color1cg")` ƒ`ch("../../Pipe_Ends_Color1cb")` · `Pipe_Ends_Color1interp` = ƒ`ch("../../Pipe_Ends_Color1interp")` · `Pipe_Ends_Color2pos` = ƒ`ch("../../Pipe_Ends_Color2pos")` · `Pipe_Ends_Color2c` = ƒ`ch("../../Pipe_Ends_Color2cr")` ƒ`ch("../../Pipe_Ends_Color2cg")` ƒ`ch("../../Pipe_Ends_Color2cb")` · `Pipe_Ends_Color2interp` = ƒ`ch("../../Pipe_Ends_Color2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Pipe_Ends_Color`

#### `/CreatePipes/delete4` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePipes/attribwrangle4` — `attribwrangle` [display, render]
- inputs: 0 ← `delete4`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Nuts_Bolts_Color` = ƒ`ch("../../Nuts_Bolts_Color")` · `Nuts_Bolts_Color1pos` = ƒ`ch("../../Nuts_Bolts_Color1pos")` · `Nuts_Bolts_Color1c` = ƒ`ch("../../Nuts_Bolts_Color1cr")` ƒ`ch("../../Nuts_Bolts_Color1cg")` ƒ`ch("../../Nuts_Bolts_Color1cb")` · `Nuts_Bolts_Color1interp` = ƒ`ch("../../Nuts_Bolts_Color1interp")` · `Nuts_Bolts_Color2pos` = ƒ`ch("../../Nuts_Bolts_Color2pos")` · `Nuts_Bolts_Color2c` = ƒ`ch("../../Nuts_Bolts_Color2cr")` ƒ`ch("../../Nuts_Bolts_Color2cg")` ƒ`ch("../../Nuts_Bolts_Color2cb")` · `Nuts_Bolts_Color2interp` = ƒ`ch("../../Nuts_Bolts_Color2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Nuts_Bolts_Color`

#### `/CreatePipes/merge1` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle3`; 2 ← `attribwrangle4`

#### `/CreatePipes/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePipes/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`

#### `/CreatePipes/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribdelete1`
- parms: `ptdel` = "Length Size id"

#### `/CreatePipes/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreatePipes/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePipes/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 45 · `origifzero` = "on"

#### `/CreatePipes/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreatePipes/CreatePipePoints` (31 nodes, context Sop)


#### `/CreatePipes/CreatePipePoints/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../BodyOut

#### `/CreatePipes/CreatePipePoints/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `object_merge6`

#### `/CreatePipes/CreatePipePoints/delete8` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2 z1 z2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePipes/CreatePipePoints/transform2` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.8 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/CreatePipes/CreatePipePoints/delete1` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePipes/CreatePipePoints/transform3` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.9 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePipes/CreatePipePoints/delete2` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePipes/CreatePipePoints/transform4` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 0.9 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePipes/CreatePipePoints/merge1` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/CreatePipes/CreatePipePoints/divide3` — `divide`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 0.5 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreatePipes/CreatePipePoints/measure1` — `measure::2.0`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/CreatePipes/CreatePipePoints/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < .2" · `mergeop1` = "replace"

#### `/CreatePipes/CreatePipePoints/delete10` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePipes/CreatePipePoints/sort1` — `sort`
- inputs: 0 ← `delete10`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "seed" · `primseed` = ƒ`ch("../../../PipePlacementSeed")` · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreatePipes/CreatePipePoints/transform1` — `xform`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.75 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePipes/CreatePipePoints/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePipes/CreatePipePoints/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/CreatePipes/CreatePipePoints/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreatePipes/CreatePipePoints/grouprange1` — `grouprange`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 20

#### `/CreatePipes/CreatePipePoints/color1` — `color`
- inputs: 0 ← `grouprange1`
- parms: `class` = 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePipes/CreatePipePoints/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = grouprange1 · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePipes/CreatePipePoints/foreach_end2` — `block_end`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreatePipes/CreatePipePoints/delete11` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePipes/CreatePipePoints/normal7` — `normal`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreatePipes/CreatePipePoints/primitive1` — `primitive`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreatePipes/CreatePipePoints/fuse3` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off" · `recomputenml` = "off"

#### `/CreatePipes/CreatePipePoints/attribrandomize3` — `attribrandomize`
- inputs: 0 ← `fuse3`
- parms: `name` = Length · `dimensions` = 1 · `min` = ƒ`ch("../../../PipesLengthMin")` 0 0 0 · `max` = ƒ`ch("../../../PipesLengthMax")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 9145 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreatePipes/CreatePipePoints/attribrandomize4` — `attribrandomize`
- inputs: 0 ← `attribrandomize3`
- parms: `name` = Size · `dimensions` = 1 · `min` = ƒ`ch("../../../PipesSizeMin")` 0 0 0 · `max` = ƒ`ch("../../../PipesSizeMax")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 4702 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreatePipes/CreatePipePoints/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribrandomize4`
- parms: `vtxdel` = uv · `primdel` = * · `dtldel` = *

#### `/CreatePipes/CreatePipePoints/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePipes/CreatePipePoints/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreateFanBezel` (15 nodes, context Sop)


#### `/CreateFanBezel/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainBody/FanBaseOut

#### `/CreateFanBezel/reverse1` — `reverse`
- inputs: 0 ← `object_merge6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFanBezel/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0 · `inset` = -0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFanBezel/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFanBezel/fuse2` — `fuse`
- inputs: 0 ← `polyextrude5`

#### `/CreateFanBezel/group1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateFanBezel/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=259)]: `group` = group1 · `grouptype` = 4 · `offset` = 0.019 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CreateFanBezel/FanBezelBase` — `null`
- inputs: 0 ← `polybevel5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFanBezel/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `FanBezelBase`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateFanBezel/groupdelete2` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFanBezel/normal5` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateFanBezel/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `ptdel` = "TopDepth TopWidth"

#### `/CreateFanBezel/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FanBezel

#### `/CreateFanBezel/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../FanBezelColorr")` ƒ`ch("../../FanBezelColorg")` ƒ`ch("../../FanBezelColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFanBezel/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CreateMainBody` (23 nodes, context Sop)

- dots: __dot1 ← object_merge1 0 1

#### `/CreateMainBody/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../ACMainBodyWidth")` ƒ`ch("../../ACMainBodyHeight")` ƒ`ch("../../ACMainBodyLength")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateMainBody/SideEdgeBev1` — `groupcreate`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../box1/sizex") + 1` ƒ`ch("../box1/sizey")* 0.5` ƒ`ch("../box1/sizez") + 1` · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateMainBody/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `SideEdgeBev1`
- parms [defaults: consensus(n=259)]: `group` = SideEdgeBev1 · `grouptype` = "edges" · `offset` = 0.36 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "off"

#### `/CreateMainBody/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateMainBody/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=259)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.2 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CreateMainBody/transform1` — `xform`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateMainBody/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FanBaseOut

#### `/CreateMainBody/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateMainBody/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../polyextrude1/dist")* 0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateMainBody/boolean1` — `boolean::2.0`
- inputs: 0 ← `(__dot1)`; 1 ← `transform2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/CreateMainBody/groupdelete2` — `groupdelete`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateMainBody/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateMainBody/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateMainBody/normal6` — `normal`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 28 · `origifzero` = "off"

#### `/CreateMainBody/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainBody

#### `/CreateMainBody/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribcreate1`
- parms: `ptdel` = "TopDepth TopWidth" · `dtldel` = *

#### `/CreateMainBody/color2` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = ƒ`ch("../../MainBodyColorr")` ƒ`ch("../../MainBodyColorg")` ƒ`ch("../../MainBodyColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateMainBody/output1` — `output` [display, render]
- inputs: 0 ← `color2`
- parms: `outputidx` = 0

#### `/CreateMainBody/ProcessFanBase` — `subnet`
- inputs: 0 ← `transform1`

#### `/CreateMainBody/FanBaseOut` — `null`
- inputs: 0 ← `ProcessFanBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateMainBody/CreateMainBody` — `subnet`
- inputs: 0 ← `transform1`

#### `/CreateMainBody/MainBodyOut` — `null`
- inputs: 0 ← `CreateMainBody`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateMainBody/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainBodyOut

### Network `/CreateMainBody/ProcessFanBase` (7 nodes, context Sop)


#### `/CreateMainBody/ProcessFanBase/ProcessTop` — `subnet`
- inputs: 0 ← `(0)`

#### `/CreateMainBody/ProcessFanBase/TopPointOut` — `null`
- inputs: 0 ← `ProcessTop`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateMainBody/ProcessFanBase/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`point("../foreach_begin1", 0, "TopWidth", 0)* 0.3` · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/CreateMainBody/ProcessFanBase/foreach_begin1` — `block_begin`
- inputs: 0 ← `TopPointOut`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateMainBody/ProcessFanBase/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `circle2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateMainBody/ProcessFanBase/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateMainBody/ProcessFanBase/output0` — `output`
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/CreateMainBody/ProcessFanBase/ProcessTop` (12 nodes, context Sop)


#### `/CreateMainBody/ProcessFanBase/ProcessTop/knife9` — `knife`
- inputs: 0 ← `(0)`
- comment: Referenced from knife1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../../CreateMainBody/knife1/group")` · `knifeop` = "below" · `origin` = ƒ`ch("../../../CreateMainBody/knife1/originx")` ƒ`ch("../../../CreateMainBody/knife1/originy")` ƒ`ch("../../../CreateMainBody/knife1/originz")` · `dist` = ƒ`ch("../../../CreateMainBody/knife1/dist")` · `dir` = ƒ`ch("../../../CreateMainBody/knife1/dirx")` ƒ`ch("../../../CreateMainBody/knife1/diry")` ƒ`ch("../../../CreateMainBody/knife1/dirz")` · `newg` = ƒ`ch("../../../CreateMainBody/knife1/newg")` · `above` = ƒ`chs("../../../CreateMainBody/knife1/above")` · `below` = ƒ`chs("../../../CreateMainBody/knife1/below")` · `clippts` = ƒ`ch("../../../CreateMainBody/knife1/clippts")`

#### `/CreateMainBody/ProcessFanBase/ProcessTop/knife10` — `knife`
- inputs: 0 ← `knife9`
- comment: Referenced from knife3
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../../CreateMainBody/knife3/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../../../CreateMainBody/knife3/originx")` ƒ`ch("../../../CreateMainBody/knife3/originy")` ƒ`ch("../../../CreateMainBody/knife3/originz")` · `dist` = ƒ`ch("../../../CreateMainBody/knife3/dist")` · `dir` = ƒ`ch("../../../CreateMainBody/knife3/dirx")` ƒ`ch("../../../CreateMainBody/knife3/diry")` ƒ`ch("../../../CreateMainBody/knife3/dirz")` · `newg` = ƒ`ch("../../../CreateMainBody/knife3/newg")` · `above` = ƒ`chs("../../../CreateMainBody/knife3/above")` · `below` = ƒ`chs("../../../CreateMainBody/knife3/below")` · `clippts` = ƒ`ch("../../../CreateMainBody/knife3/clippts")`

#### `/CreateMainBody/ProcessFanBase/ProcessTop/group1` — `groupcreate`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateMainBody/ProcessFanBase/ProcessTop/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateMainBody/ProcessFanBase/ProcessTop/IN` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateMainBody/ProcessFanBase/ProcessTop/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TopWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/CreateMainBody/ProcessFanBase/ProcessTop/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TopDepth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_ZSIZE)` 0 0 0 · `string1` = ""

#### `/CreateMainBody/ProcessFanBase/ProcessTop/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/CreateMainBody/ProcessFanBase/ProcessTop/transform1` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateMainBody/ProcessFanBase/ProcessTop/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on"

#### `/CreateMainBody/ProcessFanBase/ProcessTop/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateMainBody/ProcessFanBase/ProcessTop/output0` — `output` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `outputidx` = 0

### Network `/CreateMainBody/CreateMainBody` (17 nodes, context Sop)


#### `/CreateMainBody/CreateMainBody/knife1` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 -1.749999761581421 · `dir` = 0 0 -1

#### `/CreateMainBody/CreateMainBody/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 -1.7000000476837158 · `dir` = 0 0 1

#### `/CreateMainBody/CreateMainBody/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 1.75 · `dir` = 0 0 -1

#### `/CreateMainBody/CreateMainBody/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 1.000000238418579 1.8000000715255737 · `dir` = 6.123234262925839e-17 1.1920928955078125e-7 -1

#### `/CreateMainBody/CreateMainBody/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -1 0 0 · `dir` = 1 0 0

#### `/CreateMainBody/CreateMainBody/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.949999988079071 0 0 · `dir` = 1 0 0

#### `/CreateMainBody/CreateMainBody/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.9750000238418579 1.000000238418579 1.75 · `dir` = 1 0 0

#### `/CreateMainBody/CreateMainBody/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1.024999976158142 1.000000238418579 1.789190948009491 · `dir` = 1 0 0

#### `/CreateMainBody/CreateMainBody/groupdelete1` — `groupdelete`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateMainBody/CreateMainBody/PrimExtrude1` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../../box1/sizex")*2` ƒ`ch("../../box1/sizey") * 2` 0.20107877254486084 · `t` = 0.008207261562347412 ƒ`ch("../../box1/sizey") * 0.5` ƒ`ch("../knife4/originz")` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateMainBody/CreateMainBody/PrimExtrude2` — `groupcreate`
- inputs: 0 ← `PrimExtrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../PrimExtrude1/sizex")` ƒ`ch("../../box1/sizey") * 2` 0.20107877254486084 · `t` = 0.008207261562347412 ƒ`ch("../../box1/sizey") * 0.5` ƒ`ch("../knife2/originz")` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateMainBody/CreateMainBody/PrimExtrude3` — `groupcreate`
- inputs: 0 ← `PrimExtrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.2 ƒ`ch("../../box1/sizey") * 2` ƒ`ch("../../box1/sizez") * 2.0` · `t` = ƒ`ch("../knife5/originx")` ƒ`ch("../../box1/sizey") * 0.5` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateMainBody/CreateMainBody/PrimExtrude4` — `groupcreate`
- inputs: 0 ← `PrimExtrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.2 ƒ`ch("../../box1/sizey") * 2` ƒ`ch("../PrimExtrude3/sizez")` · `t` = ƒ`ch("../knife7/originx")` ƒ`ch("../../box1/sizey") * 0.5` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateMainBody/CreateMainBody/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `PrimExtrude4`
- parms [defaults: consensus(n=2149)]: `group` = PrimExtrude* · `dist` = -0.0313873291015625 · `inset` = 0.016 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/CreateMainBody/CreateMainBody/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=259)]: `group` = extrudeBackSeam · `grouptype` = 4 · `offset` = 0.007 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `cornerprims` = "" · `useedgeprims` = "on" · `edgeprims` = ""

#### `/CreateMainBody/CreateMainBody/fuse1` — `fuse` [display, render, template]
- inputs: 0 ← `polybevel6`

#### `/CreateMainBody/CreateMainBody/output0` — `output`
- inputs: 0 ← `fuse1`
- parms: `outputidx` = 0

### Network `/mats` (2 nodes, context Vop)


#### `/mats/materialbuilder1` — `materialbuilder`

#### `/mats/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

### Network `/mats/materialbuilder1` (5 nodes, context Vop)


#### `/mats/materialbuilder1/surface_globals` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/materialbuilder1/displacement_globals` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = displace

#### `/mats/materialbuilder1/surface_output` — `output`
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/materialbuilder1/displacement_output` — `output`
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/materialbuilder1/output_collect` — `collect`
- inputs: 0 ← `surface_output`; 1 ← `displacement_output`
- parms [defaults: consensus(n=28)]: `inputnum` = 2

### Network `/mats/Metal_GalvanizedRusty_01` (32 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/Metal_GalvanizedRusty_01/uv` — `uvcoords::2.0`

#### `/mats/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Metal_GalvanizedRusty_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/Metal_GalvanizedRusty_01/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/Metal_GalvanizedRusty_01/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/mats/Metal_GalvanizedRusty_01/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/mats/Metal_GalvanizedRusty_01/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.2 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Metal_GalvanizedRusty_01/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.3 · `destmax` = 0.6

#### `/mats/Metal_GalvanizedRusty_01/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/mats/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 7 ← `fit2`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Aluminum_Brushed_baseColor.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Aluminum_Brushed_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.4 · `destmax` = 0.65

#### `/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/mats/Metal_GalvanizedRusty_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Metal_GalvanizedRusty_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/mats/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/mats/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/mats/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

## Code (wrangles, Python, multi-line strings) in full

### `/CreatePipes/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreatePipes/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/CreatePipes/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Pipe_Ends_Color', r));
```

### `/CreatePipes/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Nuts_Bolts_Color', r));
```
