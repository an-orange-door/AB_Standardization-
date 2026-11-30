# PoleGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.PoleGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/PoleGenerator_1.0/AB_8_8Sop_1PoleGenerator_8_81.0`
- operator: `AB::PoleGenerator::1.0` label "AB Pole Creator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `Contents.gz`, `CreateScript`, `InternalFileOptions`, `IconSVG`, `ViewerStateName.orig`, `ExtraFileOptions`
- node count (incl. root, excl. locked nested HDA contents): 140
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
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
- `PoleShape` "Pole Shape" ordinal · default `0` · menu: 0 `0` Circle, 1 `1` Square
- `PoleHeight` "Pole Height" float · default `3` · range `0.01! 10`
- `PoleSize` "Pole Size" float · default `0.1` · range `0 10`
- `second_angle_translater` "Translate Scalar" float · default `0.5` · range `0 2` · invisible `yes`
- `PoleColor` "Pole Color" color size 3 · default `0.333 0.333 0.333` · range `0 1`

## Node type census

`principledshader::2.0` 16, `xform` 16, `null` 10, `switch` 9, `merge` 6, `attribcreate::2.0` 6, `object_merge` 5, `skin` 4, `convert` 4, `groupcreate` 4, `reverse` 4, `uvflatten::3.0` 4, `fuse::2.0` 4, `boolean::2.0` 4, `uvunwrap` 4, `output` 2, `subnet` 2, `normal` 2, `groupdelete` 2, `polybevel::3.0` 2, `material` 2, `attribwrangle` 2, `grid` 2, `polyextrude::2.0` 2, `fuse` 2, `cop2net` 1, `file` 1, `matnet` 1, `surfacecolor::3.0` 1, `circle` 1, `delete` 1, `polybevel::2.0` 1, `line` 1, `resample` 1, `copytopoints` 1, `tube` 1, `copytopoints::2.0` 1, `grouprange` 1, `divide` 1, `attribdelete` 1, `attribcopy` 1, `uvlayout::3.0` 1, `texture` 1, `color` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (13 nodes, context Sop)


#### `/ImageProcessing` — `cop2net`
- parms [defaults: consensus(n=3)]: `usecoppath` = "off" · `coppath` = "" · `frame` = ƒ`$F` · `planemask` = * · `method` = "mesh" · `plane` = "xy" · `sampling` = "center" · `t` = 0 0 0 · `scale` = 1 · `visualize` = "on" · `visrange` = 0 1

#### `/mats` — `matnet`

#### `/CreateRoundPole` — `subnet`

