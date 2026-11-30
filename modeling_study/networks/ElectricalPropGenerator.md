# ElectricalPropGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.ElectricalPropGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/ElectricalPropGenerator_2.0/AB_8_8Sop_1ElectricalPropGenerator_8_82.0`
- operator: `AB::ElectricalPropGenerator::2.0` label "Electrical Props"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 513
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity, 3 `3` MaterialX
- `add_uv_layout` "Add UV Layout" toggle · default `0`
- `add_lightmaps_uv` "Add Lightmap UV" toggle · default `0`
- `name_pack_on` "Name and Pack" toggle · default `0`
- `lightmap_style` "Lightmap Style" ordinal · default `0` · menu: 0 `0` Unreal Engine, 1 `1` Unity
- `h_attach_1` "H Attachment" ordinal · default `1` · menu: 0 `0` Electric Meter, 1 `1` Elbow, 2 `2` Wall Inlet
- `main_pipe_rad` "Pipe Radius" float · default `0.05` · range `0 10`
- `pipe_lngth_1` "Pipe H Length 01" float · default `2` · range `0.0001! 10`
- `pipe_lngth_2` "Pipe V Length 01" float · default `0.5` · range `0.0001! 10`
- `elbow_rad` "Elbow Radius" float · default `0.25` · range `0 10`
- `pipe_end_01_length` "Pipe End 01 Length" float · default `0.2` · range `0.1 10`
- `sepparm` "Separator" separator · default ``
- `num_h_straps` "H Straps Amount" integer · default `3` · range `1! 50`
- `num_v_straps` "V Straps Amount" integer · default `1` · range `1! 10`
- `strap_width` "Strap Width" float · default `0.05` · range `0 10`
- `strap_thickness` "Strap Thickness" float · default `0.01` · range `-1 1`
- `strap_length` "Strap Length" float · default `0.1` · range `0 10`

## Node type census

`object_merge` 55, `delete` 50, `null` 46, `xform` 42, `copytopoints` 27, `groupcreate` 26, `subnet` 21, `merge` 19, `polyextrude::2.0` 18, `attribwrangle` 15, `circle` 15, `attribcreate::2.0` 15, `fuse` 14, `switch` 14, `uvunwrap` 12, `normal` 11, `groupdelete` 11, `reverse` 10, `convert` 9, `attribdelete` 9, `uvlayout::3.0` 9, `skin` 8, `polybevel::2.0` 8, `line` 7, `divide` 6, `grouprange` 4, `texture` 4, `color` 4, `uvquickshade` 3, `uvtransform::2.0` 3, `polybevel::3.0` 2, `resample` 2, `attribcopy` 2, `polyframe` 1, `polyfill` 1, `join` 1, `box` 1, `carve` 1, `bound` 1, `boolean::2.0` 1, `knife` 1, `material` 1, `pack` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (72 nodes, context Sop)


#### `/elbow_create` — `subnet`

#### `/create_h_length` — `subnet`

#### `/create_clasp_01` — `subnet`

#### `/main_elbow_attach_pts` — `subnet`

#### `/create_v_length` — `subnet`

#### `/create_v_length1` — `subnet`

#### `/VerticalPipeIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../v_pipe_place/VerticalPipeOut

#### `/HorizontalPipeIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../h_pipe_place/HorizontalPipeOut

#### `/MetalElbowIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../elbow_create/MetalElbowOut

#### `/obHorizontalStrapsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../h_straps_01/HorizontalStrapsOut

#### `/VerticalStrapsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../v_straps_02/VerticalStrapsOut

#### `/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../v_attach/VERT_ATTACH_OUT

#### `/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../h_attach/HORZ_ATTACH_OUT

#### `/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../v_attach_1/VERT_ATTACH_OUT

#### `/merge1` — `merge`
- inputs: 0 ← `VerticalPipeIn`; 1 ← `HorizontalPipeIn`; 2 ← `MetalElbowIn1`; 3 ← `obHorizontalStrapsIn`; 4 ← `VerticalStrapsIn`; 5 ← `object_merge11`; 6 ← `object_merge12`; 7 ← `object_merge13`

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1061)]: `group1` = "bevelprims elbow extrude* EdgeBev1 abseams EdgePoints1 EdgePoints2 patch"

#### `/delete1` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = PipeConnectorMetal · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PipeConnectorMetal

#### `/delete2` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = PipeConnectorMetal · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/delete3` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "pipe pipe_connect_01 @name=MetalElbow" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MeterGlass

#### `/delete6` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "MeterMetal metal" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/groupdelete7` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MeterMetal

#### `/delete7` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = metal_ring · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/groupdelete6` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MetalRing

#### `/delete4` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = "pipe pipe_connect_01 @name=MetalElbow" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Pipes

#### `/merge2` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate5`; 3 ← `attribcreate4`; 4 ← `attribcreate3`

#### `/null2` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 3 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res4"

#### `/uv_layout` — `switch`
- inputs: 0 ← `null2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_uv_layout")`

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `uv_layout`; 1 ← `uv_layout`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `connectivityoverrides` = 1 · `targetassignment` = 1 · `areaadjustment` = 1 · `projoffset` = 1 · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "off" · `packingadvanced` = 1 · `resolution` = "res2" · `rectanglesgroup` = 1

