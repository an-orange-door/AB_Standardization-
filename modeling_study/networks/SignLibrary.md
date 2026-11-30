# SignLibrary 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.SignLibrary.1.0.hda`
- extracted: `C:/abtmp/mx/SignLibrary_1.0/AB_8_8Sop_1SignLibrary_8_81.0`
- operator: `AB::SignLibrary::1.0` label "AB Sign Library"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Tools.shelf`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 24
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Sign Library** (`SignLibrary`)
  - `LibraryFile` "Library File" file · default `$ASSETBASH/config/signs_library.csv`
  - `SetFilter` "Set" string · default `Any` · menu: 0 `Any` Any set, 1 `Highway_Signs_US` US Highway, 2 `Highway_Signs_International` Intl Highway, 3 `Symbol_Signs_Recreational` Recreational, 4 `Symbol_Signs_Transportation_01` Transportation 1, 5 `Symbol_Signs_Transportation_02` Transportation 2, 6 `International_Icons_Electronic_Labeling` Electronic
  - `ShapeFilter` "Shape" string · default `Any` · menu: 0 `Any` Any, 1 `Rectangle` Rectangle, 2 `Circle` Circle, 3 `Ellipse` Ellipse, 4 `Diamond` Diamond, 5 `Triangle` Triangle, 6 `Octagon` Octagon, 7 `Traced` Traced, 8 `Pictogram` Pictogram
  - `HideDecals` "Hide Decals" toggle · default `1`
  - `SizeClass` "Size Class" string · default `conventional` · menu: 0 `minimum` Minimum, 1 `conventional` Conventional road, 2 `expressway` Expressway, 3 `freeway` Freeway, 4 `oversized` Oversized
  - `TracedDir` "Traced Profiles" file · default `$AB_SIGNS/_Traced`
  - `Sign` "Sign" string · default `X01A01` · scripted menu: `import csv, hou node = kwargs["node"] try:     path = hou.text.expandString(node.evalParm("LibraryFile"))     want_set = node.evalParm("SetFilter")     want_shape = node.evalParm("ShapeFilter")     hide_decals = node.evalParm("HideDecals")     out = []     with open(path, encoding="utf-8") as fh:         for r in csv.DictReader(fh):             if want_set != "Any" and r["set"] != want_set:       `
  - `Width` "Width" float · default `[ detail("./ReadLibrary", "width", 0) hscript-expr ]` · range `0.05 6`
  - `Thickness` "Thickness" float · default `0.004` · range `0.001 0.1`
  - `CornerRadius` "Corner Radius" float · default `0.03` · range `0 0.3`
  - `ChamferSize` "Edge Chamfer" float · default `0.001` · range `0 0.01`
  - **[groupcollapsible] Materials** (`Materials`)
    - `MatFront` "Material Front" oppath · default `[ opfullpath("./matnet/SignFrontMat") hscript-expr ]`
    - `MatBack` "Material Back" oppath · default `[ opfullpath("./matnet/SignBackMat") hscript-expr ]`
  - **[groupcollapsible] Resolved** (`Info`)
    - `InfoName` "Name" string · default `[ details("./ReadLibrary", "sign_name") hscript-expr ]`
    - `InfoShape` "Shape" string · default `[ details("./ReadLibrary", "sign_shape") hscript-expr ]`
    - `InfoTexture` "Texture" string · default `[ details("./ReadLibrary", "sign_texture") hscript-expr ]`
    - `InfoSizeSource` "Size Source" string · default `[ details("./ReadLibrary", "size_source") hscript-expr ]`
    - `InfoWarning` "Warning" string · default `[ ifs(detail("./ReadLibrary","traced_missing",0), "no traced profile - using a Rectangle stand-in", "") hscript-expr ]`
    - `InfoAspect` "Aspect" float · default `[ detail("./ReadLibrary", "aspect", 0) hscript-expr ]` · range `0 10`

## Node type census

`principledshader::2.0` 3, `output` 3, `global` 2, `normalize` 2, `matnet` 1, `materialbuilder` 1, `collect` 1, `texture::2.0` 1, `luminance` 1, `dot` 1, `abs` 1, `parameter` 1, `pow` 1, `multiply` 1, `python` 1, `AB::SignPlate::1.0` 1, `null` 1

## Nested HDA types used

- `AB::SignPlate::1.0` ×1

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/matnet` — `matnet`

