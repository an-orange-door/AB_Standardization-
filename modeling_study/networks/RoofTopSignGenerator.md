# RoofTopSignGenerator 4.8 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.RoofTopSignGenerator.4.8.hda`
- extracted: `C:/abtmp/mx/RoofTopSignGenerator_4.8/AB_8_8Sop_1RoofTopSignGenerator_8_84.8`
- operator: `AB::RoofTopSignGenerator::4.8` label "AB Rooftop Signs"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `Contents.gz`, `CreateScript`, `InternalFileOptions`, `IconSVG`, `ViewerStateName.orig`, `ExtraFileOptions`, `HDA_SignMaker.svg`
- node count (incl. root, excl. locked nested HDA contents): 596
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `AddUVLayout` "UV Layout" toggle · default `0`
- `AddUVLayoutSepBBFront` "UV Layout Front Sign" toggle · default `0`
- `AddLightmapUVs` "Add Lightmaps" toggle · default `0`
- `DCCEngine` "Engine" ordinal · default `0` · hidewhen `{ AddLightmapUVs != 1 }` · menu: 0 `0` Unreal Engine, 1 `1` Unity, 2 `2` USD
- `VisUVs` "UV Quickshade" toggle · default `0`
- `DelMatPaths` "Delete Material Paths" toggle · default `0`
- `ColorMaterialID` "Material ID Color" toggle · default `0`
- `quadrangulate` "Quadrangulate" toggle · default `1` · range `0 1`
- `AddSignShape` "Add Sign Shape" toggle · default `1` · range `0 1`
- `add_text` "Add Text" toggle · default `0` · range `0 1` · hidewhen `{ AddSignShape != 0 }`
- `MainSignOptions` "Main Sign Options" label · default `Main Sign Options`
- `sign_length` "Sign Length" float · default `15` · range `1! 100`
- `sign_post_height` "Sign Post Height" float · default `12` · range `1! 100`
- `main_sign_options` "Main Sign Options" label · default `` · range `0 1`
- `number_of_posts` "Number Of Posts" integer · default `3` · range `2! 10`
- `PostType` "Post Type" ordinal · default `0` · menu: 0 `0` I Beam, 1 `1` C Channel, 2 `2` T Bar, 3 `3` Angle, 4 `4` Square Tube
- `PostSizeWidth` "Post Size Width" float · default `0.4` · range `0.0001 1`
- `PostSizeHeight` "Post Size Height" float · default `0.6` · range `0.0001 1`
- `PostSizeThick` "Post Size Thickness" float · default `0.04` · range `0.0001! 0.5`
- `HorizontalSupportOptions` "HorizontalSupportOptions" label · default `Horizontal Support Options`
- `use_h_supports` "Use H Supports" toggle · default `1` · range `0 1`
- `HorizSupportsType` "Horiz Supports Type" ordinal · default `1` · menu: 0 `0` I Beam, 1 `1` C Channel, 2 `2` T Bar, 3 `3` Angle, 4 `4` Square Tube
- `HorizSupportsWidth` "Horiz Supports Width" float · default `0.2` · range `0.0001 1`
- `HorizSupportsHeight` "Horiz Supports Height" float · default `0.3` · range `0.0001 1`
- `HorizSupportsThick` "Horiz Support Thickness" float · default `0.04` · range `0.0001! 0.5`
- `number_of_supports` "Number Of Supports" integer · default `6` · range `0 10` · disablewhen `{ use_h_supports == 0 }` · hidewhen `{ use_h_supports == 0 }`
- `vertical_spread` "Spread" float · default `1` · range `0 10` · disablewhen `{ use_h_supports == 0 }` · hidewhen `{ use_h_supports == 0 }`
- `overhang_amount` "Overhang Amount" float · default `1` · range `0 10` · disablewhen `{ use_h_supports == 0 }` · hidewhen `{ use_h_supports == 0 }`
- `horiz_supp_trans_tweak` "Transform" vector size 3 · default `0 0 0` · range `0 10` · disablewhen `{ use_h_supports == 0 }` · hidewhen `{ use_h_supports == 0 }`
- `AngledSupportOptions2` "AngledSupportOptions" label · default `Angled Support Options`
- `add_primary_angle_supports` "Add Primary Angle Supports" toggle · default `1` · range `0 1`
- `prim_angle_rot` "Angle Rotation" float · default `45` · range `10 70`
- `start_height` "Start Height" float · default `0.75` · range `0! 1!` · disablewhen `{ add_primary_angle_supports == 0 }` · hidewhen `{ add_primary_angle_supports == 0 }`
- `add_2nd_angle_supports` "Add Secondary Angle Supports" toggle · default `1` · range `0 1` · disablewhen `{ add_primary_angle_supports == 0 }` · hidewhen `{ add_primary_angle_supports == 0 }`
- `second_angle_trans` "Translate" float · default `4` · range `0! 4`
- `poly_options3` "Separator" separator · default `` · range `0 1`
- `labelparm` "Footing Options" label · default `` · range `0 1`
- `add_foot` "Add Footings" toggle · default `1` · range `0 1`
- `foot_height` "Footing Height" float · default `0.2` · range `0.001! 10` · disablewhen `{ add_foot == 0 }` · hidewhen `{ add_foot == 0 }`
- `add_secondary_supports` "Add Secondary Supports" toggle · default `1` · range `0 1`
- `poly_options2` "Separator" separator · default `` · range `0 1`
- `add_support_bolts` "Add Support Bolts" toggle · default `1` · range `0 1`
- `bolt_adj` "Bolt Adj." float · default `0` · range `0 1`
- `poly_options` "Separator" separator · default `` · range `0 1`
- `SignShapeOptions` "Sign Shape Options" label · default `Sign Shape Options`
- `Control_SideExtend` "Control Extend Sides" float · default `1` · range `0 4`
- `CircleScaleY` "Scale Circle" float · default `1` · range `0 10`
- `AddCasingLighting` "Add Casing Lighting" toggle · default `1`
- `CasingLightStyle` "Light Style" ordinal · default `0` · hidewhen `{ AddCasingLighting != 1 }` · menu: 0 `0` Neon, 1 `1` Lightbulbs
- `SignFrontColor` "Sign" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `SignCasing` "Sign Casing" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `SignNeon` "Sign Neon" color size 3 · default `1 0 0` · range `0 1`
- **[group] Text Options** (`sign_options7_1`)
  - **[group] Top Line** (`folder11`)
    - `TopSignFont` "Font" file · default `Arial` · scripted menureplace: `opmenu -l -a RoofSign/font_creation/font1 file`
    - `TopSignText` "Top Text" string · default `The `
    - `TopSignTextLOD` "Font Res" float · default `1` · range `0.001! 5`
    - `TopSignFontSize` "Font Size" float · default `0.75` · range `0! 100`
    - `sepparm2` "Separator" separator · default `` · range `0 1`
    - `top_add_div` "Divide Polygons" toggle · default `1` · range `0 1`
    - `top_font_extrude_depthscale` "Depth Scale" float · default `0.2` · range `0.0001 1`
    - `top_font_trans` "Transform" vector size 3 · default `-4 -0.5 0` · range `-1 1`
  - **[group] Middle Line** (`folder11_1`)
    - `MiddleSignFont` "Font" file · default `Arial` · scripted menureplace: `opmenu -l -a RoofSign/font_creation/font1 file`
    - `MiddleSignText` "Text" string · default `Barclay`
    - `MiddleSignFontRes` "Font Res" float · default `1` · range `0.001! 5`
    - `MiddleSignFontSize` "Font Size" float · default `1.5` · range `0! 100`
    - `sepparm4` "Separator" separator · default `` · range `0 1`
    - `mid_add_div` "Divide Polygons" toggle · default `1` · range `0 1`
    - `mid_font_extrude_depthscale` "Depth Scale" float · default `0.2` · range `0 1`
    - `mid_font_trans` "Transform" vector size 3 · default `0 0 0` · range `-1 1`
  - **[group] Bottom Line** (`folder11_2`)
    - `BottomSignFont` "Font" file · default `Arial` · scripted menureplace: `opmenu -l -a RoofSign/font_creation/font2 file`
    - `BottomSignText` "Text" string · default `Hotel`
    - `BottomSignFontRes` "Font Res" float · default `1` · range `0.001! 5`
    - `BottomSignFontSize` "Font Size" float · default `1.25` · range `0! 100`
    - `sepparm8` "Separator" separator · default `` · range `0 1`
    - `bot_add_div` "Divide Polygons" toggle · default `1` · range `0 1`
    - `bot_font_extrude_depthscale` "Depth Scale" float · default `0.2` · range `0 1`
    - `bot_font_trans` "Transform" vector size 3 · default `2 0.25 0` · range `-1 1`
