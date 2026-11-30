# HighwaySignGenerator 5.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.HighwaySignGenerator.5.0.hda`
- extracted: `C:/abtmp/mx/HighwaySignGenerator_5.0/AB_8_8Sop_1HighwaySignGenerator_8_85.0`
- operator: `AB::HighwaySignGenerator::5.0` label "AB Highway Signs"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `Contents.gz`, `CreateScript`, `InternalFileOptions`, `IconSVG`, `ViewerStateName.orig`, `ExtraFileOptions`, `HDA_SignMaker.svg`
- node count (incl. root, excl. locked nested HDA contents): 797
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `SignStyle` "Sign Style" ordinal · default `0` · menu: 0 `0` Side Supports, 1 `1` Single Support
- `SingleSignPosition` "Sign Position" ordinal · default `0` · hidewhen `{ SignStyle != 1 }` · menu: 0 `0` Centered, 1 `1` Right, 2 `2` Left
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` USD
- `AddUVLayout` "UV Layout" toggle · default `0`
- `AddLightmapUVs` "Add Lightmaps" toggle · default `0`
- `DCCEngine` "Engine" ordinal · default `0` · hidewhen `{ AddLightmapUVs != 1 }` · menu: 0 `0` Unreal Engine, 1 `1` Unity, 2 `2` USD
- `VisUVs` "UV Quickshade" toggle · default `0`
- `AddNameAndPack` "Pack Geo" toggle · default `0`
- `PrepUSD` "USD Prep" toggle · default `0`
- `ColorMaterialID` "Material ID Color" toggle · default `0`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `MainSupportOptions` "Main Support Options" label · default `Main Support Options`
- `HwyMainSupportWidth` "Main Support Width" float · default `20` · range `1! 100`
- `HwyMainSupportHeight` "Main Support Height" float · default `8` · range `1! 20`
- `HwyMainSupportRadius` "Main Support Radius" float · default `0.4` · range `0.01! 4`
- `MainSupportElbowRadius` "Main Support Elbow Radius" float · default `2` · range `0 4`
- `sepparm` "" separator · default ``
- `HighwaySignOptions` "Highway Sign Options" label · default `Highway Sign Options`
- `AutoSignGeneration` "Auto Sign Generation" toggle · default `1`
- `SignHighway2_HwySignWidth` "Sign Width" float · default `4` · range `0.0001 10` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_HwySignHeight` "Sign Height" float · default `2` · range `0.0001 10` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_VerticalBackSupports` "Vertical Back Supports" integer · default `5` · range `0! 10` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_HorizontalBackSupports` "Horizontal Back Supports" integer · default `4` · range `0! 20` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_PlatformFrameWidth` "Platform Frame Width " float · default `0.03` · range `0.0001! 1` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_PlatformFrameHeight` "Platform Frame Height" float · default `0.05` · range `-1 1` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_PlatformMetalGridWidth` "Grid Width" integer · default `10` · range `1! 50` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_PlatformMetalGridDepth` "Grid Depth" integer · default `20` · range `1! 40` · hidewhen `{ AutoSignGeneration != 0 }`
- `SignHighway2_AddBevels` "Add Bevels" toggle · default `[ on hscript-expr ]` · hidewhen `{ AutoSignGeneration != 0 }`
- `NumOfHwySigns` "Number of Signs" integer · default `3` · range `1! 5` · hidewhen `{ AutoSignGeneration != 1 }`
- `sepparm2` "" separator · default ``
- `FooterOptions2` "Footer Options" label · default `Footer Options`
- `FooterHeight` "Footer Height" float · default `1` · range `0.0001! 4`
- `MetalPlateThickness` "Metal Plate Thickness" float · default `0.1` · range `1e-05! 1`
- `MetalPlateBevelShape` "Metal Plate Bevel Shape" ordinal · default `round` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `MetalPlateBevelSize` "Bevel Size" float · default `0.01` · range `0! 1`
- `MetalPlateBevelDivs` "Metal Plate Bevel Divs" integer · default `1` · range `1! 20`
- `MetalPlateFinalScale` "Bolt Scale" float · default `0.5` · range `0 1`
- `MetalPlateAddWasher` "Add Washer" toggle · default `[ on hscript-expr ]`
- `MetalPlateWasherThickness` "Washer Thickness" float · default `0.1` · range `0.0001 0.2` · hidewhen `{ MetalPlateAddWasher != 1 }`
- `MetalPlateWasherResolution` "Washer Resolution" integer · default `24` · range `3! 50` · hidewhen `{ MetalPlateAddWasher != 1 }`
- `MetalPlateBoltHeight` "Metal Plate Bolt Height" float · default `0.5` · range `0 10` · hidewhen `{ MetalPlateAddWasher != 1 }`
- `MetalPlateBoltResolution` "Bolt Resolution" integer · default `12` · range `3! 50` · hidewhen `{ MetalPlateAddWasher != 1 }`
- `sepparm3` "" separator · default ``
- `SupportBracketOptions2` "Support Bracket Options" label · default `Support Bracket Options`
- `SupportRadiusScale` "Support Bracket Width" float · default `0.2` · range `0! 1`
- `SupportBracketBoltSize` "Support Bracket Bolt Size" float · default `0.35` · range `0 1`
- `SupportBracketAddWasher` "Add Washer" toggle · default `[ on hscript-expr ]`
- `SupportBracketWasherThickness` "Washer Thickness" float · default `0.04` · range `0.0001 0.2` · hidewhen `{ SupportBracketAddWasher != 1 }`
- `SupportBracketWasherResolution` "Washer Resolution" integer · default `24` · range `3! 50` · hidewhen `{ SupportBracketAddWasher != 1 }`
- `SupportBracketBoltHeight` "Bolt Height" float · default `0.5` · range `0 10` · hidewhen `{ SupportBracketAddWasher != 1 }`
- `SupportBracketBoltResolution` "Bolt Resolution" integer · default `12` · range `3! 50` · hidewhen `{ SupportBracketAddWasher != 1 }`
- `sepparm4` "" separator · default ``
- `second_angle_translater` "Translate Scalar" float · default `0.5` · range `0 2` · invisible `yes`
- `TrafficSignOptions` "Traffic Sign Options" label · default `Traffic Sign Options`
- `AddTrafficSigns` "Add Traffic Signs" toggle · default `1`
- `sepparm6` "" separator · default ``
- `SignSide` "Sign Side" ordinal · default `1` · hidewhen `{ AddTrafficSigns != 1 }` · menu: 0 `0` Left, 1 `1` Right
- `SecondarySignRotateY2` "Rotate Y" float · default `0` · range `-180 180` · hidewhen `{ AddTrafficSigns != 1 }`
- `AddFrontBolts` "Add Front Bolts" toggle · default `1` · hidewhen `{ AddTrafficSigns != 1 }`
- `labelparm5` "Secondary Sign Options" label · default `Secondary Sign Options` · hidewhen `{ AddTrafficSigns != 1 }`
- `AddSecondSign` "Add Second Sign" toggle · default `1`
- `PrimarySignRotateY` "Rotate Y" float · default `0` · range `-180 180` · hidewhen `{ AddSecondSign != 1 }`
- **[group] Primary Sign** (`PrimaryFolder`)
  - `PrimarySet` "Set" string · default `Any` · menu: 0 `Any` Any set, 1 `Highway_Signs_US` US Highway, 2 `Highway_Signs_International` Intl Highway, 3 `Symbol_Signs_Recreational` Recreational, 4 `Symbol_Signs_Transportation_01` Transportation 1, 5 `Symbol_Signs_Transportation_02` Transportation 2, 6 `International_Icons_Electronic_Labeling` Electronic · callback `import csv, hou
node = kwargs["node"]
pre = "Primary" if kwargs["parm"].name().startswith("Primary") else "Secondary"
try:
    path = hou.text.expandString(node.evalParm("LibraryFile"))
    want_set = node.evalParm(pre + "Set")
    want_shape = node.evalParm(pre + "Shape")
    cur = node.evalParm(pre + "Sign")
    first, still_ok = None, False
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if want_set != "Any" and r["set"] != want_set:
                continue
            if want_shape != "Any" and r["shape"] != want_shape:
                continue
            if r["is_decal"] == "1":
                continue
            if first is None:
                first = r["code"]
            if r["code"] == cur:
                still_ok = True
                break
    # the filters used to only narrow the menu, leaving a sign that contradicts
    # them selected - so changing Shape appeared to do nothing at all
    if not still_ok and first:
        node.parm(pre + "Sign").set(first)
except Exception as e:
    hou.ui.setStatusMessage("sign filter: %s" % e,
                            hou.severityType.Warning)`
  - `PrimaryShape` "Shape" string · default `Any` · menu: 0 `Any` Any, 1 `Rectangle` Rectangle, 2 `Circle` Circle, 3 `Ellipse` Ellipse, 4 `Diamond` Diamond, 5 `Triangle` Triangle, 6 `Octagon` Octagon, 7 `Traced` Traced, 8 `Pictogram` Pictogram · callback `import csv, hou
node = kwargs["node"]
pre = "Primary" if kwargs["parm"].name().startswith("Primary") else "Secondary"
try:
    path = hou.text.expandString(node.evalParm("LibraryFile"))
    want_set = node.evalParm(pre + "Set")
    want_shape = node.evalParm(pre + "Shape")
    cur = node.evalParm(pre + "Sign")
    first, still_ok = None, False
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if want_set != "Any" and r["set"] != want_set:
                continue
            if want_shape != "Any" and r["shape"] != want_shape:
                continue
            if r["is_decal"] == "1":
                continue
            if first is None:
                first = r["code"]
            if r["code"] == cur:
                still_ok = True
                break
    # the filters used to only narrow the menu, leaving a sign that contradicts
    # them selected - so changing Shape appeared to do nothing at all
    if not still_ok and first:
        node.parm(pre + "Sign").set(first)
except Exception as e:
    hou.ui.setStatusMessage("sign filter: %s" % e,
                            hou.severityType.Warning)`
  - `PrimarySign` "Sign" string · default `X01F01` · scripted menu: `import csv, hou node = kwargs["node"] try:     path = hou.text.expandString(node.evalParm("LibraryFile"))     want_set = node.evalParm("PrimarySet")     want_shape = node.evalParm("PrimaryShape")     out = []     with open(path, encoding="utf-8") as fh:         for r in csv.DictReader(fh):             if want_set != "Any" and r["set"] != want_set:                 continue             if want_shape`