#### `/PoleGeoOut_01` — `null`
- inputs: 0 ← `CreateRoundPole`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSquarePole` — `subnet`

#### `/PoleGeoOut_02` — `null`
- inputs: 0 ← `CreateSquarePole`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch4` — `switch`
- inputs: 0 ← `PoleGeoOut_01`; 1 ← `PoleGeoOut_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PoleShape")`

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `switch4`; 1 ← `switch4`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = " uv1" · `usenewname` = "off" · `newname` = ""

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/uvtexture1` — `texture` [display, render]
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv2 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/switch1` — `switch`
- inputs: 0 ← `switch4`; 1 ← `uvtexture1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/color1` — `color`
- inputs: 0 ← `switch1`
- parms: `class` = 3 · `color` = ƒ`ch("../PoleColorr")` ƒ`ch("../PoleColorg")` ƒ`ch("../PoleColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/output1` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/ImageProcessing` (1 nodes, context Cop2)


#### `/ImageProcessing/SignMaker__4_8_Metal_RuggedIron_2k_s_tga` — `file` [display, render]
- extra files (locked/stashed data?): SignMaker__4_8_Metal_RuggedIron_2k_s_tga.cop2
- parms [defaults: consensus(n=2)]: `filename` = $AB_TEX/Metal_RuggedIron_2k_s.tga "cinspace lin cinlut "" cinwhite 685 cingamma 0.6" · `nodename` = "fileext" · `reload` = 0 · `subframes` = "off" · `overridesize` = "natural" · `size` = 2048 2048 · `sizemenu` = 0 · `filter` = box · `overrideaspect` = "off" · `aspect` = ƒ`$CPIXA` · `flipy` = "off" · `overridedepth` = "natural" · `linearize` = "on" · `colorspace` = "auto" · `depth` = "float16" · `depthmenu` = 0 · `usebwpoints` = "off" · `bwpoints` = 0 1 · `detectrange` = "off" · `manualdetect` = 0 · `singleimage` = "on" · `startframe` = 1 · `start` = 1 · `length` = 240 · `missingfr` = "closest" · `warnmissing` = "on" · `proxyenable` = "on" · `proxy2` = "" · `proxy4` = "" · `proxy8` = "" · `customprx1` = "z16" · `customfile1` = "" · `customprx2` = "z32" · `customfile2` = "" · `customprx3` = "z3" · `customfile3` = "" · `effectamount` = 1 · `maskplane` = A · `maskresize` = "off" · `maskinvert` = "off" · `preextend` = "black" · `prehold` = 0 · `postextend` = "black" · `posthold` = 0 · `projdepth` = 0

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
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.10816999524831772 0.12277922779321671 0.14499999582767487 · `basecolor_useTexture` = "on" · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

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

### Network `/CreateRoundPole` (56 nodes, context Sop)


#### `/CreateRoundPole/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`ch("../../PoleSize")` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateRoundPole/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../PoleHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/merge1` — `merge`
- inputs: 0 ← `circle2`; 1 ← `transform1`

#### `/CreateRoundPole/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../PoleSize")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/merge2` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform4`

#### `/CreateRoundPole/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateRoundPole/skin2` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateRoundPole/MainPoleIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainPoleOut

#### `/CreateRoundPole/MainPoleIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PoleTopOut

#### `/CreateRoundPole/merge3` — `merge`
- inputs: 0 ← `MainPoleIn1`; 1 ← `MainPoleIn2`

#### `/CreateRoundPole/convert1` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/CreateRoundPole/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = 0 · `orderu` = 4

#### `/CreateRoundPole/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoundPole/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 45 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoundPole/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 3

#### `/CreateRoundPole/switch1` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoundPole/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/CreateRoundPole/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoundPole/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalRound

#### `/CreateRoundPole/material1` — `material`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=PoleMetalRound · `shop_materialpath1` = ../../mats/Metal_Galvanized_01

#### `/CreateRoundPole/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalPoles.MetalPoles'

#### `/CreateRoundPole/switch3` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/CreateRoundPole/RoundPoleOut` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundPole/Seam1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateRoundPole/reverse1` — `reverse`
- inputs: 0 ← `Seam1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundPole/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/CreateRoundPole/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundPole/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateRoundPole/group1` — `groupcreate`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRoundPole/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoundPole/transform5` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateRoundPole/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateRoundPole/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoundPole/output0` — `output` [display, render]
- inputs: 0 ← `RoundPoleOut`
- parms: `outputidx` = 0

#### `/CreateRoundPole/transform6` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/transform8` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.20000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/transform7` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateRoundPole/merge4` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform6`; 2 ← `transform8`; 3 ← `transform7`

#### `/CreateRoundPole/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateRoundPole/convert3` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = 0 · `orderu` = 4

#### `/CreateRoundPole/reverse3` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundPole/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateRoundPole/transform9` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateRoundPole/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../PoleSize")*.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.90000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateRoundPole/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../transform10/ty")*0.75` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateRoundPole/merge5` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform10`; 2 ← `transform11`

#### `/CreateRoundPole/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/CreateRoundPole/convert4` — `convert`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = 12 · `orderu` = 4

#### `/CreateRoundPole/reverse4` — `reverse`
- inputs: 0 ← `convert4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoundPole/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateRoundPole/merge6` — `merge`
- inputs: 0 ← `uvflatten2`; 1 ← `uvflatten4`

