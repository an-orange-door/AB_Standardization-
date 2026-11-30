# BillboardGenerator 2.1 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.BillboardGenerator.2.1.hda`
- extracted: `C:/abtmp/mx/BillboardGenerator_2.1/AB_8_8Sop_1BillboardGenerator_8_82.1`
- operator: `AB::BillboardGenerator::2.1` label "AB Billboards"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 707
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal
- `UVLayoutOn` "UV Layout On" toggle · default `0`
- `PackOn` "Pack" toggle · default `0`
- `AddDoubleBillboard` "Add Double Billboard" toggle · default `0`
- `MainSupportHeight` "Main Support Height" float · default `4` · range `0.0001! 20`
- `MainSupportRadScale` "Main Sopprt Radius" float · default `0.5` · range `0.001! 2`
- `TorsionSupportWidth` "Torsion Support Width" float · default `1.3` · range `1! 2`
- `TorsionSupportHeight` "Torsion Support Height" float · default `0.2` · range `0.0001! 2`
- `TorsionTubeLength` "Torsion Tube Length" float · default `8` · range `0.001! 10`
- `TorsionTubeRotation` "Torsion Tube Rotation" float · default `0` · range `-180 180`
- `SupportBevelsOn` "Add Support Bevels" toggle · default `1`
- `SupportBevelsOffset` "Support Bevel Amount" float · default `0.02` · range `0! 1` · hidewhen `{ SupportBevelsOn != 1 }`
- `SupportBevelsShape` "Support Bevels Shape" ordinal · default `round` · hidewhen `{ SupportBevelsOn != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `SupportBevelsDiv` "Support Bevels Div" integer · default `12` · range `1! 20` · hidewhen `{ SupportBevelsOn != 1 }`
- `sepparm` "Separator" separator · default ``
- `ButtonOptionsLabel` "Button Options" label · default ``
- `BoltsOn` "Add Bolts" toggle · default `1`
- `NumOfBolts` "Number of Bolts" integer · default `12` · range `3! 50` · hidewhen `{ BoltsOn != 1 }`
- `sepparm2` "Separator" separator · default ``
- `AddWeldLine` "Add Weld Line" toggle · default `1`
- `WeldLineRadius` "Weld Line Radius" float · default `0.02` · range `0.001! 0.1` · hidewhen `{ AddWeldLine != 1 }`
- `WeldLineDiv` "Weld Line Divisions" integer · default `8` · range `3! 10` · hidewhen `{ AddWeldLine != 1 }`
- `sepparm3` "Separator" separator · default ``
- `PlatformOptions` "Platform Options" label · default ``
- `PlatformWidth` "Platform Width" float · default `2` · range `0 10`
- `WoodPlankNumber` "Wood Plank Number" integer · default `9` · range `2! 10`
- `PlankSizeRandom` "Plank Size Random" float · default `0.48` · range `-1 1`
- `sepparm5` "Separator" separator · default ``
- `PlatformSupportOptions` "Platform Support Options" label · default ``
- `PlatformMetalSyle` "Support Style" ordinal · default `0` · menu: 0 `0` I Beams, 1 `1` Channel
- `PlatformSupportNumber` "Support Number" integer · default `6` · range `2! 10`
- `MetalExtrusionWidth` "Metal Ext  Width" float · default `0.15` · range `0 1`
- `MetalExtrusionHeight` "Metal Ext Height" float · default `0.2` · range `0 1`
- `ExtrusionThickness` "Extrusion Thickness" float · default `0.02` · range `0 1`
- `sepparm6` "Separator" separator · default ``
- `BillboardVertSupportOption` "Billboard Vertical Support Options" label · default ``
- `ext_type` "Shape Type" ordinal · default `0` · menu: 0 `0` I Beam, 1 `1` C Channel, 2 `2` T Bar, 3 `3` Angle, 4 `4` Square Tube
- `segs` "Amount" integer · default `6` · range `2! 10`
- `BaseWidth` "Metal Ext  Width" float · default `0.15` · range `0 1`
- `BaseHeight` "Metal Ext Height" float · default `0.25` · range `0 1`
- `ExtrusionThickness2` "Extrusion Thickness" float · default `0.015` · range `0 1`
- `sepparm7` "Separator" separator · default ``
- `BillboardHorizSupportOption` "Billboard Horizontal Support Options" label · default ``
- `ext_type2` "Shape Type" ordinal · default `1` · menu: 0 `0` I Beam, 1 `1` C Channel, 2 `2` T Bar, 3 `3` Angle, 4 `4` Square Tube
- `segs2` "Number" integer · default `4` · range `1! 10`
- `BaseWidth2` "Metal Ext  Width" float · default `0.15` · range `0 1`
- `BaseHeight2` "Metal Ext Height" float · default `0.25` · range `0 1`
- `ExtrusionThickness3` "Extrusion Thickness" float · default `0.015` · range `0 1`
- `sepparm4` "Separator" separator · default ``
- `MainSupportColor` "Main Support Color" color size 3 · default `0.392 0.27842 0.195608` · range `0 1`
- `ColorOptions` "Color Options" label · default ``
- `BoltsColor` "Bolts Color" ramp_rgb · default `2` · range `1! 10`
- `NutsColor` "Nuts Color" ramp_rgb · default `2` · range `1! 10`
- `WashersColor` "Washers Color" ramp_rgb · default `2` · range `1! 10`
- `VerticalBackSupportColor` "V Back Support Color" ramp_rgb · default `2` · range `1! 10`
- `HorizBackSupportColor` "H Back Support Color" ramp_rgb · default `2` · range `1! 10`

## Node type census

`null` 45, `merge` 41, `xform` 37, `object_merge` 35, `delete` 30, `attribwrangle` 24, `switch` 22, `attribcreate::2.0` 22, `aanoise` 19, `parameter` 18, `fit` 17, `output` 17, `uvtransform::2.0` 15, `carve` 14, `attribdelete` 14, `groupcreate` 14, `block_begin` 12, `convert` 12, `colormix` 11, `multiply` 10, `pow` 10, `uvunwrap` 10, `uvlayout::3.0` 10, `skin` 10, `copytopoints::2.0` 9, `polybevel::3.0` 9, `normal` 9, `principledshader::2.0` 8, `uvcoords::2.0` 8, `luminance` 8, `color` 8, `resample` 8, `line` 7, `block_end` 7, `sweep::2.0` 7, `subnet` 6, `polyextrude::2.0` 6, `groupdelete` 6, `add` 5, `materialbuilder` 5, `rampparm` 5, `global` 5, `collect` 5, `surfaceexports` 5, `displaceexports` 5, `properties` 5, `reverse` 4, `uvflatten::3.0` 4, `vectofloat` 3, `voronoise` 3, `tube` 3, `ray` 3, `grouprange` 3, `sort` 3, `copnet` 2, `previewmaterial` 2, `floattovec` 2, `surfacecolor::3.0` 2, `bind` 2, `layermix` 2, `worleynoise` 2, `tangentnormals` 2, `veins` 2, `circle` 2, `mirror` 2, `knife` 2, `polyframe` 2, `boolean::2.0` 2, `clean` 2, `fuse::2.0` 2, `AB::MetalExtrusionMaker::2.0` 2, `sopimport` 1, `fractalnoise` 1, `rasterizesetup` 1, `rasterizegeo` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `matnet` 1, `normalize` 1, `aaflownoise` 1, `tangentnormal` 1, `curlnoise` 1, `min` 1, `pworleynoise` 1, `subtract` 1, `splatter` 1, `curvature` 1, `material` 1, `grid` 1, `facet` 1, `primitive` 1, `connectivity` 1, `bound` 1, `ends` 1, `sphere` 1, `labs::measure_curvature::3.0` 1, `join` 1, `pack` 1, `split` 1, `divide` 1, `orientalongcurve` 1

## Nested HDA types used

- `AB::MetalExtrusionMaker::2.0` ×2
- `labs::measure_curvature::3.0` ×1

## Networks

### Network `/ (asset root)` (438 nodes, context Sop)

- dots: __dot1 ← transform8 0 1; __dot10 ← null1 0 1; __dot11 ← null1 0 1; __dot12 ← UnrealMaterial 0 1; __dot13 ← transform6 0 1; __dot14 ← transform6 0 1; __dot15 ← transform4 0 1; __dot16 ← merge11 0 1; __dot2 ← transform1 0 1; __dot3 ← delete16 0 1; __dot5 ← PrincipleMaterial 0 1
- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- sticky note `__stickynote5`: type = postitnote
matchesdef = 0

- sticky note `__stickynote6`: type = postitnote
matchesdef = 0

- sticky note `__stickynote7`: type = postitnote
matchesdef = 0

- sticky note `__stickynote8`: type = postitnote
matchesdef = 0

- sticky note `__stickynote9`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox10`, `__netbox11`, `__netbox12`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`, `__netbox7`, `__netbox8`, `__netbox9`

#### `/cops` — `copnet`
- parms [defaults: consensus(n=4)]: `usecoppath` = "off" · `coppath` = "" · `singleoutput` = "on" · `output` = 0 · `plane` = "xy" · `docompile` = "off" · `outputapexgraph` = "off" · `setres` = "on" · `res` = 2048 2048 · `resmenu` = "none" · `setpixelscale` = "on" · `pixelscale` = 1 · `setborder` = "off" · `border` = "wrap" · `setprecision` = "off" · `precision` = "b32" · `setvistile` = "off" · `vistile` = 3

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = 0 0 ƒ`-ch("dist")*0.5` · `dir` = 0 0 1 · `dist` = ƒ`ch("../PlatformWidth")` · `points` = ƒ`ch("../WoodPlankNumber")+1` · `order` = 2

#### `/InteriorPts1` — `grouprange`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `InteriorPts1`
- parms [defaults: consensus(n=121)]: `bindgroup` = InteriorPts1 · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = ƒ`ch("../PlankSizeRandom")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `amp`, `rough`

#### `/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToMaterialCleanUp

#### `/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `object_merge7`
- parms: `fd_curvaturevalues` = 0 · `viscolor` = "off" · `fd_convexadjustment` = 0 · `fd_concaveadjustment` = 0 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