- **[group] Secondary Sign** (`PrimaryFolder_1`)
  - `SecondarySet` "Set" string · default `Any` · menu: 0 `Any` Any set, 1 `Highway_Signs_US` US Highway, 2 `Highway_Signs_International` Intl Highway, 3 `Symbol_Signs_Recreational` Recreational, 4 `Symbol_Signs_Transportation_01` Transportation 1, 5 `Symbol_Signs_Transportation_02` Transportation 2, 6 `International_Icons_Electronic_Labeling` Electronic · callback `import csv, hou
node = kwargs["node"]
pre = "Primary" if kwargs["parm"].name().startswith("Primary") else "Secondary"
try:
    path = hou.text.expandString(node.evalParm("LibraryFile"))
    want_set = node.evalParm(pre + "Set")
    want_shape = node.evalParm(pre + "Shape")
    cur = node.evalParm(pre + "Sign")
    first, still_ok = None, False
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if want_set != "Any" and r["set"] != want_set:
                continue
            if want_shape != "Any" and r["shape"] != want_shape:
                continue
            if r["is_decal"] == "1":
                continue
            if first is None:
                first = r["code"]
            if r["code"] == cur:
                still_ok = True
                break
    # the filters used to only narrow the menu, leaving a sign that contradicts
    # them selected - so changing Shape appeared to do nothing at all
    if not still_ok and first:
        node.parm(pre + "Sign").set(first)
except Exception as e:
    hou.ui.setStatusMessage("sign filter: %s" % e,
                            hou.severityType.Warning)`
  - `SecondaryShape` "Shape" string · default `Any` · menu: 0 `Any` Any, 1 `Rectangle` Rectangle, 2 `Circle` Circle, 3 `Ellipse` Ellipse, 4 `Diamond` Diamond, 5 `Triangle` Triangle, 6 `Octagon` Octagon, 7 `Traced` Traced, 8 `Pictogram` Pictogram · callback `import csv, hou
node = kwargs["node"]
pre = "Primary" if kwargs["parm"].name().startswith("Primary") else "Secondary"
try:
    path = hou.text.expandString(node.evalParm("LibraryFile"))
    want_set = node.evalParm(pre + "Set")
    want_shape = node.evalParm(pre + "Shape")
    cur = node.evalParm(pre + "Sign")
    first, still_ok = None, False
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if want_set != "Any" and r["set"] != want_set:
                continue
            if want_shape != "Any" and r["shape"] != want_shape:
                continue
            if r["is_decal"] == "1":
                continue
            if first is None:
                first = r["code"]
            if r["code"] == cur:
                still_ok = True
                break
    # the filters used to only narrow the menu, leaving a sign that contradicts
    # them selected - so changing Shape appeared to do nothing at all
    if not still_ok and first:
        node.parm(pre + "Sign").set(first)
except Exception as e:
    hou.ui.setStatusMessage("sign filter: %s" % e,
                            hou.severityType.Warning)`
  - `SecondarySign` "Sign" string · default `X01F14` · scripted menu: `import csv, hou node = kwargs["node"] try:     path = hou.text.expandString(node.evalParm("LibraryFile"))     want_set = node.evalParm("SecondarySet")     want_shape = node.evalParm("SecondaryShape")     out = []     with open(path, encoding="utf-8") as fh:         for r in csv.DictReader(fh):             if want_set != "Any" and r["set"] != want_set:                 continue             if want_s`
- `SignSizeClass` "Sign Size Class" string · default `freeway` · menu: 0 `minimum` Minimum, 1 `conventional` Conventional road, 2 `expressway` Expressway, 3 `freeway` Freeway, 4 `oversized` Oversized
- `SignSpacing` "Sign Spacing" float · default `0.1` · range `0 1.5`
- `SignThickness` "Sign Thickness" float · default `0.006` · range `0.001 0.05`
- `sepparm5` "" separator · default ``
- `HighwaySignColorOptions` "Highway Sign Color Options" label · default `Color Options`
- `MetalColor` "Metal" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `ConcreteColor` "Concrete" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `FooterBoltColor` "Footer Bolts" color size 3 · default `0.438 0.347772 0.257544` · range `0 1`
- `MetalSupportColor` "Metal Support" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `SignBackColor` "Sign Back" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `SignFrontColor` "Sign Front" color size 3 · default `0.075 0.269 0.075` · range `0 1`
- `WhiteReflectiveColor` "Reflective" color size 3 · default `1 1 1` · range `0 1`
- `LibraryFile` "Library File" file · default `$ASSETBASH/config/signs_library.csv`

## Node type census

`xform` 81, `delete` 60, `null` 59, `merge` 51, `groupcreate` 34, `attribwrangle` 33, `polyextrude::2.0` 27, `switch` 27, `output` 23, `groupdelete` 21, `subnet` 18, `object_merge` 14, `add` 14, `block_begin` 14, `attribdelete` 14, `uvlayout::3.0` 14, `uvtransform::2.0` 14, `polybevel::3.0` 13, `reverse` 13, `parameter` 12, `principledshader::2.0` 12, `attribcreate::2.0` 11, `copytopoints::2.0` 11, `uvunwrap` 11, `circle` 10, `normal` 10, `color` 10, `block_end` 9, `fuse::2.0` 6, `divide` 6, `aanoise` 5, `carve` 5, `convert` 5, `copyxform` 5, `grid` 5, `knife` 5, `grouprange` 4, `name` 4, `AB::SignLibrary::1.0` 4, `fit` 4, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `AB::SignHighway::2.0` 3, `texture` 3, `uvcoords::2.0` 3, `AB::HardwareMaker::2.0` 3, `line` 3, `sweep::2.0` 3, `bound` 3, `mirror` 3, `AB::MetalExtrusionMaker::2.0` 3, `global` 3, `resample` 2, `vectofloat` 2, `floattovec` 2, `primitive` 2, `rampparm` 2, `bind` 2, `join` 2, `clean` 2, `connectivity` 2, `skin` 2, `attribpromote` 2, `surfacecolor::3.0` 2, `materialbuilder` 2, `multiply` 2, `collect` 2, `pow` 2, `normalize` 2, `scatter::2.0` 1, `labs::measure_curvature::3.0` 1, `AB::GroupWalls::2.0` 1, `dissolve::2.0` 1, `polydoctor` 1, `grouprename` 1, `pack` 1, `material` 1, `matnet` 1, `texture::2.0` 1, `colormix` 1, `surfaceexports` 1, `displaceexports` 1, `properties` 1, `layermix` 1, `luminance` 1, `dot` 1, `abs` 1, `copnet` 1, `sopimport` 1, `constant` 1, `rasterizesetup` 1, `rasterizegeo` 1, `wrangle` 1, `unpack` 1

## Nested HDA types used

- `AB::SignLibrary::1.0` ×4
- `AB::SignHighway::2.0` ×3
- `AB::HardwareMaker::2.0` ×3
- `AB::MetalExtrusionMaker::2.0` ×3
- `labs::measure_curvature::3.0` ×1
- `AB::GroupWalls::2.0` ×1

## Networks

### Network `/ (asset root)` (15 nodes, context Sop)


#### `/HighwaySigns` — `subnet` [display, render]

#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `metal_ext_thickness` = 0.2
- spare parms: `copyinput`, `cacheinput`, `metal_ext_thickness`, `chamfer_size`

#### `/PrincipledMaterials` — `subnet`
- inputs: 0 ← `HighwaySigns`

#### `/UnrealMaterials` — `subnet`
- inputs: 0 ← `HighwaySigns`

#### `/NoMaterials` — `subnet`
- inputs: 0 ← `HighwaySigns`

#### `/switch1` — `switch`
- inputs: 0 ← `PrincipledMaterials`; 1 ← `UnrealMaterials`; 2 ← `NoMaterials`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/Cops` — `subnet`
- inputs: 0 ← `switch1`

#### `/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `Cops`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/transform1` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/unpack1` — `unpack`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = "" · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on" · `convertpolysoup` = "off"

#### `/pack1` — `pack`
- inputs: 0 ← `unpack1`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = name · `transfer_groups` = ""

#### `/switch_PackOn` — `switch`
- inputs: 0 ← `transform1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddNameAndPack")`

#### `/output0` — `output`
- inputs: 0 ← `switch_PackOn`
- parms: `outputidx` = 0

#### `/CurveTypes` — `subnet`

#### `/Parts` — `subnet`

### Network `/HighwaySigns` (7 nodes, context Sop)


#### `/HighwaySigns/HwyStyle_01` — `subnet`

#### `/HighwaySigns/HwyStyle_02` — `subnet`

#### `/HighwaySigns/switch1` — `switch`
- inputs: 0 ← `HwyStyle_01`; 1 ← `HwyStyle_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../SignStyle")`

#### `/HighwaySigns/switch2` — `switch`
- inputs: 0 ← `HwyStyle_01`; 1 ← `HwyStyle_02`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/HighwaySigns/switch3` — `switch` [display, render]
- inputs: 0 ← `switch1`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ToolModeOn")`

#### `/HighwaySigns/StructureOut` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/output0` — `output`
- inputs: 0 ← `StructureOut`
- parms: `outputidx` = 0

### Network `/HighwaySigns/HwyStyle_01` (47 nodes, context Sop)

- dots: __dot1 ← delete4 0 1; __dot2 ← object_merge4 0 1; __dot3 ← merge1 0 1; __dot4 ← object_merge4 0 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns` — `subnet`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets` — `subnet`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube` — `subnet`

#### `/HighwaySigns/HwyStyle_01/CreateFooter` — `subnet`

#### `/HighwaySigns/HwyStyle_01/MainTubeOut` — `null`
- inputs: 0 ← `CreateMainTube`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/SupportBracketsOut` — `null`
- inputs: 0 ← `CreateSupportBrackets`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/FooterOut` — `null`
- inputs: 0 ← `CreateFooter`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTubeOut

#### `/HighwaySigns/HwyStyle_01/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SupportBracketsOut

#### `/HighwaySigns/HwyStyle_01/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FooterOut

#### `/HighwaySigns/HwyStyle_01/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`

#### `/HighwaySigns/HwyStyle_01/PrimarySignLib` — `AB::SignLibrary::1.0`
- nested HDA instance, locked (matches definition)
- comment: Data only - resolves a library row for the sign materials.
- parms: `SignLibrary` = 0 · `LibraryFile` = ƒ`chs("../../../LibraryFile")` · `SetFilter` = ƒ`chs("../../../PrimarySet")` · `ShapeFilter` = ƒ`chs("../../../PrimaryShape")` · `SizeClass` = ƒ`chs("../../../SignSizeClass")` · `Sign` = ƒ`chs("../../../PrimarySign")` · `Width` = ƒ`detail("./ReadLibrary", "width", 0)` · `Thickness` = ƒ`ch("../../../SignThickness")` · `Materials` = 0 · `MatFront` = ƒ`opfullpath("./matnet/SignFrontMat")` · `MatBack` = ƒ`opfullpath("./matnet/SignBackMat")` · `Info` = 0 · `InfoName` = ƒ`details("./ReadLibrary", "sign_name")` · `InfoShape` = ƒ`details("./ReadLibrary", "sign_shape")` · `InfoTexture` = ƒ`details("./ReadLibrary", "sign_texture")` · `InfoSizeSource` = ƒ`details("./ReadLibrary", "size_source")` · `InfoWarning` = ƒ`ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "")` · `InfoAspect` = ƒ`detail("./ReadLibrary", "aspect", 0)`