#### `/CreateRoundPole/switch2` — `switch`
- inputs: 0 ← `merge6`; 1 ← `uvflatten3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoundPole/MainPoleOut` — `null`
- inputs: 0 ← `uvflatten1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoundPole/PoleTopOut` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateSquarePole` (52 nodes, context Sop)


#### `/CreateSquarePole/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../PoleSize")` ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateSquarePole/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "points" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/CreateSquarePole/switch1` — `switch`
- inputs: 0 ← `grid2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateSquarePole/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateSquarePole/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateSquarePole/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 15 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateSquarePole/transform2` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateSquarePole/fuse1` — `fuse`
- inputs: 0 ← `polyextrude1`

#### `/CreateSquarePole/fuse2` — `fuse`
- inputs: 0 ← `transform2`

#### `/CreateSquarePole/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateSquarePole/SquarePoleOut` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSquarePole/boolean1` — `boolean::2.0`
- inputs: 0 ← `SquarePoleOut`; 1 ← `fuse2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateSquarePole/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 3 · `points` = 2 · `order` = 4

#### `/CreateSquarePole/transform3` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.94999999999999996 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateSquarePole/resample1` — `resample`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 32

#### `/CreateSquarePole/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.02 · `height` = 1 · `cols` = 24

#### `/CreateSquarePole/copytopoints1` — `copytopoints`
- inputs: 0 ← `tube1`; 1 ← `resample1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/CreateSquarePole/transform4` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSquarePole/SquarePoleHollowOut` — `null`
- inputs: 0 ← `boolean1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSquarePole/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/CreateSquarePole/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateSquarePole/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `grouprange1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSquarePole/null1` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"
- spare parms: `copyinput`, `cacheinput`, `newparameter`

#### `/CreateSquarePole/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`point("../null1", 0, "distance", 0)*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSquarePole/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `grid1`; 1 ← `transform5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateSquarePole/boolean4` — `boolean::2.0`
- inputs: 0 ← `SquarePoleHollowOut`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=97)]: `booleanop` = "shatter" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateSquarePole/boolean5` — `boolean::2.0`
- inputs: 0 ← `boolean4`; 1 ← `boolean4`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateSquarePole/fuse4` — `fuse::2.0`
- inputs: 0 ← `boolean5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSquarePole/boolean3` — `boolean::2.0`
- inputs: 0 ← `transform4`; 1 ← `fuse4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `subtractchoices` = "bminusa" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateSquarePole/divide1` — `divide`
- inputs: 0 ← `boolean3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateSquarePole/fuse5` — `fuse::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSquarePole/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateSquarePole/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 1

#### `/CreateSquarePole/switch2` — `switch`
- inputs: 0 ← `divide1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateSquarePole/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = distance

#### `/CreateSquarePole/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateSquarePole/SquarePoleHollowHoles` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSquarePole/SquarePoleIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquarePoleOut

#### `/CreateSquarePole/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `SquarePoleIn`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateSquarePole/SquarePoleHollowIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquarePoleHollowOut

#### `/CreateSquarePole/SquarePoleHollowIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SquarePoleHollowHoles

#### `/CreateSquarePole/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `SquarePoleHollowIn`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateSquarePole/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `SquarePoleHollowIn1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateSquarePole/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalSquare

#### `/CreateSquarePole/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalSquare

#### `/CreateSquarePole/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PoleMetalSquare

#### `/CreateSquarePole/switch3` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate3`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/CreateSquarePole/normal1` — `normal`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateSquarePole/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=PoleMetalSquare · `shop_materialpath1` = ../../mats/Metal_Galvanized_01

#### `/CreateSquarePole/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalPoles.MetalPoles'

#### `/CreateSquarePole/switch4` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/CreateSquarePole/PoleSquareOut` — `null` [display, render]
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full

### `/CreateSquarePole/attribwrangle1` · `snippet` (attribwrangle)
```c
vector one = point(0,'P', 0);
vector two = point(0,'P', 1);

f@distance = distance(one, two);
```