#### `/OutToMaterials` — `null`
- inputs: 0 ← `measure_curvature1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PrincipleMaterial` — `subnet`
- inputs: 0 ← `OutToMaterials`

#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `RadScale` = ƒ`ch("../MainSupportRadScale")` · `MainHeight` = ƒ`ch("../MainSupportHeight")`
- spare parms: `copyinput`, `cacheinput`, `RadScale`, `MainHeight`

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ToolOut

#### `/pack1` — `pack`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/switch11` — `switch`
- inputs: 0 ← `object_merge8`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PackOn")`

#### `/output0` — `output`
- inputs: 0 ← `switch11`
- parms: `outputidx` = 0

#### `/MetalExtrusionProfiles` — `subnet`

#### `/MetalExtrusionOut` — `null`
- inputs: 0 ← `MetalExtrusionProfiles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../PlatformOut", D_XSIZE)-1.0` 3 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/BillboardSignIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BillboardSignOut1

#### `/BackVerticalSupportsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BackVerticalSupportsOut

#### `/merge26` — `merge`
- inputs: 0 ← `BillboardSignIn2`; 1 ← `BackVerticalSupportsIn`

#### `/transform28` — `xform`
- inputs: 0 ← `merge26`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BackHorizontalSupportsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BackHorizontalSupportsOut

#### `/merge27` — `merge`
- inputs: 0 ← `transform28`; 1 ← `BackHorizontalSupportsIn`

#### `/transform25` — `xform`
- inputs: 0 ← `merge27`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform26` — `xform`
- inputs: 0 ← `transform25`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../PlatformOut", D_X)` ƒ`bbox("../PlatformOut", D_YMAX)` ƒ`centroid("../PlatformOut", D_Z)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = SignFront · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = SignBack · `outputsidegrp` = "on" · `sidegrp` = SignSide

#### `/facet1` — `facet`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/delete11` — `delete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3347)]: `group` = "SignBack SignSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/BillboardBack` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/delete12` — `delete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3347)]: `group` = SignFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap6`
- parms [defaults: consensus(n=301)]: `t` = 1 1 0 · `s` = 1 1 1

#### `/BillboardFront` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/merge25` — `merge`
- inputs: 0 ← `BillboardBack`; 1 ← `BillboardFront`

#### `/color4` — `color`
- inputs: 0 ← `merge25`
- parms: `group` = SignBack · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = SignFront · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = SignSide · `color` = ƒ`ch("../color4/colorr")` ƒ`ch("../color4/colorg")` ƒ`ch("../color4/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/groupdelete6` — `groupdelete`
- inputs: 0 ← `transform26`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/delete30` — `delete`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=3347)]: `group` = @name=BillboardFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete30`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/delete34` — `delete`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=3347)]: `group` = @name=BillboardFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/uvlayout7` — `uvlayout::3.0`
- inputs: 0 ← `delete34`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribdelete8` — `attribdelete`
- inputs: 0 ← `uvlayout7`
- parms: `dtldel` = *

#### `/switch13` — `switch`
- inputs: 0 ← `delete34`; 1 ← `attribdelete8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/merge40` — `merge`
- inputs: 0 ← `uvunwrap4`; 1 ← `switch13`

#### `/normal7` — `normal`
- inputs: 0 ← `merge40`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "on"

#### `/BillboardSignOut` — `null`
- inputs: 0 ← `normal7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete15` — `delete`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=3347)]: `group` = SignBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = ƒ`ch("../ext_type")` · `width` = ƒ`ch("../BaseWidth")` · `height` = ƒ`ch("../BaseHeight")` · `thick` = ƒ`ch("../ExtrusionThickness2")`

#### `/MetalExtrusionOut1` — `null`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = ƒ`bbox("../BB_BackOut", D_XSIZE) - ch("../BaseWidth")` · `points` = 2 · `order` = 4

#### `/BB_BackOut` — `null`
- inputs: 0 ← `delete15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/resample4` — `resample`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../segs")-1`

#### `/attribwrangle10` — `attribwrangle`
- inputs: 0 ← `resample4`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_VertBackBeams` — `block_begin`
- inputs: 0 ← `attribwrangle10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `MetalExtrusionOut1`; 1 ← `foreach_VertBackBeams`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/transform29` — `xform`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform29`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../BB_BackOut", D_YSIZE)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/transform30` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/foreach_VertBackBeams_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end5

#### `/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `transform30`; 1 ← `foreach_VertBackBeams_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `attribwrangle11`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/foreach_end5` — `block_end`
- inputs: 0 ← `uvunwrap8`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_VertBackBeams · `templatepath` = ../foreach_VertBackBeams

#### `/attribwrangle12` — `attribwrangle`
- inputs: 0 ← `foreach_end5`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../VerticalBackSupportColor")` · `Ramp_Color1pos` = ƒ`ch("../VerticalBackSupportColor1pos")` · `Ramp_Color1c` = ƒ`ch("../VerticalBackSupportColor1cr")` ƒ`ch("../VerticalBackSupportColor1cg")` ƒ`ch("../VerticalBackSupportColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../VerticalBackSupportColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../VerticalBackSupportColor2pos")` · `Ramp_Color2c` = ƒ`ch("../VerticalBackSupportColor2cr")` ƒ`ch("../VerticalBackSupportColor2cg")` ƒ`ch("../VerticalBackSupportColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../VerticalBackSupportColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `attribwrangle12`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch6` — `switch`
- inputs: 0 ← `attribwrangle12`; 1 ← `uvlayout5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/BillboardSignOut1` — `null`
- inputs: 0 ← `color6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `switch6`
- parms: `ptdel` = id · `dtldel` = *

#### `/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VerticalBackSupports

#### `/BackVerticalSupportsOut` — `null`
- inputs: 0 ← `attribcreate3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MetalExtrusionMaker2` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = ƒ`ch("../ext_type2")` · `width` = ƒ`ch("../BaseWidth2")` · `height` = ƒ`ch("../BaseHeight2")` · `thick` = ƒ`ch("../ExtrusionThickness3")`

#### `/MetalExtrusionOut2` — `null`
- inputs: 0 ← `MetalExtrusionMaker2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0 ƒ`-(ch("dist") * 0.5) - (ch("../MetalExtrusionMaker2/height") * 0.5)` 0 · `dir` = 0 1 0 · `dist` = ƒ`bbox("../BB_BackOut", D_YSIZE) - (ch("../BaseHeight2") * 2)` · `points` = 15 · `order` = 4

#### `/resample5` — `resample`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../segs2")-1`

#### `/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `resample5`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_VertBackBeams1` — `block_begin`
- inputs: 0 ← `attribwrangle13`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/copytopoints7` — `copytopoints::2.0`
- inputs: 0 ← `MetalExtrusionOut2`; 1 ← `foreach_VertBackBeams1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `copytopoints7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../BB_BackOut", D_XSIZE)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/foreach_VertBackBeams_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end6

#### `/attribwrangle15` — `attribwrangle`
- inputs: 0 ← `polyextrude6`; 1 ← `foreach_VertBackBeams_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/transform33` — `xform`
- inputs: 0 ← `attribwrangle15`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/uvunwrap9` — `uvunwrap`
- inputs: 0 ← `transform33`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/foreach_end6` — `block_end`
- inputs: 0 ← `uvunwrap9`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_VertBackBeams1 · `templatepath` = ../foreach_VertBackBeams1

#### `/attribwrangle14` — `attribwrangle`
- inputs: 0 ← `foreach_end6`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../HorizBackSupportColor")` · `Ramp_Color1pos` = ƒ`ch("../HorizBackSupportColor1pos")` · `Ramp_Color1c` = ƒ`ch("../HorizBackSupportColor1cr")` ƒ`ch("../HorizBackSupportColor1cg")` ƒ`ch("../HorizBackSupportColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../HorizBackSupportColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../HorizBackSupportColor2pos")` · `Ramp_Color2c` = ƒ`ch("../HorizBackSupportColor2cr")` ƒ`ch("../HorizBackSupportColor2cg")` ƒ`ch("../HorizBackSupportColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../HorizBackSupportColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/uvlayout6` — `uvlayout::3.0`
- inputs: 0 ← `attribwrangle14`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch7` — `switch`
- inputs: 0 ← `attribwrangle14`; 1 ← `uvlayout6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/attribdelete7` — `attribdelete`
- inputs: 0 ← `switch7`
- parms: `ptdel` = id · `dtldel` = *

#### `/attribcreate13` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = HorizontalBackSupports

#### `/BackHorizontalSupportsOut` — `null`
- inputs: 0 ← `attribcreate13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../CONTROL/RadScale")` · `order` = 2 · `divs` = 60 · `arc` = "closed" · `angle` = 0 360

#### `/BaseCircleOut` — `null`
- inputs: 0 ← `circle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/reverse2` — `reverse`
- inputs: 0 ← `BaseCircleOut`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ReversedCircleOut` — `null`
- inputs: 0 ← `reverse2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform3` — `xform`
- inputs: 0 ← `ReversedCircleOut`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../CONTROL/MainHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge2` — `merge`
- inputs: 0 ← `ReversedCircleOut`; 1 ← `transform3`

#### `/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Xform_FlangeWidth` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../TorsionSupportWidth")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/null1` — `null`
- inputs: 0 ← `Xform_FlangeWidth`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../TorsionSupportHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform6` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../transform5/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../circle3/scale")*2)+(ch("../polywire1/radius")* 0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/LowerSupportBottom1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerSupportBottomOut

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperSupportBottomOut

#### `/merge18` — `merge`
- inputs: 0 ← `LowerSupportBottom1`; 1 ← `object_merge4`

#### `/carve1` — `carve`
- inputs: 0 ← `merge18`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = 0.1 · `height` = 0.04 · `cols` = 6

#### `/tube3` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = ƒ`ch("../tube2/radscale")*1.5` · `height` = 0.01 · `cols` = 24

#### `/transform15` — `xform`
- inputs: 0 ← `tube3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Washer

#### `/transform14` — `xform`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.012 · `filletshape` = "round" · `divisions` = 1

#### `/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.0017 · `filletshape` = "round" · `divisions` = 2

#### `/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Nut