#### `/HighwaySigns/HwyStyle_01/NameTrafficFace_0` — `attribwrangle`
- inputs: 0 ← `PrimarySignLib`
- parms: `class` = "primitive" · `snippet` = "if (s@name == "SignFront") s@name = "TrafficSignFront_0";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/reverse1` — `reverse`
- inputs: 0 ← `NameTrafficFace_0`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_01/PrimarySignIn` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `PrimarySignIn`; 1 ← `(__dot2)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/HighwaySigns/HwyStyle_01/merge3` — `merge`
- inputs: 0 ← `(__dot3)`; 1 ← `copytopoints1`

#### `/HighwaySigns/HwyStyle_01/switch1` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddTrafficSigns")`

#### `/HighwaySigns/HwyStyle_01/SecondarySignLib` — `AB::SignLibrary::1.0`
- nested HDA instance, locked (matches definition)
- comment: Data only - resolves a library row for the sign materials.
- parms: `SignLibrary` = 0 · `LibraryFile` = ƒ`chs("../../../LibraryFile")` · `SetFilter` = ƒ`chs("../../../SecondarySet")` · `ShapeFilter` = ƒ`chs("../../../SecondaryShape")` · `SizeClass` = ƒ`chs("../../../SignSizeClass")` · `Sign` = ƒ`chs("../../../SecondarySign")` · `Width` = ƒ`detail("./ReadLibrary", "width", 0)` · `Thickness` = ƒ`ch("../../../SignThickness")` · `Materials` = 0 · `MatFront` = ƒ`opfullpath("./matnet/SignFrontMat")` · `MatBack` = ƒ`opfullpath("./matnet/SignBackMat")` · `Info` = 0 · `InfoName` = ƒ`details("./ReadLibrary", "sign_name")` · `InfoShape` = ƒ`details("./ReadLibrary", "sign_shape")` · `InfoTexture` = ƒ`details("./ReadLibrary", "sign_texture")` · `InfoSizeSource` = ƒ`details("./ReadLibrary", "size_source")` · `InfoWarning` = ƒ`ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "")` · `InfoAspect` = ƒ`detail("./ReadLibrary", "aspect", 0)`

#### `/HighwaySigns/HwyStyle_01/reverse2` — `reverse`
- inputs: 0 ← `SecondarySignLib`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_01/NameTrafficFace_1` — `attribwrangle`
- inputs: 0 ← `reverse2`
- parms: `class` = "primitive" · `snippet` = "if (s@name == "SignFront") s@name = "TrafficSignFront_1";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/PrimarySignIn1` — `null`
- inputs: 0 ← `NameTrafficFace_1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/transform3` — `xform`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(bbox("../PrimarySignIn", D_YSIZE) * 0.5 + bbox("../PrimarySignIn1", D_YSIZE) * 0.5 + ch("../../../SignSpacing"))` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `PrimarySignIn1`; 1 ← `transform3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/HighwaySigns/HwyStyle_01/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `copytopoints2`

#### `/HighwaySigns/HwyStyle_01/switch4` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddSecondSign")`

#### `/HighwaySigns/HwyStyle_01/transform1` — `xform`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/StructureWithLine` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/delete1` — `delete`
- inputs: 0 ← `StructureWithLine`
- parms [defaults: consensus(n=3347)]: `group` = SignLine · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/SignsOut` — `null`
- inputs: 0 ← `CreateSigns`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignsOut

#### `/HighwaySigns/HwyStyle_01/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `object_merge5`

#### `/HighwaySigns/HwyStyle_01/delete2` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=SignFront_* @name=SignFront @name=MainSupport" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/switch2` — `switch`
- inputs: 0 ← `delete2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_01/delete3` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = "@name=SignFront_* @name=SignFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/merge5` — `merge`
- inputs: 0 ← `switch2`; 1 ← `delete3`; 2 ← `(__dot1)`

#### `/HighwaySigns/HwyStyle_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_01/transform2` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/normal1` — `normal`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_01/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `normal1`
- parms: `fd_curvaturevalues` = 0 · `viscolor` = "off" · `fd_convexadjustment` = 0 · `convexintensity` = 60 · `convexblur` = 2 · `fd_concaveadjustment` = 0 · `concaveintensity` = 10 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/switch3` — `switch`
- inputs: 0 ← `normal1`; 1 ← `measure_curvature1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/HighwaySigns/HwyStyle_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch3`
- parms: `dtldel` = *

#### `/HighwaySigns/HwyStyle_01/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/HighwaySigns/HwyStyle_01/MainTubeAttachPtsOut` — `null`
- inputs: 0 ← `CreateMainTube` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTubeAttachPtsOut

#### `/HighwaySigns/HwyStyle_01/delete4` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = @name=MainSupport · `negate` = "keep" · `range` = 0 ƒ`$N`

### Network `/HighwaySigns/HwyStyle_01/CreateSigns` (88 nodes, context Sop)


#### `/HighwaySigns/HwyStyle_01/CreateSigns/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../StructureWithLine

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete1` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = SignLine · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignHighway2` — `AB::SignHighway::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `HwySignWidth` = ƒ`ch("../../../../SignHighway2_HwySignWidth")` · `HwySignHeight` = ƒ`ch("../../../../SignHighway2_HwySignHeight")` · `VerticalBackSupports` = ƒ`ch("../../../../SignHighway2_VerticalBackSupports")` · `HorizontalBackSupports` = ƒ`ch("../../../../SignHighway2_HorizontalBackSupports")` · `PlatformFrameWidth` = ƒ`ch("../../../../SignHighway2_PlatformFrameWidth")` · `PlatformFrameHeight` = ƒ`ch("../../../../SignHighway2_PlatformFrameHeight")` · `PlatformMetalGridWidth` = ƒ`ch("../../../../SignHighway2_PlatformMetalGridWidth")` · `PlatformMetalGridDepth` = ƒ`ch("../../../../SignHighway2_PlatformMetalGridDepth")` · `AddBevels` = ƒ`ch("../../../../SignHighway2_AddBevels")`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform6` — `xform`
- inputs: 0 ← `SignHighway2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform12` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainSignCurve

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform11` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform12`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignHighway1` — `AB::SignHighway::2.0`
- nested HDA instance, locked (matches definition)
- parms: `MaterialStyle` = ƒ`ch("../../../../MaterialStyle")` · `UVLayoutOn` = ƒ`ch("../../../../AddUVLayout")` · `HwySignWidth` = ƒ`point("../foreach_Signs", 0, "SignWidth", 0)` · `HwySignHeight` = ƒ`point("../foreach_Signs", 0, "SignHeight", 0)` · `MetalSupportColor` = ƒ`ch("../../../../MetalSupportColorr")` ƒ`ch("../../../../MetalSupportColorg")` ƒ`ch("../../../../MetalSupportColorb")` · `SignBackColor` = ƒ`ch("../../../../SignBackColorr")` ƒ`ch("../../../../SignBackColorg")` ƒ`ch("../../../../SignBackColorb")` · `SignFrontColor` = ƒ`ch("../../../../SignFrontColorr")` ƒ`ch("../../../../SignFrontColorg")` ƒ`ch("../../../../SignFrontColorb")` · `WhiteReflectiveColor` = ƒ`ch("../../../../WhiteReflectiveColorr")` ƒ`ch("../../../../WhiteReflectiveColorg")` ƒ`ch("../../../../WhiteReflectiveColorb")`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform3` — `xform`
- inputs: 0 ← `SignHighway1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/resample1` — `resample`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../NumOfHwySigns")`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/MainSignCurve` — `null`
- inputs: 0 ← `resample1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/NoisePts` — `grouprange`
- inputs: 0 ← `MainSignCurve`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1` — `attribvop`
- inputs: 0 ← `NoisePts`
- parms [defaults: consensus(n=121)]: `bindgroup` = NoisePts · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = 2 · `offset` = 13.6 0 0
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `amp`, `offset`, `vex_strictvariables`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/carve1` — `carve`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/primitive1` — `primitive`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=73)]: `s` = 0.85 0.85 0.85 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform7` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../polyextrude1/translatey")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignShapesIn` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/foreach_begin1` — `block_begin`
- inputs: 0 ← `SignShapesIn`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = SignWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = SignHeight · `value2v` = ƒ`bbox("../IN", D_YSIZE)` 0 0 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform2` — `xform`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/foreach_Signs` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/HighwaySigns/HwyStyle_01/CreateSigns/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform4`; 1 ← `foreach_Signs`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/HighwaySigns/HwyStyle_01/CreateSigns/foreach_Signs_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_Signs_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete6` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = "SignFront_`detail("../foreach_Signs_metadata1", "iteration", 0)"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete7` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/merge2` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `uvunwrap2`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/foreach_end2` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_Signs · `templatepath` = ../foreach_Signs

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete12` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete12`
- parms: `ptdel` = "SignHeight SignWidth id" · `dtldel` = *

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete3` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/switch1` — `switch`
- inputs: 0 ← `delete3`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete4` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/switch2` — `switch`
- inputs: 0 ← `delete4`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=301)]: `t` = 5 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/merge1` — `merge`
- inputs: 0 ← `uvtransform1`; 1 ← `uvtransform2`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete5` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+0.5` 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceMergeOut_01` — `null`
- inputs: 0 ← `uvtransform8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete9` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront_1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=301)]: `t` = 1 ƒ`-$CEY+0.5` 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceMergeOut_02` — `null`
- inputs: 0 ← `uvtransform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete10` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront_2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=301)]: `t` = 2 ƒ`-$CEY+0.5` 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceMergeOut_03` — `null`
- inputs: 0 ← `uvtransform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete11` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront_3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `r` = 0 ƒ`-$CEY+0.5` 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceMergeOut_04` — `null`
- inputs: 0 ← `uvtransform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/merge3` — `merge`
- inputs: 0 ← `SignFaceMergeOut_01`; 1 ← `SignFaceMergeOut_02`; 2 ← `SignFaceMergeOut_03`; 3 ← `SignFaceMergeOut_04`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribdelete3` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `ptdel` = "SignHeight SignWidth id"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtransform10` — `uvtransform::2.0`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/merge4` — `merge`
- inputs: 0 ← `merge1`; 1 ← `uvtransform10`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge4`
- parms: `dtldel` = "coverage numnonpacked"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/switch3` — `switch`
- inputs: 0 ← `copytopoints2`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../AutoSignGeneration")`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSigns/delete2` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = "SignLine FooterConcrete SupportBracket HW_Bolt HW_Nut HW_Washer MetalPlateRound MetalPlateSquare" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/MainSupportPipe` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform5` — `xform`
- inputs: 0 ← `uvtransform8`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceOut_01` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform8` — `xform`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceOut_02` — `null`
- inputs: 0 ← `transform8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform9` — `xform`
- inputs: 0 ← `uvtransform6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceOut_03` — `null`
- inputs: 0 ← `transform9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/transform10` — `xform`
- inputs: 0 ← `uvtransform7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFaceOut_04` — `null`
- inputs: 0 ← `transform10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/divide1` — `divide`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 0.25 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/uvtexture1` — `texture`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp1pos` = 0.18536585569381714 · `ramp1c` = 1 1 1 · `ramp1interp` = "linear" · `ramp2pos` = 0.6666666865348816 · `ramp2c` = 0 0 0 · `ramp2interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `vex_strictvariables`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribvop2`
- parms: `ptdel` = Cd · `vtxdel` = N