- **[group] RoofTopSigns** (`sign_options7_1_1`)
  - **[group] Sign Options** (`sign_options7`)
    - `second_angle_translater` "Translate Scalar" float · default `0.5` · range `0 2` · invisible `yes`

## Node type census

`xform` 63, `delete` 51, `null` 43, `merge` 39, `groupcreate` 37, `polyextrude::2.0` 32, `switch` 21, `attribcreate::2.0` 21, `add` 19, `groupdelete` 17, `color` 17, `output` 16, `subnet` 16, `principledshader::2.0` 16, `polybevel::3.0` 13, `normal` 13, `uvunwrap` 12, `attribwrangle` 12, `convert` 10, `object_merge` 8, `reverse` 7, `fuse::2.0` 7, `grid` 5, `divide` 5, `carve` 5, `polyfill` 5, `fuse` 5, `uvlayout::3.0` 5, `copytopoints::2.0` 4, `uvtransform::2.0` 4, `uvtransform` 4, `AB::MetalExtrusionMaker::2.0` 4, `knife` 3, `circle` 3, `ends` 3, `resample` 3, `skin` 3, `uvproject` 3, `font` 3, `block_begin` 3, `attribdelete` 3, `polywire` 2, `sphere` 2, `line` 2, `group` 2, `block_end` 2, `grouprename` 1, `bound` 1, `boolean::2.0` 1, `texture` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `rampparm` 1, `uvcoords::2.0` 1, `attribpromote` 1, `cop2net` 1, `file` 1, `matnet` 1, `surfacecolor::3.0` 1, `sweep::2.0` 1, `uvflatten::3.0` 1, `copyxform` 1, `uvlayout` 1, `polybevel::2.0` 1, `AB::HardwareMaker::2.0` 1, `material` 1, `matchsize` 1

## Nested HDA types used

- `AB::MetalExtrusionMaker::2.0` ×4
- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (25 nodes, context Sop)

- dots: __dot1 ← xform1 0 1; __dot2 ← RoofSign 0 1; __dot3 ← (__dot2) 0 1
- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`

#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `metal_ext_thickness` = 0.18
- spare parms: `copyinput`, `cacheinput`, `metal_ext_thickness`, `chamfer_size`

#### `/material1` — `material`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/RoofSign` — `subnet` [display, render]

#### `/delete2` — `delete`
- inputs: 0 ← `RoofSign`
- parms [defaults: consensus(n=3347)]: `group` = "@name=LightbulbEnd @name=LightbulbEmit @name=SignNeon" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFonts` — `subnet`

#### `/delete1` — `delete`
- inputs: 0 ← `RoofSign`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoofSignHorizonatlSupports · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/matchsize1` — `matchsize`
- inputs: 0 ← `CreateFonts`; 1 ← `delete1`
- parms: `sepparm` =  · `goal_x` = "same" · `justify_y` = "max" · `goal_y` = "same" · `goal_z` = "same" · `doscale` = "on" · `uniformscale` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `matchsize1`

#### `/switch_ADD_TEXT` — `switch`
- inputs: 0 ← `(__dot3)`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_text")`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `switch_ADD_TEXT`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = id

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/xform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMAX` · `updateaffectednmls` = "off"

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=1005)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=RoofSignHorizonatlSupports @name=RoofSignVerticalPosts @name=SignFrame" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoofSignFooter · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Concretes/Concrete_01.Concrete_01'

#### `/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = "@name=SignNeon @name=SignBack @name=SignFront @name=LightbulbEmit" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_VertexColors.Emit_VertexColors'

#### `/switch1` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/RoofSignOut` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `RoofSignOut`
- parms: `outputidx` = 0

#### `/CurveTypes` — `subnet`

#### `/Parts` — `subnet`

#### `/SignShapes` — `subnet`

#### `/ImageProcessing` — `cop2net`
- parms [defaults: consensus(n=3)]: `usecoppath` = "off" · `coppath` = "" · `frame` = ƒ`$F` · `planemask` = * · `method` = "mesh" · `plane` = "xy" · `sampling` = "center" · `t` = 0 0 0 · `scale` = 1 · `visualize` = "on" · `visrange` = 0 1

#### `/mats` — `matnet`

### Network `/RoofSign` (17 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`

#### `/RoofSign/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../VerticalSupportsOut

#### `/RoofSign/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizontalSupportsOut

#### `/RoofSign/merge4` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge1`

#### `/RoofSign/switch9` — `switch`
- inputs: 0 ← `object_merge2`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../use_h_supports")`

#### `/RoofSign/divide_turn_into_quads` — `divide`
- inputs: 0 ← `switch9`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off" · `dualattribstoswap` = ""

#### `/RoofSign/switch8` — `switch`
- inputs: 0 ← `switch9`; 1 ← `divide_turn_into_quads`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../quadrangulate")`

#### `/RoofSign/CreateHorizontalSupports` — `subnet`