#### `/ReadLibrary` — `python`
- parms [defaults: consensus(n=6)]: `python` = <code below> · `maintainstate` = "off"

#### `/Plate` — `AB::SignPlate::1.0`
- nested HDA instance, locked (matches definition)
- parms: `SignPlate` = 0 · `Shape` = ƒ`detail("../ReadLibrary", "shape_index", 0)` · `Width` = ƒ`ch("../Width")` · `Aspect` = ƒ`detail("../ReadLibrary", "aspect", 0)` · `Thickness` = ƒ`ch("../Thickness")` · `CornerRadius` = ƒ`ch("../CornerRadius")` · `ChamferSize` = ƒ`ch("../ChamferSize")` · `UVWindowFolder` = 0 · `UMin` = ƒ`detail("../ReadLibrary", "u0", 0)` · `VMin` = ƒ`detail("../ReadLibrary", "v0", 0)` · `UMax` = ƒ`detail("../ReadLibrary", "u1", 0)` · `VMax` = ƒ`detail("../ReadLibrary", "v1", 0)` · `Identity` = 0 · `SignCode` = ƒ`details("../ReadLibrary", "sign_code")` · `SignName` = ƒ`details("../ReadLibrary", "sign_name")` · `SignShapeName` = ƒ`details("../ReadLibrary", "sign_shape")` · `TexturePath` = "$AB_SIGNS/`details("../ReadLibrary", "sign_texture")`" · `TracedFile` = ƒ`details("../ReadLibrary", "traced_file")` · `MatFront` = ƒ`chs("../MatFront")` · `MatBack` = ƒ`chs("../MatBack")` · `Derived` = 0 · `ProfileBranch` = ƒ`if(ch("Shape")==0, 1, if(ch("Shape")==6, 2, 0))` · `ShapeDivs` = ƒ`if(ch("Shape")==3, 4, if(ch("Shape")==4, 3, if(ch("Shape")==5, 8, 64)))` · `ShapeRotate` = ƒ`if(ch("Shape")==4, -90, if(ch("Shape")==5, 22.5, 0))`

#### `/OUT_SIGNLIBRARY` — `null` [display, render]
- inputs: 0 ← `Plate`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `OUT_SIGNLIBRARY`
- parms: `outputidx` = 0

### Network `/matnet` (3 nodes, context Vop)


#### `/matnet/SignBackMat` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `metallic` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Galvanized_01_basecolor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Metal_Galvanized_01_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_Galvanized_01_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/matnet/SignFrontMat_Retro` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv`, `st`, `retrofalloff`

#### `/matnet/SignFrontMat` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `rough` = 0.35 · `basecolor_useTexture` = "on" · `basecolor_texture` = "$AB_SIGNS/`details("../../ReadLibrary", "sign_texture")`" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/matnet/SignFrontMat_Retro` (15 nodes, context Vop)


#### `/matnet/SignFrontMat_Retro/surface_globals` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/matnet/SignFrontMat_Retro/displacement_globals` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = displace

#### `/matnet/SignFrontMat_Retro/surface_output` — `output`
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/matnet/SignFrontMat_Retro/displacement_output` — `output`
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/matnet/SignFrontMat_Retro/SignArt` — `texture::2.0`
- parms: `signature` = default · `map` = "$AB_SIGNS/`details("../../../ReadLibrary", "sign_texture")`"

#### `/matnet/SignFrontMat_Retro/NormalizeN` — `normalize`
- inputs: 0 ← `surface_globals` (out 8)

#### `/matnet/SignFrontMat_Retro/NormalizeI` — `normalize`
- inputs: 0 ← `surface_globals` (out 5)

#### `/matnet/SignFrontMat_Retro/FacingDot` — `dot`
- inputs: 0 ← `NormalizeN`; 1 ← `NormalizeI`
- parms [defaults: consensus(n=2)]: `signature` = default · `vec1` = 1 0 0 · `vec2` = 0 1 0 · `vec1_c` = 1 0 0 · `vec2_c` = 0 1 0 · `vec1_uv` = 1 0 0 · `vec2_uv` = 0 1 0 · `vec1_uc` = 1 0 0 · `vec2_uc` = 0 1 0