#### `/merge21` — `merge`
- inputs: 0 ← `attribcreate7`; 1 ← `attribcreate6`

#### `/transform16` — `xform`
- inputs: 0 ← `merge21`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/tube4` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = ƒ`ch("../tube2/radscale")*0.5` · `height` = 0.04 · `cols` = 12

#### `/BackBoltFace` — `groupcreate`
- inputs: 0 ← `tube4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/transform17` — `xform`
- inputs: 0 ← `BackBoltFace`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/delete6` — `delete`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3347)]: `group` = BackBoltFace · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/EdgeBev5` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev5 · `grouptype` = "edges" · `offset` = ƒ`ch("../tube4/radscale")* 0.1` · `filletshape` = "round" · `divisions` = 12

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Bolt

#### `/merge22` — `merge`
- inputs: 0 ← `transform16`; 1 ← `attribcreate5`

#### `/transform9` — `xform`
- inputs: 0 ← `merge22`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 ƒ`point("../foreach_MainBolts1", 0, "RotateZ", 0)` · `s` = 1 1 1 · `scale` = 0.8

#### `/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/convert4` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/resample1` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../NumOfBolts")`

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = "@N= {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/LowerSupportTop1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerSupportTopOut

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperSupportTopOut

#### `/merge19` — `merge`
- inputs: 0 ← `LowerSupportTop1`; 1 ← `object_merge5`

#### `/carve6` — `carve`
- inputs: 0 ← `merge19`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/convert9` — `convert`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/resample2` — `resample`
- inputs: 0 ← `convert9`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../resample1/segs")`

#### `/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `resample2`
- parms: `snippet` = "@N= {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/merge12` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `attribwrangle6`

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = RotateZ · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT) * 360)` 0 0 0 · `string1` = ""

#### `/foreach_MainBolts1` — `block_begin`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `uvunwrap5`; 1 ← `foreach_MainBolts1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_MainBolts1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `copytopoints2`; 1 ← `foreach_MainBolts1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_MainBolts1 · `templatepath` = ../foreach_MainBolts1

#### `/delete7` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = @name=Bolt · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ColorBolts` — `attribwrangle`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `grouptype` = "points" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../BoltsColor")` · `Ramp_Color1pos` = ƒ`ch("../BoltsColor1pos")` · `Ramp_Color1c` = ƒ`ch("../BoltsColor1cr")` ƒ`ch("../BoltsColor1cg")` ƒ`ch("../BoltsColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../BoltsColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../BoltsColor2pos")` · `Ramp_Color2c` = ƒ`ch("../BoltsColor2cr")` ƒ`ch("../BoltsColor2cg")` ƒ`ch("../BoltsColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../BoltsColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/delete8` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = @name=Nut · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ColorNuts` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `group` = "" · `grouptype` = "points" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../NutsColor")` · `Ramp_Color1pos` = ƒ`ch("../NutsColor1pos")` · `Ramp_Color1c` = ƒ`ch("../NutsColor1cr")` ƒ`ch("../NutsColor1cg")` ƒ`ch("../NutsColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../NutsColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../NutsColor2pos")` · `Ramp_Color2c` = ƒ`ch("../NutsColor2cr")` ƒ`ch("../NutsColor2cg")` ƒ`ch("../NutsColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../NutsColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/delete9` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = @name=Washer · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ColorWashers` — `attribwrangle`
- inputs: 0 ← `delete9`
- parms: `group` = "" · `grouptype` = "points" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../WashersColor")` · `Ramp_Color1pos` = ƒ`ch("../WashersColor1pos")` · `Ramp_Color1c` = ƒ`ch("../WashersColor1cr")` ƒ`ch("../WashersColor1cg")` ƒ`ch("../WashersColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../WashersColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../WashersColor2pos")` · `Ramp_Color2c` = ƒ`ch("../WashersColor2cr")` ƒ`ch("../WashersColor2cg")` ƒ`ch("../WashersColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../WashersColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/merge23` — `merge`
- inputs: 0 ← `ColorBolts`; 1 ← `ColorNuts`; 2 ← `ColorWashers`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge23`
- parms: `ptdel` = "RotateZ id"

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Bolts

#### `/MainSupportIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainSupportOut

#### `/LowerSupportBracketIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerSupportBracketOut

#### `/HorizontalSupportAttatchIN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizontalSupportAttatchOut

#### `/UpperSupportSupportBracketIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperSupportSupportBracketOut

#### `/UpperReturnIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UpperReturnOut

#### `/merge6` — `merge`
- inputs: 0 ← `MainSupportIn1`; 1 ← `LowerSupportBracketIn`; 2 ← `HorizontalSupportAttatchIN`; 3 ← `UpperSupportSupportBracketIn`; 4 ← `UpperReturnIn`

#### `/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseCircleOut

#### `/merge32` — `merge`
- inputs: 0 ← `merge6`; 1 ← `object_merge9`

#### `/convert7` — `convert`
- inputs: 0 ← `merge32`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/MainSupportCleanUp` — `subnet`
- inputs: 0 ← `convert7`

#### `/MainVerticalSupport` — `attribcreate::2.0`
- inputs: 0 ← `MainSupportCleanUp`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/BaseShapeOut` — `null`
- inputs: 0 ← `MainVerticalSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SupportCurve_03

#### `/delete3` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/transform4` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform12` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.4 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/LastCurveOut` — `null`
- inputs: 0 ← `transform12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge5` — `merge`
- inputs: 0 ← `transform3`; 1 ← `Xform_FlangeWidth`

#### `/skin2` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/merge7` — `merge`
- inputs: 0 ← `(__dot11)`; 1 ← `transform5`

#### `/transform34` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../TorsionSupportHeight")*0.5)+(ch("../TorsionSupportHeight")*0.1)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform36` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../transform5/ty")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.96 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform37` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../TorsionSupportHeight")*0.5)-(ch("../TorsionSupportHeight")*0.1)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge33` — `merge`
- inputs: 0 ← `(__dot10)`; 1 ← `transform34`; 2 ← `transform36`; 3 ← `transform37`; 4 ← `transform5`

#### `/sort1` — `sort`
- inputs: 0 ← `merge33`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "byy" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/switch10` — `switch`
- inputs: 0 ← `merge7`; 1 ← `sort1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SupportCurve_02` — `null`
- inputs: 0 ← `switch10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/skin3` — `skin`
- inputs: 0 ← `SupportCurve_02`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/null5` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge8` — `merge`
- inputs: 0 ← `null5`; 1 ← `(__dot14)`

#### `/SupportCurve_03` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/skin4` — `skin`
- inputs: 0 ← `SupportCurve_03`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/merge9` — `merge`
- inputs: 0 ← `(__dot13)`; 1 ← `transform7`

#### `/skin5` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../CONTROL/RadScale")* 0.9` · `order` = 2 · `divs` = 60 · `arc` = "closed" · `angle` = 0 360

#### `/HorizontalSupportAttatchIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizontalSupportAttatchOut

#### `/carve4` — `carve`
- inputs: 0 ← `HorizontalSupportAttatchIn1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve5` — `carve`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/convert6` — `convert`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/delete1` — `delete`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/HorizontalSupportBaseCurveOut` — `null`
- inputs: 0 ← `circle3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HorizontalSupportBaseCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizontalSupportBaseCurveOut

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HorizontalSupportBaseCurveIn1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/HorizontalSupportAttatchOut` — `null`
- inputs: 0 ← `skin5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform1` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = -0.1 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HorizontalSupportAttatchIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizontalSupportAttatchOut

#### `/ray1` — `ray`
- inputs: 0 ← `attribwrangle5`; 1 ← `HorizontalSupportAttatchIn2`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/TorsionTubeIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TorsionTubeOut

#### `/color2` — `color`
- inputs: 0 ← `TorsionTubeIn`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 1 1

#### `/PlatformIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformOut

#### `/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `PlatformIn`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/PlatformSupportsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformSupportsOut

#### `/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `PlatformSupportsIn1`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/BillboardSignIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BillboardSignOut

#### `/uvtransform11` — `uvtransform::2.0`
- inputs: 0 ← `BillboardSignIn1`
- parms [defaults: consensus(n=301)]: `group` = @name=BillboardFront · `t` = 3 0 0 · `s` = 1 1 1

#### `/uvtransform12` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform11`
- parms [defaults: consensus(n=301)]: `group` = "@name=BillboardBack @name=HorizontalBackSupports @name=VerticalBackSupports" · `t` = 4 0 0 · `s` = 1 1 1

#### `/merge4` — `merge`
- inputs: 0 ← `uvtransform6`; 1 ← `uvtransform7`; 2 ← `uvtransform8`; 3 ← `uvtransform12`

#### `/WeldLineIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WeldLineOut

#### `/color3` — `color`
- inputs: 0 ← `WeldLineIn1`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/merge20` — `merge`
- inputs: 0 ← `merge4`; 1 ← `color3`

#### `/switch1` — `switch`
- inputs: 0 ← `merge4`; 1 ← `merge20`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddWeldLine")`

#### `/RailingIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RailingOut

#### `/merge30` — `merge`
- inputs: 0 ← `switch1`; 1 ← `RailingIn1`

#### `/switch9` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge30`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/delete13` — `delete`
- inputs: 0 ← `switch9`
- parms [defaults: consensus(n=3347)]: `group` = "@name=PlatformRailing @name=WeldLine" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvlayout9` — `uvlayout::3.0`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/uvtransform13` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout9`
- parms [defaults: consensus(n=301)]: `t` = 7 0 0 · `s` = 1 1 1

#### `/switch16` — `switch`
- inputs: 0 ← `delete13`; 1 ← `uvtransform13`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/merge41` — `merge`
- inputs: 0 ← `(__dot3)`; 1 ← `switch16`

#### `/null3` — `null`
- inputs: 0 ← `merge41`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MirrorOperation` — `subnet`
- inputs: 0 ← `null3`

#### `/switch4` — `switch`
- inputs: 0 ← `null3`; 1 ← `MirrorOperation`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddDoubleBillboard")`