#### `/RoofSign/CreateVerticalPosts` — `subnet` [display, render]

#### `/RoofSign/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignShapesOut

#### `/RoofSign/merge1` — `merge`
- inputs: 0 ← `switch8`; 1 ← `object_merge4`

#### `/RoofSign/switch1` — `switch`
- inputs: 0 ← `switch8`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddSignShape")`

#### `/RoofSign/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoofSign/VerticalSupportsOut` — `null`
- inputs: 0 ← `CreateVerticalPosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/HorizontalSupportsOut` — `null`
- inputs: 0 ← `CreateHorizontalSupports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

#### `/RoofSign/InjestSignShapes` — `subnet`

#### `/RoofSign/SignShapesOut` — `null`
- inputs: 0 ← `InjestSignShapes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/RoofSign/CreateHorizontalSupports` (31 nodes, context Sop)


#### `/RoofSign/CreateHorizontalSupports/vertical_line` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../../sign_post_height")-.5` · `points` = 2 · `order` = 4

#### `/RoofSign/CreateHorizontalSupports/resample1` — `resample`
- inputs: 0 ← `vertical_line`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.100000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../../number_of_supports")+1` · `useattribs` = "off" · `allequal` = "off"

#### `/RoofSign/CreateHorizontalSupports/xform20` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 ƒ`ch("../../../vertical_spread")` 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/RoofSign/CreateHorizontalSupports/delete_first_and_last_point` — `delete`
- inputs: 0 ← `xform20`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `filter` = ƒ`` · `pattern` = "0, `npoints("../resample1")-1`" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateHorizontalSupports/horizontal_line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../sign_length") + ch("../../../PostSizeWidth") + ch("../../../overhang_amount")` · `points` = 2 · `order` = 2

#### `/RoofSign/CreateHorizontalSupports/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = ƒ`ch("../../../../RoofTopSigns2/HorizSupportsType")` · `width` = ƒ`ch("../../../HorizSupportsWidth")` · `height` = ƒ`ch("../../../HorizSupportsHeight")` · `thick` = ƒ`ch("../../../HorizSupportsThick")`

#### `/RoofSign/CreateHorizontalSupports/transform1` — `xform`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoofSign/CreateHorizontalSupports/sweep1` — `sweep::2.0`
- inputs: 0 ← `horizontal_line1`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/RoofSign/CreateHorizontalSupports/convert6` — `convert`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0 · `lodv` = 0 · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/RoofSign/CreateHorizontalSupports/Seam1` — `groupcreate`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/RoofSign/CreateHorizontalSupports/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `Seam1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/RoofSign/CreateHorizontalSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoofSign/CreateHorizontalSupports/xform_vert_post_zmax1` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMAX` · `updateaffectednmls` = "off"

#### `/RoofSign/CreateHorizontalSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete_first_and_last_point`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/RoofSign/CreateHorizontalSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `xform_vert_post_zmax1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/RoofSign/CreateHorizontalSupports/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/RoofSign/CreateHorizontalSupports/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/RoofSign/CreateHorizontalSupports/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/RoofSign/CreateHorizontalSupports/HorizontalsSupports` — `group`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/RoofSign/CreateHorizontalSupports/fuse1` — `fuse`
- inputs: 0 ← `HorizontalsSupports`

#### `/RoofSign/CreateHorizontalSupports/xform11` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `updateaffectednmls` = "off"

#### `/RoofSign/CreateHorizontalSupports/xform14` — `xform`
- inputs: 0 ← `xform11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 0 · `updateaffectednmls` = "off"

#### `/RoofSign/CreateHorizontalSupports/xform_final_tweak` — `xform`
- inputs: 0 ← `xform14`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../horiz_supp_trans_tweakx")` ƒ`ch("../../../horiz_supp_trans_tweaky")` ƒ`ch("../../../horiz_supp_trans_tweakz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/RoofSign/CreateHorizontalSupports/normal1` — `normal`
- inputs: 0 ← `xform_final_tweak`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

#### `/RoofSign/CreateHorizontalSupports/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/RoofSign/CreateHorizontalSupports/uvtransform1` — `uvtransform`
- inputs: 0 ← `uvlayout2`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 1 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/RoofSign/CreateHorizontalSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvtransform1`
- parms: `ptdel` = id · `dtldel` = *

#### `/RoofSign/CreateHorizontalSupports/RoofSignHorizonatlSupports` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/RoofSign/CreateHorizontalSupports/color1` — `color`
- inputs: 0 ← `RoofSignHorizonatlSupports`
- parms: `class` = 3 · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/RoofSign/CreateHorizontalSupports/HorizontalSupportsOut` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateHorizontalSupports/output0` — `output` [display, render]
- inputs: 0 ← `HorizontalSupportsOut`
- parms: `outputidx` = 0

### Network `/RoofSign/CreateVerticalPosts` (14 nodes, context Sop)


#### `/RoofSign/CreateVerticalPosts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../VerticalPostOut

#### `/RoofSign/CreateVerticalPosts/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SignFootersOut

#### `/RoofSign/CreateVerticalPosts/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge3`

#### `/RoofSign/CreateVerticalPosts/switchAddFooters` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_foot")`

#### `/RoofSign/CreateVerticalPosts/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `switchAddFooters`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/RoofSign/CreateVerticalPosts/copy1` — `copyxform`
- inputs: 0 ← `uvlayout3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../number_of_posts")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`ch("../../../sign_length")/ch("ncy")` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/RoofSign/CreateVerticalPosts/transform8` — `xform`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoofSign/CreateVerticalPosts/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform8`
- parms: `dtldel` = *

#### `/RoofSign/CreateVerticalPosts/VerticalPostsOut` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateFooters` — `subnet`

#### `/RoofSign/CreateVerticalPosts/SignFootersOut` — `null`
- inputs: 0 ← `CreateFooters`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts` — `subnet`

#### `/RoofSign/CreateVerticalPosts/VerticalPostOut` — `null`
- inputs: 0 ← `CreateVerticalPosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/output0` — `output` [display, render]
- inputs: 0 ← `VerticalPostsOut`
- parms: `outputidx` = 0

### Network `/RoofSign/CreateVerticalPosts/CreateFooters` (31 nodes, context Sop)


#### `/RoofSign/CreateVerticalPosts/CreateFooters/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../grid2/sizey")` ƒ`ch("../grid2/sizey")` · `t` = ƒ`centroid("../ANGLED_FOOTER_OUT", D_X)` 0 ƒ`centroid("../ANGLED_FOOTER_OUT", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/RoofSign/CreateVerticalPosts/CreateFooters/transform9` — `xform`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../transform3/scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../../CreateVerticalPosts/MAIN_V_POST", D_ZSIZE)` ƒ`bbox("../../CreateVerticalPosts/MAIN_V_POST", D_ZSIZE)` · `t` = ƒ`centroid("../../CreateVerticalPosts/MAIN_V_POST", D_X)` 0 ƒ`centroid("../../CreateVerticalPosts/MAIN_V_POST", D_Z)+ch("../../CreateVerticalPosts/transform1/tz")` · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/RoofSign/CreateVerticalPosts/CreateFooters/transform3` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.86 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/merge5` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform3`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../../../../foot_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/reverse1` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RoofSign/CreateVerticalPosts/CreateFooters/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/RoofSign/CreateVerticalPosts/CreateFooters/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/switchAddBevels` — `switch`
- inputs: 0 ← `uvunwrap5`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/RoofSign/CreateVerticalPosts/CreateFooters/normal1` — `normal`
- inputs: 0 ← `switchAddBevels`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/SignFooter` — `group`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/RoofSign/CreateVerticalPosts/CreateFooters/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `SignFooter`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofSignFooter

#### `/RoofSign/CreateVerticalPosts/CreateFooters/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/HardwareMaker1` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.5 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/RoofSign/CreateVerticalPosts/CreateFooters/group1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/RoofSign/CreateVerticalPosts/CreateFooters/delete4` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/RoofSign/CreateVerticalPosts/CreateFooters/transform1` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/normal2` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker1`; 1 ← `normal2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/RoofSign/CreateVerticalPosts/CreateFooters/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/RoofSign/CreateVerticalPosts/CreateFooters/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `foreach_end1`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/RoofSign/CreateVerticalPosts/CreateFooters/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateVerticalPosts/VerticalPostsOutToFooter

#### `/RoofSign/CreateVerticalPosts/CreateFooters/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = MainAngle · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/fuse1` — `fuse`
- inputs: 0 ← `delete1`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/RoofSign/CreateVerticalPosts/CreateFooters/delete2` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/delete3` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateVerticalPosts/CreateFooters/ANGLED_FOOTER_OUT` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/RoofSign/CreateVerticalPosts/CreateVerticalPosts` (48 nodes, context Sop)

- dots: __dot1 ← MAIN_V_POST 0 1; __dot2 ← MAIN_V_POST 0 1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = ƒ`ch("../../../../../RoofTopSigns2/PostType")` · `axis` = "1" · `width` = ƒ`ch("../../../../PostSizeWidth")` · `height` = ƒ`ch("../../../../PostSizeHeight")` · `thick` = ƒ`ch("../../../../PostSizeThick")`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/BASE_SHAPE_OUT` — `null`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `BASE_SHAPE_OUT`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../sign_post_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/xform_vert_post_zmax` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMAX` · `updateaffectednmls` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MetalExtrusionMaker2` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `axis` = "1" · `width` = ƒ`ch("../MetalExtrusionMaker1/width")*0.98` · `height` = ƒ`ch("../MetalExtrusionMaker1/height")*0.5` · `thick` = ƒ`ch("../MetalExtrusionMaker1/thick")*0.98`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/BASE_SHAPE_OUT1` — `null`
- inputs: 0 ← `MetalExtrusionMaker2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/xform31` — `xform`
- inputs: 0 ← `BASE_SHAPE_OUT1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`(ch("../polyextrude1/dist")-.5)*ch("../../../../start_height")` ƒ`-bbox("../MAIN_V_POST", D_ZSIZE)` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 0.95 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `xform31`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../sign_post_height")*10` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MainAngle` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `MainAngle`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/LargeAngle` — `groupcreate`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MAIN_ANGLE` — `null`
- inputs: 0 ← `LargeAngle`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MetalExtrusionMaker3` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `axis` = "1" · `width` = ƒ`ch("../MetalExtrusionMaker2/width")*0.98` · `height` = ƒ`ch("../MetalExtrusionMaker2/height")*0.9` · `thick` = ƒ`ch("../MetalExtrusionMaker2/thick")*0.98`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/BASE_SHAPE_OUT2` — `null`
- inputs: 0 ← `MetalExtrusionMaker3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `BASE_SHAPE_OUT2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../sign_post_height")*1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.95 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$ZMIN` · `updateaffectednmls` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MAIN_ANGLE", D_YMIN)` ƒ`ch("../../../../second_angle_trans")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/SmallAngle` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/SECOND_ANGLE` — `null`
- inputs: 0 ← `SmallAngle`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/merge3` — `merge`
- inputs: 0 ← `MAIN_ANGLE`; 1 ← `SECOND_ANGLE`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/switch2` — `switch`
- inputs: 0 ← `MAIN_ANGLE`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../add_2nd_angle_supports")`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/transform4` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = ƒ`ch("../../../../prim_angle_rot")` 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`centroid("../MAIN_ANGLE", D_Y)` 0

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/knife1` — `knife`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `xform_vert_post_zmax`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/EdgeBev2` — `groupcreate`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MAIN_V_POST` — `null`
- inputs: 0 ← `polybevel2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/delete1` — `delete`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=3347)]: `group` = LargeAngle · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyfill1` — `polyfill`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/delete2` — `delete`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=3347)]: `group` = SmallAngle · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyfill2` — `polyfill`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/merge1` — `merge`
- inputs: 0 ← `polyfill1`; 1 ← `polyfill2`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/EdgeBev1` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/merge4` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `polybevel1`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../add_primary_angle_supports")`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../MAIN_V_POST", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/normal2` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/uvlayout1` — `uvlayout`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3)]: `group` = "" · `packing` = "oneframe" · `scale` = 1 · `padding` = 10 · `paddingboundary` = "off" · `correctareas` = "on" · `axisalignislands` = "on" · `optimizewastedspace` = "on"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/switch3` — `switch`
- inputs: 0 ← `normal2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../AddUVLayout")`

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/VerticalPostsOutToFooter` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/groupdelete1` — `groupdelete`
- inputs: 0 ← `VerticalPostsOutToFooter`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofSignVerticalPosts

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/color1` — `color` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/VerticalPostsOut` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/output0` — `output`
- inputs: 0 ← `VerticalPostsOut`
- parms: `outputidx` = 0

### Network `/RoofSign/InjestSignShapes` (4 nodes, context Sop)


#### `/RoofSign/InjestSignShapes/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SignShapes/OUT

#### `/RoofSign/InjestSignShapes/transform2` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`centroid("../../HorizontalSupportsOut", D_Y)+1` ƒ`-$ZMAX-.4` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2

#### `/RoofSign/InjestSignShapes/normal1` — `normal`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/RoofSign/InjestSignShapes/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateFonts` (63 nodes, context Sop)

- network boxes: `TOP_TEXT_LINE`, `TOP_TEXT_LINE1`, `TOP_TEXT_LINE2`, `netbox10`, `netbox8`