#### `/matnet/SignFrontMat_Retro/FacingAbs` — `abs`
- inputs: 0 ← `FacingDot`
- parms [defaults: consensus(n=7)]: `signature` = default · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/matnet/SignFrontMat_Retro/Falloff` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = retrofalloff · `parmlabel` = "Retro Falloff" · `parmtype` = "float" · `floatdef` = 2.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/matnet/SignFrontMat_Retro/RetroFalloff` — `pow`
- inputs: 0 ← `FacingAbs`; 1 ← `Falloff`
- parms [defaults: consensus(n=46)]: `exp` = 1

#### `/matnet/SignFrontMat_Retro/ArtLuminance` — `luminance`
- inputs: 0 ← `SignArt`

#### `/matnet/SignFrontMat_Retro/RetroByArt` — `multiply`
- inputs: 0 ← `RetroFalloff`; 1 ← `ArtLuminance`

#### `/matnet/SignFrontMat_Retro/Sheeting` — `principledshader::2.0`
- inputs: 1 ← `SignArt`; 27 ← `SignArt`; 28 ← `RetroByArt`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `rough` = 0.25 · `basecolor_useTexture` = "on" · `basecolor_texture` = "$AB_SIGNS/`details("../../../ReadLibrary", "sign_texture")`" · `diffuse_folder_14_3` = 0 · `emitcolor_useTexture` = "on" · `emitcolor_texture` = "$AB_SIGNS/`details("../../../ReadLibrary", "sign_texture")`" · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/matnet/SignFrontMat_Retro/output_collect` — `collect`
- inputs: 0 ← `Sheeting`; 1 ← `displacement_output`
- parms [defaults: consensus(n=28)]: `inputnum` = 2

## Code (wrangles, Python, multi-line strings) in full

### `/ReadLibrary` · `python` (python)
```python

import csv, hou

node = hou.pwd()
geo = node.geometry()
hda = node.parent()

path = hou.text.expandString(hda.evalParm("LibraryFile"))
code = hda.evalParm("Sign")

row = None
try:
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["code"] == code:
                row = r
                break
except Exception:
    row = None

# Defaults keep the node cooking even with a bad path or an empty menu, so a broken
# library shows an obvious 1x1 plate rather than an error the user has to decode.
size_class = hda.evalParm("SizeClass") or "conventional"

defaults = dict(shape_index="0", aspect="1.0", width="0.5",
                u0="0", v0="0", u1="1", v1="1",
                name="(none)", code="", texture="", is_decal="0", shape="Rectangle")
src = dict(row) if row else dict(defaults)
# The MUTCD gives a size per sign PER CLASS, so the class selects a column rather
# than scaling one number. Older library files without the columns fall back.
col = "width_" + size_class
if col in src:
    src["width"] = src[col]

# A Traced shape needs a cached profile on disk. If one has not been authored yet the
# switch reads an empty File SOP and the node silently produces NOTHING - which is how
# a highway shield default turned into an invisible sign. Fall back to a Rectangle and
# say so, rather than emitting zero geometry.
traced_dir = hou.text.expandString(hda.evalParm("TracedDir"))
traced_file = ""
traced_missing = 0
if src["shape"] == "Traced":
    import os as _os
    for ext in (".bgeo.sc", ".bgeo", ".obj", ".geo"):
        cand = _os.path.join(traced_dir, "%s_%s%s" % (src["name"], src["code"], ext))
        if _os.path.exists(cand):
            traced_file = cand.replace(chr(92), "/")   # chr(92) survives every quoting layer
            break
    if not traced_file:
        traced_missing = 1
        src = dict(src)
        src["shape_index"] = "0"          # Rectangle stand-in

def put(name, value):
    # addAttrib only seeds the DEFAULT. String detail attributes come back empty
    # unless the value is set explicitly as well.
    geo.addAttrib(hou.attribType.Global, name, value)
    geo.setGlobalAttribValue(name, value)

put("shape_index", int(float(src["shape_index"])))
for key in ("aspect", "width", "u0", "v0", "u1", "v1"):
    put(key, float(src[key]))
for key in ("name", "code", "texture", "shape"):
    put("sign_" + key, str(src[key]))
put("size_source", str(src.get("size_source", "")))
put("is_decal", int(float(src["is_decal"])))
put("found", 1 if row else 0)
put("traced_file", traced_file)
put("traced_missing", traced_missing)
```