#### `/XformRotY1` — `xform`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`ch("../TorsionTubeRotation")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform8` — `xform`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../TorsionTubeLength")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge1` — `merge`
- inputs: 0 ← `ray1`; 1 ← `transform8`

#### `/skin6` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/TorsionTubeNurbsOut` — `null`
- inputs: 0 ← `skin6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge10` — `merge`
- inputs: 0 ← `TorsionTubeNurbsOut`; 1 ← `(__dot1)`

#### `/BaseShapeIn4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseShapeOut

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge10`
- parms: `ptdel` = N

#### `/convert8` — `convert`
- inputs: 0 ← `attribdelete2`
- comment: Referenced from convert7
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert7/group")` · `fromtype` = ƒ`ch("../convert7/fromtype")` · `totype` = ƒ`ch("../convert7/totype")` · `surftype` = ƒ`ch("../convert7/surftype")` · `lodu` = ƒ`ch("../convert7/lodu")` · `lodv` = ƒ`ch("../convert7/lodv")` · `lodtrim` = ƒ`ch("../convert7/lodtrim")` · `divu` = ƒ`ch("../convert7/divu")` · `divv` = ƒ`ch("../convert7/divv")` · `divtrim` = ƒ`ch("../convert7/divtrim")` · `orderu` = ƒ`ch("../convert7/orderu")` · `orderv` = ƒ`ch("../convert7/orderv")` · `pastecoord` = ƒ`ch("../convert7/pastecoord")` · `pasteattrib` = ƒ`ch("../convert7/pasteattrib")` · `new` = ƒ`ch("../convert7/new")` · `interphull` = ƒ`ch("../convert7/interphull")` · `offset` = ƒ`ch("../convert7/offset")`

#### `/TorsionTubeCleanUp` — `subnet`
- inputs: 0 ← `convert8`

#### `/attribcreate11` — `attribcreate::2.0`
- inputs: 0 ← `TorsionTubeCleanUp`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = TorsionTube

#### `/TorsionTubeOut` — `null`
- inputs: 0 ← `attribcreate11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/color1` — `color`
- inputs: 0 ← `BaseShapeIn4`
- parms: `color` = ƒ`ch("../MainSupportColorr")` ƒ`ch("../MainSupportColorg")` ƒ`ch("../MainSupportColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=301)]: `t` = 5 0 0 · `s` = 1 1 1

#### `/merge11` — `merge`
- inputs: 0 ← `uvtransform4`; 1 ← `XformRotY1`

#### `/LowerSupportBottomOut` — `null`
- inputs: 0 ← `skin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LowerSupportTopOut` — `null`
- inputs: 0 ← `skin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/normal3` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/switch5` — `switch`
- inputs: 0 ← `normal3`; 1 ← `attribdelete5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/SupportBracketBoltsOut` — `null`
- inputs: 0 ← `switch5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SupportBracketBoltsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SupportBracketBoltsOut

#### `/uvtransform9` — `uvtransform::2.0`
- inputs: 0 ← `SupportBracketBoltsIn1`
- parms [defaults: consensus(n=301)]: `t` = 6 0 0 · `s` = 1 1 1

#### `/merge13` — `merge`
- inputs: 0 ← `merge11`; 1 ← `uvtransform9`

#### `/null2` — `null`
- inputs: 0 ← `ray1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/convert10` — `convert`
- inputs: 0 ← `null2`
- comment: Referenced from convert7
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert7/group")` · `fromtype` = ƒ`ch("../convert7/fromtype")` · `totype` = ƒ`ch("../convert7/totype")` · `surftype` = ƒ`ch("../convert7/surftype")` · `lodu` = ƒ`ch("../convert7/lodu")` · `lodv` = ƒ`ch("../convert7/lodv")` · `lodtrim` = ƒ`ch("../convert7/lodtrim")` · `divu` = ƒ`ch("../convert7/divu")` · `divv` = ƒ`ch("../convert7/divv")` · `divtrim` = ƒ`ch("../convert7/divtrim")` · `orderu` = ƒ`ch("../convert7/orderu")` · `orderv` = ƒ`ch("../convert7/orderv")` · `pastecoord` = ƒ`ch("../convert7/pastecoord")` · `pasteattrib` = ƒ`ch("../convert7/pasteattrib")` · `new` = ƒ`ch("../convert7/new")` · `interphull` = ƒ`ch("../convert7/interphull")` · `offset` = ƒ`ch("../convert7/offset")`

#### `/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `convert10`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/sweep4` — `sweep::2.0`
- inputs: 0 ← `orientalongcurve1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = ƒ`ch("../WeldLineRadius")` · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/attribcreate10` — `attribcreate::2.0`
- inputs: 0 ← `sweep4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WeldLine

#### `/normal6` — `normal`
- inputs: 0 ← `attribcreate10`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WeldLineOut` — `null`
- inputs: 0 ← `normal6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TorsionTubeNurbsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TorsionTubeNurbsOut

#### `/carve7` — `carve`
- inputs: 0 ← `TorsionTubeNurbsIn`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve8` — `carve`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.097 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/merge14` — `merge`
- inputs: 0 ← `LowerSupportBottomOut`; 1 ← `skin3`; 2 ← `LowerSupportTopOut`

#### `/SupportCurve_01` — `null`
- inputs: 0 ← `merge5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SupportCurve_01

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SupportCurve_02

#### `/skin7` — `skin`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/BotUpSupport` — `groupcreate`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/skin8` — `skin`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/skin9` — `skin`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/TopUpSupport` — `groupcreate`
- inputs: 0 ← `skin9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge15` — `merge`
- inputs: 0 ← `BotUpSupport`; 1 ← `skin8`; 2 ← `TopUpSupport`

#### `/transform11` — `xform`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../circle3/scale")*2)+(ch("../polywire1/radius")* 0.5) + ch("../TorsionSupportHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge16` — `merge`
- inputs: 0 ← `(__dot15)`; 1 ← `transform12`

#### `/skin10` — `skin`
- inputs: 0 ← `merge16`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/merge17` — `merge`
- inputs: 0 ← `skin10`; 1 ← `LastCurveOut`

#### `/transform13` — `xform`
- inputs: 0 ← `merge17`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../circle3/scale")*2)+(ch("../polywire1/radius")* 0.5) + ch("../TorsionSupportHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/UpperSupportSupportBracketOut` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LowerSupportBracketOut` — `null`
- inputs: 0 ← `merge14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/UpperReturnOut` — `null`
- inputs: 0 ← `transform13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MainSupportOut` — `null`
- inputs: 0 ← `skin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete4` — `delete`
- inputs: 0 ← `UpperSupportSupportBracketOut`
- parms [defaults: consensus(n=3347)]: `group` = BotUpSupport · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/UpperSupportBottomOut` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete5` — `delete`
- inputs: 0 ← `UpperSupportSupportBracketOut`
- parms [defaults: consensus(n=3347)]: `group` = TopUpSupport · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/UpperSupportTopOut` — `null`
- inputs: 0 ← `delete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `(__dot16)`; 1 ← `merge13`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BoltsOn")`

#### `/carve9` — `carve`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/primitive1` — `primitive`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=73)]: `s` = 0.9 ƒ`ch("sx")` ƒ`ch("sx")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/convert12` — `convert`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/PlatformCurveOut` — `null`
- inputs: 0 ← `carve8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/convert11` — `convert`
- inputs: 0 ← `PlatformCurveOut`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `convert11`
- parms: `snippet` = "@N = (1.0, 0.0, 0.0);" · `bindings` = 0 · `groupbindings` = 0

#### `/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `convert12`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = 0 · `idattrib` = name

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`-bbox("../PlatformCurveOut", D_XSIZE)` 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/transform18` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude2/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polybevel7` — `polybevel::3.0`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `groupdelete3`

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `foreach_begin2`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ColorWashers1` — `attribwrangle`
- inputs: 0 ← `foreach_end3`
- parms: `group` = "" · `grouptype` = "points" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.30000001192092896 0.2698500156402588 0.23970000445842743 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.30000001192092896 0.22155000269412994 0.14310000836849213 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `ColorWashers1`
- parms: `ptdel` = id · `primdel` = class

#### `/normal4` — `normal`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/transform21` — `xform`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform22` — `xform`
- inputs: 0 ← `transform21`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../PlatformSupportsOut", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `transform22`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch12` — `switch`
- inputs: 0 ← `transform22`; 1 ← `uvlayout4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `switch12`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WoodPlatform

#### `/PlatformOut` — `null`
- inputs: 0 ← `attribcreate8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PlatformCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformCurveOut

#### `/transform19` — `xform`
- inputs: 0 ← `PlatformCurveIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../line1/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/resample3` — `resample`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../PlatformSupportNumber")+1`

#### `/MetalExtrusionIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MetalExtrusionOut

#### `/transform20` — `xform`
- inputs: 0 ← `MetalExtrusionIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `resample3`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/EndPts1` — `grouprange`
- inputs: 0 ← `attribwrangle8`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/delete10` — `delete`
- inputs: 0 ← `EndPts1`
- parms [defaults: consensus(n=3347)]: `group` = EndPts1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `transform20`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../line1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `polyextrude3`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end4` — `block_end`
- inputs: 0 ← `attribwrangle9`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ColorPlatformSupports` — `attribwrangle`
- inputs: 0 ← `foreach_end4`
- parms: `group` = "" · `grouptype` = "points" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 3 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.1 0.1 0.1 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `ColorPlatformSupports`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel8` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/switch3` — `switch`
- inputs: 0 ← `EdgeBev1`; 1 ← `polybevel8`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/attribcreate9` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PlatformSupportMetal

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribcreate9`
- parms: `ptdel` = id

#### `/normal5` — `normal`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/groupdelete5` — `groupdelete`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/PlatformSupportsOut` — `null`
- inputs: 0 ← `groupdelete5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch8` — `switch`
- inputs: 0 ← `(__dot5)`; 1 ← `(__dot12)`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformOut

#### `/bound1` — `bound`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Top1` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/delete22` — `delete`
- inputs: 0 ← `Top1`
- parms [defaults: consensus(n=3347)]: `group` = Top1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/convert1` — `convert`
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/ends1` — `ends`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/carve10` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = -1 0 0 · `dist` = 0.176 · `points` = 2 · `order` = 2