#### `/CreateFonts/FontMiddleLine` — `font`
- parms: `type` = "poly" · `file` = ƒ`chs("../../MiddleSignFont")` · `text` = ƒ`chs("../../MiddleSignText")` · `t` = 0 0 0 · `r` = 0 0 0 · `fontsize` = ƒ`ch("../../MiddleSignFontSize")` · `lod` = ƒ`ch("../../MiddleSignFontRes")` · `autokern` = "on" · `hole` = "on" · `addattrib` = "off"

#### `/CreateFonts/middle_font_xform_center` — `xform`
- inputs: 0 ← `FontMiddleLine`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateFonts/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `middle_font_xform_center`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../mid_font_extrude_depthscale")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MiddleTextFront · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = MiddleTextBack · `outputsidegrp` = "on" · `sidegrp` = MiddleTextSide

#### `/CreateFonts/delete3` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = "MiddleTextBack MiddleTextFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFonts/uvproject4` — `uvproject`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv · `group` = "" · `grouptype` = "vertices" · `projtype` = "texture" · `torrad` = 0.2 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.01

#### `/CreateFonts/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvproject4`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX + 0.5` ƒ`-$CEY + 0.5` 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0

#### `/CreateFonts/delete7` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = "MiddleTextBack MiddleTextFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFonts/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFonts/merge15` — `merge`
- inputs: 0 ← `uvtransform4`; 1 ← `uvunwrap2`

#### `/CreateFonts/divide2` — `divide`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off" · `dualattribstoswap` = ""

#### `/CreateFonts/switch2` — `switch`
- inputs: 0 ← `merge15`; 1 ← `divide2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../mid_add_div")`

#### `/CreateFonts/fuse4` — `fuse`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=215)]: `gridspacing` = 0.100000001 0.100000001 0.100000001 · `accurate` = "off"

#### `/CreateFonts/normal2` — `normal`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateFonts/xform_get_set_to_z_min2` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `updateaffectednmls` = "off"

#### `/CreateFonts/xform2` — `xform`
- inputs: 0 ← `xform_get_set_to_z_min2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../sign_post_height")/2` 0.25 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CreateFonts/middle_line_transform` — `xform`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../mid_font_transx")` ƒ`ch("../../mid_font_transy")` ƒ`ch("../../mid_font_transz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateFonts/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `middle_line_transform`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateFonts/uvtransform2` — `uvtransform`
- inputs: 0 ← `uvlayout5`
- extra files (locked/stashed data?): uvtransform2.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 1 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/CreateFonts/MIDDLE_LINE_OUT` — `null`
- inputs: 0 ← `uvtransform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFonts/FontTopLine` — `font`
- parms: `type` = "poly" · `file` = ƒ`chs("../../TopSignFont")` · `text` = ƒ`chs("../../TopSignText")` · `t` = 0 0 0 · `r` = 0 0 0 · `fontsize` = ƒ`ch("../../TopSignFontSize")` · `lod` = ƒ`ch("../../TopSignTextLOD")` · `autokern` = "on" · `hole` = "on" · `addattrib` = "off"

#### `/CreateFonts/top_font_xform_center` — `xform`
- inputs: 0 ← `FontTopLine`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateFonts/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `top_font_xform_center`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../top_font_extrude_depthscale")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = TopTextFront · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = TopTextBack · `outputsidegrp` = "on" · `sidegrp` = TopTextSide

#### `/CreateFonts/delete1` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "TopTextBack TopTextFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFonts/uvproject5` — `uvproject`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv · `group` = "" · `grouptype` = "vertices" · `projtype` = "texture" · `torrad` = 0.2 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.01

#### `/CreateFonts/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvproject5`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX + 0.5` ƒ`-$CEY + 0.5` 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0

#### `/CreateFonts/delete2` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = TopTextSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFonts/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFonts/merge11` — `merge`
- inputs: 0 ← `uvtransform5`; 1 ← `uvunwrap1`

#### `/CreateFonts/divide1` — `divide`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off" · `dualattribstoswap` = ""

#### `/CreateFonts/switch1` — `switch`
- inputs: 0 ← `merge11`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../top_add_div")`

#### `/CreateFonts/fuse1` — `fuse`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=215)]: `gridspacing` = 0.100000001 0.100000001 0.100000001 · `accurate` = "off"

#### `/CreateFonts/normal1` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateFonts/xform_get_set_to_z_min1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$ZMIN` · `updateaffectednmls` = "off"

#### `/CreateFonts/xform1` — `xform`
- inputs: 0 ← `xform_get_set_to_z_min1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../sign_post_height")-.5` 0.25 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFonts/top_line_transform` — `xform`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../top_font_transx")` ƒ`ch("../../top_font_transy")` ƒ`ch("../../top_font_transz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `updateaffectednmls` = "off"

#### `/CreateFonts/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `top_line_transform`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateFonts/uvtransform1` — `uvtransform`
- inputs: 0 ← `uvlayout4`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/CreateFonts/TOP_LINE_OUT` — `null`
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFonts/switch6` — `switch`
- inputs: 0 ← `MIDDLE_LINE_OUT`; 1 ← `TOP_LINE_OUT`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateFonts/merge12` — `merge` [template]
- inputs: 0 ← `switch6`; 1 ← `MIDDLE_LINE_OUT`

#### `/CreateFonts/FontBottomLine` — `font`
- parms: `type` = "poly" · `file` = ƒ`chs("../../BottomSignFont")` · `text` = ƒ`chs("../../BottomSignText")` · `t` = 0 0 0 · `r` = 0 0 0 · `fontsize` = ƒ`ch("../../BottomSignFontSize")` · `lod` = ƒ`ch("../../BottomSignFontRes")` · `autokern` = "on" · `hole` = "on" · `addattrib` = "off"

#### `/CreateFonts/bottom_font_xform_center1` — `xform`
- inputs: 0 ← `FontBottomLine`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateFonts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `bottom_font_xform_center1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../bot_font_extrude_depthscale")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = BottomTextFront · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = BottomTextBack · `outputsidegrp` = "on" · `sidegrp` = BottomTextSide

#### `/CreateFonts/delete5` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "BottomTextBack BottomTextFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFonts/uvproject3` — `uvproject`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv · `group` = "" · `grouptype` = "vertices" · `projtype` = "texture" · `torrad` = 0.200000003 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.00999999978

#### `/CreateFonts/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `uvproject3`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX + 0.5` ƒ`-$CEY + 0.5` 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0

#### `/CreateFonts/delete6` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = BottomTextSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFonts/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFonts/merge16` — `merge`
- inputs: 0 ← `uvtransform6`; 1 ← `uvunwrap3`

#### `/CreateFonts/divide3` — `divide`
- inputs: 0 ← `merge16`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off" · `dualattribstoswap` = ""

#### `/CreateFonts/switch3` — `switch`
- inputs: 0 ← `merge16`; 1 ← `divide3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../bot_add_div")`