#### `/attribcopy2` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv1 · `usenewname` = "on" · `newname` = uv2

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribcopy2`
- parms: `vtxdel` = uv1

#### `/switch3` — `switch`
- inputs: 0 ← `uvlayout2`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../lightmap_style")`

#### `/switch2` — `switch`
- inputs: 0 ← `uv_layout`; 1 ← `switch3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_lightmaps_uv")`

#### `/null3` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/color1` — `color`
- inputs: 0 ← `null3`
- parms: `group` = @name=MetalRing · `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=MeterGlass · `class` = 3 · `color` = 0.85199999809265137 0.97730666399002075 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=MeterMetal · `class` = 3 · `color` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = "@name=PipeConnectorMetal @name=Pipes" · `class` = 3 · `color` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/null1` — `null`
- inputs: 0 ← `color4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/material1` — `material`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1005)]: `group` = @name=MeterGlass · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/AutomotiveMaterials/Materials/Exterior/Glass/MI_Glass_Tinted.MI_Glass_Tinted'

#### `/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = "@name=PipeConnectorMetal @name=Pipes" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = @name=MetalRing · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/AutomotiveMaterials/Materials/Exterior/Metal/MI_Metal_Frosted.MI_Metal_Frosted'

#### `/unreal_material3` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material2`
- parms [defaults: consensus(n=1005)]: `group` = @name=MeterMetal · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/AutomotiveMaterials/Materials/Exterior/Metal/MI_Metal_Frosted.MI_Metal_Frosted'

#### `/unity_material` — `attribcreate::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unity_material · `type1` = "index" · `string1` = relative/path/to/.mat/within/your/unity/project/including/the/.mat/extension

#### `/switch4` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material3`; 2 ← `unity_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/OUT_bsae` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CTRL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `main_pipe_rad` = ƒ`ch("../main_pipe_rad")` · `pipe_lngth_1` = ƒ`ch("../pipe_lngth_1")` · `pipe_lngth_2` = ƒ`ch("../pipe_lngth_2")`
- spare parms: `copyinput`, `cacheinput`, `main_pipe_rad`, `pipe_lngth_1`, `pipe_lngth_2`

#### `/h_straps_01` — `subnet`

#### `/v_pipe_place` — `subnet`

#### `/h_pipe_place` — `subnet`

#### `/v_straps_02` — `subnet`

#### `/v_attach` — `subnet`

#### `/h_attach` — `subnet`

#### `/v_pipe_place1` — `subnet`

#### `/v_attach_1` — `subnet`

#### `/parts` — `subnet`

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_bsae

#### `/pack1` — `pack`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "on" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge8`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/elbow_create` (25 nodes, context Sop)


#### `/elbow_create/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../elbow_rad")` · `order` = 4 · `divs` = 12 · `arc` = "openarc" · `angle` = 180 270

#### `/elbow_create/transform3` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/elbow_create/grouprange1` — `grouprange`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/elbow_create/delete7` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/elbow_create/delete8` — `delete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/elbow_create/pointwrangle3` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `snippet` = "@N = {0,1,0};    " · `bindings` = 0 · `groupbindings` = 0

#### `/elbow_create/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_h_length/PIPE_CONN_ST_OUT

#### `/elbow_create/transform4` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/elbow_create/transform5` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/elbow_create/copytopoints5` — `copytopoints`
- inputs: 0 ← `transform5`; 1 ← `pointwrangle3`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/elbow_create/circle5` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")` · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/elbow_create/polyframe1` — `polyframe`
- inputs: 0 ← `grouprange1`

#### `/elbow_create/copytopoints6` — `copytopoints`
- inputs: 0 ← `circle5`; 1 ← `polyframe1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/elbow_create/skin2` — `skin`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/elbow_create/uvtexture2` — `texture`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/elbow_create/convert2` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 1 · `lodv` = 1 · `divu` = 0 · `divv` = 1 · `orderu` = 4

#### `/elbow_create/transform6` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/elbow_create/merge3` — `merge`
- inputs: 0 ← `transform6`; 1 ← `copytopoints5`; 2 ← `convert2`

#### `/elbow_create/transform7` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/elbow_create/elbow` — `groupcreate`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/elbow_create/attribdelete2` — `attribdelete`
- inputs: 0 ← `elbow`
- parms: `ptdel` = "tangentu N"

#### `/elbow_create/normal2` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/elbow_create/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MetalElbow

#### `/elbow_create/MeterMetal` — `groupcreate`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/elbow_create/MetalElbowOut` — `null` [display, render]
- inputs: 0 ← `MeterMetal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_h_length` (58 nodes, context Sop)


#### `/create_h_length/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")+.03` · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/create_h_length/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/create_h_length/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.0050000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/create_h_length/delete5` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = "bevelprims extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_h_length/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_h_length/transform1` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_h_length/fuse1` — `fuse`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/create_h_length/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0,0,-1};    " · `bindings` = 0 · `groupbindings` = 0