#### `/sweep1` — `sweep::2.0`
- inputs: 0 ← `carve10`; 1 ← `line4`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/carve11` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/convert13` — `convert`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polybevel9` — `polybevel::3.0`
- inputs: 0 ← `convert13`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.1 · `filletshape` = "round" · `divisions` = 12 · `useoffsetedges` = "on" · `useoffsetpoints` = "on" · `usemergedpoints` = "on"

#### `/delete23` — `delete`
- inputs: 0 ← `polybevel9`
- parms [defaults: consensus(n=3347)]: `group` = "offsetpoints mergedpoints" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/carve12` — `carve`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = ƒ`(ch("../polybevel9/offset")*2)-.01` · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/copytopoints8` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `convert13`
- parms [defaults: consensus(n=335)]: `targetgroup` = "1 2" · `idattrib` = name

#### `/group1` — `groupcreate`
- inputs: 0 ← `polybevel9`; 1 ← `copytopoints8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/delete25` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `carve12`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/resample6` — `resample`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10

#### `/EndPts2` — `grouprange`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/delete24` — `delete`
- inputs: 0 ← `EndPts2`
- parms [defaults: consensus(n=3347)]: `group` = EndPts2 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/foreach_end7` — `block_end`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/attribwrangle16` — `attribwrangle`
- inputs: 0 ← `foreach_end7`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.4 · `points` = 2 · `order` = 4

#### `/copytopoints9` — `copytopoints::2.0`
- inputs: 0 ← `line5`; 1 ← `attribwrangle16`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/transform35` — `xform`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line5/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/sweep3` — `sweep::2.0`
- inputs: 0 ← `transform35`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.01 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/sweep2` — `sweep::2.0`
- inputs: 0 ← `copytopoints9`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.01 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/merge29` — `merge`
- inputs: 0 ← `sweep3`; 1 ← `sweep2`

#### `/normal1` — `normal`
- inputs: 0 ← `merge29`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/uvlayout8` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch15` — `switch`
- inputs: 0 ← `normal1`; 1 ← `uvlayout8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/attribdelete9` — `attribdelete`
- inputs: 0 ← `switch15`
- parms: `ptdel` = id · `dtldel` = *

#### `/attribcreate16` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PlatformRailing

#### `/color7` — `color`
- inputs: 0 ← `attribcreate16`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/RailingOut` — `null`
- inputs: 0 ← `color7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LadderOut

#### `/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=301)]: `t` = 8 0 0 · `s` = 1 1 1

#### `/merge39` — `merge`
- inputs: 0 ← `switch2`; 1 ← `uvtransform1`

#### `/switch14` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge39`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/OutToMaterialCleanUp` — `null` [display, render, template]
- inputs: 0 ← `switch14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ToolOut` — `null`
- inputs: 0 ← `switch8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BaseShapeIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseShapeOut

#### `/line6` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`(bbox("../BaseShapeIn1", D_ZSIZE)*0.5)+.1` 0 0.2 · `dir` = 0 1 0 · `dist` = ƒ`bbox("../BaseShapeIn1", D_YSIZE)* 0.98` · `points` = 2 · `order` = 4

#### `/mirror1` — `mirror`
- inputs: 0 ← `line6`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/attribwrangle17` — `attribwrangle`
- inputs: 0 ← `mirror1`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};   " · `bindings` = 0 · `groupbindings` = 0

#### `/carve14` — `carve`
- inputs: 0 ← `attribwrangle17`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.3 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `carve14`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/carve16` — `carve`
- inputs: 0 ← `foreach_begin4`
- comment: Referenced from carve15
- parms [defaults: consensus(n=386)]: `group` = ƒ`chs("../carve15/group")` · `arclen` = ƒ`ch("../carve15/arclen")` · `firstu` = ƒ`ch("../carve15/firstu")` · `domainu1` = ƒ`ch("../carve15/domainu1")` · `usedomainu1attrib` = ƒ`ch("../carve15/usedomainu1attrib")` · `domainu1attrib` = ƒ`chs("../carve15/domainu1attrib")` · `secondu` = ƒ`ch("../carve15/secondu")` · `domainu2` = ƒ`ch("../carve15/domainu2")` · `usedomainu2attrib` = ƒ`ch("../carve15/usedomainu2attrib")` · `domainu2attrib` = ƒ`chs("../carve15/domainu2attrib")` · `firstv` = ƒ`ch("../carve15/firstv")` · `domainv1` = ƒ`ch("../carve15/domainv1")` · `usedomainv1attrib` = ƒ`ch("../carve15/usedomainv1attrib")` · `domainv1attrib` = ƒ`chs("../carve15/domainv1attrib")` · `secondv` = ƒ`ch("../carve15/secondv")` · `domainv2` = ƒ`ch("../carve15/domainv2")` · `usedomainv2attrib` = ƒ`ch("../carve15/usedomainv2attrib")` · `domainv2attrib` = ƒ`chs("../carve15/domainv2attrib")` · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve15/divsu")` · `divsv` = ƒ`ch("../carve15/divsv")` · `allubreakpoints` = ƒ`ch("../carve15/allubreakpoints")` · `allvbreakpoints` = ƒ`ch("../carve15/allvbreakpoints")` · `keepin` = ƒ`ch("../carve15/keepin")` · `keepout` = ƒ`ch("../carve15/keepout")` · `extractop` = ƒ`ch("../carve15/extractop")` · `keepOriginal` = ƒ`ch("../carve15/keepOriginal")`

#### `/carve17` — `carve`
- inputs: 0 ← `carve16`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.2 · `secondu` = "on" · `domainu2` = 0.8 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/resample8` — `resample`
- inputs: 0 ← `carve17`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/add2` — `add`
- inputs: 0 ← `resample8`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 0 · `closedall` = "off"

#### `/attribwrangle19` — `attribwrangle`
- inputs: 0 ← `add2`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/BaseShapeIn1` — `null`
- inputs: 0 ← `BaseShapeIn`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ray3` — `ray`
- inputs: 0 ← `attribwrangle19`; 1 ← `BaseShapeIn1`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/merge37` — `merge`
- inputs: 0 ← `attribwrangle19`; 1 ← `ray3`

#### `/sort3` — `sort`
- inputs: 0 ← `merge37`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/add3` — `add`
- inputs: 0 ← `sort3`
- parms [defaults: consensus(n=450)]: `points` = 0 · `add` = "group" · `closedall` = "off"

#### `/sweep6` — `sweep::2.0`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.01 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/delete31` — `delete`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/ray2` — `ray`
- inputs: 0 ← `delete31`; 1 ← `BaseShapeIn1`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/transform38` — `xform`
- inputs: 0 ← `ray2`
- parms [defaults: consensus(n=3618)]: `t` = -0.01 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge34` — `merge`
- inputs: 0 ← `delete31`; 1 ← `transform38`

#### `/add1` — `add`
- inputs: 0 ← `merge34`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/convert15` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/reverse1` — `reverse`
- inputs: 0 ← `convert15`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge35` — `merge`
- inputs: 0 ← `foreach_begin4`; 1 ← `reverse1`

#### `/join1` — `join`
- inputs: 0 ← `merge35`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/convert16` — `convert`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polybevel10` — `polybevel::3.0`
- inputs: 0 ← `convert16`
- parms [defaults: consensus(n=385)]: `group` = 1 · `grouptype` = "points" · `offset` = 0.08 · `filletshape` = "round" · `divisions` = 6

#### `/sort2` — `sort`
- inputs: 0 ← `polybevel10`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "vtxord" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/polyframe1` — `polyframe`
- inputs: 0 ← `sort2`

#### `/sweep7` — `sweep::2.0`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.01 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/reverse3` — `reverse`
- inputs: 0 ← `sweep7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/boolean2` — `boolean::2.0`
- inputs: 0 ← `sweep6`; 1 ← `reverse3`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/merge38` — `merge`
- inputs: 0 ← `boolean2`; 1 ← `reverse3`

#### `/foreach_end8` — `block_end`
- inputs: 0 ← `merge38`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/delete33` — `delete`
- inputs: 0 ← `carve14`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/carve15` — `carve`
- inputs: 0 ← `delete33`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/resample7` — `resample`
- inputs: 0 ← `carve15`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.4 · `dosegs` = "off" · `segs` = 10

#### `/line7` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../line6/originz")*2` · `points` = 2 · `order` = 4

#### `/attribwrangle18` — `attribwrangle`
- inputs: 0 ← `resample7`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/polyframe2` — `polyframe`
- inputs: 0 ← `line7`

#### `/copytopoints10` — `copytopoints::2.0`
- inputs: 0 ← `polyframe2`; 1 ← `attribwrangle18`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/sweep5` — `sweep::2.0`
- inputs: 0 ← `copytopoints10`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 12 · `radius` = 0.01 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/reverse4` — `reverse`
- inputs: 0 ← `sweep5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/boolean1` — `boolean::2.0`
- inputs: 0 ← `reverse4`; 1 ← `foreach_end8`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/merge36` — `merge`
- inputs: 0 ← `boolean1`; 1 ← `foreach_end8`

#### `/attribdelete13` — `attribdelete`
- inputs: 0 ← `merge36`
- parms: `ptdel` = "tangentu N"

#### `/uvlayout10` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete13`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch17` — `switch`
- inputs: 0 ← `attribdelete13`; 1 ← `uvlayout10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/attribdelete10` — `attribdelete`
- inputs: 0 ← `switch17`
- parms: `ptdel` = id · `dtldel` = *

#### `/attribcreate17` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete10`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LadderMain

#### `/normal9` — `normal`
- inputs: 0 ← `attribcreate17`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/color8` — `color`
- inputs: 0 ← `normal9`
- parms: `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/LadderOut` — `null`
- inputs: 0 ← `color8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/UnrealMaterial` — `subnet`
- inputs: 0 ← `OutToMaterials`

#### `/delete16` — `delete`
- inputs: 0 ← `switch9`
- parms [defaults: consensus(n=3347)]: `group` = "@name=PlatformRailing @name=WeldLine" · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/cops` (5 nodes, context Cop)