#### `/CreateFonts/fuse5` — `fuse`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=215)]: `gridspacing` = 0.100000001 0.100000001 0.100000001 · `accurate` = "off"

#### `/CreateFonts/normal3` — `normal`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateFonts/xform_get_set_to_z_min3` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `updateaffectednmls` = "off"

#### `/CreateFonts/xform3` — `xform`
- inputs: 0 ← `xform_get_set_to_z_min3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../sign_post_height")*.15` 0.25 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CreateFonts/top_line_transform2` — `xform`
- inputs: 0 ← `xform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../bot_font_transx")` ƒ`ch("../../bot_font_transy")` ƒ`ch("../../bot_font_transz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateFonts/uvlayout6` — `uvlayout::3.0`
- inputs: 0 ← `top_line_transform2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateFonts/uvtransform3` — `uvtransform`
- inputs: 0 ← `uvlayout6`
- extra files (locked/stashed data?): uvtransform3.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 2 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/CreateFonts/BOTTOM_LINE_OUT` — `null` [display, render]
- inputs: 0 ← `uvtransform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFonts/switch7` — `switch`
- inputs: 0 ← `merge12`; 1 ← `BOTTOM_LINE_OUT`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateFonts/merge14` — `merge`
- inputs: 0 ← `merge12`; 1 ← `switch7`

#### `/CreateFonts/SignTestOut` — `null`
- inputs: 0 ← `merge14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFonts/output0` — `output`
- inputs: 0 ← `SignTestOut`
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
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 0.3 0.4 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/Parts/LightSign_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 12

#### `/Parts/LightSign_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.005 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/Parts/LightSign_001/polyext_InsetTop` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Parts/LightSign_001/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polyext_InsetTop`
- parms [defaults: consensus(n=385)]: `group` = extrudeBackSeam · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 1

#### `/Parts/LightSign_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LightTop · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = LightTop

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
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.026 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/LightSign_001/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN+ 0.01` ƒ`-ch("../polyext_InsetTop/inset")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/reverse2` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/LightSign_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.004 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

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
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.03999999910593033 0 0 · `dir` = 1 0 0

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

### Network `/SignShapes` (13 nodes, context Sop)


#### `/SignShapes/Shape_001` — `subnet`

#### `/SignShapes/ShapeOut_001` — `null`
- inputs: 0 ← `Shape_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/CreateArrows` — `subnet`

#### `/SignShapes/ArrowOut` — `null`
- inputs: 0 ← `CreateArrows`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/switch1` — `switch`
- inputs: 0 ← `ShapeOut_001`; 1 ← `ArrowOut`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/SignShapes/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1

#### `/SignShapes/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../sign_length")`

#### `/SignShapes/OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/SignShapes/Circular_01` — `subnet`

#### `/SignShapes/InsetTopBottom` — `subnet` [display, render, template]

#### `/SignShapes/ShapeOut_002` — `null`
- inputs: 0 ← `Circular_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/ShapeOut_003` — `null`
- inputs: 0 ← `InsetTopBottom`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/Shape_001` (127 nodes, context Sop)

- dots: __dot1 ← polyextrude3 0 1
- network boxes: `__netbox1`

#### `/SignShapes/Shape_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`(ch("../circle2/scale")*2.1)++ch("../Control/SideExtend")` ƒ`ch("../circle2/scale")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SignShapes/Shape_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/Shape_001/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `rad` = 1 ƒ`ch("../../../CircleScaleY")` · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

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

#### `/SignShapes/Shape_001/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.001 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/SignShapes/Shape_001/bound1` — `bound`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=101)]: `minsize` = 0 0 1 · `minpad` = -0.1 1 -0.1 · `maxpad` = -0.1 1 -0.1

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
- inputs: 0 ← `transform3`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `BevPts1`
- parms [defaults: consensus(n=385)]: `group` = BevPts1 · `grouptype` = "points" · `offset` = 0.4126 · `filletshape` = "round" · `divisions` = 12

#### `/SignShapes/Shape_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Shape_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/SignShapes/Shape_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.034 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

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
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 300

#### `/SignShapes/Shape_001/polywire1` — `polywire`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "off" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/SignShapes/Shape_001/transform4` — `xform`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polywire1/radius")*2.0` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Shape_001/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignNeon

#### `/SignShapes/Shape_001/color4` — `color`
- inputs: 0 ← `attribcreate4`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignNeonr")` ƒ`ch("../../../SignNeong")` ƒ`ch("../../../SignNeonb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LightBulbOut_01

#### `/SignShapes/Shape_001/resample1` — `resample`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.25 · `dosegs` = "off" · `segs` = 10

#### `/SignShapes/Shape_001/convert7` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/SignShapes/Shape_001/uvtexture1` — `texture`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/SignShapes/Shape_001/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `uvtexture1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=301)]: `t` = -0.5 0 0 · `s` = 1 1 1

#### `/SignShapes/Shape_001/attribvop1` — `attribvop`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0.5 1 · `ramp1interp` = "linear" · `ramp2pos` = 0.5 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 0 0.5 1 · `ramp3interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `st`

#### `/SignShapes/Shape_001/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `attribvop1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/SignShapes/Shape_001/color5` — `color`
- inputs: 0 ← `copytopoints2`
- parms: `group` = @name=LightbulbEnd · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/attribpromote1` — `attribpromote`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/SignShapes/Shape_001/switch1` — `switch`
- inputs: 0 ← `color4`; 1 ← `attribpromote1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../CasingLightStyle")`

#### `/SignShapes/Shape_001/merge5` — `merge`
- inputs: 0 ← `polyextrude5`; 1 ← `switch1`

#### `/SignShapes/Shape_001/switch3` — `switch`
- inputs: 0 ← `polyextrude5`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddCasingLighting")`

#### `/SignShapes/Shape_001/transform1` — `xform`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/delete4` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/Shape_001/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFront

#### `/SignShapes/Shape_001/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignFrontColorr")` ƒ`ch("../../../SignFrontColorg")` ƒ`ch("../../../SignFrontColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/SignFrontOut` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignBack

#### `/SignShapes/Shape_001/color2` — `color`
- inputs: 0 ← `attribcreate2`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/SignShapes/Shape_001/SignBackOut` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/delete1` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/delete15` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = Neon · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/Shape_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 3 · `convexity` = 3

#### `/SignShapes/Shape_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Shape_001/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFrame

#### `/SignShapes/Shape_001/color3` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = ƒ`ch("../../../SignCasingr")` ƒ`ch("../../../SignCasingg")` ƒ`ch("../../../SignCasingb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Shape_001/CasingOut` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/delete14` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignNeon · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/delete16` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=LightbulbEmit @name=LightbulbEnd" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/Shape_001/switch2` — `switch`
- inputs: 0 ← `delete14`; 1 ← `delete16`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/SignShapes/Shape_001/EmitsOut` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Shape_001/merge1` — `merge`
- inputs: 0 ← `SignFrontOut`; 1 ← `SignBackOut`; 2 ← `CasingOut`; 3 ← `EmitsOut`

