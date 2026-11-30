# BalconyGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.BalconyGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/BalconyGenerator_2.0/AB_8_8Sop_1BalconyGenerator_8_82.0`
- operator: `AB::BalconyGenerator::2.0` label "Balcony Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 187
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity, 3 `3` MaterialX
- `add_pack` "Add Name & Pack" toggle · default `1`
- `AddLightmapUVs` "Add Lightmap UV" toggle · default `0`
- `lightmap_style` "Lightmap Style" ordinal · default `0` · hidewhen `{ AddLightmapUVs != 1 }` · menu: 0 `0` Unreal Engine, 1 `1` Unity
- `BalconyDepth` "Depth" float · default `1.25` · range `0.1! 3`
- `length` "Length" float · default `3` · range `0.0001! 10`
- `balc_flr_height` "Floor Thickness" float · default `0.1` · range `0.001! 1`
- `filletshape` "Floor Bevel Style" ordinal · default `chamfer` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round, 5 `profile` Profile
- `flr_bev_size` "Floor Bevel Size" float · default `0.01` · range `0.0001! 0.1`
- `divisions2` "Divisions" integer · default `1` · range `1! 10`
- `sepparm` "Separator" separator · default ``
- `BannisterVerticalCopies` "Bannister Number" integer · default `3` · range `1! 4`
- `BannisterVertSep` "Banister Seperation" float · default `0.2` · range `0 10`
- `ptfilletshape` "Banister Bevel Style" ordinal · default `round` · menu: 0 `none` None, 1 `solid` Solid, 2 `chamfer` Chamfer, 3 `round` Round
- `BanisterCornerBevel` "Banister Corner Bevel" float · default `0.1` · range `0 1`
- `CornerDivisions` "Corner Divisions" integer · default `8` · range `0 10`
- `BannisterRadius` "Bannister Radius" float · default `0.04` · range `0.0001! 1`
- `add_bevels` "Add Bevels" toggle · default `on`
- `HardwareStyle` "Hardware Style" ordinal · default `0` · menu: 0 `0` Bolts Nuts Washers, 1 `1` Rivets, 2 `2` Locks
- `FinalScale` "Uniform Scale" float · default `0.3` · range `0 1`
- `BoltHeight` "Bolt Height" float · default `0.5` · range `0 10`
- `BoltResolution` "Bolt Resolution" integer · default `12` · range `3! 50`
- `AddWasher` "Add Washer" toggle · default `on`
- `WasherThickness` "Washer Thickness" float · default `0.04` · range `0.0005 0.2` · hidewhen `{ AddWasher != 1 }`
- `WasherResolution` "Washer Resolution" integer · default `24` · range `3! 50` · hidewhen `{ AddWasher != 1 }`
- `PlatformColor` "Platform" color size 3 · default `0.6667 0.6667 0.6667` · range `0 1`
- `BannisterColor` "Bannister" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `ColorBolt` "Bolt" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `ColorNut` "Nut" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `ColorWasher` "Washer" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ AddWasher != 1 }`

## Node type census

`xform` 14, `null` 12, `delete` 9, `object_merge` 8, `attribcreate::2.0` 7, `switch` 7, `groupcreate` 7, `merge` 6, `subnet` 6, `parameter` 6, `polyextrude::2.0` 5, `uvunwrap` 5, `color` 5, `output` 5, `bound` 4, `normal` 4, `fit` 4, `groupdelete` 4, `reverse` 3, `copytopoints::2.0` 3, `attribdelete` 3, `aanoise` 3, `add` 3, `convert` 3, `polybevel::2.0` 2, `uvlayout::3.0` 2, `attribcopy` 2, `polybevel::3.0` 2, `principledshader::2.0` 2, `uvcoords::2.0` 2, `subnetconnector` 2, `material` 2, `mirror` 1, `attribwrangle` 1, `block_end` 1, `block_begin` 1, `AB::HardwareMaker::2.0` 1, `matnet` 1, `materialbuilder` 1, `rampparm` 1, `global` 1, `surfacecolor::3.0` 1, `multiply` 1, `bind` 1, `colormix` 1, `collect` 1, `surfaceexports` 1, `displaceexports` 1, `properties` 1, `layermix` 1, `pow` 1, `luminance` 1, `subinput` 1, `mtlxdisplacement` 1, `mtlxstandard_surface` 1, `mtlxnoise3d` 1, `mtlxposition` 1, `copyxform` 1, `circle` 1, `polyframe` 1, `skin` 1, `grouprange` 1, `texture` 1, `divide` 1, `sort` 1, `AB::MetalExtrusionMaker::2.0` 1

## Nested HDA types used

- `AB::MetalExtrusionMaker::2.0` ×1
- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (71 nodes, context Sop)

- dots: __dot1 ← BackPlateOut 0 1

#### `/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `width` = 0.20000000000000001 · `height` = 0.40000000000000002 · `thick` = 0.02 · `bev_size` = ƒ`ch("../BanisterCornerBevel")` · `divisions` = ƒ`ch("../CornerDivisions")`

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../BalconyDepth")` · `inset` = 0 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/IBeamBase` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BottomPts` — `groupcreate`
- inputs: 0 ← `IBeamBase`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 0.20000000000000001 1 · `t` = 0 ƒ`bbox("../IBeamBase", D_YMIN)` ƒ`bbox("../IBeamBase", D_ZMIN)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform2` — `xform`
- inputs: 0 ← `BottomPts`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../length")/2` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `group` = BottomPts · `t` = 0 0.10000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 61 · `domaxedgeangle` = "on" · `maxedgeangle` = 120

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/color2` — `color`
- inputs: 0 ← `polybevel1`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Ibeam

#### `/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/bound2` — `bound`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Back1` — `groupcreate`
- inputs: 0 ← `bound2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/delete2` — `delete`
- inputs: 0 ← `Back1`
- parms [defaults: consensus(n=3347)]: `group` = Back1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/transform3` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 2 1.5 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.040000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/color1` — `color`
- inputs: 0 ← `uvunwrap1`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MetalBackPlate