#### `/cops/sopimport1` — `sopimport`
- parms [defaults: consensus(n=3)]: `usesoppath` = "on" · `soppath` = ../../OutToMaterials

#### `/cops/fractalnoise1` — `fractalnoise`
- parms: `signature` = f3 · `noisetype` = "torus" · `metric` = "euclidean" · `elementsizetype` = "BUTTONS_decompose_transforms"

#### `/cops/previewmaterial1` — `previewmaterial` [render]
- inputs: 0 ← `sopimport1`; 1 ← `fractalnoise1`
- parms: `geotype` = "grid" · `geores` = 100 · `sepparm` = 

#### `/cops/rasterizesetup1` — `rasterizesetup` [display]
- inputs: 0 ← `sopimport1`
- parms: `space` = "uv" · `orient` = "yup" · `fit` = "none"

#### `/cops/rasterizegeo1` — `rasterizegeo`
- inputs: 1 ← `rasterizesetup1`
- parms [defaults: consensus(n=2)]: `quicksetup` = "menu" · `attributes` = 1 · `outtype1` = "vector2" · `name1` = intrinsic:alpha

### Network `/attribvop1` (9 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.283 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 0.283 · `rough` = 0.5

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `vectofloat1` (out 2); 1 ← `aanoise1`

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat1` (out 1); 2 ← `add1`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/PrincipleMaterial` (4 nodes, context Sop)


#### `/PrincipleMaterial/mats` — `matnet`

#### `/PrincipleMaterial/materials` — `material` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=Bolts @name=MainSupport @name=SignMetal @name=Structure @name=LadderMain" · `shop_materialpath1` = ../mats/Metal_Galvanized · `group2` = @name=WoodPlatform · `shop_materialpath2` = ../mats/Wood_01

#### `/PrincipleMaterial/output0` — `output`
- inputs: 0 ← `materials`
- parms: `outputidx` = 0

#### `/PrincipleMaterial/cops` — `copnet`
- parms [defaults: consensus(n=4)]: `usecoppath` = "off" · `coppath` = "" · `singleoutput` = "on" · `output` = 0 · `plane` = "xy" · `docompile` = "off" · `outputapexgraph` = "off" · `setres` = "on" · `res` = 4096 4096 · `resmenu` = "none" · `setpixelscale` = "off" · `pixelscale` = 2 · `setborder` = "off" · `border` = "wrap" · `setprecision` = "off" · `precision` = "b32" · `setvistile` = "off" · `vistile` = 3

### Network `/PrincipleMaterial/mats` (6 nodes, context Vop)


#### `/PrincipleMaterial/mats/StairtopWalls` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

#### `/PrincipleMaterial/mats/Metal_Galvanized` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

#### `/PrincipleMaterial/mats/Concrete_01` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp2c` = 1 1 1
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/PrincipleMaterial/mats/Metal_Shiny_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ior` = 3 · `rough` = 0.2 · `metallic` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/Wood_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1` = 3
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `ramp1`, `GrainNoiseFreq`, `GrainNoiseOffset`, `amp`, `rough`, `maxoctave`

#### `/PrincipleMaterial/mats/Concrete_02` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp2c` = 1 1 1
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

### Network `/PrincipleMaterial/mats/StairtopWalls` (32 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/PrincipleMaterial/mats/StairtopWalls/uv` — `uvcoords::2.0`

#### `/PrincipleMaterial/mats/StairtopWalls/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipleMaterial/mats/StairtopWalls/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/PrincipleMaterial/mats/StairtopWalls/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/PrincipleMaterial/mats/StairtopWalls/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/StairtopWalls/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/StairtopWalls/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/PrincipleMaterial/mats/StairtopWalls/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/PrincipleMaterial/mats/StairtopWalls/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/PrincipleMaterial/mats/StairtopWalls/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.2 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/StairtopWalls/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/PrincipleMaterial/mats/StairtopWalls/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.3 · `destmax` = 0.6

#### `/PrincipleMaterial/mats/StairtopWalls/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/PrincipleMaterial/mats/StairtopWalls/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/PrincipleMaterial/mats/StairtopWalls/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/PrincipleMaterial/mats/StairtopWalls/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/PrincipleMaterial/mats/StairtopWalls/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/PrincipleMaterial/mats/StairtopWalls/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 7 ← `fit2`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_texture` = $AB_TEX/Concrete_Plain_Basecolor.tga · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Concrete_Plain_Roughness.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Concrete_Plain_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/StairtopWalls/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/StairtopWalls/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.4 · `destmax` = 0.65

#### `/PrincipleMaterial/mats/StairtopWalls/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/StairtopWalls/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/PrincipleMaterial/mats/StairtopWalls/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/PrincipleMaterial/mats/StairtopWalls/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/PrincipleMaterial/mats/StairtopWalls/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/PrincipleMaterial/mats/StairtopWalls/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/PrincipleMaterial/mats/StairtopWalls/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/PrincipleMaterial/mats/StairtopWalls/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/StairtopWalls/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/PrincipleMaterial/mats/StairtopWalls/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/StairtopWalls/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/PrincipleMaterial/mats/StairtopWalls/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

### Network `/PrincipleMaterial/mats/Metal_Galvanized` (35 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/PrincipleMaterial/mats/Metal_Galvanized/uv` — `uvcoords::2.0`

#### `/PrincipleMaterial/mats/Metal_Galvanized/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipleMaterial/mats/Metal_Galvanized/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/PrincipleMaterial/mats/Metal_Galvanized/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/PrincipleMaterial/mats/Metal_Galvanized/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Metal_Galvanized/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/Metal_Galvanized/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/PrincipleMaterial/mats/Metal_Galvanized/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/PrincipleMaterial/mats/Metal_Galvanized/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/PrincipleMaterial/mats/Metal_Galvanized/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.2 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/Metal_Galvanized/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/PrincipleMaterial/mats/Metal_Galvanized/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/PrincipleMaterial/mats/Metal_Galvanized/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/PrincipleMaterial/mats/Metal_Galvanized/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/PrincipleMaterial/mats/Metal_Galvanized/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/PrincipleMaterial/mats/Metal_Galvanized/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/PrincipleMaterial/mats/Metal_Galvanized/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `metallic` = 1 · `basecolor_useTexture` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/Metal_Galvanized/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.3 · `destmax` = 0.6

#### `/PrincipleMaterial/mats/Metal_Galvanized/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Metal_Galvanized/colormix2` — `colormix`
- inputs: 2 ← `aanoise4`
- parms [defaults: consensus(n=42)]: `primary` = 0.23199999332427979 0.1269039809703827 0.021807994693517685 · `secondary` = 0.1379999965429306 0.07721099257469177 0.016422001644968987

#### `/PrincipleMaterial/mats/Metal_Galvanized/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Metal_Galvanized/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.4 · `destmax` = 0.65

#### `/PrincipleMaterial/mats/Metal_Galvanized/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix2`; 7 ← `fit5`; 219 ← `aanoise4`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/Metal_Galvanized/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/PrincipleMaterial/mats/Metal_Galvanized/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/PrincipleMaterial/mats/Metal_Galvanized/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/PrincipleMaterial/mats/Metal_Galvanized/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/PrincipleMaterial/mats/Metal_Galvanized/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/PrincipleMaterial/mats/Metal_Galvanized/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/PrincipleMaterial/mats/Metal_Galvanized/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Metal_Galvanized/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/PrincipleMaterial/mats/Metal_Galvanized/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Metal_Galvanized/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/PrincipleMaterial/mats/Metal_Galvanized/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/PrincipleMaterial/mats/Metal_Galvanized/worleynoise1` — `worleynoise`
- inputs: 0 ← `global1` (out 3)
- parms: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 100 100 100 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

### Network `/PrincipleMaterial/mats/Concrete_01` (31 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/PrincipleMaterial/mats/Concrete_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/PrincipleMaterial/mats/Concrete_01/ramp1` — `rampparm` [display, render]
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/PrincipleMaterial/mats/Concrete_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipleMaterial/mats/Concrete_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.3 0.3 0.3 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Concrete_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/Concrete_01/luminance1` — `luminance`
- inputs: 0 ← `fit5`

#### `/PrincipleMaterial/mats/Concrete_01/colormix2` — `colormix`
- inputs: 2 ← `luminance1`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/PrincipleMaterial/mats/Concrete_01/multiply3` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `colormix2`

#### `/PrincipleMaterial/mats/Concrete_01/veins1` — `veins`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=5)]: `pos` = 0 0 0 · `vproj` = 0 · `voffset` = 0 0 0 · `vdir` = 1 0 0 · `vspacing` = 2 · `vatten` = 2 · `vfreq` = 0.2 · `nfreq` = 1 1 1 · `namp` = 2 · `evensoft` = "on"

#### `/PrincipleMaterial/mats/Concrete_01/colormix1` — `colormix`
- inputs: 2 ← `veins1`
- parms [defaults: consensus(n=42)]: `primary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `secondary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344

#### `/PrincipleMaterial/mats/Concrete_01/multiply1` — `multiply`
- inputs: 0 ← `multiply3`; 1 ← `colormix1`

#### `/PrincipleMaterial/mats/Concrete_01/luminance3` — `luminance`
- inputs: 0 ← `multiply1`

#### `/PrincipleMaterial/mats/Concrete_01/fit1` — `fit`
- inputs: 0 ← `luminance3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.35 · `destmax` = 0.65

#### `/PrincipleMaterial/mats/Concrete_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 10 10 10 · `amp` = 10 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Concrete_01/multiply2` — `multiply`
- inputs: 0 ← `global1` (out 8); 1 ← `aanoise4`

#### `/PrincipleMaterial/mats/Concrete_01/normalize1` — `normalize`
- inputs: 0 ← `multiply2`

#### `/PrincipleMaterial/mats/Concrete_01/tangentnormals1` — `tangentnormals`
- inputs: 0 ← `global1` (out 3); 1 ← `normalize1`
- parms: `Compiler` = 0

#### `/PrincipleMaterial/mats/Concrete_01/fit6` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/Concrete_01/colormix3` — `colormix`
- inputs: 0 ← `global1` (out 8); 1 ← `tangentnormals1`; 2 ← `fit6`
- parms [defaults: consensus(n=42)]: `primary` = 1 0.7 1 · `secondary` = 0.3 0.3 1

