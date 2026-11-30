# StreetSignGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.StreetSignGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/StreetSignGenerator_3.0/AB_8_8Sop_1StreetSignGenerator_8_83.0`
- operator: `AB::StreetSignGenerator::3.0` label "AB Street Signs"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `Contents.gz`, `CreateScript`, `InternalFileOptions`, `IconSVG`, `ExtraFileOptions`, `HDA_SignMaker.svg`
- node count (incl. root, excl. locked nested HDA contents): 182
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` USD
- `AddUVLayout` "UV Layout" toggle · default `0`
- `AddLightmapUVs` "Add Lightmaps" toggle · default `0`
- `DCCEngine` "Engine" ordinal · default `0` · hidewhen `{ AddLightmapUVs != 1 }` · menu: 0 `0` Unreal Engine, 1 `1` Unity, 2 `2` USD
- `VisUVs` "UV Quickshade" toggle · default `0`
- `AddNameAndPack` "Name & Pack" toggle · default `0`
- `DelMatPaths` "Delete Material Paths" toggle · default `0`
- `ColorMaterialID` "Material ID Color" toggle · default `0`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `second_angle_translater` "Translate Scalar" float · default `0.5` · range `0 2` · invisible `yes`
- `st_pole_shape` "Pole Shape" ordinal · default `0` · menu: 0 `0` Round Pole, 1 `1` Square Pole, 2 `2` Square Pole Holes
- `pole_thick` "Pole Thickness" float · default `0.1` · range `0.01 1`
- `pole_hgt` "Pole Height" float · default `3` · range `0.01 6`
- `sepparm18` "" separator · default ``
- `labelparm4` "Primary Sign Options" label · default `Primary Sign OptionsPrimary Sign Options`
- `PrimarySignScale` "Primary Sign Scale" float · default `0.75` · range `0.0001 2`
- `SecondarySignRotateY2` "Rotate Y" float · default `0` · range `-180 180`
- `AddFrontBolts` "Add Front Bolts" toggle · default `1`
- `labelparm5` "Secondary Sign Options" label · default `Secondary Sign Options`
- `AddSecondSign` "Add Second Sign" toggle · default `1`
- `SecondarySignScale` "Secondary Sign Scale" float · default `0.5` · range `0 2`
- `PrimarySignRotateY` "Rotate Y" float · default `0` · range `-180 180`
- `LibraryFile` "Library File" file · default `$ASSETBASH/config/signs_library.csv`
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
  - `PrimarySign` "Sign" string · default `X01A01` · scripted menu: `import csv, hou node = kwargs["node"] try:     path = hou.text.expandString(node.evalParm("LibraryFile"))     want_set = node.evalParm("PrimarySet")     want_shape = node.evalParm("PrimaryShape")     out = []     with open(path, encoding="utf-8") as fh:         for r in csv.DictReader(fh):             if want_set != "Any" and r["set"] != want_set:                 continue             if want_shape`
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
  - `SecondarySign` "Sign" string · default `X01A03` · scripted menu: `import csv, hou node = kwargs["node"] try:     path = hou.text.expandString(node.evalParm("LibraryFile"))     want_set = node.evalParm("SecondarySet")     want_shape = node.evalParm("SecondaryShape")     out = []     with open(path, encoding="utf-8") as fh:         for r in csv.DictReader(fh):             if want_set != "Any" and r["set"] != want_set:                 continue             if want_s`
- `SignThickness` "Sign Thickness" float · default `0.004` · range `0.001 0.05`

## Node type census

`xform` 27, `merge` 14, `null` 13, `switch` 13, `groupcreate` 8, `skin` 7, `attribcreate::2.0` 7, `attribwrangle` 6, `convert` 5, `object_merge` 5, `subnet` 4, `reverse` 4, `copytopoints::2.0` 4, `fuse::2.0` 4, `boolean::2.0` 4, `uvunwrap` 4, `output` 3, `carve` 3, `uvflatten::3.0` 3, `material` 3, `line` 3, `principledshader::2.0` 3, `circle` 2, `resample` 2, `normal` 2, `groupdelete` 2, `polybevel::3.0` 2, `grid` 2, `polyextrude::2.0` 2, `fuse` 2, `attribdelete` 2, `AB::HardwareMaker::2.0` 2, `AB::SignLibrary::1.0` 2, `ends` 1, `add` 1, `block_end` 1, `block_begin` 1, `delete` 1, `polybevel::2.0` 1, `copytopoints` 1, `tube` 1, `grouprange` 1, `divide` 1, `color` 1, `matnet` 1

## Nested HDA types used

- `AB::SignLibrary::1.0` ×2
- `AB::HardwareMaker::2.0` ×2

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `metal_ext_thickness` = 0.18
- spare parms: `copyinput`, `cacheinput`, `metal_ext_thickness`, `chamfer_size`

#### `/StreetSign` — `subnet` [display, render]

#### `/StreetSignsOut` — `null`
- inputs: 0 ← `StreetSign`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MaterialStyleStrip` — `attribdelete`
- inputs: 0 ← `StreetSignsOut`
- parms: `primdel` = ƒ`ifs(ch("../MaterialStyle") == 2, "shop_materialpath unreal_material", ifs(ch("../MaterialStyle") == 1, "shop_materialpath", ""))`