#### `/create_h_length/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")+.01` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_h_length/copytopoints1` — `copytopoints`
- inputs: 0 ← `circle2`; 1 ← `pointwrangle1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_h_length/reverse1` — `reverse`
- inputs: 0 ← `copytopoints1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_h_length/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.044617200000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_h_length/flange_edge_bev_1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/create_h_length/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `flange_edge_bev_1`
- parms [defaults: consensus(n=259)]: `group` = flange_edge_bev_1 · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/create_h_length/divide1` — `divide`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/create_h_length/delete3` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_h_length/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_h_length/transform2` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_h_length/fuse2` — `fuse`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/create_h_length/pointwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0,0,-1};    " · `bindings` = 0 · `groupbindings` = 0

#### `/create_h_length/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 -0 1 · `dist` = ƒ`ch("../../CTRL/pipe_lngth_1")` · `points` = 2 · `order` = 2

#### `/create_h_length/divide2` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/create_h_length/merge1` — `merge`
- inputs: 0 ← `divide2`; 1 ← `divide1`

#### `/create_h_length/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = flange_edge_bev_1

#### `/create_h_length/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_h_length/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "off" · `packingadvanced` = 1 · `resolution` = "res2"

#### `/create_h_length/pipe_connect_01` — `groupcreate`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_h_length/attribdelete1` — `attribdelete`
- inputs: 0 ← `pipe_connect_01`
- parms: `dtldel` = "coverage numnonpacked"

#### `/create_h_length/copytopoints2` — `copytopoints`
- inputs: 0 ← `line1`; 1 ← `pointwrangle2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_h_length/LENGTH_LINE_OUT` — `null`
- inputs: 0 ← `copytopoints2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_h_length/delete1` — `delete`
- inputs: 0 ← `LENGTH_LINE_OUT`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_h_length/PIPE_CONN_ST_OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_h_length/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_ST_OUT

#### `/create_h_length/copytopoints3` — `copytopoints`
- inputs: 0 ← `object_merge1`; 1 ← `delete1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_h_length/PIPE_CONN_END_OUT` — `null`
- inputs: 0 ← `copytopoints3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_h_length/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_h_length/copytopoints4` — `copytopoints`
- inputs: 0 ← `circle3`; 1 ← `LENGTH_LINE_OUT`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_h_length/skin1` — `skin`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/create_h_length/reverse2` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_h_length/uvtexture1` — `texture`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/create_h_length/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_h_length/polyfill1` — `polyfill`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/create_h_length/delete7` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_h_length/delete8` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_h_length/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `vtxdel` = uv

#### `/create_h_length/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/create_h_length/merge3` — `merge`
- inputs: 0 ← `delete7`; 1 ← `uvunwrap3`

#### `/create_h_length/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `merge3`
- parms: `g0` = 0

#### `/create_h_length/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_h_length/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 5 1

#### `/create_h_length/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_ST_OUT

#### `/create_h_length/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_END_OUT

#### `/create_h_length/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_OUT

#### `/create_h_length/merge2` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/create_h_length/pipe` — `groupcreate`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_h_length/PIPE_OUT` — `null`
- inputs: 0 ← `pipe`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_h_length/normal1` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_h_length/HORIZ_PIPE_OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_clasp_01` (35 nodes, context Sop)


#### `/create_clasp_01/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")` · `order` = 2 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/create_clasp_01/end_pts` — `grouprange`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=378)]: `groupname1` = $OS · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/create_clasp_01/delete12` — `delete`
- inputs: 0 ← `end_pts`
- parms [defaults: consensus(n=3347)]: `group` = end_pts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_clasp_01/pointwrangle5` — `attribwrangle`
- inputs: 0 ← `delete12`
- parms: `snippet` = "@N = {0,-1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_clasp_01/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../circle6/scale")+.04` · `points` = 2 · `order` = 4

#### `/create_clasp_01/delete14` — `delete`
- inputs: 0 ← `pointwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_clasp_01/copytopoints9` — `copytopoints`
- inputs: 0 ← `line3`; 1 ← `delete14`
- parms [defaults: consensus(n=54)]: `targetgroup` = end_pts

#### `/create_clasp_01/pointwrangle6` — `attribwrangle`
- inputs: 0 ← `copytopoints9`
- parms: `snippet` = "@N = {1 ,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_clasp_01/line5` — `line`
- comment: Referenced from line3
- parms [defaults: consensus(n=191)]: `type` = ƒ`ch("../line3/type")` · `origin` = ƒ`ch("../line3/originx")` ƒ`ch("../line3/originy")` ƒ`ch("../line3/originz")` · `dir` = ƒ`ch("../line3/dirx")` ƒ`ch("../line3/diry")` ƒ`ch("../line3/dirz")` · `dist` = ƒ`ch("../line3/dist")` · `points` = ƒ`ch("../line3/points")` · `order` = ƒ`ch("../line3/order")`

#### `/create_clasp_01/delete13` — `delete`
- inputs: 0 ← `pointwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_clasp_01/copytopoints10` — `copytopoints`
- inputs: 0 ← `line5`; 1 ← `delete13`
- parms [defaults: consensus(n=54)]: `targetgroup` = end_pts