#### `/BackPlateOut` — `null`
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `BackPlateOut`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1

#### `/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = ƒ`ch("../HardwareStyle")` · `FinalScale` = 0.29999999999999999 · `sepparm3` =  · `BoltHeight` = ƒ`ch("../BoltHeight")` · `BoltResolution` = ƒ`ch("../BoltResolution")` · `AddWasher` = ƒ`ch("../AddWasher")` · `WasherThickness` = ƒ`ch("../WasherThickness")` · `WasherResolution` = ƒ`ch("../WasherResolution")` · `sepparm` =  · `ColorBolt` = ƒ`ch("../ColorBoltr")` ƒ`ch("../ColorBoltg")` ƒ`ch("../ColorBoltb")` · `ColorNut` = ƒ`ch("../ColorNutr")` ƒ`ch("../ColorNutg")` ƒ`ch("../ColorNutb")` · `ColorWasher` = ƒ`ch("../ColorWasherr")` ƒ`ch("../ColorWasherg")` ƒ`ch("../ColorWasherb")` · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/delete3` — `delete`
- inputs: 0 ← `BackPlateOut`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/transform4` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.80000000000000004 0.90000000000000002 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform4`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/merge3` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `foreach_end1`

#### `/switchAddBolts` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/merge2` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `switchAddBolts`

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/mirror1` — `mirror`
- inputs: 0 ← `groupdelete2`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/BalconyStructureIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BalconyStructureOut

#### `/bound1` — `bound`
- inputs: 0 ← `BalconyStructureIn`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/LowerSupportsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerSupportsOut

#### `/BannistersIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BannistersOut

#### `/FloorPlateIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FloorPlateOut

#### `/merge1` — `merge`
- inputs: 0 ← `LowerSupportsIn`; 1 ← `BannistersIn`; 2 ← `FloorPlateIn`

#### `/CreateFloorPlate` — `subnet`

#### `/FloorPlateOut` — `null`
- inputs: 0 ← `CreateFloorPlate`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BalconyStructureIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BalconyStructureOut

#### `/LowerSupportsOut` — `null`
- inputs: 0 ← `BalconyStructureIn1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform5` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMAX` · `updateaffectednmls` = "off"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/switch2` — `switch`
- inputs: 0 ← `transform5`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/OUT_base` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform6` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMAX` 0

#### `/BalconyStructureOut` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBannisters` — `subnet`

#### `/BannistersOut` — `null`
- inputs: 0 ← `CreateBannisters`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_base

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge3`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/attribcopy2` — `attribcopy`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge3`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv2

#### `/switchunreal_or_unity` — `switch`
- inputs: 0 ← `attribcopy1`; 1 ← `attribcopy2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../lightmap_style")`

#### `/switch_add_game_dev_uvs` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `switchunreal_or_unity`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddLightmapUVs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_add_game_dev_uvs`
- parms: `dtldel` = "coverage numnonpacked"