#### `/output0` — `output`
- inputs: 0 ← `MaterialStyleStrip`
- parms: `outputidx` = 0

#### `/CreatePoles` — `subnet`

#### `/PoleOut` — `null`
- inputs: 0 ← `CreatePoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/mats` — `matnet`

### Network `/StreetSign` (34 nodes, context Sop)


#### `/StreetSign/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreatePoles/CreateRoundPole/RoundPoleOut

#### `/StreetSign/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreatePoles/CreateSquarePole/PoleSquareOut

#### `/StreetSign/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../st_pole_shape")`

#### `/StreetSign/transform2` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-(ch("../../pole_thick")*0.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/PoleOut` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StreetSign/PrimarySignLib` — `AB::SignLibrary::1.0`
- nested HDA instance, locked (matches definition)
- parms: `SignLibrary` = 0 · `LibraryFile` = ƒ`chs("../../LibraryFile")` · `SetFilter` = ƒ`chs("../../PrimarySet")` · `ShapeFilter` = ƒ`chs("../../PrimaryShape")` · `Sign` = ƒ`chs("../../PrimarySign")` · `Width` = ƒ`detail("./ReadLibrary", "width", 0)` · `Thickness` = ƒ`ch("../../SignThickness")` · `Materials` = 0 · `MatFront` = ƒ`opfullpath("./matnet/SignFrontMat")` · `MatBack` = ƒ`opfullpath("./matnet/SignBackMat")` · `Info` = 0 · `InfoName` = ƒ`details("./ReadLibrary", "sign_name")` · `InfoShape` = ƒ`details("./ReadLibrary", "sign_shape")` · `InfoTexture` = ƒ`details("./ReadLibrary", "sign_texture")` · `InfoSizeSource` = ƒ`details("./ReadLibrary", "size_source")` · `InfoWarning` = ƒ`ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "")` · `InfoAspect` = ƒ`detail("./ReadLibrary", "aspect", 0)`

#### `/StreetSign/SignIn` — `null`
- inputs: 0 ← `PrimarySignLib`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StreetSign/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../pole_hgt")-((bbox("../SignIn", D_YSIZE)*0.5)+0.1)` · `points` = 2 · `order` = 4

#### `/StreetSign/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `line1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/StreetSign/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `SignIn`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = 1 · `idattrib` = name