#### `/create_clasp_01/pointwrangle7` — `attribwrangle`
- inputs: 0 ← `copytopoints10`
- parms: `snippet` = "@N = {-1 ,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_clasp_01/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../strap_length")` · `points` = 2 · `order` = 2

#### `/create_clasp_01/copytopoints7` — `copytopoints`
- inputs: 0 ← `line2`; 1 ← `pointwrangle6`
- parms [defaults: consensus(n=54)]: `targetgroup` = 1

#### `/create_clasp_01/attribdelete4` — `attribdelete`
- inputs: 0 ← `copytopoints7`
- parms: `ptdel` = N

#### `/create_clasp_01/line4` — `line`
- comment: Referenced from line2
- parms [defaults: consensus(n=191)]: `type` = ƒ`ch("../line2/type")` · `origin` = ƒ`ch("../line2/originx")` ƒ`ch("../line2/originy")` ƒ`ch("../line2/originz")` · `dir` = ƒ`ch("../line2/dirx")` ƒ`ch("../line2/diry")` ƒ`ch("../line2/dirz")` · `dist` = ƒ`ch("../line2/dist")` · `points` = ƒ`ch("../line2/points")` · `order` = ƒ`ch("../line2/order")`

#### `/create_clasp_01/copytopoints8` — `copytopoints`
- inputs: 0 ← `line4`; 1 ← `pointwrangle7`
- parms [defaults: consensus(n=54)]: `targetgroup` = 1

#### `/create_clasp_01/merge5` — `merge`
- inputs: 0 ← `attribdelete4`; 1 ← `copytopoints9`; 2 ← `circle6`; 3 ← `copytopoints10`; 4 ← `copytopoints8`

#### `/create_clasp_01/join1` — `join`
- inputs: 0 ← `merge5`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/create_clasp_01/convert4` — `convert`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_clasp_01/polyextrude_width` — `polyextrude::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`ch("../../strap_width")` · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_clasp_01/IN` — `null`
- inputs: 0 ← `polyextrude_width`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_clasp_01/EdgePoints1` — `groupcreate`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../line2/dist")*0.2` 1 1 · `t` = ƒ`bbox("../IN", D_XMIN)` 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_clasp_01/EdgePoints2` — `groupcreate`
- inputs: 0 ← `EdgePoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../line2/dist")*0.2` 1 1 · `t` = ƒ`bbox("../IN", D_XMAX)` 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_clasp_01/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgePoints2`
- parms [defaults: consensus(n=385)]: `group` = EdgePoints* · `grouptype` = "points" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 12

#### `/create_clasp_01/polyextrude_thickness` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../strap_thickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_clasp_01/transform9` — `xform`
- inputs: 0 ← `polyextrude_thickness`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = 1 1 1 · `scale` = 1

#### `/create_clasp_01/fuse3` — `fuse`
- inputs: 0 ← `transform9`

#### `/create_clasp_01/attribdelete5` — `attribdelete`
- inputs: 0 ← `fuse3`
- parms: `ptdel` = N

#### `/create_clasp_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/create_clasp_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 2

#### `/create_clasp_01/switch1` — `switch`
- inputs: 0 ← `attribdelete5`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/create_clasp_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_clasp_01/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_clasp_01/HORIZ_PIPE_OUT1` — `null` [display, render]
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/main_elbow_attach_pts` (41 nodes, context Sop)


#### `/main_elbow_attach_pts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../elbow_create/MetalElbowOut

#### `/main_elbow_attach_pts/delete1` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/group1` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 2

#### `/main_elbow_attach_pts/delete4` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/transform1` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/main_elbow_attach_pts/fuse1` — `fuse`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/main_elbow_attach_pts/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/main_elbow_attach_pts/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/transform2` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/main_elbow_attach_pts/fuse2` — `fuse`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/main_elbow_attach_pts/pointwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0,0,-1};" · `bindings` = 0 · `groupbindings` = 0

#### `/main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y` — `null`
- inputs: 0 ← `pointwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Z` — `null`
- inputs: 0 ← `pointwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/main_elbow_attach_pts/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../v_pipe_place/VerticalPipeOut

#### `/main_elbow_attach_pts/delete5` — `delete`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/group2` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = -0.5

#### `/main_elbow_attach_pts/delete7` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/transform3` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/main_elbow_attach_pts/fuse3` — `fuse`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/main_elbow_attach_pts/pointwrangle3` — `attribwrangle`
- inputs: 0 ← `fuse3`
- parms: `snippet` = "@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/main_elbow_attach_pts/VERT_ATTACH_Y` — `null`
- inputs: 0 ← `pointwrangle3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/main_elbow_attach_pts/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../h_pipe_place/HorizontalPipeOut

#### `/main_elbow_attach_pts/delete8` — `delete`
- inputs: 0 ← `object_merge12`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/delete10` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/group3` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 2

#### `/main_elbow_attach_pts/delete9` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/transform4` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/main_elbow_attach_pts/fuse4` — `fuse`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/main_elbow_attach_pts/pointwrangle4` — `attribwrangle`
- inputs: 0 ← `fuse4`
- parms: `snippet` = "@N = {0,0,-1};" · `bindings` = 0 · `groupbindings` = 0