#### `/HighwaySigns/HwyStyle_01/CreateSigns/scatter1` — `scatter::2.0`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=36)]: `npts` = 100 · `usedensityattrib` = "on" · `seed` = 0 · `relaxiterations` = 0 · `scaleradiiby` = 0.316 · `maxradius` = 0 · `vertattribs` = "N uv*"

#### `/HighwaySigns/HwyStyle_01/CreateSigns/SignFacePointCloud_01` — `null`
- inputs: 0 ← `scatter1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1` (8 nodes, context Vop)


#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `pointdef` = 8.1 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.603 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `offset`; 3 ← `amp`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `offset` = 8.1 0 0 · `amp` = 0.603 · `rough` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `aanoise1`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2` (5 nodes, context Vop)


#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2/uvcoords1` — `uvcoords::2.0`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

#### `/HighwaySigns/HwyStyle_01/CreateSigns/attribvop2/bind1` — `bind`
- inputs: 0 ← `ramp1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/HighwaySigns/HwyStyle_01/CreateSupportBrackets` (41 nodes, context Sop)

- dots: __dot1 ← delete6 0 1

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CreateMainTube/circleMaster/scale") + ch("../../../../SupportRadiusScale")` · `order` = 2 · `divs` = ƒ`ch("../../CreateMainTube/circleMaster/divs")` · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainTube/ArcOut

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/FirstLastPts1` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = ƒ`ch("../../../../SupportBracketBoltSize")` · `sepparm3` =  · `BoltHeight` = ƒ`ch("../../../../SupportBracketBoltHeight")` · `BoltResolution` = ƒ`ch("../../../../SupportBracketBoltResolution")` · `WasherThickness` = ƒ`ch("../../../../SupportBracketWasherThickness")` · `WasherResolution` = ƒ`ch("../../../../SupportBracketWasherResolution")` · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.06 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/delete5` — `delete`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/transform7` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.85 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/BoltPts` — `grouprange`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `BoltPts`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = BoltPts · `idattrib` = name · `pack` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/NamePack_copytopoints3` — `attribwrangle`
- inputs: 0 ← `copytopoints3`
- parms: `class` = "primitive" · `snippet` = "s@name = "HW_Bolt";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/groupdelete2` — `groupdelete`
- inputs: 0 ← `NamePack_copytopoints3`
- parms [defaults: consensus(n=1061)]: `group1` = BoltPts

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/delete7` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/group1` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/delete8` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/merge1` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `delete8`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/SupportBracket` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/name1` — `name`
- inputs: 0 ← `SupportBracket`
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = "" · `name1` = SupportBracket

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/normal1` — `normal`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MetalColorr")` ƒ`ch("../../../../MetalColorg")` ƒ`ch("../../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/merge5` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `color1`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/copy1` — `copyxform`
- inputs: 0 ← `merge5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/delete9` — `delete`
- inputs: 0 ← `FirstLastPts1`
- parms [defaults: consensus(n=3347)]: `group` = FirstLastPts1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete9`
- parms: `group` = 1 · `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `attribwrangle3`
- parms: `group` = 0 · `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `copy1`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = FirstLastPts1 · `idattrib` = name · `pack` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/delete6` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/NamePack_copytopoints2` — `attribwrangle`
- inputs: 0 ← `copytopoints2`
- parms: `class` = "primitive" · `snippet` = "s@name = "SupportBracket";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/groupdelete3` — `groupdelete`
- inputs: 0 ← `NamePack_copytopoints2`
- parms [defaults: consensus(n=1061)]: `group1` = FirstLastPts1

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/switchUVLayout` — `switch`
- inputs: 0 ← `groupdelete3`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/copy2` — `copyxform`
- inputs: 0 ← `switchUVLayout`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`ch("../../CreateMainTube/XformCreateSignWidth/tx")` 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/normal2` — `normal`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/output0` — `output` [display, render]
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

### Network `/HighwaySigns/HwyStyle_01/CreateMainTube` (43 nodes, context Sop)