#### `/transform9` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/material1` — `material`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/Metal_GalvanizedRusty_01

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=1005)]: `group` = "@name=HW_Bolt @name=HW_Nut @name=HW_Washer @name=FloorPlate @name=Bannisters @name=BannisterMountPlate @name=Ibeam @name=MetalBackPlate" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/BuildingProps/BalconyMetal_01.BalconyMetal_01'

#### `/unity_material` — `attribcreate::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unity_material · `type1` = "index" · `string1` = relative/path/to/.mat/within/your/unity/project/including/the/.mat/extension

#### `/material2` — `material`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/Metal_Rusty_01_MTLX

#### `/switch1` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material`; 2 ← `unity_material`; 3 ← `material2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/mats` — `matnet`

#### `/BaseBoundsOut` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFloorPlate` (9 nodes, context Sop)


#### `/CreateFloorPlate/BaseBoundsIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseBoundsOut

#### `/CreateFloorPlate/transform8` — `xform`
- inputs: 0 ← `BaseBoundsIn2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.05 1 1.05 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMAX`

#### `/CreateFloorPlate/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../balc_flr_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFloorPlate/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = ƒ`ch("../../flr_bev_size")` · `filletshape` = ƒ`ch("../../filletshape")` · `divisions` = ƒ`ch("../../divisions2")` · `allowvertexsplits` = "on"

#### `/CreateFloorPlate/color1` — `color`
- inputs: 0 ← `polybevel2`
- parms: `class` = 3 · `color` = ƒ`ch("../../PlatformColorr")` ƒ`ch("../../PlatformColorg")` ƒ`ch("../../PlatformColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFloorPlate/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FloorPlate

#### `/CreateFloorPlate/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CreateFloorPlate/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

#### `/CreateFloorPlate/OUT` — `null` [display, render]
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBannisters` (12 nodes, context Sop)


#### `/CreateBannisters/BaseBoundsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseBoundsOut

#### `/CreateBannisters/transform7` — `xform`
- inputs: 0 ← `BaseBoundsIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.94999999999999996 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMAX`

#### `/CreateBannisters/prep_sweep_curve` — `subnet`
- inputs: 0 ← `transform7`

#### `/CreateBannisters/CreateBannister` — `subnet`
- inputs: 0 ← `prep_sweep_curve`

#### `/CreateBannisters/copy1` — `copyxform`
- inputs: 0 ← `CreateBannister`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../BannisterVerticalCopies")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../../BannisterVertSep")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateBannisters/BannisterOut` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBannisters/CreateBannisterMounts` — `subnet`
- inputs: 0 ← `BannisterOut`

#### `/CreateBannisters/groupdelete3` — `groupdelete`
- inputs: 0 ← `BannisterOut`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBannisters/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Bannisters

#### `/CreateBannisters/merge4` — `merge`
- inputs: 0 ← `attribcreate3`; 1 ← `CreateBannisterMounts`

#### `/CreateBannisters/switch2` — `switch` [display, render]
- inputs: 0 ← `attribcreate3`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBannisters/output0` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

### Network `/CreateBannisters/prep_sweep_curve` (8 nodes, context Sop)


#### `/CreateBannisters/prep_sweep_curve/transform3` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` ƒ`$ZMAX`

#### `/CreateBannisters/prep_sweep_curve/add1` — `add`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateBannisters/prep_sweep_curve/sort1` — `sort`
- inputs: 0 ← `add1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "shif" · `pointseed` = 0 · `pointoffset` = 1 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 1 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreateBannisters/prep_sweep_curve/add2` — `add`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateBannisters/prep_sweep_curve/transform6` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBannisters/prep_sweep_curve/transform4` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../MD_metal_extrusion_maker1/height")+ (ch("../../../balc_flr_height")*2)+ch("../../../BannisterVertSep")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CreateBannisters/prep_sweep_curve/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=259)]: `group` = "1 2" · `grouptype` = "points" · `offset` = ƒ`ch("../../../BanisterCornerBevel")` · `ptfilletshape` = ƒ`ch("../../../ptfilletshape")` · `filletshape` = "chamfer" · `divisions` = ƒ`ch("../../../CornerDivisions")` · `allowvertexsplits` = "on"

#### `/CreateBannisters/prep_sweep_curve/OUT` — `null` [display, render]
- inputs: 0 ← `polybevel1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBannisters/CreateBannister` (20 nodes, context Sop)