#### `/StreetSign/PrimarySign` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StreetSign/PrimarySignOut` — `null`
- inputs: 0 ← `PrimarySign`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StreetSign/merge1` — `merge`
- inputs: 0 ← `PoleOut`; 1 ← `PrimarySignOut`

#### `/StreetSign/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.15 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/StreetSign/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0 ƒ`-ch("dist")*0.5` 0 · `dir` = 0 1 0 · `dist` = ƒ`bbox("../PrimarySignOut", D_YSIZE)*0.5` · `points` = 2 · `order` = 4

#### `/StreetSign/transform1` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`centroid("../PrimarySignOut", D_Y)` ƒ`bbox("../PrimarySignOut", D_ZMAX)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/StreetSign/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/StreetSign/PrimarySignBolts` — `groupcreate`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StreetSign/material1` — `material`
- inputs: 0 ← `PrimarySignBolts`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../../mats/Metal_Galvanized_01

#### `/StreetSign/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `PrimarySignBolts`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/StreetSign/switch5` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/StreetSign/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `switch5`

#### `/StreetSign/switch3` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddFrontBolts")`

#### `/StreetSign/SecondarySignLib` — `AB::SignLibrary::1.0`
- nested HDA instance, locked (matches definition)
- parms: `SignLibrary` = 0 · `LibraryFile` = ƒ`chs("../../LibraryFile")` · `SetFilter` = ƒ`chs("../../SecondarySet")` · `ShapeFilter` = ƒ`chs("../../SecondaryShape")` · `Sign` = ƒ`chs("../../SecondarySign")` · `Width` = ƒ`detail("./ReadLibrary", "width", 0)` · `Thickness` = ƒ`ch("../../SignThickness")` · `Materials` = 0 · `MatFront` = ƒ`opfullpath("./matnet/SignFrontMat")` · `MatBack` = ƒ`opfullpath("./matnet/SignBackMat")` · `Info` = 0 · `InfoName` = ƒ`details("./ReadLibrary", "sign_name")` · `InfoShape` = ƒ`details("./ReadLibrary", "sign_shape")` · `InfoTexture` = ƒ`details("./ReadLibrary", "sign_texture")` · `InfoSizeSource` = ƒ`details("./ReadLibrary", "size_source")` · `InfoWarning` = ƒ`ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "")` · `InfoAspect` = ƒ`detail("./ReadLibrary", "aspect", 0)`

#### `/StreetSign/transform4` — `xform`
- inputs: 0 ← `SecondarySignLib`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../PrimarySignOut", D_YMIN)-0.05` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/SecondSign` — `groupcreate`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/StreetSign/merge3` — `merge`
- inputs: 0 ← `switch3`; 1 ← `SecondSign`

#### `/StreetSign/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddSecondSign")`

#### `/StreetSign/transform3` — `xform`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../pole_thick")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/transform6` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `group` = SecondSign · `t` = 0 0 0 · `r` = 0 ƒ`ch("../../PrimarySignRotateY")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `group` = "PrimarySign PrimarySignBolts" · `t` = 0 0 0 · `r` = 0 ƒ`ch("../../SecondarySignRotateY2")` 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetSign/output0` — `output` [display, render]
- inputs: 0 ← `transform7`
- parms: `outputidx` = 0

### Network `/CreatePoles` (48 nodes, context Sop)


#### `/CreatePoles/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = 0.5 0.5 · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../Control/MainPoleSize")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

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

#### `/CreatePoles/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.45 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CreatePoles/ends1` — `ends`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/CreatePoles/transform4` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 5

#### `/CreatePoles/merge4` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform4`

#### `/CreatePoles/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/carve1` — `carve`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePoles/resample1` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 6

#### `/CreatePoles/switch2` — `switch`
- inputs: 0 ← `carve1`; 1 ← `resample1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch1/input")`

#### `/CreatePoles/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `switch2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePoles/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreatePoles/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreatePoles/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreatePoles/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/merge2` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform5`; 2 ← `transform4`

#### `/CreatePoles/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/transform1` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../Control/SignHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePoles/merge1` — `merge`
- inputs: 0 ← `ends1`; 1 ← `transform1`