#### `/PrincipleMaterial/mats/Concrete_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `multiply1`; 7 ← `fit1`; 219 ← `colormix3`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.35 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/Concrete_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/PrincipleMaterial/mats/Concrete_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Concrete_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/PrincipleMaterial/mats/Concrete_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Concrete_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/PrincipleMaterial/mats/Concrete_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/PrincipleMaterial/mats/Concrete_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/PrincipleMaterial/mats/Concrete_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/PrincipleMaterial/mats/Concrete_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/PrincipleMaterial/mats/Concrete_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/PrincipleMaterial/mats/Concrete_01/uvcoords2` — `uvcoords::2.0`

### Network `/PrincipleMaterial/mats/Wood_01` (32 nodes, context Vop)


#### `/PrincipleMaterial/mats/Wood_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipleMaterial/mats/Wood_01/worleynoise1` — `worleynoise`
- inputs: 0 ← `global1` (out 3)
- parms: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 6 1 6 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `metric` = wnoise

#### `/PrincipleMaterial/mats/Wood_01/pow3` — `pow`
- inputs: 0 ← `worleynoise1`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/PrincipleMaterial/mats/Wood_01/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = GrainNoiseFreq · `parmlabel` = "Grain Noise Frequency" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 3 0.1 1 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipleMaterial/mats/Wood_01/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = GrainNoiseOffset · `parmlabel` = "Grain Noise Offset" · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipleMaterial/mats/Wood_01/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipleMaterial/mats/Wood_01/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.45 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipleMaterial/mats/Wood_01/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipleMaterial/mats/Wood_01/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `global1` (out 3); 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 0 · `freq` = 3 0.1 1 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0.45 · `flow` = 1 · `flowrate` = 1 · `advect` = 1

#### `/PrincipleMaterial/mats/Wood_01/multiply4` — `multiply`
- inputs: 0 ← `global1` (out 3); 1 ← `aaflownoise1`

#### `/PrincipleMaterial/mats/Wood_01/voronoise1` — `voronoise`
- inputs: 0 ← `multiply4`
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 10 10 10 · `freq_p` = 10 10 10 · `freq_n` = 1 1 1 · `freq_c` = 4 10 10 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/PrincipleMaterial/mats/Wood_01/pow2` — `pow` [display, render]
- inputs: 0 ← `voronoise1`
- parms [defaults: consensus(n=46)]: `exp` = 2

#### `/PrincipleMaterial/mats/Wood_01/voronoise2` — `voronoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 1 1 1 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/PrincipleMaterial/mats/Wood_01/multiply5` — `multiply`
- inputs: 0 ← `pow2`; 1 ← `voronoise2`

#### `/PrincipleMaterial/mats/Wood_01/min1` — `min`
- inputs: 0 ← `pow3`; 1 ← `multiply5`

#### `/PrincipleMaterial/mats/Wood_01/pow4` — `pow`
- inputs: 0 ← `min1`
- parms [defaults: consensus(n=46)]: `exp` = 0.8

#### `/PrincipleMaterial/mats/Wood_01/ramp2` — `rampparm`
- inputs: 0 ← `pow4`
- parms [defaults: consensus(n=86)]: `parmname` = ramp1 · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/PrincipleMaterial/mats/Wood_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1100 100 100 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Wood_01/tangentnormal1` — `tangentnormal`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=5)]: `tstyle` = uv · `onspace` = 0 · `flipX` = "off" · `flipY` = "off" · `heightScale` = 1

#### `/PrincipleMaterial/mats/Wood_01/principledshader2` — `principledshader::2.0`
- inputs: 1 ← `ramp2`; 146 ← `multiply5`; 219 ← `tangentnormal1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `coat` = 1 · `coatrough` = 0.2 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipleMaterial/mats/Wood_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/PrincipleMaterial/mats/Wood_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Wood_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader2` (out 2)

#### `/PrincipleMaterial/mats/Wood_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Wood_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/PrincipleMaterial/mats/Wood_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/PrincipleMaterial/mats/Wood_01/tangentnormals1` — `tangentnormals`
- inputs: 0 ← `global1` (out 3); 1 ← `tangentnormal1`
- parms: `Compiler` = 0

#### `/PrincipleMaterial/mats/Wood_01/pow1` — `pow`
- inputs: 0 ← `voronoise2`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/PrincipleMaterial/mats/Wood_01/curlnoise1` — `curlnoise`
- inputs: 1 ← `global1` (out 3)
- parms: `signature` = default · `type` = pnoise · `pos` = 0 0 0 · `pos_vp` = 0 0 0 0 · `freq` = 10 10 10 · `freq_vp` = 1 1 1 1 · `offset` = 0 0 0 · `offset_vp` = 0 0 0 0 · `amp` = 1 · `rough` = 0.938 · `atten` = 1 · `turb` = 3 · `h` = 0.0001 · `radius` = 1 · `dist` = 1 · `normal` = 0 0 0 · `sdf` = "" · `bounce` = "off"

#### `/PrincipleMaterial/mats/Wood_01/aanoise2` — `aanoise`
- inputs: 0 ← `curlnoise1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq_ff` = 100 · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0

#### `/PrincipleMaterial/mats/Wood_01/voronoise3` — `voronoise`
- inputs: 0 ← `curlnoise1`
- parms [defaults: consensus(n=10)]: `signature` = v · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 1 1 1 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/PrincipleMaterial/mats/Wood_01/vectofloat1` — `vectofloat`
- inputs: 0 ← `curlnoise1`

### Network `/PrincipleMaterial/mats/Concrete_02` (41 nodes, context Vop)


#### `/PrincipleMaterial/mats/Concrete_02/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/PrincipleMaterial/mats/Concrete_02/ramp1` — `rampparm` [display, render]
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/PrincipleMaterial/mats/Concrete_02/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipleMaterial/mats/Concrete_02/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 4 4 4 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Concrete_02/pworleynoise1` — `pworleynoise`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=4)]: `signature` = v · `four` = 1 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 10 10 10 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `periodx` = 0 · `periody` = 0 · `periodz` = 10 · `periodw` = 0 · `metric` = wnoise

#### `/PrincipleMaterial/mats/Concrete_02/colormix5` — `colormix`
- inputs: 2 ← `pworleynoise1`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/PrincipleMaterial/mats/Concrete_02/aanoise5` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 2 2 2 · `amp` = 1.5 · `rough` = 0.8

#### `/PrincipleMaterial/mats/Concrete_02/pow3` — `pow`
- inputs: 0 ← `aanoise5`
- parms [defaults: consensus(n=46)]: `exp` = 1.4

#### `/PrincipleMaterial/mats/Concrete_02/splatter1` — `splatter`
- inputs: 0 ← `global1` (out 3); 3 ← `pow3`
- parms [defaults: consensus(n=2)]: `mainfreq` = 8 · `secfreq` = 1 · `thresh` = 0.5 · `niter` = 1 · `filter` = gauss

#### `/PrincipleMaterial/mats/Concrete_02/colormix4` — `colormix`
- inputs: 1 ← `colormix5`; 2 ← `splatter1`
- parms [defaults: consensus(n=42)]: `primary` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `secondary` = 0.3 0.3 1

#### `/PrincipleMaterial/mats/Concrete_02/pow2` — `pow`
- inputs: 0 ← `pworleynoise1`
- parms [defaults: consensus(n=46)]: `exp` = 2

#### `/PrincipleMaterial/mats/Concrete_02/colormix1` — `colormix`
- inputs: 2 ← `pow2`
- parms [defaults: consensus(n=42)]: `primary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `secondary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344

#### `/PrincipleMaterial/mats/Concrete_02/multiply1` — `multiply`
- inputs: 0 ← `colormix4`; 1 ← `colormix1`

#### `/PrincipleMaterial/mats/Concrete_02/fit1` — `fit`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1 · `destmin_v` = 0.3 0.3 0.3 · `destmax_v` = 0.6 0.5 0.6

#### `/PrincipleMaterial/mats/Concrete_02/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 8)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 5 0.1 5 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Concrete_02/luminance3` — `luminance`
- inputs: 0 ← `aanoise3`

#### `/PrincipleMaterial/mats/Concrete_02/colormix6` — `colormix`
- inputs: 0 ← `fit1`; 2 ← `luminance3`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224

#### `/PrincipleMaterial/mats/Concrete_02/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix6`; 219 ← `aanoise3`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.45 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on" · `dispInput_enable` = "on"

#### `/PrincipleMaterial/mats/Concrete_02/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/PrincipleMaterial/mats/Concrete_02/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Concrete_02/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/PrincipleMaterial/mats/Concrete_02/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipleMaterial/mats/Concrete_02/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/PrincipleMaterial/mats/Concrete_02/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/PrincipleMaterial/mats/Concrete_02/aanoise2` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/PrincipleMaterial/mats/Concrete_02/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/PrincipleMaterial/mats/Concrete_02/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 0.6

#### `/PrincipleMaterial/mats/Concrete_02/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/PrincipleMaterial/mats/Concrete_02/fit5` — `fit`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/PrincipleMaterial/mats/Concrete_02/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Concrete_02/luminance1` — `luminance`
- inputs: 0 ← `fit5`

#### `/PrincipleMaterial/mats/Concrete_02/colormix2` — `colormix`
- inputs: 2 ← `luminance1`
- parms [defaults: consensus(n=42)]: `primary` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/PrincipleMaterial/mats/Concrete_02/multiply3` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `colormix2`

#### `/PrincipleMaterial/mats/Concrete_02/veins1` — `veins`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=5)]: `pos` = 0 0 0 · `vproj` = 0 · `voffset` = 0 0 0 · `vdir` = 1 0 0 · `vspacing` = 2 · `vatten` = 2 · `vfreq` = 0.2 · `nfreq` = 1 1 1 · `namp` = 2 · `evensoft` = "on"

#### `/PrincipleMaterial/mats/Concrete_02/uvcoords2` — `uvcoords::2.0`

#### `/PrincipleMaterial/mats/Concrete_02/subtract1` — `subtract`
- inputs: 0 ← `pow2`

#### `/PrincipleMaterial/mats/Concrete_02/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/PrincipleMaterial/mats/Concrete_02/floattovec1` — `floattovec`
- inputs: 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/PrincipleMaterial/mats/Concrete_02/curvature1` — `curvature`
- inputs: 0 ← `global1` (out 3); 1 ← `global1` (out 8)
- parms: `mode` = 1 · `space` = 0 · `smooth` = "on" · `tolerance` = 1e-5 · `convexscale` = 1 · `convexbias` = 0.5 · `concavescale` = 1 · `concavebias` = 0.72 · `biasmap` = 0.916