#### `/SignShapes/Shape_001/AttachPointRight` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMIN)` 0 0

#### `/SignShapes/Shape_001/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `AttachPointRight`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/PointRight` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/AttachPointRight1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`bbox("../CasingOut", D_XMAX)` 0 0

#### `/SignShapes/Shape_001/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `AttachPointRight1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/PointLeft` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/AttachPointTop` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../CasingOut", D_YMAX)` 0

#### `/SignShapes/Shape_001/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `AttachPointTop`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/PointTop` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/AttachPointBottom` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`bbox("../CasingOut", D_YMIN)` 0

#### `/SignShapes/Shape_001/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `AttachPointBottom`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/SignShapes/Shape_001/PointBottom` — `groupcreate`
- inputs: 0 ← `attribwrangle4`; 1 ← `AttachPointBottom`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SignShapes/Shape_001/merge2` — `merge`
- inputs: 0 ← `PointRight`; 1 ← `PointLeft`; 2 ← `PointTop`; 3 ← `PointBottom`

#### `/SignShapes/Shape_001/merge3` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge2`

#### `/SignShapes/Shape_001/output0` — `output` [display, render]
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

#### `/SignShapes/Shape_001/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `SideExtend` = ƒ`ch("../../../Control_SideExtend")`
- spare parms: `copyinput`, `cacheinput`, `SideExtend`

#### `/SignShapes/Shape_001/sphere2` — `sphere`
- parms: `type` = "nurbs" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/SignShapes/Shape_001/carve1` — `carve`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/Shape_001/carve3` — `carve`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = ƒ`ch("../carve1/domainv1")` · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/Shape_001/transform5` — `xform`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.66 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/merge4` — `merge`
- inputs: 0 ← `carve3`; 1 ← `transform5`; 2 ← `transform6`

#### `/SignShapes/Shape_001/skin1` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/SignShapes/Shape_001/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/SignShapes/Shape_001/convert1` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 1 · `orderu` = 4

#### `/SignShapes/Shape_001/convert3` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 3 · `orderu` = 4

#### `/SignShapes/Shape_001/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/merge7` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform7`

#### `/SignShapes/Shape_001/skin2` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/SignShapes/Shape_001/reverse2` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/SignShapes/Shape_001/convert4` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SignShapes/Shape_001/merge6` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert3`; 2 ← `convert4`

#### `/SignShapes/Shape_001/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/Shape_001/merge8` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`; 2 ← `transform9`

#### `/SignShapes/Shape_001/skin3` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/SignShapes/Shape_001/reverse3` — `reverse`
- inputs: 0 ← `skin3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/SignShapes/Shape_001/convert5` — `convert`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SignShapes/Shape_001/reverse4` — `reverse`
- inputs: 0 ← `transform9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/SignShapes/Shape_001/convert6` — `convert`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/SignShapes/Shape_001/merge9` — `merge`
- inputs: 0 ← `convert5`; 1 ← `convert6`

#### `/SignShapes/Shape_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Shape_001/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/SignShapes/Shape_001/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightbulbEmit

#### `/SignShapes/Shape_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SignShapes/Shape_001/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/SignShapes/Shape_001/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightbulbEnd

#### `/SignShapes/Shape_001/merge10` — `merge`
- inputs: 0 ← `attribcreate5`; 1 ← `attribcreate6`

#### `/SignShapes/Shape_001/transform10` — `xform`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/Shape_001/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../polyextrude3/inset")*0.75`

#### `/SignShapes/Shape_001/LightBulbOut_01` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/SignShapes/Shape_001/attribvop1` (4 nodes, context Vop)


#### `/SignShapes/Shape_001/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/SignShapes/Shape_001/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/SignShapes/Shape_001/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/SignShapes/Shape_001/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/SignShapes/CreateArrows` (46 nodes, context Sop)

- dots: __dot1 ← polyextrude3 0 1

#### `/SignShapes/CreateArrows/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 9 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../Control/ArrowHeadDepth")` ƒ`ch("../Control/ArrowLegWidth")` 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")*0.5` 0 · `pt3` = ƒ`ch("pt2x")+ch("../Control/ArrowLegDepth")` ƒ`ch("pt2y")` 0 · `pt4` = ƒ`ch("pt3x")` ƒ`ch("pt3y")+ch("../Control/ArrowLegHeight")` 0 · `pt5` = ƒ`ch("pt4x")+ch("../Control/ArrowLegWidth")` ƒ`ch("pt4y")` 0 · `pt6` = ƒ`ch("pt5x")` ƒ`-ch("pt2y")` 0 · `pt7` = ƒ`ch("pt2x")` ƒ`ch("pt6y")` 0 · `pt8` = ƒ`ch("pt7x")` ƒ`-ch("pt1y")` 0

#### `/SignShapes/CreateArrows/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `ArrowLegHeight` = 2
- spare parms: `copyinput`, `cacheinput`, `ArrowLegHeight`, `ArrowLegDepth`, `ArrowLegWidth`, `ArrowHeadDepth`, `NeonDiam`, `InnerRadius`, `RadiusDivs`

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
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 1

#### `/SignShapes/CreateArrows/switch1` — `switch`
- inputs: 0 ← `EdgeBev1`; 1 ← `polybevel3`
- parms [defaults: consensus(n=1222)]: `input` = 1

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
- parms: `class` = 3 · `color` = 0.9900000095367432 0.4247100055217743 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/CreateArrows/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=385)]: `group` = 3 · `grouptype` = "points" · `offset` = ƒ`ch("../Control/InnerRadius")` · `filletshape` = "round" · `divisions` = 12

#### `/SignShapes/CreateArrows/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = 6 · `grouptype` = "points" · `offset` = ƒ`ch("../polybevel1/offset")*2` · `filletshape` = "round" · `divisions` = ƒ`ch("../Control/RadiusDivs")`

#### `/SignShapes/CreateArrows/transform5` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = -0 0 0 · `scale` = 1

#### `/SignShapes/CreateArrows/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = ƒ`-ch("../Control/NeonDiam")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.064 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/CreateArrows/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SignShapes/CreateArrows/convert1` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 2 · `orderv` = 2

#### `/SignShapes/CreateArrows/group1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/CreateArrows/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/carve2` — `carve`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/CreateArrows/ends1` — `ends`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/SignShapes/CreateArrows/transform1` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../Control/NeonDiam")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/CreateArrows/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/CreateArrows/carve3` — `carve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SignShapes/CreateArrows/ends2` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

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