- dots: __dot1 ← grouprange1 0 1

#### `/CreateBannisters/CreateBannister/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../BannisterRadius")` · `order` = 2 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateBannisters/CreateBannister/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `circle1`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBannisters/CreateBannister/polyframe1` — `polyframe`
- inputs: 0 ← `(0)`

#### `/CreateBannisters/CreateBannister/convert1` — `convert`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBannisters/CreateBannister/skin1` — `skin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateBannisters/CreateBannister/grouprange1` — `grouprange`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateBannisters/CreateBannister/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBannisters/CreateBannister/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `circle1`; 1 ← `delete1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBannisters/CreateBannister/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateBannisters/CreateBannister/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateBannisters/CreateBannister/convert3` — `convert`
- inputs: 0 ← `copytopoints2`
- comment: Referenced from convert2
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert2/group")` · `fromtype` = ƒ`ch("../convert2/fromtype")` · `totype` = ƒ`ch("../convert2/totype")` · `surftype` = ƒ`ch("../convert2/surftype")` · `lodu` = ƒ`ch("../convert2/lodu")` · `lodv` = ƒ`ch("../convert2/lodv")` · `lodtrim` = ƒ`ch("../convert2/lodtrim")` · `divu` = ƒ`ch("../convert2/divu")` · `divv` = ƒ`ch("../convert2/divv")` · `divtrim` = ƒ`ch("../convert2/divtrim")` · `orderu` = ƒ`ch("../convert2/orderu")` · `orderv` = ƒ`ch("../convert2/orderv")` · `pastecoord` = ƒ`ch("../convert2/pastecoord")` · `pasteattrib` = ƒ`ch("../convert2/pasteattrib")` · `new` = ƒ`ch("../convert2/new")` · `interphull` = ƒ`ch("../convert2/interphull")` · `offset` = ƒ`ch("../convert2/offset")`

#### `/CreateBannisters/CreateBannister/divide1` — `divide`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateBannisters/CreateBannister/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBannisters/CreateBannister/BanisterBacks` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBannisters/CreateBannister/merge1` — `merge`
- inputs: 0 ← `convert2`; 1 ← `BanisterBacks`

#### `/CreateBannisters/CreateBannister/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateBannisters/CreateBannister/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `ptdel` = tangentu · `dtldel` = "coverage numnonpacked"

#### `/CreateBannisters/CreateBannister/normal2` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 89 · `origifzero` = "off"

#### `/CreateBannisters/CreateBannister/color1` — `color`
- inputs: 0 ← `normal2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../BannisterColorr")` ƒ`ch("../../../BannisterColorg")` ƒ`ch("../../../BannisterColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBannisters/CreateBannister/OUT` — `null` [display, render]
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBannisters/CreateBannisterMounts` (23 nodes, context Sop)


#### `/CreateBannisters/CreateBannisterMounts/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BanisterBacks · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBannisters/CreateBannisterMounts/group1` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.5 100 100 · `t` = ƒ`bbox("../../BannisterOut", D_XMIN)` 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBannisters/CreateBannisterMounts/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBannisters/CreateBannisterMounts/bound3` — `bound`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateBannisters/CreateBannisterMounts/group2` — `groupcreate`
- inputs: 0 ← `bound3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBannisters/CreateBannisterMounts/delete6` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBannisters/CreateBannisterMounts/transform7` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1000000000000001 1 1 · `scale` = 1.1000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBannisters/CreateBannisterMounts/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBannisters/CreateBannisterMounts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0144869 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBannisters/CreateBannisterMounts/delete7` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBannisters/CreateBannisterMounts/bound4` — `bound`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateBannisters/CreateBannisterMounts/group3` — `groupcreate`
- inputs: 0 ← `bound4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBannisters/CreateBannisterMounts/delete8` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBannisters/CreateBannisterMounts/transform8` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.1000000000000001 1 1 · `scale` = 1.1000000000000001 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBannisters/CreateBannisterMounts/reverse3` — `reverse`
- inputs: 0 ← `transform8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBannisters/CreateBannisterMounts/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0144869 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBannisters/CreateBannisterMounts/merge1` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `polyextrude3`

#### `/CreateBannisters/CreateBannisterMounts/groupdelete4u` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBannisters/CreateBannisterMounts/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4u`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = BannisterMountPlate