- dots: __dot1 ← line1 0 1; __dot2 ← object_merge1 0 1; __dot3 ← sweep2 0 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../../../HwyMainSupportHeight")-ch("../circle1/scale")` · `points` = 2 · `order` = 2

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../../MainSupportElbowRadius")` · `order` = 2 · `divs` = 100 · `arc` = "openarc" · `angle` = 0 90

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`ch("../line1/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/ArcOut` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/merge1` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `ArcOut`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/join1` — `join`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/XformCreateSignWidth` — `xform`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../HwyMainSupportWidth")` 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/merge2` — `merge`
- inputs: 0 ← `join1`; 1 ← `XformCreateSignWidth`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/join2` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/circleMaster` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../HwyMainSupportRadius")` · `order` = 2 · `divs` = 24 · `arc` = "openarc" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/reverse2` — `reverse`
- inputs: 0 ← `circleMaster`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/MainSupportCurveOut` — `null`
- inputs: 0 ← `join2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/convert2` — `convert` [bypass]
- inputs: 0 ← `MainSupportCurveOut`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/sweep2` — `sweep::2.0`
- inputs: 0 ← `convert2`; 1 ← `reverse2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `stretcharoundturns` = "off" · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `uvseams_folder` = 1 · `attributes_folder` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/convert1` — `convert`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/normal1` — `normal`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/name1` — `name`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = "" · `name1` = MainSupport

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/MainSupport` — `groupcreate`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/MainSupportOut` — `null` [template]
- inputs: 0 ← `MainSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/carve1` — `carve`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/carve2` — `carve`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.41 · `secondu` = "on" · `domainu2` = 0.59 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/SignLine` — `groupcreate`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/SignLineOut` — `null`
- inputs: 0 ← `SignLine`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/merge3` — `merge`
- inputs: 0 ← `MainSupportOut`; 1 ← `SignLineOut`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/color1` — `color`
- inputs: 0 ← `merge3`
- parms: `group` = @name=MainSupport · `class` = 3 · `color` = ƒ`ch("../../../../MetalColorr")` ƒ`ch("../../../../MetalColorg")` ƒ`ch("../../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/output0` — `output`
- inputs: 0 ← `fuse1`
- parms: `outputidx` = 0

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0 ƒ`bbox("../MainSupportCurveOut", D_YMAX)` 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../XformCreateSignWidth/tx") - (bbox("../ArcOut", D_XSIZE)*2)` · `points` = 2 · `order` = 4

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/transform2` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../MainSupportCurveOut", D_X)` 0 ƒ`(ch("../circleMaster/scale")*0.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../line1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/XformCreateSignWidth1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../HwyMainSupportWidth")` 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/RightSideAttachLine` — `groupcreate`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/LeftSideAttachLine` — `groupcreate`
- inputs: 0 ← `XformCreateSignWidth1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/merge4` — `merge`
- inputs: 0 ← `RightSideAttachLine`; 1 ← `LeftSideAttachLine`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/transform4` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../circleMaster/scale")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/delete1` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = LeftSideAttachLine · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/delete2` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = RightSideAttachLine · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/switch1` — `switch`
- inputs: 0 ← `delete1`; 1 ← `delete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../SignSide")`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/carve3` — `carve`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.2 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/delete3` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateMainTube/output1` — `output`
- inputs: 0 ← `attribwrangle1`
- parms: `outputidx` = 1

### Network `/HighwaySigns/HwyStyle_01/CreateFooter` (72 nodes, context Sop)

- dots: __dot1 ← TopOut 0 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CreateMainTube/circleMaster/scale")*2` · `order` = 2 · `divs` = ƒ`ch("../../CreateMainTube/circleMaster/divs")` · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_01/CreateFooter/reverse1` — `reverse`
- inputs: 0 ← `circle3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../MetalPlateThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/bound1` — `bound`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0 0.1 · `maxpad` = 0.1 0 0.1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/transform3` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../../MetalPlateBevelSize")` · `filletshape` = ƒ`ch("../../../../MetalPlateBevelShape")` · `divisions` = ƒ`ch("../../../../MetalPlateBevelDivs")`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_01/CreateFooter/MetalPlateRound` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "edges" · `offset` = ƒ`ch("../polybevel3/offset")` · `filletshape` = "round" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/MetalPlateSquare` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateFooter/merge3` — `merge`
- inputs: 0 ← `MetalPlateRound`; 1 ← `MetalPlateSquare`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/HighwaySigns/HwyStyle_01/CreateFooter/transform4` — `xform`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = MetalPlateSquare · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/Top` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/delete2` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/transform5` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform5`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = ƒ`ch("../../../../MetalPlateFinalScale")` · `sepparm3` =  · `BoltHeight` = ƒ`ch("../../../../MetalPlateBoltHeight")` · `BoltResolution` = ƒ`ch("../../../../MetalPlateBoltResolution")` · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/HighwaySigns/HwyStyle_01/CreateFooter/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name · `pack` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/TopOut` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/delete3` — `delete`
- inputs: 0 ← `TopOut`
- parms [defaults: consensus(n=3347)]: `group` = MetalPlateSquare · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/Bottom1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/delete4` — `delete`
- inputs: 0 ← `Bottom1`
- parms [defaults: consensus(n=3347)]: `group` = Bottom1 · `negate` = "keep" · `range` = 0 ƒ`$N` · `dir` = 0 -1 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/transform6` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../FooterHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/groupdelete3` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_01/CreateFooter/FooterConcrete` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateFooter/merge4` — `merge`
- inputs: 0 ← `FooterConcrete`; 1 ← `TopOut`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/name1` — `name`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = FooterConcrete · `name1` = FooterConcrete

#### `/HighwaySigns/HwyStyle_01/CreateFooter/normal1` — `normal`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/groupdelete6` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_01/CreateFooter/NamePack_copytopoints1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`
- parms: `class` = "primitive" · `snippet` = "s@name = "HW_Bolt";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/merge1` — `merge`
- inputs: 0 ← `groupdelete6`; 1 ← `NamePack_copytopoints1`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = @name=FooterConcrete · `class` = 3 · `color` = ƒ`ch("../../../../ConcreteColorr")` ƒ`ch("../../../../ConcreteColorg")` ƒ`ch("../../../../ConcreteColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = "@name=MetalPlateRound @name=MetalPlateSquare" · `class` = 3 · `color` = ƒ`ch("../../CreateMainTube/color1/colorr")` ƒ`ch("../../CreateMainTube/color1/colorg")` ƒ`ch("../../CreateMainTube/color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=HW_NutBolt · `class` = 3 · `color` = ƒ`ch("../../../../FooterBoltColorr")` ƒ`ch("../../../../FooterBoltColorg")` ƒ`ch("../../../../FooterBoltColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.1 0.4 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/Top1` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `Top1`
- parms [defaults: consensus(n=2149)]: `group` = Top1 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/WedgeAdjPts` — `groupcreate`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "10 11" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_01/CreateFooter/transform1` — `xform`
- inputs: 0 ← `WedgeAdjPts`
- parms [defaults: consensus(n=3618)]: `group` = WedgeAdjPts · `t` = 0 0 -0.1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/transform7` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`bbox("../TubeRadiusIn", D_ZMAX) - 0.02` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/HighwaySigns/HwyStyle_01/CreateFooter/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_01/CreateFooter/EdgeBev2` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "chamfer" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/switch1` — `switch`
- inputs: 0 ← `EdgeBev2`; 1 ← `polybevel4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/normal2` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SupportWedge

#### `/HighwaySigns/HwyStyle_01/CreateFooter/copy2` — `copyxform`
- inputs: 0 ← `attribcreate1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 9 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 ƒ`360 / ch("ncy")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/HighwaySigns/HwyStyle_01/CreateFooter/color4` — `color`
- inputs: 0 ← `copy2`
- parms: `class` = 3 · `color` = ƒ`ch("../../CreateMainTube/color1/colorr")` ƒ`ch("../../CreateMainTube/color1/colorg")` ƒ`ch("../../CreateMainTube/color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/groupdelete5` — `groupdelete`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1061)]: `group1` = EdgeBev2

#### `/HighwaySigns/HwyStyle_01/CreateFooter/merge5` — `merge`
- inputs: 0 ← `color3`; 1 ← `groupdelete5`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/copy1` — `copyxform`
- inputs: 0 ← `merge5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`ch("../../CreateMainTube/XformCreateSignWidth/tx")` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/HighwaySigns/HwyStyle_01/CreateFooter/divide1` — `divide`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/delete5` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = @name=FooterConcrete · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/delete6` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MetalPlateRound @name=MetalPlateSquare @name=SupportWedge" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_01/CreateFooter/merge6` — `merge`
- inputs: 0 ← `uvtransform2`; 1 ← `uvtransform3`

#### `/HighwaySigns/HwyStyle_01/CreateFooter/output0` — `output` [display, render]
- inputs: 0 ← `merge6`
- parms: `outputidx` = 0

#### `/HighwaySigns/HwyStyle_01/CreateFooter/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../CreateMainTube/circleMaster/scale")` · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_01/CreateFooter/TubeRadiusIn` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvlayout2` — `uvlayout::3.0`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_01/CreateFooter/uvlayout3` — `uvlayout::3.0`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

### Network `/HighwaySigns/HwyStyle_02` (22 nodes, context Sop)

- dots: __dot1 ← TrafficAttachN 0 1; __dot2 ← merge1 0 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure` — `subnet`

#### `/HighwaySigns/HwyStyle_02/MainStructure` — `null`
- inputs: 0 ← `CreateStructure`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter` — `subnet`

#### `/HighwaySigns/HwyStyle_02/FooterOut` — `null`
- inputs: 0 ← `CreateFooter`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/merge1` — `merge`
- inputs: 0 ← `MainStructure`; 1 ← `FooterOut`

#### `/HighwaySigns/HwyStyle_02/PrimarySignLib` — `AB::SignLibrary::1.0`
- nested HDA instance, locked (matches definition)
- parms: `SignLibrary` = 0 · `LibraryFile` = U:/Git/AssetBashTools/config/signs_library.csv · `SetFilter` = ƒ`chs("../../../PrimarySet")` · `ShapeFilter` = ƒ`chs("../../../PrimaryShape")` · `SizeClass` = freeway · `TracedDir` = U:/Textures/SignsSymbols/_Traced · `Sign` = ƒ`chs("../../../PrimarySign")` · `Width` = ƒ`detail("./ReadLibrary", "width", 0)` · `Thickness` = 0.006 · `Materials` = 0 · `MatFront` = ƒ`opfullpath("./matnet/SignFrontMat")` · `MatBack` = ƒ`opfullpath("./matnet/SignBackMat")` · `Info` = 0 · `InfoName` = ƒ`details("./ReadLibrary", "sign_name")` · `InfoShape` = ƒ`details("./ReadLibrary", "sign_shape")` · `InfoTexture` = ƒ`details("./ReadLibrary", "sign_texture")` · `InfoSizeSource` = ƒ`details("./ReadLibrary", "size_source")` · `InfoWarning` = ƒ`ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "")` · `InfoAspect` = ƒ`detail("./ReadLibrary", "aspect", 0)`

#### `/HighwaySigns/HwyStyle_02/reverse1` — `reverse`
- inputs: 0 ← `PrimarySignLib`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/NameTrafficFace_0` — `attribwrangle`
- inputs: 0 ← `reverse1`
- parms: `class` = "primitive" · `snippet` = "if (s@name == "SignFront") s@name = "TrafficSignFront_0";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `NameTrafficFace_0`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name · `applyattribs1` = "" · `applymethod2` = "copy" · `applyattribs2` = "" · `applymethod3` = "copy" · `applyattribs3` = ""

#### `/HighwaySigns/HwyStyle_02/SecondarySignLib` — `AB::SignLibrary::1.0`
- nested HDA instance, locked (matches definition)
- parms: `SignLibrary` = 0 · `LibraryFile` = U:/Git/AssetBashTools/config/signs_library.csv · `SetFilter` = ƒ`chs("../../../SecondarySet")` · `ShapeFilter` = ƒ`chs("../../../SecondaryShape")` · `SizeClass` = freeway · `TracedDir` = U:/Textures/SignsSymbols/_Traced · `Sign` = ƒ`chs("../../../SecondarySign")` · `Width` = ƒ`detail("./ReadLibrary", "width", 0)` · `Thickness` = 0.006 · `Materials` = 0 · `MatFront` = ƒ`opfullpath("./matnet/SignFrontMat")` · `MatBack` = ƒ`opfullpath("./matnet/SignBackMat")` · `Info` = 0 · `InfoName` = ƒ`details("./ReadLibrary", "sign_name")` · `InfoShape` = ƒ`details("./ReadLibrary", "sign_shape")` · `InfoTexture` = ƒ`details("./ReadLibrary", "sign_texture")` · `InfoSizeSource` = ƒ`details("./ReadLibrary", "size_source")` · `InfoWarning` = ƒ`ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "")` · `InfoAspect` = ƒ`detail("./ReadLibrary", "aspect", 0)`

#### `/HighwaySigns/HwyStyle_02/reverse2` — `reverse`
- inputs: 0 ← `SecondarySignLib`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/NameTrafficFace_1` — `attribwrangle`
- inputs: 0 ← `reverse2`
- parms: `class` = "primitive" · `snippet` = "if (s@name == "SignFront") s@name = "TrafficSignFront_1";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/TrafficAttachPts` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`ch("../CreateStructure/transform11/ty") * 0.5625` ƒ`-ch("../../../HwyMainSupportRadius")`

#### `/HighwaySigns/HwyStyle_02/TrafficAttachN` — `attribwrangle`
- inputs: 0 ← `TrafficAttachPts`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/SecondarySignOffset` — `xform`
- inputs: 0 ← `TrafficAttachN`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../HwyStyle_01/transform3/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `NameTrafficFace_1`; 1 ← `SecondarySignOffset`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name · `applyattribs1` = "" · `applymethod2` = "copy" · `applyattribs2` = "" · `applymethod3` = "copy" · `applyattribs3` = ""

#### `/HighwaySigns/HwyStyle_02/TrafficMerge` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `copytopoints1`; 2 ← `copytopoints2`

#### `/HighwaySigns/HwyStyle_02/TrafficSwitch` — `switch`
- inputs: 0 ← `merge1`; 1 ← `TrafficMerge`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AddTrafficSigns")`

#### `/HighwaySigns/HwyStyle_02/attribdelete1` — `attribdelete`
- inputs: 0 ← `TrafficSwitch`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly"

#### `/HighwaySigns/HwyStyle_02/transform1` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`centroid("../FooterOut", D_X)` 0 ƒ`centroid("../FooterOut", D_Z)`

#### `/HighwaySigns/HwyStyle_02/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/HighwaySigns/HwyStyle_02/CreateStructure` (176 nodes, context Sop)

- dots: __dot1 ← delete4 0 1; __dot2 ← transform12 0 1; __dot3 ← merge16 0 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../../HwyMainSupportWidth")` ƒ`ch("../../../../HwyMainSupportRadius")*2+.5` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 6

#### `/HighwaySigns/HwyStyle_02/CreateStructure/BaseOut` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin1` — `block_begin`
- inputs: 0 ← `BaseOut`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete1` — `delete`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/add1` — `add`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/groupcreate1` — `groupcreate`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=2338)]: `groupname` = "DiagLines_`detail("../foreach_begin1_metadata1", "iteration", 0)" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete2` — `delete`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3347)]: `group` = "1 3" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/add2` — `add`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/groupcreate` — `groupcreate`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=2338)]: `groupname` = "VerticalLines_`detail("../foreach_begin1_metadata1", "iteration", 0)" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge1` — `merge`
- inputs: 0 ← `groupcreate1`; 1 ← `groupcreate`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_end1` — `block_end`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete3` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = VerticalLines_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform2` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../BaseOut", D_XMAX)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete4` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge2` — `merge`
- inputs: 0 ← `transform1`; 1 ← `(__dot1)`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete5` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = DiagLines* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete6` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = DiagLines* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = "1" · `width` = 0.1 · `height` = 0.2 · `thick` = 0.02 · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`; 1 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_end2` — `block_end`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin3` — `block_begin`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform6` — `xform`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = ƒ`ch("../MetalExtrusionMaker1/height")*0.5` ƒ`-ch("../MetalExtrusionMaker2/height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MetalExtrusionMaker2` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = "1" · `width` = 0.05 · `height` = 0.1 · `thick` = 0.014 · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/sweep2` — `sweep::2.0`
- inputs: 0 ← `transform6`; 1 ← `MetalExtrusionMaker2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `addendcapsgroup` = "on" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_end3` — `block_end`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform3` — `xform`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform5` — `xform`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform4` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../MetalExtrusionMaker1/height")*0.5` 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge3` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MetalExtrusionMaker3` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `axis` = "2" · `pivot` = "2" · `width` = ƒ`ch("../MetalExtrusionMaker1/width")` · `height` = ƒ`ch("../MetalExtrusionMaker1/height")` · `thick` = ƒ`ch("../MetalExtrusionMaker1/thick")` · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform7` — `xform`
- inputs: 0 ← `MetalExtrusionMaker3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 -1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../InteriorStructureOut", D_XMIN)` ƒ`bbox("../InteriorStructureOut", D_YMAX)` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/InteriorStructureOut` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/reverse1` — `reverse`
- inputs: 0 ← `transform8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../InteriorStructureOut", D_XSIZE)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/mirror1` — `mirror`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/HighwaySigns/HwyStyle_02/CreateStructure/UpperMainSupports` — `null`
- inputs: 0 ← `mirror1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge4` — `merge`
- inputs: 0 ← `UpperMainSupports`; 1 ← `InteriorStructureOut`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/EdgeBev1` — `groupcreate`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform9` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../../HwyMainSupportRadius")+ch("../MetalExtrusionMaker2/width")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/mirror2` — `mirror`
- inputs: 0 ← `transform9`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/HighwaySigns/HwyStyle_02/CreateStructure/connectivity1` — `connectivity`
- inputs: 0 ← `mirror2`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `uvunwrap1`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_end4` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end4`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.5 0.5 0.5 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.75 0.75 0.75 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`, `vex_strictvariables`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateStructure/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/switch2` — `switch`
- inputs: 0 ← `groupdelete1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/normal1` — `normal`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = id · `primdel` = class · `dtldel` = *

#### `/HighwaySigns/HwyStyle_02/CreateStructure/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../../HwyMainSupportRadius")` · `order` = 2 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform12` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../HwyMainSupportHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform15` — `xform`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../HwyMainSupportRadius")*2` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform16` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform17` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../../HwyMainSupportRadius")*2` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/switch1` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `transform15`; 2 ← `transform17`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../SingleSignPosition")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SetZone_MainSupport` — `attribwrangle`
- inputs: 0 ← `switch1`
- parms: `class` = "primitive" · `snippet` = "s@name = "MainSupport";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainSupport` — `null`
- inputs: 0 ← `SetZone_MainSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform11` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MainSupport", D_YMIN)-ch("../polyextrude8/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge5` — `merge`
- inputs: 0 ← `circle1`; 1 ← `transform11`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/skin1` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/reverse2` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/uvtexture1` — `texture`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SetZone_MainPoleSupport` — `attribwrangle`
- inputs: 0 ← `convert1`
- parms: `class` = "primitive" · `snippet` = "s@name = "MainSupport";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainPoleSupport` — `null`
- inputs: 0 ← `SetZone_MainPoleSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignsOut

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform18` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMAX`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform19` — `xform`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../MainSupport", D_X)` ƒ`centroid("../MainSupport", D_Y)` ƒ`-bbox("../MainSupport", D_ZSIZE)*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/mirror3` — `mirror`
- inputs: 0 ← `transform19`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/HighwaySigns/HwyStyle_02/CreateStructure/switch3` — `switch`
- inputs: 0 ← `transform19`; 1 ← `mirror3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainSupport2` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge6` — `merge`
- inputs: 0 ← `MainPoleSupport`; 1 ← `MainSupport`; 2 ← `MainSupport2`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SignsFinalIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignsFinalOut

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainStructureIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainStructureOut

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge13` — `merge`
- inputs: 0 ← `SignsFinalIn`; 1 ← `MainStructureIn`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/divide1` — `divide`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/divide2` — `divide`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polydoctor1` — `polydoctor`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/clean1` — `clean`
- inputs: 0 ← `polydoctor1`
- parms: `degentol` = 0.0001 · `make_manifold` = "on" · `delete_small` = "off" · `prim_count` = 4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/groupdelete2` — `groupdelete`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateStructure/output0` — `output`
- inputs: 0 ← `groupdelete2`
- parms: `outputidx` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns` — `subnet`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SignsOut` — `null`
- inputs: 0 ← `CreateSigns`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainSupport

#### `/HighwaySigns/HwyStyle_02/CreateStructure/bound1` — `bound`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound1`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete7` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete8` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete9` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude6/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../polyextrude6/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/reverse3` — `reverse`
- inputs: 0 ← `polyextrude7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge7` — `merge`
- inputs: 0 ← `reverse3`; 1 ← `delete8`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = ƒ`ch("../polyextrude2/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide1 · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/knife1` — `knife`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform21` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `group` = extrudeSide · `t` = ƒ`-ch("../transform22/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/knife2` — `knife`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge8` — `merge`
- inputs: 0 ← `knife2`; 1 ← `transform21`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/knife3` — `knife`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform22` — `xform`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=3618)]: `group` = extrudeSide · `t` = 0.02 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/knife4` — `knife`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge9` — `merge`
- inputs: 0 ← `transform22`; 1 ← `knife4`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform23` — `xform`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/LeftSideOut` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform24` — `xform`
- inputs: 0 ← `transform23`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../LeftSideOut", D_XMAX)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge10` — `merge`
- inputs: 0 ← `transform24`; 1 ← `LeftSideOut`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform25` — `xform`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform25`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MetalSides` — `null`
- inputs: 0 ← `fuse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/DissolveEdgeGrp1` — `groupcreate`
- inputs: 0 ← `MetalSides`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.01 ƒ`bbox("../MetalSides", D_YSIZE)+1` ƒ`bbox("../MetalSides", D_ZSIZE)+1` · `t` = 0 ƒ`centroid("../MetalSides", D_Y)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateStructure/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `DissolveEdgeGrp1`
- parms [defaults: consensus(n=160)]: `group` = DissolveEdgeGrp1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform26` — `xform`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform27` — `xform`
- inputs: 0 ← `transform26`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../MainSupport", D_XMAX)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform28` — `xform`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform29` — `xform`
- inputs: 0 ← `transform28`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../MainSupport", D_XMIN)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge11` — `merge`
- inputs: 0 ← `transform27`; 1 ← `transform29`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainStructureIN1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainStructurePreOut

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete10` — `delete`
- inputs: 0 ← `MainStructureIN1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=SignBack @name=SignFront @name=WhiteReflective" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge12` — `merge`
- inputs: 0 ← `delete10`; 1 ← `(__dot3)`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/connectivity2` — `connectivity`
- inputs: 0 ← `merge12`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_begin5_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end5

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `foreach_begin5`; 1 ← `foreach_begin5_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/IN10` — `null`
- inputs: 0 ← `attribwrangle3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `IN10`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/switch_UE_Attributes8` — `switch`
- inputs: 0 ← `IN10`; 1 ← `attribwrangle13`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/foreach_end5` — `block_end`
- inputs: 0 ← `switch_UE_Attributes8`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribdelete3` — `attribdelete`
- inputs: 0 ← `merge6`
- parms: `primdel` = "profile_area profile_loop"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainStructurePreOut` — `null` [display, render]
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete11` — `delete`
- inputs: 0 ← `MainStructurePreOut`
- parms [defaults: consensus(n=3347)]: `group` = "@name=SignBack @name=SignFront @name=WhiteReflective" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `foreach_end5`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.4 0.4 0.4 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.8 0.8 0.8 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`, `vex_strictvariables`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("sizey")` ƒ`bbox("../MainSupport", D_ZSIZE)` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/HighwaySigns/HwyStyle_02/CreateStructure/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform30` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform31` — `xform`
- inputs: 0 ← `transform30`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MainSupport", D_YMIN)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform32` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform33` — `xform`
- inputs: 0 ← `transform32`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MainSupport", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../../../HwyMainSupportRadius")` · `order` = 2 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform35` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../BottomPoleSupport", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/BottomPoleSupport` — `null`
- inputs: 0 ← `transform31`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/TopPoleSupport` — `null`
- inputs: 0 ← `transform33`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/transform36` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../TopPoleSupport", D_YMIN)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge14` — `merge`
- inputs: 0 ← `transform35`; 1 ← `transform36`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/skin2` — `skin`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/reverse4` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/uvtexture2` — `texture`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/convert2` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainPoleSupport1` — `null`
- inputs: 0 ← `convert2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SetZone_MainPoleSupport1` — `attribwrangle`
- inputs: 0 ← `MainPoleSupport1`
- parms: `class` = "primitive" · `snippet` = "s@name = "MainSupport";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SetZone_BottomPoleSupport` — `attribwrangle`
- inputs: 0 ← `BottomPoleSupport`
- parms: `class` = "primitive" · `snippet` = "s@name = "MetalPlateSquare";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SetZone_TopPoleSupport` — `attribwrangle`
- inputs: 0 ← `TopPoleSupport`
- parms: `class` = "primitive" · `snippet` = "s@name = "MetalPlateSquare";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge15` — `merge`
- inputs: 0 ← `SetZone_MainPoleSupport1`; 1 ← `SetZone_BottomPoleSupport`; 2 ← `SetZone_TopPoleSupport`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SetZone_merge11` — `attribwrangle`
- inputs: 0 ← `merge11`
- parms: `class` = "primitive" · `snippet` = "s@name = "SignPlatformMetal";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/merge16` — `merge`
- inputs: 0 ← `SetZone_merge11`; 1 ← `merge15`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribdelete2` — `attribdelete`
- parms: `ptdel` = id · `primdel` = class

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribpromote1` — `attribpromote`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/delete12` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/IN11` — `null`
- inputs: 0 ← `delete11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle14` — `attribwrangle`
- inputs: 0 ← `IN11`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/switch_UE_Attributes9` — `switch`
- inputs: 0 ← `IN11`; 1 ← `attribwrangle14`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/SignsFinalOut` — `null`
- inputs: 0 ← `switch_UE_Attributes9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribwrangle4`
- parms: `ptdel` = id · `primdel` = class