#### `/SignShapes/CreateArrows/SignArrowNeon` — `attribcreate::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/SignShapes/CreateArrows/color2` — `color`
- inputs: 0 ← `SignArrowNeon`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/CreateArrows/merge2` — `merge`
- inputs: 0 ← `SignArrowCasing`; 1 ← `color3`; 2 ← `color2`

#### `/SignShapes/CreateArrows/transform3` — `xform`
- inputs: 0 ← `merge2`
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

#### `/SignShapes/CreateArrows/ArrowOut` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/CreateArrows/output0` — `output` [display, render]
- inputs: 0 ← `ArrowOut`
- parms: `outputidx` = 0

### Network `/SignShapes/Circular_01` (39 nodes, context Sop)


#### `/SignShapes/Circular_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

#### `/SignShapes/Circular_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/Circular_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/Circular_01/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.034 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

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
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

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

#### `/SignShapes/Circular_01/delete1` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/Circular_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/Circular_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 3 · `convexity` = 3

#### `/SignShapes/Circular_01/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/Circular_01/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFrame

#### `/SignShapes/Circular_01/color3` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/Circular_01/CasingOut` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/Circular_01/merge1` — `merge` [template]
- inputs: 0 ← `color1`; 1 ← `color2`; 2 ← `CasingOut`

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

#### `/SignShapes/Circular_01/merge2` — `merge` [display, render]
- inputs: 0 ← `PointRight`; 1 ← `PointLeft`; 2 ← `PointTop`; 3 ← `PointBottom`

#### `/SignShapes/Circular_01/merge3` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge2`

#### `/SignShapes/Circular_01/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

#### `/SignShapes/Circular_01/transform2` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../Control/SideExtend")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/SignShapes/InsetTopBottom` (42 nodes, context Sop)


#### `/SignShapes/InsetTopBottom/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 2 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 3

#### `/SignShapes/InsetTopBottom/transform3` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `group` = 4 · `grouptype` = "points" · `t` = 0 -0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SignShapes/InsetTopBottom/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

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
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/SignShapes/InsetTopBottom/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/InsetTopBottom/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.034 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/SignShapes/InsetTopBottom/transform1` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/SignShapes/InsetTopBottom/delete4` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/SignShapes/InsetTopBottom/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFront

#### `/SignShapes/InsetTopBottom/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/InsetTopBottom/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignBack

#### `/SignShapes/InsetTopBottom/color2` — `color`
- inputs: 0 ← `attribcreate2`
- comment: Referenced from color1
- parms: `group` = ƒ`chs("../color1/group")` · `grouptype` = ƒ`ch("../color1/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color1/deleteallcolorattribs")` · `enable` = ƒ`ch("../color1/enable")` · `class` = ƒ`ch("../color1/class")` · `colortype` = ƒ`ch("../color1/colortype")` · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `seed` = ƒ`ch("../color1/seed")` · `rampattribute` = ƒ`chs("../color1/rampattribute")` · `ramprange` = ƒ`ch("../color1/ramprange1")` ƒ`ch("../color1/ramprange2")` · `ramp1pos` = ƒ`ch("../color1/ramp1pos")` · `ramp1c` = ƒ`ch("../color1/ramp1cr")` ƒ`ch("../color1/ramp1cg")` ƒ`ch("../color1/ramp1cb")` · `ramp1interp` = ƒ`ch("../color1/ramp1interp")` · `ramp2pos` = ƒ`ch("../color1/ramp2pos")` · `ramp2c` = ƒ`ch("../color1/ramp2cr")` ƒ`ch("../color1/ramp2cg")` ƒ`ch("../color1/ramp2cb")` · `ramp2interp` = ƒ`ch("../color1/ramp2interp")`

#### `/SignShapes/InsetTopBottom/delete1` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SignShapes/InsetTopBottom/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/SignShapes/InsetTopBottom/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 3 · `convexity` = 3

#### `/SignShapes/InsetTopBottom/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SignShapes/InsetTopBottom/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFrame

#### `/SignShapes/InsetTopBottom/color3` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignShapes/InsetTopBottom/CasingOut` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SignShapes/InsetTopBottom/merge1` — `merge` [display, render]
- inputs: 0 ← `color1`; 1 ← `color2`; 2 ← `CasingOut`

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
- inputs: 0 ← `merge1`; 1 ← `merge2`

#### `/SignShapes/InsetTopBottom/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

#### `/SignShapes/InsetTopBottom/transform2` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../Control/SideExtend")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/ImageProcessing` (1 nodes, context Cop2)


#### `/ImageProcessing/SignMaker__4_8_Metal_RuggedIron_2k_s_tga` — `file` [display, render]
- extra files (locked/stashed data?): SignMaker__4_8_Metal_RuggedIron_2k_s_tga.cop2
- parms [defaults: consensus(n=2)]: `filename` = $AB_TEX/Metal_RuggedIron_2k_s.tga "cinspace lin cinlut "" cinwhite 685 cingamma 0.6" · `nodename` = "fileext" · `reload` = 0 · `subframes` = "off" · `overridesize` = "natural" · `size` = 2048 2048 · `sizemenu` = 0 · `filter` = box · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `flipy` = "off" · `overridedepth` = "natural" · `linearize` = "on" · `colorspace` = "auto" · `ocio_space` = automatic · `depth` = "float16" · `depthmenu` = 0 · `usebwpoints` = "off" · `bwpoints` = 0 1 · `detectrange` = "off" · `manualdetect` = 0 · `singleimage` = "on" · `startframe` = 1 · `start` = 1 · `length` = 240 · `missingfr` = "closest" · `warnmissing` = "on" · `proxyenable` = "on" · `proxy2` = "" · `proxy4` = "" · `proxy8` = "" · `customprx1` = "z16" · `customfile1` = "" · `customprx2` = "z32" · `customfile2` = "" · `customprx3` = "z3" · `customfile3` = "" · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0 · `projdepth` = 0

### Network `/mats` (17 nodes, context Vop)


#### `/mats/Metal_Galvanized_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_RuggedIron_2k_s.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_01.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_02` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_02.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_03` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_03.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/Emit_01` — `principledshader::2.0`
- inputs: 27 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0 0 0 · `albedomult` = 0 · `emitint` = 1 · `emitcolor_usePointColor` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Wood_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_RuggedIron_2k_s.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/BillboardFront` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/BillboardBottom` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.10816999524831772 0.1227792277932167 0.14499999582767487 · `basecolor_useTexture` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_04` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_04.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_05` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_05.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_06` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_06.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_07` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_07.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_08` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_08.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_09` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_09.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/AB_RoadSigns_10` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/AssetBash_StreetSigns_10.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Concrete_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Concrete_Plain_baseColor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Concrete_Plain_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Concrete_Plain_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full

### `/RoofSign/CreateHorizontalSupports/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```