#### `/CreateBannisters/CreateBannisterMounts/color1` — `color`
- inputs: 0 ← `attribcreate4`
- parms: `class` = 3 · `color` = ƒ`ch("../../../BannisterColorr")` ƒ`ch("../../../BannisterColorg")` ƒ`ch("../../../BannisterColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBannisters/CreateBannisterMounts/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBannisters/CreateBannisterMounts/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateBannisters/CreateBannisterMounts/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/mats` (2 nodes, context Vop)


#### `/mats/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0 · `RustStyle` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`, `RustStyle`

#### `/mats/Metal_Rusty_01_MTLX` — `subnet`
- spare parms: `tabmenumask`

### Network `/mats/Metal_GalvanizedRusty_01` (34 nodes, context Vop)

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
- parms [defaults: consensus(n=51)]: `parmname` = convexity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "on" · `exportcontext` = surface

#### `/mats/Metal_GalvanizedRusty_01/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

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
- inputs: 0 ← `uv`; 1 ← `colormix1`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.45000000000000001 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Galvanized_01_basecolor.png · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Metal_Galvanized_01_roughness.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Galvanized_01_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on" · `uvscale` = 1 ƒ`ch("uvscale1")`

#### `/mats/Metal_GalvanizedRusty_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.40000000000000002 · `destmax` = 0.65000000000000002

#### `/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_usePointColor` = "off" · `rough` = 0.65000000000000002 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_WornAnvilIron_2k_alb.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_WornAnvilIron_2k_n.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/switcher` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = RustStyle · `parmlabel` = "Rust Style" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "off" · `tags` = ""

#### `/mats/Metal_GalvanizedRusty_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.70799999999999996

#### `/mats/Metal_GalvanizedRusty_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Metal_GalvanizedRusty_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.10000000000000001 · `destmin` = 0.20000000000000001 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.35399999999999998

#### `/mats/Metal_GalvanizedRusty_01/add1` — `add`
- inputs: 0 ← `fit3`; 1 ← `pow1`

#### `/mats/Metal_GalvanizedRusty_01/switch1` — `switch`
- inputs: 0 ← `switcher`; 1 ← `add1`; 2 ← `pow1`; 3 ← `fit3`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `MechanicalsMetal` (out 2); 1 ← `principledshader1` (out 2); 2 ← `switch1`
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

### Network `/mats/Metal_Rusty_01_MTLX` (7 nodes, context Vop)


#### `/mats/Metal_Rusty_01_MTLX/inputs` — `subinput` [display, render]

#### `/mats/Metal_Rusty_01_MTLX/mtlxdisplacement` — `mtlxdisplacement`
- parms [defaults: consensus(n=3)]: `signature` = default · `displacement` = 0 · `scale` = 1 · `displacement_vector3` = 0 0 0

#### `/mats/Metal_Rusty_01_MTLX/mtlxposition1` — `mtlxposition`
- parms [defaults: consensus(n=1)]: `space` = object

#### `/mats/Metal_Rusty_01_MTLX/mtlxnoise3d1` — `mtlxnoise3d`
- inputs: 2 ← `mtlxposition1`
- parms [defaults: consensus(n=1)]: `signature` = default · `amplitude` = 1 · `pivot` = 0 · `position` = 0 0 0 · `amplitude_color3` = 1 1 1 · `amplitude_color4` = 1 1 1 1 · `amplitude_vector2` = 1 1 · `amplitude_vector3` = 1 1 1 · `amplitude_vector4` = 1 1 1 1

#### `/mats/Metal_Rusty_01_MTLX/mtlxstandard_surface1` — `mtlxstandard_surface`
- inputs: 1 ← `mtlxnoise3d1`
- parms: `signature` = default

#### `/mats/Metal_Rusty_01_MTLX/surface_output` — `subnetconnector`
- inputs: 0 ← `mtlxstandard_surface1`
- parms [defaults: consensus(n=6)]: `connectorkind` = "output" · `parmaccess` = "" · `parmname` = surface · `parmlabel` = Surface · `parmtype` = "surface" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `useasparmdefiner` = "off" · `parmuniform` = "on"

#### `/mats/Metal_Rusty_01_MTLX/displacement_output` — `subnetconnector`
- inputs: 0 ← `mtlxdisplacement`
- parms [defaults: consensus(n=6)]: `connectorkind` = "output" · `parmaccess` = "" · `parmname` = displacement · `parmlabel` = Displacement · `parmtype` = "displacement" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `useasparmdefiner` = "off" · `parmuniform` = "on"

## Code (wrangles, Python, multi-line strings) in full