#### `/HighwaySigns/HwyStyle_02/CreateStructure/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/MainStructureOut` — `null`
- inputs: 0 ← `attribpromote2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns` (37 nodes, context Sop)


#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/SignHighway1` — `AB::SignHighway::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `MaterialStyle` = ƒ`ch("../../../../../MaterialStyle")` · `HwySignWidth` = ƒ`point("../foreach_Signs", 0, "SignWidth", 0)` · `HwySignHeight` = ƒ`point("../foreach_Signs", 0, "SignHeight", 0)` · `MetalSupportColor` = ƒ`ch("../../../../../MetalSupportColorr")` ƒ`ch("../../../../../MetalSupportColorg")` ƒ`ch("../../../../../MetalSupportColorb")` · `SignBackColor` = ƒ`ch("../../../../../SignBackColorr")` ƒ`ch("../../../../../SignBackColorg")` ƒ`ch("../../../../../SignBackColorb")` · `SignFrontColor` = ƒ`ch("../../../../../SignFrontColorr")` ƒ`ch("../../../../../SignFrontColorg")` ƒ`ch("../../../../../SignFrontColorb")` · `WhiteReflectiveColor` = ƒ`ch("../../../../../WhiteReflectiveColorr")` ƒ`ch("../../../../../WhiteReflectiveColorg")` ƒ`ch("../../../../../WhiteReflectiveColorb")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/transform3` — `xform`
- inputs: 0 ← `SignHighway1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../../../HwyMainSupportWidth")` · `points` = 2 · `order` = 4

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/resample1` — `resample`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../../NumOfHwySigns")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/NoisePts` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1` — `attribvop`
- inputs: 0 ← `NoisePts`
- parms [defaults: consensus(n=121)]: `bindgroup` = NoisePts · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = 2 · `offset` = 13.6 0 0
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `amp`, `offset`, `vex_strictvariables`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/carve1` — `carve`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/primitive1` — `primitive`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=73)]: `s` = 0.85 0.85 0.85 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/transform7` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../polyextrude1/translatey")*0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/SignShapesIn` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/foreach_begin1` — `block_begin`
- inputs: 0 ← `SignShapesIn`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = SignWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = SignHeight · `value2v` = ƒ`bbox("../IN", D_YSIZE)` 0 0 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/transform2` — `xform`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/foreach_Signs` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform4`; 1 ← `foreach_Signs`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/foreach_Signs_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_Signs_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_Signs · `templatepath` = ../foreach_Signs

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "SignHeight SignWidth id" · `dtldel` = *

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/delete3` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/uvwlayout1` — `uvlayout::3.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/switch1` — `switch`
- inputs: 0 ← `delete3`; 1 ← `uvwlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/delete4` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = @name=SignFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/switch2` — `switch`
- inputs: 0 ← `delete4`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../AddUVLayout")`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=301)]: `t` = 5 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/merge1` — `merge`
- inputs: 0 ← `uvtransform1`; 1 ← `uvtransform2`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/output0` — `output`
- inputs: 0 ← `attribdelete2`
- parms: `outputidx` = 0

### Network `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1` (8 nodes, context Vop)


#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `pointdef` = 8.1 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.603 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 2 ← `offset`; 3 ← `amp`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `offset` = 8.1 0 0 · `amp` = 0.603 · `rough` = 1

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `aanoise1`

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

### Network `/HighwaySigns/HwyStyle_02/CreateFooter` (72 nodes, context Sop)

- dots: __dot1 ← TopOut 0 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../HwyMainSupportRadius")*2` · `order` = 2 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_02/CreateFooter/reverse1` — `reverse`
- inputs: 0 ← `circle3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../MetalPlateThickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/bound1` — `bound`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0 0.1 · `maxpad` = 0.1 0 0.1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/transform3` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../../MetalPlateBevelSize")` · `filletshape` = ƒ`ch("../../../../MetalPlateBevelShape")` · `divisions` = ƒ`ch("../../../../MetalPlateBevelDivs")`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateFooter/MetalPlateRound` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "edges" · `offset` = ƒ`ch("../polybevel3/offset")` · `filletshape` = "round" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/MetalPlateSquare` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateFooter/merge3` — `merge`
- inputs: 0 ← `MetalPlateRound`; 1 ← `MetalPlateSquare`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/HighwaySigns/HwyStyle_02/CreateFooter/transform4` — `xform`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = MetalPlateSquare · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/Top` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/delete2` — `delete`
- inputs: 0 ← `Top`
- parms [defaults: consensus(n=3347)]: `group` = Top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/transform5` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform5`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = ƒ`ch("../../../../MetalPlateFinalScale")` · `sepparm3` =  · `BoltHeight` = ƒ`ch("../../../../MetalPlateBoltHeight")` · `BoltResolution` = ƒ`ch("../../../../MetalPlateBoltResolution")` · `WasherThickness` = ƒ`ch("../../../../MetalPlateWasherThickness")` · `WasherResolution` = ƒ`ch("../../../../MetalPlateWasherResolution")` · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/HighwaySigns/HwyStyle_02/CreateFooter/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name · `pack` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/TopOut` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/delete3` — `delete`
- inputs: 0 ← `TopOut`
- parms [defaults: consensus(n=3347)]: `group` = MetalPlateSquare · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/Bottom1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/delete4` — `delete`
- inputs: 0 ← `Bottom1`
- parms [defaults: consensus(n=3347)]: `group` = Bottom1 · `negate` = "keep" · `range` = 0 ƒ`$N` · `dir` = 0 -1 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/transform6` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../FooterHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/groupdelete3` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateFooter/FooterConcrete` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateFooter/merge4` — `merge`
- inputs: 0 ← `FooterConcrete`; 1 ← `TopOut`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/name1` — `name`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = FooterConcrete · `name1` = FooterConcrete

#### `/HighwaySigns/HwyStyle_02/CreateFooter/normal1` — `normal`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/groupdelete6` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateFooter/NamePack_copytopoints1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`
- parms: `class` = "primitive" · `snippet` = "s@name = "HW_Bolt";" · `bindings` = 0 · `groupbindings` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/merge1` — `merge`
- inputs: 0 ← `groupdelete6`; 1 ← `NamePack_copytopoints1`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `group` = @name=FooterConcrete · `class` = 3 · `color` = ƒ`ch("../../../../ConcreteColorr")` ƒ`ch("../../../../ConcreteColorg")` ƒ`ch("../../../../ConcreteColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = "@name=MetalPlateRound @name=MetalPlateSquare" · `class` = 3 · `color` = ƒ`ch("../../../../MetalColorr")` ƒ`ch("../../../../MetalColorg")` ƒ`ch("../../../../MetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=HW_NutBolt · `class` = 3 · `color` = ƒ`ch("../../../../FooterBoltColorr")` ƒ`ch("../../../../FooterBoltColorg")` ƒ`ch("../../../../FooterBoltColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.1 0.4 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/Top1` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `Top1`
- parms [defaults: consensus(n=2149)]: `group` = Top1 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/WedgeAdjPts` — `groupcreate`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "10 11" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/HighwaySigns/HwyStyle_02/CreateFooter/transform1` — `xform`
- inputs: 0 ← `WedgeAdjPts`
- parms [defaults: consensus(n=3618)]: `group` = WedgeAdjPts · `t` = 0 0 -0.1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/transform7` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`ch("../../../../HwyMainSupportRadius")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/HighwaySigns/HwyStyle_02/CreateFooter/groupdelete4` — `groupdelete`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/HighwaySigns/HwyStyle_02/CreateFooter/EdgeBev2` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "chamfer" · `divisions` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/switch1` — `switch`
- inputs: 0 ← `EdgeBev2`; 1 ← `polybevel4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/normal2` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SupportWedge

#### `/HighwaySigns/HwyStyle_02/CreateFooter/copy2` — `copyxform`
- inputs: 0 ← `attribcreate1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 9 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 ƒ`360 / ch("ncy")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/HighwaySigns/HwyStyle_02/CreateFooter/color4` — `color`
- inputs: 0 ← `copy2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../MetalSupportColorr")` ƒ`ch("../../../../MetalSupportColorg")` ƒ`ch("../../../../MetalSupportColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/groupdelete5` — `groupdelete`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1061)]: `group1` = EdgeBev2

#### `/HighwaySigns/HwyStyle_02/CreateFooter/merge5` — `merge`
- inputs: 0 ← `color3`; 1 ← `groupdelete5`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/divide1` — `divide`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/delete5` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = @name=FooterConcrete · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/delete6` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=MetalPlateRound @name=MetalPlateSquare @name=SupportWedge" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = 1 1 1

#### `/HighwaySigns/HwyStyle_02/CreateFooter/merge6` — `merge`
- inputs: 0 ← `uvtransform2`; 1 ← `uvtransform3`

#### `/HighwaySigns/HwyStyle_02/CreateFooter/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge6`
- parms: `dtldel` = "coverage numnonpacked"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/fuse1` — `fuse::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/clean1` — `clean`
- inputs: 0 ← `fuse1`
- parms: `fusepts` = "on" · `make_manifold` = "on"

#### `/HighwaySigns/HwyStyle_02/CreateFooter/output0` — `output` [display, render]
- inputs: 0 ← `clean1`
- parms: `outputidx` = 0

#### `/HighwaySigns/HwyStyle_02/CreateFooter/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../CreateMainTube/circleMaster/scale")` · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/HighwaySigns/HwyStyle_02/CreateFooter/TubeRadiusIn` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/PrincipledMaterials` (3 nodes, context Sop)


#### `/PrincipledMaterials/material1` — `material` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 11 · `group1` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=Ibeams @name=LightPipe @name=MainSupport @name=MetalPlateRound @name=MetalPlateSquare @name=SignBack @name=SignPlatform @name=SupportBracket @name=SupportWedge @name=SignMetal @name=HorizontalSupportsMetal @name=LightPipeMetal @name=PlatformSupportsMetal @name=SignPlatformMetal @name=VerticalSupportsMetal @name="LightCasing"" · `shop_materialpath1` = ../mats/MetalGalvanized_01 · `group2` = @name=FooterConcrete · `shop_materialpath2` = ../mats/Concrete_01 · `group3` = @name=LightEmit · `shop_materialpath3` = ../mats/Emit · `group4` = @name=SignFront_0 · `shop_materialpath4` = ../mats/SignShape_001 · `group5` = @name=SignFront_1 · `shop_materialpath5` = ../mats/SignShape_002 · `group6` = @name=SignFront_2 · `shop_materialpath6` = ../mats/SignShape_003 · `group7` = @name=SignFront_3 · `shop_materialpath7` = ../mats/SignShape_004 · `group8` = @name=WhiteReflective · `shop_materialpath8` = ../mats/WhiteReflective

#### `/PrincipledMaterials/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/PrincipledMaterials/mats` — `matnet`

### Network `/PrincipledMaterials/mats` (13 nodes, context Vop)


#### `/PrincipledMaterials/mats/SignShape_001` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0 0.137 0.064 · `basecolor_usePointColor` = "off" · `ior` = 1.1 · `rough` = 0.8 · `reflect` = 0.1 · `diffuse_folder_14_3` = 0 · `emitcolor_useTexture` = "on" · `emitcolor_texture` = op:`opfullpath('../../ImageProcessing/SignShape_001')` · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/texture1` — `texture::2.0`
- parms: `signature` = default · `map` = op:`opfullpath('../../ImageProcessing/SignMetalBaseColor')`

#### `/PrincipledMaterials/mats/MetalGalvanized_01` — `principledshader::2.0`
- inputs: 1 ← `texture1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePackedColor` = "on" · `rough` = 0.45 · `metallic` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Galvanized_01_basecolor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Metal_Galvanized_01_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Galvanized_01_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/PrincipledMaterials/mats/Emit` — `principledshader::2.0`
- inputs: 27 ← `surfacecolor1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `ior` = 1.74 · `rough` = 0 · `emitint` = 2 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/Concrete_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.98 · `metallic` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Concrete_Plain_baseColor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Concrete_Plain_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Concrete_Plain_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/SignShape_002` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = ƒ`ch("../SignShape_001/basecolorr")` ƒ`ch("../SignShape_001/basecolorg")` ƒ`ch("../SignShape_001/basecolorb")` · `basecolor_usePointColor` = "off" · `ior` = 1.1 · `rough` = ƒ`ch("../SignShape_001/rough")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/SignShape_003` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = ƒ`ch("../SignShape_001/basecolorr")` ƒ`ch("../SignShape_001/basecolorg")` ƒ`ch("../SignShape_001/basecolorb")` · `basecolor_usePointColor` = "off" · `ior` = 1.1 · `rough` = ƒ`ch("../SignShape_001/rough")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/SignShape_004` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = ƒ`ch("../SignShape_001/basecolorr")` ƒ`ch("../SignShape_001/basecolorg")` ƒ`ch("../SignShape_001/basecolorb")` · `ior` = 1.1 · `rough` = ƒ`ch("../SignShape_001/rough")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0 · `RustStyle` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`, `RustStyle`

#### `/PrincipledMaterials/mats/WhiteReflective` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `retrofalloff`, `retrogain`

#### `/PrincipledMaterials/mats/TrafficSign_001` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_SIGNS/`chs("../../../HighwaySigns/HwyStyle_01/PrimarySignLib/InfoTexture")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/TrafficSign_002` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_SIGNS/`chs("../../../HighwaySigns/HwyStyle_01/SecondarySignLib/InfoTexture")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01` (34 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/uv` — `uvcoords::2.0`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = convexity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "on" · `exportcontext` = surface

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.45 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Galvanized_01_basecolor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Metal_Galvanized_01_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Galvanized_01_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on" · `uvscale` = 1 ƒ`ch("uvscale1")`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.4 · `destmax` = 0.65

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePointColor` = "off" · `rough` = 0.65 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_WornAnvilIron_2k_alb.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_WornAnvilIron_2k_n.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = RustStyle · `parmlabel` = "Rust Style" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.708

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.1 · `destmin` = 0.2 · `destmax` = 1

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.354

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/add1` — `add`
- inputs: 0 ← `fit3`; 1 ← `pow1`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `add1`; 2 ← `pow1`; 3 ← `fit3`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `MechanicalsMetal` (out 2); 1 ← `principledshader1` (out 2); 2 ← `switch1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/PrincipledMaterials/mats/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

### Network `/PrincipledMaterials/mats/WhiteReflective` (14 nodes, context Vop)


#### `/PrincipledMaterials/mats/WhiteReflective/surface_globals` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/PrincipledMaterials/mats/WhiteReflective/displacement_globals` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = displace

#### `/PrincipledMaterials/mats/WhiteReflective/surface_output` — `output`
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipledMaterials/mats/WhiteReflective/displacement_output` — `output`
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/PrincipledMaterials/mats/WhiteReflective/Gain` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = retrogain · `parmlabel` = "Retro Gain" · `parmtype` = "float" · `floatdef` = 1.6 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipledMaterials/mats/WhiteReflective/NormalizeN` — `normalize`
- inputs: 0 ← `surface_globals` (out 8)

#### `/PrincipledMaterials/mats/WhiteReflective/NormalizeI` — `normalize`
- inputs: 0 ← `surface_globals` (out 5)

#### `/PrincipledMaterials/mats/WhiteReflective/FacingDot` — `dot`
- inputs: 0 ← `NormalizeN`; 1 ← `NormalizeI`
- parms [defaults: consensus(n=2)]: `signature` = default · `vec1` = 1 0 0 · `vec2` = 0 1 0 · `vec1_c` = 1 0 0 · `vec2_c` = 0 1 0 · `vec1_uv` = 1 0 0 · `vec2_uv` = 0 1 0 · `vec1_uc` = 1 0 0 · `vec2_uc` = 0 1 0

#### `/PrincipledMaterials/mats/WhiteReflective/FacingAbs` — `abs`
- inputs: 0 ← `FacingDot`
- parms [defaults: consensus(n=7)]: `signature` = default · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/PrincipledMaterials/mats/WhiteReflective/Falloff` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = retrofalloff · `parmlabel` = "Retro Falloff" · `parmtype` = "float" · `floatdef` = 2.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/PrincipledMaterials/mats/WhiteReflective/RetroFalloff` — `pow`
- inputs: 0 ← `FacingAbs`; 1 ← `Falloff`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/PrincipledMaterials/mats/WhiteReflective/RetroGain` — `multiply`
- inputs: 0 ← `Gain`; 1 ← `RetroFalloff`

#### `/PrincipledMaterials/mats/WhiteReflective/Sheeting` — `principledshader::2.0`
- inputs: 28 ← `RetroGain`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.85 0.85 0.85 · `rough` = 0.25 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/PrincipledMaterials/mats/WhiteReflective/output_collect` — `collect`
- inputs: 0 ← `Sheeting`; 1 ← `displacement_output`
- parms [defaults: consensus(n=28)]: `inputnum` = 2

### Network `/UnrealMaterials` (7 nodes, context Sop)


#### `/UnrealMaterials/UE_MAT_Conctete` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = @name=FooterConcrete · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/UnrealMaterials/UE_MAT_MetalStructure` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Conctete`
- parms [defaults: consensus(n=1005)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=Ibeams @name=MainSupport @name=MetalPlateRound @name=MetalPlateSquare @name=SignBack @name=SupportBracket @name=SupportWedge @name=HorizontalSupportsMetal @name=LightCasing @name=LightPipe @name=LightPipeMetal @name=PlatformSupportsMetal @name=SignMetal @name=SignPlatformMetal @name=VerticalSupportsMetal" · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/Metals/MAT_Metal_Painted_White_01.MAT_Metal_Painted_White_01'

#### `/UnrealMaterials/UE_MAT_material1` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_MetalStructure`
- parms [defaults: consensus(n=1005)]: `group` = @name=FooterConcrete · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/Buildings/MI_Concrete_01.MI_Concrete_01'

#### `/UnrealMaterials/UE_MAT_HighwaySignFront` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_material1`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignFront · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/Metals/MAT_Metal_Painted_Green_02.MAT_Metal_Painted_Green_02'

#### `/UnrealMaterials/UE_MAT_RetroReflective` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_HighwaySignFront`
- parms [defaults: consensus(n=1005)]: `group` = @name=WhiteReflective · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Road_Creator_Pro/Materials/Road_Signs/MI_Sign_Destination_Retro-Reflective.MI_Sign_Destination_Retro-Reflective'

#### `/UnrealMaterials/UE_MAT_LightEmit` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_RetroReflective`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Road_Creator_Pro/Materials/Road_Signs/MI_Sign_Destination_Retro-Reflective.MI_Sign_Destination_Retro-Reflective'

#### `/UnrealMaterials/output0` — `output` [display, render]
- inputs: 0 ← `UE_MAT_LightEmit`
- parms: `outputidx` = 0

### Network `/NoMaterials` (1 nodes, context Sop)


#### `/NoMaterials/output0` — `output` [display, render]
- inputs: 0 ← `(0)`
- parms: `outputidx` = 0

### Network `/Cops` (5 nodes, context Sop)


#### `/Cops/cops` — `copnet`
- parms [defaults: consensus(n=4)]: `usecoppath` = "off" · `coppath` = "" · `singleoutput` = "on" · `useinput` = "off" · `output` = 0 · `plane` = "xy" · `docompile` = "off" · `outputapexgraph` = "off" · `setres` = "on" · `res` = 2048 2048 · `resmenu` = "none" · `setpixelscale` = "off" · `pixelscale` = 2 · `setborder` = "off" · `border` = "wrap" · `setprecision` = "off" · `precision` = "b32" · `setcanvas` = "off" · `canvassource` = "camera" · `camera` = "" · `plane_orient` = "xy" · `plane_size` = 1 1 · `plane_t` = 0 0 0 · `plane_r` = 0 0 0 · `plane_scale` = 1 · `setvistile` = "off" · `vistile` = 3 · `setudim` = "off" · `udim` = 1001 · `setudimlist` = "off" · `udimlistsource` = "explicit" · `udimlist` = 1001 · `udimlistgeo` = "" · `udimlistattrib` = UDIM_list

#### `/Cops/CopyUVtoUV2` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `class` = "vertex" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Cops/AtlasLayout` — `uvlayout::3.0`
- inputs: 0 ← `CopyUVtoUV2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv2 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/Cops/OutToCops` — `null` [display, render]
- inputs: 0 ← `AtlasLayout`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Cops/output0` — `output`
- inputs: 0 ← `OutToCops`
- parms: `outputidx` = 0

### Network `/Cops/cops` (5 nodes, context Cop)


#### `/Cops/cops/SourceGeo` — `sopimport` [render]
- parms [defaults: consensus(n=3)]: `usesoppath` = "on" · `soppath` = ../../OutToCops

#### `/Cops/cops/Canvas` — `constant` [display]
- parms [defaults: consensus(n=1)]: `signature` = auto · `mask` = 1 · `scopergba` = 15 · `f1` = 1 · `f2` = 1 1 · `f3` = 1 1 1 · `f4` = 1 1 1 1

#### `/Cops/cops/RasterSetup` — `rasterizesetup`
- inputs: 0 ← `SourceGeo`
- parms: `space` = "uv" · `orient` = "yup" · `fit` = "none" · `uvattrib` = uv2

#### `/Cops/cops/RasterGeo` — `rasterizegeo`
- inputs: 0 ← `Canvas`; 1 ← `RasterSetup`
- parms [defaults: consensus(n=2)]: `quicksetup` = "menu" · `resetorig` = "off" · `border` = "auto" · `depthmode` = "min" · `faceculling` = "noculling" · `attributes` = 4 · `name1` = intrinsic:alpha · `attribmenu1` = 0 · `outtype1` = "float" · `optional1` = "off" · `f1_def1` = 1 · `f2_def1` = 1 1 · `f3_def1` = 1 1 1 · `f4_def1` = 1 1 1 1 · `i_def1` = 0 · `name2` = intrinsic:alpha · `attribmenu2` = 0 · `outtype2` = "float" · `optional2` = "off" · `f1_def2` = 1 · `f2_def2` = 1 1 · `f3_def2` = 1 1 1 · `f4_def2` = 1 1 1 1 · `i_def2` = 0 · `name3` = P · `attribmenu3` = 0 · `outtype3` = "vector3" · `optional3` = "off" · `f1_def3` = 1 · `f2_def3` = 1 1 · `f3_def3` = 1 1 1 · `f4_def3` = 1 1 1 1 · `i_def3` = 0 · `name4` = N · `attribmenu4` = 0 · `outtype4` = "vector3" · `optional4` = "off" · `f1_def4` = 1 · `f2_def4` = 1 1 · `f3_def4` = 1 1 1 · `f4_def4` = 1 1 1 1 · `i_def4` = 0

#### `/Cops/cops/Masks` — `wrangle`
- inputs: 0 ← `RasterGeo`
- parms [defaults: consensus(n=1)]: `vexsnippet` = <code below> · `vex_exportlist` = "upface downface height" · `vex_strict` = "off" · `vex_cwdpath` = "" · `vex_outputmask` = * · `cablerenamebylabel` = "off" · `aovs` = 1 · `type1` = "vector4" · `layer1` = P · `geoinput1` = 1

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
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../circle1/scale")*2` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LightTop · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = LightTop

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
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = Emit · `newname1` = LightEmit · `conflict1` = "warn"

#### `/Parts/LightSign_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.03 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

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

#### `/Parts/LightSign_001/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Parts/LightSign_001/output0` — `output` [display, render]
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

## Code (wrangles, Python, multi-line strings) in full

### `/HighwaySigns/HwyStyle_01/CreateSigns/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/HighwaySigns/HwyStyle_02/TrafficAttachN` · `snippet` (attribwrangle)
```c
v@N  = set(0, 0, -1);
v@up = set(0, 1, 0);
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle3` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle13` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/attribwrangle14` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/Cops/CopyUVtoUV2` · `snippet` (attribwrangle)
```c
// keep uv for artwork; uv2 is the aging atlas
v@uv2 = v@uv;
```

### `/Cops/cops/Masks` · `vexsnippet` (wrangle)
```c
// masks in atlas space, from the baked world normal and position
@upface   = clamp(@N.y, 0, 1);
@downface = clamp(-@N.y, 0, 1);
@height   = @P.y;
```