#### `/main_elbow_attach_pts/HORZ_ATTACH_Z` — `null`
- inputs: 0 ← `pointwrangle4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/main_elbow_attach_pts/object_merge9` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../h_attach/HORZ_ATTACH_OUT

#### `/main_elbow_attach_pts/delete11` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/delete12` — `delete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/group4` — `groupcreate`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 1

#### `/main_elbow_attach_pts/delete13` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/main_elbow_attach_pts/transform5` — `xform`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/main_elbow_attach_pts/fuse5` — `fuse`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/main_elbow_attach_pts/pointwrangle5` — `attribwrangle`
- inputs: 0 ← `fuse5`
- parms: `snippet` = "@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/main_elbow_attach_pts/VERT_ATTACH_Y1` — `null`
- inputs: 0 ← `pointwrangle5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_v_length` (52 nodes, context Sop)


#### `/create_v_length/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")+.03` · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/create_v_length/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/create_v_length/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.0050000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/create_v_length/delete5` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = "bevelprims extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_v_length/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_v_length/transform1` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_v_length/fuse1` — `fuse`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/create_v_length/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0,0,-1};    " · `bindings` = 0 · `groupbindings` = 0

#### `/create_v_length/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")+.01` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_v_length/copytopoints1` — `copytopoints`
- inputs: 0 ← `circle2`; 1 ← `pointwrangle1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length/reverse1` — `reverse`
- inputs: 0 ← `copytopoints1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_v_length/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.044617200000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_v_length/flange_edge_bev_1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/create_v_length/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `flange_edge_bev_1`
- parms [defaults: consensus(n=259)]: `group` = flange_edge_bev_1 · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/create_v_length/divide1` — `divide`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/create_v_length/delete3` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_v_length/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_v_length/transform2` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_v_length/fuse2` — `fuse`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/create_v_length/pointwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0,0,-1};    " · `bindings` = 0 · `groupbindings` = 0

#### `/create_v_length/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 -0 1 · `dist` = ƒ`ch("../../CTRL/pipe_lngth_2")` · `points` = 2 · `order` = 2

#### `/create_v_length/divide2` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/create_v_length/merge1` — `merge`
- inputs: 0 ← `divide2`; 1 ← `divide1`

#### `/create_v_length/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = flange_edge_bev_1

#### `/create_v_length/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_v_length/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "off" · `packingadvanced` = 1 · `resolution` = "res2"

#### `/create_v_length/pipe_connect_01` — `groupcreate`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_v_length/attribdelete1` — `attribdelete`
- inputs: 0 ← `pipe_connect_01`
- parms: `dtldel` = "coverage numnonpacked"

#### `/create_v_length/copytopoints2` — `copytopoints`
- inputs: 0 ← `line1`; 1 ← `pointwrangle2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length/LENGTH_LINE_OUT` — `null`
- inputs: 0 ← `copytopoints2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length/delete1` — `delete`
- inputs: 0 ← `LENGTH_LINE_OUT`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_v_length/PIPE_CONN_ST_OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_ST_OUT

#### `/create_v_length/copytopoints3` — `copytopoints`
- inputs: 0 ← `object_merge1`; 1 ← `delete1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length/PIPE_CONN_END_OUT` — `null`
- inputs: 0 ← `copytopoints3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_v_length/copytopoints4` — `copytopoints`
- inputs: 0 ← `circle3`; 1 ← `LENGTH_LINE_OUT`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length/skin1` — `skin`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/create_v_length/reverse2` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_v_length/uvtexture1` — `texture`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/create_v_length/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_v_length/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `convert1`
- parms: `g0` = 0

#### `/create_v_length/switch1` — `switch`
- inputs: 0 ← `convert1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_v_length/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 5 1

#### `/create_v_length/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_ST_OUT

#### `/create_v_length/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_END_OUT

#### `/create_v_length/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_OUT

#### `/create_v_length/merge2` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/create_v_length/pipe` — `groupcreate`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_v_length/PIPE_OUT` — `null`
- inputs: 0 ← `pipe`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length/normal1` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_v_length/HORIZ_PIPE_OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_v_length1` (52 nodes, context Sop)


#### `/create_v_length1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")+.03` · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/create_v_length1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/create_v_length1/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.0050000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/create_v_length1/delete5` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = "bevelprims extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_v_length1/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_v_length1/transform1` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_v_length1/fuse1` — `fuse`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/create_v_length1/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0,0,-1};    " · `bindings` = 0 · `groupbindings` = 0

#### `/create_v_length1/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")+.01` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_v_length1/copytopoints1` — `copytopoints`
- inputs: 0 ← `circle2`; 1 ← `pointwrangle1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length1/reverse1` — `reverse`
- inputs: 0 ← `copytopoints1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_v_length1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.044617200000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_v_length1/flange_edge_bev_1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 89 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/create_v_length1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `flange_edge_bev_1`
- parms [defaults: consensus(n=259)]: `group` = flange_edge_bev_1 · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on" · `usecornerprims` = "on" · `useedgeprims` = "on"

#### `/create_v_length1/divide1` — `divide`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/create_v_length1/delete3` — `delete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_v_length1/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = bevelprims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_v_length1/transform2` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/create_v_length1/fuse2` — `fuse`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/create_v_length1/pointwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0,0,-1};    " · `bindings` = 0 · `groupbindings` = 0

#### `/create_v_length1/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 -0 1 · `dist` = ƒ`ch("../../CTRL/pipe_lngth_2")` · `points` = 2 · `order` = 2