#### `/PrincipleMaterial/mats/Concrete_02/aanoise6` — `aanoise`
- parms [defaults: consensus(n=111)]: `signature` = ff · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipleMaterial/mats/Concrete_02/multiply4` — `multiply`

### Network `/PrincipleMaterial/cops` (1 nodes, context Cop)


#### `/PrincipleMaterial/cops/previewmaterial1` — `previewmaterial` [display, render]
- parms: `geotype` = "grid" · `sepparm` = 

### Network `/MetalExtrusionProfiles` (7 nodes, context Sop)


#### `/MetalExtrusionProfiles/add1` — `add` [display, render]
- parms [defaults: consensus(n=450)]: `points` = 12 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 0 ƒ`ch("../CONTROL/ExtrusionThickness")0000000000000001` · `pt2` = ƒ`(ch("../CONTROL/BaseWidth")* 0.5) - ch("../add1/pt1z")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("../CONTROL/BaseHeight")-ch("../add1/pt1z")` · `pt4` = 0 0 ƒ`ch("pt3z")` · `pt5` = 0 0 ƒ`ch("../CONTROL/BaseHeight")` · `pt6` = ƒ`ch("../CONTROL/BaseWidth")` 0 ƒ`ch("../CONTROL/BaseHeight")` · `pt7` = ƒ`ch("../CONTROL/BaseWidth")` 0 ƒ`ch("../CONTROL/BaseHeight") - ch("../add1/pt1z")` · `pt8` = ƒ`(ch("../CONTROL/BaseWidth")* 0.5) + ch("../add1/pt1z")` 0 ƒ`ch("pt7z")` · `pt9` = ƒ`ch("pt8x")` 0 ƒ`ch("../add1/pt1z")` · `pt10` = ƒ`ch("../CONTROL/BaseWidth")` 0 ƒ`ch("../add1/pt1z")` · `pt11` = ƒ`ch("../CONTROL/BaseWidth")` 0 0

#### `/MetalExtrusionProfiles/IBeamCurveOut` — `null`
- inputs: 0 ← `add1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MetalExtrusionProfiles/switch1` — `switch`
- inputs: 0 ← `IBeamCurveOut`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../PlatformMetalSyle")`

#### `/MetalExtrusionProfiles/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MetalExtrusionProfiles/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MetalExtrusionProfiles/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

#### `/MetalExtrusionProfiles/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `BaseWidth` = ƒ`ch("../../MetalExtrusionWidth")` · `BaseHeight` = ƒ`ch("../../MetalExtrusionHeight")` · `ExtrusionThickness` = ƒ`ch("../../ExtrusionThickness")`
- spare parms: `copyinput`, `cacheinput`, `BaseWidth`, `BaseHeight`, `ExtrusionThickness`

### Network `/MainSupportCleanUp` (24 nodes, context Sop)

- dots: __dot1 ← uvunwrap1 0 1

#### `/MainSupportCleanUp/clean1` — `clean`
- inputs: 0 ← `(0)`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `make_manifold` = "on"

#### `/MainSupportCleanUp/Tops` — `groupcreate`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/MainSupportCleanUp/Bottoms` — `groupcreate`
- inputs: 0 ← `Tops`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/MainSupportCleanUp/delete1` — `delete`
- inputs: 0 ← `Bottoms`
- parms [defaults: consensus(n=3347)]: `group` = "Bottoms Tops" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MainSupportCleanUp/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/MainSupportCleanUp/Seam1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 90

#### `/MainSupportCleanUp/split1` — `split`
- inputs: 0 ← `Seam1`
- parms: `group` = Seam1

#### `/MainSupportCleanUp/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `split1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/MainSupportCleanUp/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `split1` (out 1)
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/MainSupportCleanUp/merge1` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvflatten2`

#### `/MainSupportCleanUp/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `(__dot1)`

#### `/MainSupportCleanUp/clean2` — `clean`
- inputs: 0 ← `merge2`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `make_manifold` = "on"

#### `/MainSupportCleanUp/EdgeBev3` — `groupcreate`
- inputs: 0 ← `clean2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/MainSupportCleanUp/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = ƒ`ch("../../SupportBevelsOffset")` · `filletshape` = "round" · `divisions` = ƒ`ch("../../SupportBevelsDiv")`

#### `/MainSupportCleanUp/switchBeveling_MasterControl` — `switch`
- inputs: 0 ← `EdgeBev3`; 1 ← `polybevel3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../SupportBevelsOn")`

#### `/MainSupportCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `switchBeveling_MasterControl`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/MainSupportCleanUp/divide1` — `divide`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/MainSupportCleanUp/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/MainSupportCleanUp/attribdelete7` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `dtldel` = *

#### `/MainSupportCleanUp/switch_UV_LayoutOn` — `switch`
- inputs: 0 ← `divide1`; 1 ← `attribdelete7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/MainSupportCleanUp/normal1` — `normal` [display, render]
- inputs: 0 ← `switch_UV_LayoutOn`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/MainSupportCleanUp/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/MainSupportCleanUp/delete2` — `delete`
- inputs: 0 ← `Bottoms`
- parms [defaults: consensus(n=3347)]: `group` = "Bottoms Tops" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MainSupportCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

### Network `/MirrorOperation` (14 nodes, context Sop)


#### `/MirrorOperation/mirror1` — `mirror`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/MirrorOperation/transform23` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 ƒ`-ch("../transform24/ry")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/MirrorOperation/transform24` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 26 0 · `s` = 1 1 1 · `scale` = 1

#### `/MirrorOperation/knife1` — `knife`
- inputs: 0 ← `transform23`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/MirrorOperation/knife2` — `knife`
- inputs: 0 ← `transform24`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/MirrorOperation/delete13` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = " @name=BillboardFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MirrorOperation/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=301)]: `group` = SignFront · `t` = ƒ`-$XMIN` ƒ`-$YMIN` 0 · `s` = 1 1 1 · `p` = ƒ`$XMIN` 0 0

#### `/MirrorOperation/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=301)]: `group` = @name=BillboardFront · `t` = 0 0 0 · `s` = -1 1 1 · `p` = ƒ`$CEX` 0 0

#### `/MirrorOperation/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/MirrorOperation/delete14` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = @name=BillboardFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MirrorOperation/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/MirrorOperation/merge24` — `merge` [display, render]
- inputs: 0 ← `knife2`; 1 ← `uvtransform5`; 2 ← `uvtransform6`

#### `/MirrorOperation/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge24`
- parms: `dtldel` = *

#### `/MirrorOperation/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/TorsionTubeCleanUp` (20 nodes, context Sop)

- dots: __dot1 ← Front 0 1

#### `/TorsionTubeCleanUp/normal7` — `normal`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/TorsionTubeCleanUp/Front` — `groupcreate`
- inputs: 0 ← `normal7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/TorsionTubeCleanUp/delete1` — `delete`
- inputs: 0 ← `Front`
- parms [defaults: consensus(n=3347)]: `group` = Front · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/TorsionTubeCleanUp/Top` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 90

#### `/TorsionTubeCleanUp/delete3` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TorsionTubeCleanUp/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TorsionTubeCleanUp/delete4` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/TorsionTubeCleanUp/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TorsionTubeCleanUp/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = Front · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TorsionTubeCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/TorsionTubeCleanUp/merge1` — `merge`
- inputs: 0 ← `uvflatten2`; 1 ← `uvflatten1`; 2 ← `uvunwrap1`

#### `/TorsionTubeCleanUp/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TorsionTubeCleanUp/EdgeBev4` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/TorsionTubeCleanUp/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = ƒ`ch("../../MainSupportCleanUp/polybevel3/offset")` · `filletshape` = ƒ`ch("../../MainSupportCleanUp/polybevel3/filletshape")` · `divisions` = ƒ`ch("../../MainSupportCleanUp/polybevel3/divisions")`

#### `/TorsionTubeCleanUp/switchBeveling3` — `switch`
- inputs: 0 ← `EdgeBev4`; 1 ← `polybevel4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MainSupportCleanUp/switchBeveling_MasterControl/input")`

#### `/TorsionTubeCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `switchBeveling3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/TorsionTubeCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/TorsionTubeCleanUp/switch1` — `switch`
- inputs: 0 ← `switchBeveling3`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/TorsionTubeCleanUp/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/TorsionTubeCleanUp/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/UnrealMaterial` (7 nodes, context Sop)


#### `/UnrealMaterial/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = @name=Bolts · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/BillboarTool/SignBolts.SignBolts'

#### `/UnrealMaterial/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=MainSupport · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/BillboarTool/MainSupport.MainSupport'

#### `/UnrealMaterial/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignFront · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/BillboarTool/BillboardSignFront.BillboardSignFront'

#### `/UnrealMaterial/unreal_material3` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material2`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignMetal · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/BillboarTool/SignMetal.SignMetal'

#### `/UnrealMaterial/unreal_material4` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material3`
- parms [defaults: consensus(n=1005)]: `group` = @name=Structure · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/BillboarTool/Structure.Structure'

#### `/UnrealMaterial/unreal_material5` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `unreal_material4`
- parms [defaults: consensus(n=1005)]: `group` = @name=WoodPlatform · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/BillboarTool/WoodPlatform.WoodPlatform'

#### `/UnrealMaterial/output0` — `output`
- inputs: 0 ← `unreal_material5`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle11` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle12` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/attribwrangle15` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle14` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ColorBolts` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ColorNuts` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ColorWashers` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/attribwrangle7` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ColorWashers1` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/attribwrangle9` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ColorPlatformSupports` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