#### `/CreatePoles/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/transform7` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.24 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePoles/merge5` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform7`; 2 ← `transform8`

#### `/CreatePoles/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/merge6` — `merge`
- inputs: 0 ← `skin4`; 1 ← `transform8`

#### `/CreatePoles/merge3` — `merge`
- inputs: 0 ← `skin2`; 1 ← `skin1`; 2 ← `merge6`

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

#### `/CreatePoles/merge7` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `convert2`; 2 ← `switch3`

#### `/CreatePoles/output0` — `output` [display, render]
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

#### `/CreatePoles/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"
- spare parms: `copyinput`, `cacheinput`, `SignHeight`, `MainPoleSize`

#### `/CreatePoles/CreateRoundPole` — `subnet`

#### `/CreatePoles/CreateSquarePole` — `subnet`

### Network `/CreatePoles/CreateRoundPole` (35 nodes, context Sop)


#### `/CreatePoles/CreateRoundPole/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`ch("../../../pole_thick")/2` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreatePoles/CreateRoundPole/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../pole_hgt")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/merge1` — `merge`
- inputs: 0 ← `circle2`; 1 ← `transform1`

#### `/CreatePoles/CreateRoundPole/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.02 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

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

#### `/CreatePoles/CreateRoundPole/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.01 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.95 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.026 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateRoundPole/merge4` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`; 2 ← `transform6`

#### `/CreatePoles/CreateRoundPole/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "off" · `orderv` = 2 · `polys` = "on"

#### `/CreatePoles/CreateRoundPole/convert3` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = 6 · `orderu` = 4

#### `/CreatePoles/CreateRoundPole/reverse3` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreatePoles/CreateRoundPole/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreatePoles/CreateRoundPole/merge3` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvflatten2`; 2 ← `uvflatten3`

#### `/CreatePoles/CreateRoundPole/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePoles/CreateRoundPole/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 45 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreatePoles/CreateRoundPole/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3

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

#### `/CreatePoles/CreateRoundPole/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/CreatePoles/CreateRoundPole/switch2` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/CreatePoles/CreateRoundPole/RoundPoleOut` — `null` [display, render]
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreatePoles/CreateSquarePole` (53 nodes, context Sop)


#### `/CreatePoles/CreateSquarePole/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../../pole_thick")` ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreatePoles/CreateSquarePole/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "points" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/CreatePoles/CreateSquarePole/switch1` — `switch`
- inputs: 0 ← `grid2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreatePoles/CreateSquarePole/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../pole_hgt")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePoles/CreateSquarePole/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateSquarePole/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../pole_hgt")*5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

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
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../../pole_hgt")` · `points` = 2 · `order` = 4

#### `/CreatePoles/CreateSquarePole/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.95 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreatePoles/CreateSquarePole/resample1` — `resample`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 32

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

#### `/CreatePoles/CreateSquarePole/color1` — `color`
- inputs: 0 ← `switch3`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePoles/CreateSquarePole/normal1` — `normal`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreatePoles/CreateSquarePole/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=PoleMetalRound · `shop_materialpath1` = ../../../mats/Metal_Galvanized_01

#### `/CreatePoles/CreateSquarePole/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/CreatePoles/CreateSquarePole/switch4` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/CreatePoles/CreateSquarePole/PoleSquareOut` — `null` [display, render]
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/mats` (3 nodes, context Vop)


#### `/mats/Metal_Galvanized_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_RuggedIron_2k_s.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Wood_01` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_RuggedIron_2k_s.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Concrete_01` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Concrete_Plain_baseColor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Concrete_Plain_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Concrete_Plain_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full

### `/CreatePoles/CreateSquarePole/attribwrangle1` · `snippet` (attribwrangle)
```c
vector one = point(0,'P', 0);
vector two = point(0,'P', 1);

f@distance = distance(one, two);
```