#### `/create_v_length1/divide2` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/create_v_length1/merge1` — `merge`
- inputs: 0 ← `divide2`; 1 ← `divide1`

#### `/create_v_length1/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = flange_edge_bev_1

#### `/create_v_length1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_v_length1/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "off" · `packingadvanced` = 1 · `resolution` = "res2"

#### `/create_v_length1/pipe_connect_01` — `groupcreate`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_v_length1/attribdelete1` — `attribdelete`
- inputs: 0 ← `pipe_connect_01`
- parms: `dtldel` = "coverage numnonpacked"

#### `/create_v_length1/copytopoints2` — `copytopoints`
- inputs: 0 ← `line1`; 1 ← `pointwrangle2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length1/LENGTH_LINE_OUT` — `null`
- inputs: 0 ← `copytopoints2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length1/delete1` — `delete`
- inputs: 0 ← `LENGTH_LINE_OUT`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_v_length1/PIPE_CONN_ST_OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_ST_OUT

#### `/create_v_length1/copytopoints3` — `copytopoints`
- inputs: 0 ← `object_merge1`; 1 ← `delete1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length1/PIPE_CONN_END_OUT` — `null`
- inputs: 0 ← `copytopoints3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length1/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../CTRL/main_pipe_rad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/create_v_length1/copytopoints4` — `copytopoints`
- inputs: 0 ← `circle3`; 1 ← `LENGTH_LINE_OUT`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_v_length1/skin1` — `skin`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/create_v_length1/reverse2` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_v_length1/uvtexture1` — `texture`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/create_v_length1/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_v_length1/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `convert1`
- parms: `g0` = 0

#### `/create_v_length1/switch1` — `switch`
- inputs: 0 ← `convert1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_v_length1/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 5 1

#### `/create_v_length1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_ST_OUT

#### `/create_v_length1/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_CONN_END_OUT

#### `/create_v_length1/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PIPE_OUT

#### `/create_v_length1/merge2` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/create_v_length1/pipe` — `groupcreate`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_v_length1/PIPE_OUT` — `null`
- inputs: 0 ← `pipe`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_v_length1/normal1` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_v_length1/HORIZ_PIPE_OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/h_straps_01` (11 nodes, context Sop)


#### `/h_straps_01/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_clasp_01/HORIZ_PIPE_OUT1

#### `/h_straps_01/transform8` — `xform`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/h_straps_01/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_h_length/LENGTH_LINE_OUT

#### `/h_straps_01/resample1` — `resample`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../num_h_straps")+1`

#### `/h_straps_01/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/h_straps_01/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/h_straps_01/copytopoints3` — `copytopoints`
- inputs: 0 ← `transform8`; 1 ← `delete5`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/h_straps_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/h_straps_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/h_straps_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Straps

#### `/h_straps_01/HorizontalStrapsOut` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/v_pipe_place` (6 nodes, context Sop)


#### `/v_pipe_place/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_v_length/HORIZ_PIPE_OUT

#### `/v_pipe_place/transform4` — `xform`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/v_pipe_place/object_merge2` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y

#### `/v_pipe_place/copytopoints2` — `copytopoints`
- inputs: 0 ← `transform4`; 1 ← `object_merge2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/v_pipe_place/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VerticalPipe

#### `/v_pipe_place/VerticalPipeOut` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/h_pipe_place` (6 nodes, context Sop)

- dots: __dot1 ← object_merge3 0 1

#### `/h_pipe_place/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_h_length/HORIZ_PIPE_OUT

#### `/h_pipe_place/transform3` — `xform`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/h_pipe_place/copytopoints1` — `copytopoints`
- inputs: 0 ← `transform3`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/h_pipe_place/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Z

#### `/h_pipe_place/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = HorizontalPipe

#### `/h_pipe_place/HorizontalPipeOut` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/v_straps_02` (14 nodes, context Sop)


#### `/v_straps_02/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_clasp_01/HORIZ_PIPE_OUT1

#### `/v_straps_02/transform8` — `xform`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/v_straps_02/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_v_length/LENGTH_LINE_OUT

#### `/v_straps_02/resample1` — `resample`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../num_v_straps")+1`

#### `/v_straps_02/grouprange1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/v_straps_02/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/v_straps_02/copytopoints3` — `copytopoints`
- inputs: 0 ← `transform8`; 1 ← `delete5`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/v_straps_02/transform4` — `xform`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 180 · `s` = 1 1 1 · `scale` = 1

#### `/v_straps_02/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y

#### `/v_straps_02/copytopoints2` — `copytopoints`
- inputs: 0 ← `transform4`; 1 ← `object_merge2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/v_straps_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/v_straps_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/v_straps_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Straps

#### `/v_straps_02/VerticalStrapsOut` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/v_attach` (7 nodes, context Sop)


#### `/v_attach/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/VERT_ATTACH_Y

#### `/v_attach/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../parts/pipe_end_01/OUT

#### `/v_attach/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../parts/electrical_meter/OUT

#### `/v_attach/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/v_attach/copytopoints1` — `copytopoints`
- inputs: 0 ← `switch1`; 1 ← `object_merge8`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/v_attach/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/v_attach/VERT_ATTACH_OUT` — `null` [display, render]
- inputs: 0 ← `uvlayout1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/h_attach` (10 nodes, context Sop)


#### `/h_attach/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/HORZ_ATTACH_Z

#### `/h_attach/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../parts/electrical_meter/OUT

#### `/h_attach/transform1` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/h_attach/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../elbow_create/MetalElbowOut

#### `/h_attach/transform2` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/h_attach/switch2` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/h_attach/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../parts/pipe_end_01/OUT

#### `/h_attach/switch1` — `switch`
- inputs: 0 ← `transform1`; 1 ← `switch2`; 2 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../h_attach_1")`

#### `/h_attach/copytopoints1` — `copytopoints`
- inputs: 0 ← `switch1`; 1 ← `object_merge8`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/h_attach/HORZ_ATTACH_OUT` — `null` [display, render]
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/v_pipe_place1` (5 nodes, context Sop)


#### `/v_pipe_place1/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_v_length1/HORIZ_PIPE_OUT

#### `/v_pipe_place1/transform4` — `xform`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/v_pipe_place1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y

#### `/v_pipe_place1/copytopoints2` — `copytopoints`
- inputs: 0 ← `transform4`; 1 ← `object_merge2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/v_pipe_place1/V_PIPE_OUT` — `null` [display, render]
- inputs: 0 ← `copytopoints2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/v_attach_1` (6 nodes, context Sop)


#### `/v_attach_1/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../main_elbow_attach_pts/VERT_ATTACH_Y1

#### `/v_attach_1/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../parts/pipe_end_01/OUT

#### `/v_attach_1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../parts/electrical_meter/OUT

#### `/v_attach_1/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/v_attach_1/copytopoints1` — `copytopoints`
- inputs: 0 ← `switch1`; 1 ← `object_merge8`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/v_attach_1/VERT_ATTACH_OUT` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts` (2 nodes, context Sop)


#### `/parts/electrical_meter` — `subnet` [display, render]

#### `/parts/pipe_end_01` — `subnet`

### Network `/parts/electrical_meter` (22 nodes, context Sop)


#### `/parts/electrical_meter/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../bottom/BOTTOM_OUT

#### `/parts/electrical_meter/object_merge4` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CENTER_BASE_OUT

#### `/parts/electrical_meter/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../top/TOP_OUT

#### `/parts/electrical_meter/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../top_lid/TOP_LID_OUT

#### `/parts/electrical_meter/merge1` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge4`; 2 ← `object_merge6`; 3 ← `object_merge7`

#### `/parts/electrical_meter/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts/electrical_meter/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 90 · `s` = 1 1 1 · `scale` = 1

#### `/parts/electrical_meter/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/parts/electrical_meter/OUT` — `null`
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/parts/electrical_meter/box4` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.5 0.050000000000000003 ƒ`bbox("../CONN_IN", D_XSIZE)+.05` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/parts/electrical_meter/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `box4`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = ƒ`ch("inset")` · `inset` = 0.0060000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/parts/electrical_meter/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/parts/electrical_meter/MeterMetal` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/electrical_meter/CENTER_BASE_OUT` — `null`
- inputs: 0 ← `MeterMetal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/parts/electrical_meter/bottom` — `subnet`

#### `/parts/electrical_meter/top` — `subnet`

#### `/parts/electrical_meter/top_lid` — `subnet`

#### `/parts/electrical_meter/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../create_h_length/PIPE_CONN_ST_OUT

#### `/parts/electrical_meter/bound1` — `bound`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/parts/electrical_meter/CONN_IN` — `null`
- inputs: 0 ← `object_merge5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts/electrical_meter/bottom` (8 nodes, context Sop)


#### `/parts/electrical_meter/bottom/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CENTER_BASE_OUT

#### `/parts/electrical_meter/bottom/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = 4 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/parts/electrical_meter/bottom/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.0050000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/bottom/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4830278754234314 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/bottom/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/parts/electrical_meter/bottom/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/parts/electrical_meter/bottom/MeterMetal` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/electrical_meter/bottom/BOTTOM_OUT` — `null` [display, render]
- inputs: 0 ← `MeterMetal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts/electrical_meter/top` (21 nodes, context Sop)


#### `/parts/electrical_meter/top/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CENTER_BASE_OUT

#### `/parts/electrical_meter/top/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/parts/electrical_meter/top/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.02 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.026690632104873657 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/top/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("inset")` · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/top/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.28568917512893677 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/parts/electrical_meter/top/reverse1` — `reverse`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/parts/electrical_meter/top/FOR_LID` — `null`
- inputs: 0 ← `polyextrude15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/parts/electrical_meter/top/merge2` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `FOR_LID`

#### `/parts/electrical_meter/top/fuse1` — `fuse`
- inputs: 0 ← `merge2`

#### `/parts/electrical_meter/top/metal` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/electrical_meter/top/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `metal`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/parts/electrical_meter/top/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/parts/electrical_meter/top/create_class_dial` — `subnet`

#### `/parts/electrical_meter/top/merge1` — `merge`
- inputs: 0 ← `normal1`; 1 ← `create_class_dial`

#### `/parts/electrical_meter/top/TOP_OUT` — `null` [display, render]
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/parts/electrical_meter/top/delete2` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/parts/electrical_meter/top/group1` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/parts/electrical_meter/top/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/parts/electrical_meter/top/FRONT_BASE_OUT` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/parts/electrical_meter/top/reverse2` — `reverse`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/parts/electrical_meter/top/create_class_dial` (26 nodes, context Sop)


#### `/parts/electrical_meter/top/create_class_dial/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`bbox("../../FRONT_BASE_OUT", D_YSIZE)/2` ƒ`ch("radx")` · `t` = ƒ`centroid("../../FRONT_BASE_OUT", D_X)` ƒ`centroid("../../FRONT_BASE_OUT", D_Y)` ƒ`centroid("../../FRONT_BASE_OUT", D_Z)` · `r` = 0 0 0 · `scale` = 0.90000000000000002 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/parts/electrical_meter/top/create_class_dial/transform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.01 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.90000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/transform6` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.90000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/merge1` — `merge`
- inputs: 0 ← `circle1`; 1 ← `transform4`; 2 ← `transform5`; 3 ← `transform6`

#### `/parts/electrical_meter/top/create_class_dial/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/parts/electrical_meter/top/create_class_dial/merge3` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`

#### `/parts/electrical_meter/top/create_class_dial/skin2` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/parts/electrical_meter/top/create_class_dial/convert1` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/parts/electrical_meter/top/create_class_dial/carve1` — `carve`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "on" · `domainv2` = 0.5 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/parts/electrical_meter/top/create_class_dial/delete4` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/parts/electrical_meter/top/create_class_dial/transform7` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.094360113143920898 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.0050000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.0050000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.80000000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top/create_class_dial/merge4` — `merge`
- inputs: 0 ← `delete4`; 1 ← `transform7`; 2 ← `transform8`; 3 ← `transform9`; 4 ← `transform10`

#### `/parts/electrical_meter/top/create_class_dial/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/parts/electrical_meter/top/create_class_dial/convert2` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = 4 · `orderu` = 4

#### `/parts/electrical_meter/top/create_class_dial/reverse1` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/parts/electrical_meter/top/create_class_dial/reverse2` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/parts/electrical_meter/top/create_class_dial/metal_ring` — `groupcreate`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/electrical_meter/top/create_class_dial/glass` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/electrical_meter/top/create_class_dial/merge5` — `merge`
- inputs: 0 ← `metal_ring`; 1 ← `glass`

#### `/parts/electrical_meter/top/create_class_dial/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/parts/electrical_meter/top/create_class_dial/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/parts/electrical_meter/top/create_class_dial/OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts/electrical_meter/top_lid` (8 nodes, context Sop)


#### `/parts/electrical_meter/top_lid/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../top/FOR_LID

#### `/parts/electrical_meter/top_lid/delete3` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/parts/electrical_meter/top_lid/transform2` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.01 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/electrical_meter/top_lid/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.025898456573486328 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/parts/electrical_meter/top_lid/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/parts/electrical_meter/top_lid/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/parts/electrical_meter/top_lid/MeterMetal` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/electrical_meter/top_lid/TOP_LID_OUT` — `null` [display, render]
- inputs: 0 ← `MeterMetal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/parts/pipe_end_01` (25 nodes, context Sop)


#### `/parts/pipe_end_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../CTRL/main_pipe_rad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/parts/pipe_end_01/convert1` — `convert`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/parts/pipe_end_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/parts/pipe_end_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../CTRL/main_pipe_rad")+.03` · `order` = 4 · `divs` = 12 · `arc` = "openarc" · `angle` = 90 270

#### `/parts/pipe_end_01/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../pipe_end_01_length")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts/pipe_end_01/transform3` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts/pipe_end_01/transform2` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../transform1/tz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts/pipe_end_01/merge2` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/parts/pipe_end_01/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/parts/pipe_end_01/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/parts/pipe_end_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`(ch("../../../CTRL/main_pipe_rad")*2)+.02` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/parts/pipe_end_01/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeBackSeam extrudeFrontSeam" · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/parts/pipe_end_01/switch1` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/parts/pipe_end_01/transform4` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`ch("../polyextrude1/dist")-ch("../../../CTRL/main_pipe_rad")-.05` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts/pipe_end_01/knife1` — `knife`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/parts/pipe_end_01/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude1`; 1 ← `knife1`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/parts/pipe_end_01/fuse1` — `fuse`
- inputs: 0 ← `boolean1`

#### `/parts/pipe_end_01/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = abseams · `grouptype` = 4 · `offset` = 0.0030000000000000001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/parts/pipe_end_01/transform5` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/parts/pipe_end_01/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ` · `updatenmls` = "on"

#### `/parts/pipe_end_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/parts/pipe_end_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/parts/pipe_end_01/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/parts/pipe_end_01/PipeConnectorMetal` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/parts/pipe_end_01/OUT` — `null` [display, render]
- inputs: 0 ← `PipeConnectorMetal`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
