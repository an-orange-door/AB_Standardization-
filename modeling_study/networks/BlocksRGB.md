# BlocksRGB 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityGen/AB.BlocksRGB.1.0.hda`
- extracted: `C:/abtmp/mx/BlocksRGB_1.0/AB_8_8Sop_1BlocksRGB_8_81.0`
- operator: `AB::BlocksRGB::1.0` label "AB Blocks From Map"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 499
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `work_mode` "Work Mode" ordinal · default `0` · menu: 0 `0` Set-Up, 1 `1` Color Groups, 2 `2` Process, 3 `3` Output
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `BL_input_res` "Input Map Res" ordinal · default `1` · menu: 0 `0` 512, 1 `1` 1024, 2 `2` 2048, 3 `3` 4096
- `AB_gridRes` "Grid Res" ordinal · default `0` · menu: 0 `0` Full, 1 `1` Half, 2 `2` Quarter, 3 `3` Eight
- `rgb_map_in` "Color Map" image · default ``
- `NB_map` "Neighborhood Map" image · default ``
- `use_color` "Uce Color" toggle · default `1`
- `main_xform` "Translate" vector size 3 · default `0 0 0` · range `-1 1`
- **[group] Processing Options** (`folder3`)
  - **[group] Park Options** (`folder1`)
    - `PK_cornerRad` "Corner Radius" float · default `10` · range `0! 1`
    - `divisions2` "Divisions" integer · default `12` · range `1! 20`
    - `freq` "Frequency" float size 3 · default `1 1 1` · range `0 10`
    - `offset2` "Offset" float size 3 · default `0 0 0` · range `0 10`
    - `rough` "Roughness" float · default `0.226` · range `0 1`
    - `maxoctave` "Max Octaves" integer · default `8` · range `0 32`
    - `noisetype` "Noise Type" string · default `noise` · menu: 0 `noise` Perlin, 1 `xnoise` Simplex
    - `PK_color_ramp` "Park Color Ramp" ramp_rgb · default `2` · range `1! 10`
  - **[group] Color Options** (`folder1_1`)
    - `sepparm` "" separator · default ``
    - `labelparm3` "Color Options" label · default ``
    - `building_plane_color` "Building Plane" color size 3 · default `0.2 0.2 0.2` · range `0 1`
    - `sidewalk_color` "Sidewalk" color size 3 · default `0.05 0.05 0.05` · range `0 1`
    - `curbs_color` "Curbs" color size 3 · default `0.0125 0.0125 0.0125` · range `0 1`
    - `asphalt_color` "Asphalt" color size 3 · default `0.2 0.2 0.2` · range `0 1`
    - `crosswalk_clr` "Crosswalks" color size 3 · default `1 1 1` · range `0 1`
    - `manhole_clr` "Manholes" color size 3 · default `0.053 0.033125 0.01325` · range `0 1`
    - `streetlinmes_clr` "Street Lines" color size 3 · default `0.75 0.75 0.75` · range `0 1`
    - `streets_ctr_line_clr` "Streets Center Line" color size 3 · default `1 1 0` · range `0 1`
    - `con_pad_clr` "Concrete Pads" color size 3 · default `0.2 0.2 0.2` · range `0 1`
    - `wharf_clr` "Wharf" color size 3 · default `0.079 0.057512 0.057512` · range `0 1`

## Node type census

`groupcreate` 48, `delete` 44, `color` 34, `knife` 32, `subnet` 25, `null` 24, `output` 21, `merge` 20, `block_end` 20, `block_begin` 20, `object_merge` 16, `groupdelete` 14, `attribcreate::2.0` 11, `bound` 10, `polyextrude::2.0` 10, `connectivity` 10, `xform` 9, `fuse::2.0` 9, `attribdelete` 8, `convert` 8, `normal` 7, `texture` 6, `carve` 6, `parameter` 6, `grid` 5, `uvtransform::2.0` 4, `uvunwrap` 4, `divide` 4, `attribpromote` 4, `reverse` 4, `switch` 3, `resample` 3, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `polybevel::3.0` 3, `multiply` 3, `skin` 2, `attribwrangle` 2, `copytopoints::2.0` 2, `partition` 2, `vectofloat` 2, `add` 2, `uvcoords::2.0` 2, `attribcopy` 2, `uvproject` 1, `grouprename` 1, `name` 1, `pack` 1, `tube` 1, `attribblur` 1, `colormix` 1, `aanoise` 1, `mulconst` 1, `luminance` 1, `abs` 1, `rampparm` 1, `refine` 1, `attribtransfer` 1, `constant` 1, `floattovec` 1, `texture::2.0` 1, `AOD::BlockSingle::1.3` 1

## Nested HDA types used

- `AOD::BlockSingle::1.3` ×1

## Networks

### Network `/ (asset root)` (33 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/final_assembly` — `subnet`

#### `/process_blocks` — `subnet`

#### `/BLD_PTS_OUT` — `null`
- inputs: 0 ← `process_blocks`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ASSEMBLY_OUT` — `null`
- inputs: 0 ← `final_assembly`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `BLD_PTS_OUT`; 1 ← `ASSEMBLY_OUT`

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `vtxdel` = Cd

#### `/transform1` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../main_xformx")` ƒ`ch("../main_xformy")` ƒ`ch("../main_xformz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/pack1` — `pack` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/output0` — `output`
- inputs: 0 ← `pack1`
- parms: `outputidx` = 0

#### `/process_roads` — `subnet`

#### `/subnet1` — `subnet`

#### `/subnet2` — `subnet`

#### `/subnet3` — `subnet`

#### `/subnet4` — `subnet`

#### `/border_parks` — `subnet`

#### `/intake` — `subnet`

#### `/BLD_ROADS` — `null`
- inputs: 0 ← `process_roads`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BLOCK_PLANES_OUT` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ROADS_HORIZ` — `null`
- inputs: 0 ← `subnet3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ROADS_VERT` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ROADS_INTERSECTIONS` — `null`
- inputs: 0 ← `subnet4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/GROUP_BY_COLOR_OUT` — `null`
- inputs: 0 ← `intake`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_texture_bbox` — `subnet`

#### `/TEXTURE_BOUNDS` — `null`
- inputs: 0 ← `create_texture_bbox`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/concrete_borders` — `subnet`

#### `/CONCRETE_AREAS` — `null`
- inputs: 0 ← `concrete_borders`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PARKS` — `null`
- inputs: 0 ← `border_parks`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_empty_blocks` — `subnet`

#### `/EMPTY_BLOCKS` — `null`
- inputs: 0 ← `process_empty_blocks`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet6` — `subnet`

#### `/WHARF_OUT` — `null`
- inputs: 0 ← `subnet6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet7` — `subnet`

#### `/MANICURED_AREAS` — `null`
- inputs: 0 ← `subnet7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/final_assembly` (9 nodes, context Sop)

- dots: __dot1 ← object_merge2 0 1; __dot2 ← object_merge2 0 1

#### `/final_assembly/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_ROADS

#### `/final_assembly/process_roads_fn` — `subnet`
- inputs: 0 ← `(__dot1)`

#### `/final_assembly/process_manholes` — `subnet`
- inputs: 0 ← `(__dot2)`

#### `/final_assembly/merge3` — `merge`
- inputs: 0 ← `process_roads_fn`; 1 ← `process_manholes`

#### `/final_assembly/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadAsphalt @name=RoadCrosswalks @name=RoadLines" · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Materials/Road/Material/M_Freeway_Asphalt.M_Freeway_Asphalt'

#### `/final_assembly/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = "@name=ManholeSides @name=ManholeTop" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'

#### `/final_assembly/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/final_assembly/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/final_assembly/process_roads_fn` (40 nodes, context Sop)


#### `/final_assembly/process_roads_fn/delete6` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "roads_h roads_v blocks intersections road_planes roadsHoriz roadsVertical ST_intersections ST_roads ST_crosswalks roadsHorizStripes roadsVerticalStripes" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/groupdelete3` — `groupdelete`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/process_roads_fn/uvproject1` — `uvproject`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv · `group` = "" · `grouptype` = "vertices" · `projtype` = "texture" · `torrad` = 0.20000000000000001 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = -30.5 0 -211.5 · `r` = 90 0 0 · `s` = 1357 531 0 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.01

#### `/final_assembly/process_roads_fn/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvproject1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`bbox("../BBOX" , D_XSIZE)` ƒ`bbox("../BBOX" , D_ZSIZE)` 0

#### `/final_assembly/process_roads_fn/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/final_assembly/process_roads_fn/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0

#### `/final_assembly/process_roads_fn/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0.4991919994354248 0.50561249256134033 0 · `r` = 0 0 180 · `s` = -1 1 1

#### `/final_assembly/process_roads_fn/delete1` — `delete`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=3347)]: `group` = "hRoadWhite ST_crosswalks" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/process_roads_fn/ST_crosswalks` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/final_assembly/process_roads_fn/delete2` — `delete`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=3347)]: `group` = "hRoadWhite ST_crosswalks" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/process_roads_fn/ST_roads` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/final_assembly/process_roads_fn/delete3` — `delete`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=3347)]: `group` = "roadsHorizStripes roadsVerticalStripes" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = "roadsHorizStripes roadsVerticalStripes"

#### `/final_assembly/process_roads_fn/ST_roads_lines` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/final_assembly/process_roads_fn/merge1` — `merge`
- inputs: 0 ← `ST_crosswalks`; 1 ← `ST_roads`; 2 ← `ST_roads_lines`

#### `/final_assembly/process_roads_fn/roads` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/final_assembly/process_roads_fn/bound1` — `bound`
- inputs: 0 ← `uvproject1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/final_assembly/process_roads_fn/delete8` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/BBOX` — `null`
- inputs: 0 ← `delete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/final_assembly/process_roads_fn/delete4` — `delete`
- inputs: 0 ← `uvproject1`
- parms [defaults: consensus(n=3347)]: `group` = "ST_centerline ST_crosswalks ST_lines hRoadWhite" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/groupdelete6` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/process_roads_fn/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete6`
- parms: `primdel` = class

#### `/final_assembly/process_roads_fn/uvtexture1` — `texture`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/final_assembly/process_roads_fn/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoadAsphalt

#### `/final_assembly/process_roads_fn/delete7` — `delete`
- inputs: 0 ← `uvproject1`
- parms [defaults: consensus(n=3347)]: `group` = "ST_centerline ST_crosswalks ST_lines hRoadWhite" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/delete9` — `delete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3347)]: `group` = "ST_centerline ST_lines" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/color1` — `color`
- inputs: 0 ← `delete9`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/final_assembly/process_roads_fn/groupdelete7` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/process_roads_fn/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete7`
- parms: `primdel` = class

#### `/final_assembly/process_roads_fn/uvtexture2` — `texture`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/final_assembly/process_roads_fn/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoadCrosswalks

#### `/final_assembly/process_roads_fn/delete10` — `delete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3347)]: `group` = "ST_centerline ST_lines" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_roads_fn/groupdelete8` — `groupdelete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/final_assembly/process_roads_fn/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete8`
- parms: `primdel` = class

#### `/final_assembly/process_roads_fn/uvtexture3` — `texture`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/final_assembly/process_roads_fn/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoadLines

#### `/final_assembly/process_roads_fn/merge2` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate3`

#### `/final_assembly/process_roads_fn/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/final_assembly/process_manholes` (6 nodes, context Sop)


#### `/final_assembly/process_manholes/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "ST_manholeInside ST_manholeSides" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/final_assembly/process_manholes/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = y1

#### `/final_assembly/process_manholes/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `primdel` = class

#### `/final_assembly/process_manholes/grouprename1` — `grouprename`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=17)]: `renames` = 2 · `enable1` = "on" · `grouptype1` = "any" · `group1` = ST_manholeInside · `newname1` = ManholeTop · `enable2` = "on" · `grouptype2` = "any" · `group2` = ST_manholeSides · `newname2` = ManholeSides

#### `/final_assembly/process_manholes/name1` — `name`
- inputs: 0 ← `grouprename1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = ManholeSides · `name1` = ManholeSides

#### `/final_assembly/process_manholes/output0` — `output` [display, render]
- inputs: 0 ← `name1`
- parms: `outputidx` = 0

### Network `/process_blocks` (20 nodes, context Sop)


#### `/process_blocks/BlockSingle1` — `AOD::BlockSingle::1.3`
- nested HDA instance, locked (matches definition)
- parms: `MaterialStyle` = ƒ`ch("../../MaterialStyle")` · `BlockLength` = ƒ`point("../foreach_begin2", 0, "Depth", 0)` · `BlockWidth` = ƒ`point("../foreach_begin2", 0, "Width", 0)` · `AddStreetProps` = "on"

#### `/process_blocks/transform2` — `xform`
- inputs: 0 ← `BlockSingle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/process_blocks/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLOCK_PLANES_OUT

#### `/process_blocks/BLOCK_CLEANED_OUT` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_blocks/group1` — `groupcreate`
- inputs: 0 ← `BLOCK_CLEANED_OUT`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/process_blocks/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_blocks/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/process_blocks/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_blocks/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Width · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/process_blocks/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Depth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_ZSIZE)` 0 0 0 · `string1` = ""

#### `/process_blocks/transform1` — `xform`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/process_blocks/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/process_blocks/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/process_blocks/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/process_blocks/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/process_blocks/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/process_blocks/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/process_blocks/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "Depth Width" · `dtldel` = xform

#### `/process_blocks/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/process_blocks/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/process_roads` (12 nodes, context Sop)


#### `/process_roads/processVertRoads` — `subnet`

#### `/process_roads/processHorizRoads` — `subnet`

#### `/process_roads/processIntersections` — `subnet`

#### `/process_roads/merge1` — `merge`
- inputs: 0 ← `processVertRoads`; 1 ← `processHorizRoads`; 2 ← `processIntersections`

#### `/process_roads/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/process_roads/inputBlocks` — `subnet`

#### `/process_roads/merge6` — `merge`
- inputs: 0 ← `fuse1`; 1 ← `inputBlocks`

#### `/process_roads/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge6`
- parms: `ptdel` = Cd

#### `/process_roads/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/process_roads/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/process_roads/color6` — `color`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/transform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = ƒ`centroid("../processHorizRoads/H_ROAD_IN", D_X)` 0 0 · `scale` = 1

### Network `/process_roads/processVertRoads` (57 nodes, context Sop)


#### `/process_roads/processVertRoads/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ROADS_VERT

#### `/process_roads/processVertRoads/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/process_roads/processVertRoads/H_ROAD_IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_roads/processVertRoads/knife1` — `knife`
- inputs: 0 ← `H_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+1` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/group1` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/color1` — `color`
- inputs: 0 ← `group1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/knife2` — `knife`
- inputs: 0 ← `H_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+1` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+3` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/color2` — `color`
- inputs: 0 ← `knife3`
- parms: `class` = 3 · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+3` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-3` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/group2` — `groupcreate`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/color3` — `color`
- inputs: 0 ← `group2`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/knife10` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-3` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-1` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/color4` — `color`
- inputs: 0 ← `knife11`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/knife7` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-1` · `dir` = 0 0 1

#### `/process_roads/processVertRoads/color5` — `color`
- inputs: 0 ← `knife7`
- parms: `class` = 3 · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/group4` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadWhite · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/group6` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadMain · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/group3` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/group5` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadWhite · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `group4`; 2 ← `group6`; 3 ← `group3`; 4 ← `group5`

#### `/process_roads/processVertRoads/foreach_end1` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/process_roads/processVertRoads/roadsVertical` — `groupcreate` [display, render]
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/fuse1` — `fuse::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_roads/processVertRoads/delete2` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = hRoadMain · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processVertRoads/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/process_roads/processVertRoads/convert1` — `convert`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/process_roads/processVertRoads/carve2` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.10000000000000001 · `secondv` = "on" · `domainv2` = 0.90000000000000002 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/process_roads/processVertRoads/carve1` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/process_roads/processVertRoads/resample1` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 4 · `dosegs` = "on" · `segs` = 2

#### `/process_roads/processVertRoads/convert2` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/process_roads/processVertRoads/skin1` — `skin`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/process_roads/processVertRoads/carve3` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `allubreakpoints` = "on"

#### `/process_roads/processVertRoads/delete3` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processVertRoads/leftLine` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/delete4` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processVertRoads/cemterLine` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/delete5` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processVertRoads/right` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/merge1` — `merge`
- inputs: 0 ← `leftLine`; 1 ← `cemterLine`; 2 ← `right`

#### `/process_roads/processVertRoads/foreach_end2` — `block_end`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/process_roads/processVertRoads/color7` — `color`
- inputs: 0 ← `foreach_end2`
- parms: `group` = cemterLine · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = "leftLine right" · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processVertRoads/convert3` — `convert`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/process_roads/processVertRoads/delete6` — `delete`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=3347)]: `group` = cemterLine · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processVertRoads/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.20000000000000001 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/process_roads/processVertRoads/ST_centerline` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/delete1` — `delete`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=3347)]: `group` = cemterLine · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/process_roads/processVertRoads/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`ch("../polyextrude1/translatex")` 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/process_roads/processVertRoads/ST_lines` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/merge4` — `merge`
- inputs: 0 ← `ST_centerline`; 1 ← `ST_lines`

#### `/process_roads/processVertRoads/transform1` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.01 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/process_roads/processVertRoads/roadsVerticalStripes` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processVertRoads/merge3` — `merge`
- inputs: 0 ← `roadsVertical`; 1 ← `roadsVerticalStripes`

#### `/process_roads/processVertRoads/output0` — `output`
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/process_roads/processHorizRoads` (59 nodes, context Sop)


#### `/process_roads/processHorizRoads/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ROADS_HORIZ

#### `/process_roads/processHorizRoads/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/process_roads/processHorizRoads/H_ROAD_IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_roads/processHorizRoads/knife8` — `knife`
- inputs: 0 ← `H_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMIN)+1` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/group6` — `groupcreate`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/color7` — `color`
- inputs: 0 ← `group6`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/knife12` — `knife`
- inputs: 0 ← `H_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMIN)+1` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/knife14` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMIN)+3` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/group7` — `groupcreate`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/color8` — `color`
- inputs: 0 ← `group7`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/knife16` — `knife`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMAX)-3` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMAX)-1` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/color11` — `color`
- inputs: 0 ← `knife17`
- parms: `class` = 3 · `color` = 0.75 0.75 0.75 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/knife18` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMAX)-1` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/color12` — `color`
- inputs: 0 ← `knife18`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMIN)+3` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/group12` — `groupcreate`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadWhite · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/color9` — `color`
- inputs: 0 ← `group12`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/knife15` — `knife`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../H_ROAD_IN", D_XMAX)-3` 0 ƒ`centroid("../H_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/processHorizRoads/vRoadMain` — `groupcreate`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/group10` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadWhite · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/group11` — `groupcreate`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/merge3` — `merge`
- inputs: 0 ← `color7`; 1 ← `color9`; 2 ← `vRoadMain`; 3 ← `group10`; 4 ← `group11`

#### `/process_roads/processHorizRoads/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_roads/processHorizRoads/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/process_roads/processHorizRoads/roadsHoriz` — `groupcreate`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/fuse2` — `fuse::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_roads/processHorizRoads/delete2` — `delete`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3347)]: `group` = vRoadMain · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processHorizRoads/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/process_roads/processHorizRoads/convert1` — `convert`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/process_roads/processHorizRoads/carve2` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.10000000000000001 · `secondu` = "on" · `domainu2` = 0.90000000000000002 · `firstv` = "off" · `domainv1` = 0.10000000000000001 · `secondv` = "off" · `domainv2` = 0.90000000000000002 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/process_roads/processHorizRoads/carve1` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/process_roads/processHorizRoads/resample1` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 4 · `dosegs` = "on" · `segs` = 2

#### `/process_roads/processHorizRoads/convert2` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/process_roads/processHorizRoads/skin1` — `skin`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/process_roads/processHorizRoads/carve3` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `allubreakpoints` = "on"

#### `/process_roads/processHorizRoads/delete3` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processHorizRoads/leftLine` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/delete4` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processHorizRoads/cemterLine` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/delete5` — `delete`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processHorizRoads/right` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/merge1` — `merge`
- inputs: 0 ← `leftLine`; 1 ← `cemterLine`; 2 ← `right`

#### `/process_roads/processHorizRoads/foreach_end2` — `block_end`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/process_roads/processHorizRoads/convert3` — `convert`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/process_roads/processHorizRoads/color10` — `color`
- inputs: 0 ← `convert3`
- parms: `group` = cemterLine · `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/color13` — `color`
- inputs: 0 ← `color10`
- parms: `group` = "leftLine right" · `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processHorizRoads/delete6` — `delete`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=3347)]: `group` = cemterLine · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processHorizRoads/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0 0 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/process_roads/processHorizRoads/ST_centerline` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/delete1` — `delete`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=3347)]: `group` = cemterLine · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/process_roads/processHorizRoads/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`ch("../polyextrude3/translatez")` · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/process_roads/processHorizRoads/ST_lines` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/merge5` — `merge`
- inputs: 0 ← `ST_centerline`; 1 ← `ST_lines`

#### `/process_roads/processHorizRoads/transform1` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.01 ƒ`-ch("../polyextrude1/translatez")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/process_roads/processHorizRoads/roadsHorizStripes` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processHorizRoads/merge4` — `merge`
- inputs: 0 ← `roadsHoriz`; 1 ← `roadsHorizStripes`

#### `/process_roads/processHorizRoads/normal1` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/process_roads/processHorizRoads/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/process_roads/processIntersections` (26 nodes, context Sop)


#### `/process_roads/processIntersections/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../ROADS_INTERSECTIONS

#### `/process_roads/processIntersections/ST_intersections` — `groupcreate`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processIntersections/color10` — `color`
- inputs: 0 ← `ST_intersections`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processIntersections/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 1 · `height` = 0.01 · `cols` = 24

#### `/process_roads/processIntersections/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/process_roads/processIntersections/transform1` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/process_roads/processIntersections/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/process_roads/processIntersections/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/process_roads/processIntersections/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/process_roads/processIntersections/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/process_roads/processIntersections/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `tube1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/process_roads/processIntersections/y1` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/process_roads/processIntersections/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2149)]: `group` = y1 · `dist` = 0 · `inset` = 0.098000000000000004 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = ST_manholeInside · `outputback` = "off" · `outputsidegrp` = "off"

#### `/process_roads/processIntersections/y2` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/process_roads/processIntersections/delete1` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/process_roads/processIntersections/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/process_roads/processIntersections/divide1` — `divide`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/process_roads/processIntersections/foreach_end2` — `block_end`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/process_roads/processIntersections/delete3` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = ST_manholeInside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/processIntersections/delete2` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = ST_manholeInside · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/process_roads/processIntersections/ST_manholeSides` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/processIntersections/merge2` — `merge`
- inputs: 0 ← `delete3`; 1 ← `ST_manholeSides`

#### `/process_roads/processIntersections/color11` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = ST_manholeInside · `class` = 3 · `color` = 0.043000001460313797 0.026875000447034836 0.010750000365078449 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processIntersections/color12` — `color`
- inputs: 0 ← `color11`
- parms: `group` = ST_manholeSides · `class` = 3 · `color` = 0.018999999389052391 0.011874999850988388 0.0047499998472630978 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/processIntersections/merge1` — `merge`
- inputs: 0 ← `color12`; 1 ← `color10`

#### `/process_roads/processIntersections/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/process_roads/inputBlocks` (52 nodes, context Sop)


#### `/process_roads/inputBlocks/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../process_blocks/BLOCK_CLEANED_OUT

#### `/process_roads/inputBlocks/road_planes` — `groupcreate`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/foreach_begin1` — `block_begin`
- inputs: 0 ← `road_planes`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/process_roads/inputBlocks/V_ROAD_IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_roads/inputBlocks/knife8` — `knife`
- inputs: 0 ← `V_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMIN)+1` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/group6` — `groupcreate`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/color7` — `color`
- inputs: 0 ← `group6`
- parms: `class` = 1 · `color` = 0.10000000000000001 0.10000000000000001 0.10000000000000001 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/knife12` — `knife`
- inputs: 0 ← `V_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMIN)+1` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMIN)+3` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/group12` — `groupcreate`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadWhite · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/color13` — `color`
- inputs: 0 ← `group12`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/knife14` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMIN)+3` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/group7` — `groupcreate`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/color8` — `color`
- inputs: 0 ← `group7`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/knife15` — `knife`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMAX)-3` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/knife16` — `knife`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMAX)-3` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMAX)-1` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/color11` — `color`
- inputs: 0 ← `knife17`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/group10` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadWhite · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/knife18` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`bbox("../V_ROAD_IN", D_XMAX)-1` 0 ƒ`centroid("../V_ROAD_IN", D_Z)` · `dir` = 1 0 0

#### `/process_roads/inputBlocks/color12` — `color`
- inputs: 0 ← `knife18`
- parms: `class` = 3 · `color` = ƒ`ch("../color7/colorr")` ƒ`ch("../color7/colorg")` ƒ`ch("../color7/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/group11` — `groupcreate`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=2338)]: `groupname` = hRoadBlk · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/merge3` — `merge`
- inputs: 0 ← `color7`; 1 ← `color13`; 2 ← `knife15`; 3 ← `group10`; 4 ← `group11`

#### `/process_roads/inputBlocks/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_roads/inputBlocks/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/process_roads/inputBlocks/connectivity1` — `connectivity`
- inputs: 0 ← `foreach_end1`

#### `/process_roads/inputBlocks/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/process_roads/inputBlocks/H_ROAD_IN` — `null`
- inputs: 0 ← `foreach_begin2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/process_roads/inputBlocks/knife1` — `knife`
- inputs: 0 ← `H_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+1` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/knife2` — `knife`
- inputs: 0 ← `H_ROAD_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+1` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+3` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/color14` — `color`
- inputs: 0 ← `knife3`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/knife4` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMIN)+3` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-3` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/knife10` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-3` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-1` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/knife7` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../H_ROAD_IN", D_X)` 0 ƒ`bbox("../H_ROAD_IN", D_ZMAX)-1` · `dir` = 0 0 1

#### `/process_roads/inputBlocks/color15` — `color`
- inputs: 0 ← `knife7`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/merge2` — `merge`
- inputs: 0 ← `knife1`; 1 ← `color14`; 2 ← `knife5`; 3 ← `knife11`; 4 ← `color15`

#### `/process_roads/inputBlocks/foreach_end2` — `block_end`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/process_roads/inputBlocks/attribpromote1` — `attribpromote`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "vertex" · `outclass` = "primitive" · `method` = "mean"

#### `/process_roads/inputBlocks/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/process_roads/inputBlocks/attribdelete1` — `attribdelete`
- inputs: 0 ← `partition1`
- parms: `primdel` = Cd

#### `/process_roads/inputBlocks/delete2` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_roads/inputBlocks/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/process_roads/inputBlocks/ST_crosswalks` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/delete3` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_255 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/process_roads/inputBlocks/color1` — `color`
- inputs: 0 ← `delete3`
- parms: `class` = 3 · `color` = 0.10000000000000001 0.10000000000000001 0.10000000000000001 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/process_roads/inputBlocks/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/process_roads/inputBlocks/ST_roads` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_roads/inputBlocks/merge1` — `merge`
- inputs: 0 ← `ST_crosswalks`; 1 ← `ST_roads`

#### `/process_roads/inputBlocks/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/subnet1` (11 nodes, context Sop)


#### `/subnet1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/subnet1/delete5` — `delete` [display, render]
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet1/connectivity5` — `connectivity`
- inputs: 0 ← `delete5`

#### `/subnet1/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/subnet1/bound5` — `bound`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/subnet1/delete15` — `delete`
- inputs: 0 ← `bound5`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet1/reverse5` — `reverse`
- inputs: 0 ← `delete15`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/subnet1/color11` — `color`
- inputs: 0 ← `reverse5`
- parms: `class` = 3 · `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet1/foreach_end5` — `block_end`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/subnet1/buildingPlanes` — `groupcreate`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet1/output0` — `output`
- inputs: 0 ← `buildingPlanes`
- parms: `outputidx` = 0

### Network `/subnet2` (10 nodes, context Sop)


#### `/subnet2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/subnet2/delete6` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/connectivity4` — `connectivity`
- inputs: 0 ← `delete6`

#### `/subnet2/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/subnet2/bound4` — `bound`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/subnet2/delete14` — `delete`
- inputs: 0 ← `bound4`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet2/reverse4` — `reverse`
- inputs: 0 ← `delete14`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/subnet2/color10` — `color`
- inputs: 0 ← `reverse4`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet2/foreach_end4` — `block_end`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end4`
- parms: `outputidx` = 0

### Network `/subnet3` (10 nodes, context Sop)


#### `/subnet3/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/subnet3/delete7` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet3/connectivity3` — `connectivity`
- inputs: 0 ← `delete7`

#### `/subnet3/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/subnet3/bound3` — `bound`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/subnet3/delete12` — `delete`
- inputs: 0 ← `bound3`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet3/reverse3` — `reverse`
- inputs: 0 ← `delete12`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/subnet3/color9` — `color`
- inputs: 0 ← `reverse3`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet3/foreach_end3` — `block_end` [display, render]
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/subnet3/output0` — `output`
- inputs: 0 ← `foreach_end3`
- parms: `outputidx` = 0

### Network `/subnet4` (9 nodes, context Sop)


#### `/subnet4/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/subnet4/delete9` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet4/connectivity1` — `connectivity`
- inputs: 0 ← `delete9`

#### `/subnet4/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/subnet4/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/subnet4/delete10` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet4/color7` — `color`
- inputs: 0 ← `delete10`
- parms: `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet4/foreach_end1` — `block_end`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/subnet4/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/border_parks` (31 nodes, context Sop)


#### `/border_parks/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/border_parks/delete1` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/border_parks/divide1` — `divide`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `usemaxsides` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/border_parks/convert1` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/border_parks/refine1` — `refine`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 1 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/border_parks/foreach_begin1` — `block_begin`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/border_parks/convert2` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/border_parks/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../PK_cornerRad")` · `filletshape` = "round" · `divisions` = ƒ`ch("../../divisions2")`

#### `/border_parks/divide2` — `divide`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `usemaxsides` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 2 2 2 · `removesh` = "off"

#### `/border_parks/color3` — `color`
- inputs: 0 ← `divide2`
- parms: `class` = 1 · `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/border_parks/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/border_parks/color4` — `color`
- inputs: 0 ← `polyextrude2`
- parms: `group` = extrudeSide · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/border_parks/divide3` — `divide`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `usemaxsides` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 2 2 2 · `removesh` = "off"

#### `/border_parks/attribtransfer1` — `attribtransfer`
- inputs: 0 ← `color3`; 1 ← `divide3`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "primitive" · `dstgroups` = "" · `dstgrouptype` = "primitive" · `cardswitcher` = 1 1 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = "" · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 2 · `maxsamplecount` = 1 · `threshold` = "on" · `thresholddist` = 2 · `blendwidth` = 0 · `uniformbias` = 0.5

#### `/border_parks/foreach_end1` — `block_end`
- inputs: 0 ← `attribtransfer1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/border_parks/attribpromote2` — `attribpromote`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "point" · `method` = "max"

#### `/border_parks/attribblur1` — `attribblur`
- inputs: 0 ← `attribpromote2`
- parms: `attributes` = Cd · `method` = "uniform" · `iterations` = 10 · `influencetype` = "connectivity"

#### `/border_parks/fuse2` — `fuse::2.0`
- inputs: 0 ← `attribblur1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/border_parks/normal1` — `normal`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/border_parks/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.01

#### `/border_parks/attribvop1` — `attribvop`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../freq1")` ƒ`ch("../../freq2")` ƒ`ch("../../freq3")` · `offset` = ƒ`ch("../../offset21")` ƒ`ch("../../offset22")` ƒ`ch("../../offset23")` · `rough` = ƒ`ch("../../rough")` · `maxoctave` = ƒ`ch("../../maxoctave")` · `noisetype` = ƒ`chs("../../noisetype")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `rough`, `maxoctave`, `noisetype`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/border_parks/uvtexture1` — `texture`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/border_parks/attribvop2` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../../PK_color_ramp")` · `ramp1pos` = ƒ`ch("../../PK_color_ramp1pos")` · `ramp1c` = ƒ`ch("../../PK_color_ramp1cr")` ƒ`ch("../../PK_color_ramp1cg")` ƒ`ch("../../PK_color_ramp1cb")` · `ramp1interp` = ƒ`ch("../../PK_color_ramp1interp")` · `ramp2pos` = ƒ`ch("../../PK_color_ramp2pos")` · `ramp2c` = ƒ`ch("../../PK_color_ramp2cr")` ƒ`ch("../../PK_color_ramp2cg")` ƒ`ch("../../PK_color_ramp2cb")` · `ramp2interp` = ƒ`ch("../../PK_color_ramp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/border_parks/transform2` — `xform`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/border_parks/normal2` — `normal`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/border_parks/uvtexture2` — `texture`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/border_parks/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/border_parks/attribpromote1` — `attribpromote`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/border_parks/ST_parks` — `groupcreate`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/border_parks/resample1` — `resample`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/border_parks/output0` — `output` [display, render]
- inputs: 0 ← `ST_parks`
- parms: `outputidx` = 0

### Network `/border_parks/attribvop1` (14 nodes, context Vop)


#### `/border_parks/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/border_parks/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/border_parks/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/border_parks/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/border_parks/attribvop1/colormix1` — `colormix`
- inputs: 2 ← `vectofloat1`
- parms [defaults: consensus(n=42)]: `primary` = 1 1 1 · `secondary` = 0 0 0

#### `/border_parks/attribvop1/luminance1` — `luminance`
- inputs: 0 ← `colormix1`

#### `/border_parks/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.22600000000000001 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/border_parks/attribvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/border_parks/attribvop1/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/border_parks/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `luminance1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 100 · `rough` = 0.22600000000000001

#### `/border_parks/attribvop1/mulconst1` — `mulconst`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=7)]: `signature` = v · `mulconst` = 0.31

#### `/border_parks/attribvop1/abs1` — `abs`
- inputs: 0 ← `mulconst1`
- parms [defaults: consensus(n=7)]: `signature` = v · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/border_parks/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `abs1`

#### `/border_parks/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`; 3 ← `colormix1`

### Network `/border_parks/attribvop2` (4 nodes, context Vop)


#### `/border_parks/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/border_parks/attribvop2/uvcoords1` — `uvcoords::2.0`

#### `/border_parks/attribvop2/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/border_parks/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/intake` (11 nodes, context Sop)


#### `/intake/process_grps` — `subnet`

#### `/intake/MAP_GRID_MASTER` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 4096 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`((ch("sizex")+1)*.5)*point("../GRID_RES", 0, "resScale", 0)` · `cols` = ƒ`ch("rows")`

#### `/intake/COLOR_GRPS_OUT` — `null`
- inputs: 0 ← `process_grps`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/intake/output0` — `output` [display, render]
- inputs: 0 ← `COLOR_GRPS_OUT`
- parms: `outputidx` = 0

#### `/intake/MAP_GRID_MASTER1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 2048 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`(ch("sizex")+1)*point("../GRID_RES", 0, "resScale", 0)` · `cols` = ƒ`ch("rows")`

#### `/intake/MAP_GRID_MASTER3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 512 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`(ch("sizex")+1)*point("../GRID_RES", 0, "resScale", 0)` · `cols` = ƒ`ch("rows")`

#### `/intake/MAP_GRID_MASTER2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 1024 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`(ch("sizex")+1)*point("../GRID_RES", 0, "resScale", 0)` · `cols` = ƒ`ch("rows")`

#### `/intake/switch1` — `switch`
- inputs: 0 ← `MAP_GRID_MASTER3`; 1 ← `MAP_GRID_MASTER2`; 2 ← `MAP_GRID_MASTER1`; 3 ← `MAP_GRID_MASTER`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BL_input_res")`

#### `/intake/INPUT_GRID` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/intake/createPtAttrs` — `subnet`

#### `/intake/GRID_RES` — `null`
- inputs: 0 ← `createPtAttrs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/intake/process_grps` (7 nodes, context Sop)


#### `/intake/process_grps/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../INPUT_GRID

#### `/intake/process_grps/uvtexture1` — `texture`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "point" · `s` = 1 -1 1 · `offset` = 0 1 0

#### `/intake/process_grps/color1` — `color`
- inputs: 0 ← `uvtexture1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/intake/process_grps/attribvop4` — `attribvop`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `map` = ƒ`chs("../../../rgb_map_in")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `map`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/intake/process_grps/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribvop4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "first"

#### `/intake/process_grps/partition2` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/intake/process_grps/output0` — `output` [display, render]
- inputs: 0 ← `partition2`
- parms: `outputidx` = 0

### Network `/intake/process_grps/attribvop4` (11 nodes, context Vop)


#### `/intake/process_grps/attribvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/intake/process_grps/attribvop4/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 1 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/intake/process_grps/attribvop4/uvcoords1` — `uvcoords::2.0`

#### `/intake/process_grps/attribvop4/map` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = map · `parmlabel` = "map: Mandril.pic" · `parmtype` = "image" · `floatdef` = 0 · `float3def` = 0 0 0 · `imagedef` = Mandril.pic · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/intake/process_grps/attribvop4/texture1` — `texture::2.0`
- inputs: 0 ← `uvcoords1`; 2 ← `map`
- parms: `signature` = default · `filter` = point

#### `/intake/process_grps/attribvop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `texture1`

#### `/intake/process_grps/attribvop4/multiply1` — `multiply`
- inputs: 0 ← `const1`; 1 ← `vectofloat1`

#### `/intake/process_grps/attribvop4/multiply2` — `multiply`
- inputs: 0 ← `const1`; 1 ← `vectofloat1` (out 1)

#### `/intake/process_grps/attribvop4/multiply4` — `multiply`
- inputs: 0 ← `const1`; 1 ← `vectofloat1` (out 2)

#### `/intake/process_grps/attribvop4/floattovec1` — `floattovec`
- inputs: 0 ← `multiply1`; 1 ← `multiply2`; 2 ← `multiply4`

#### `/intake/process_grps/attribvop4/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `floattovec1`

### Network `/intake/createPtAttrs` (7 nodes, context Sop)


#### `/intake/createPtAttrs/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on"

#### `/intake/createPtAttrs/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = resScale · `class1` = "point" · `type1` = "float" · `value1v` = 1 0 0 0 · `string1` = ""

#### `/intake/createPtAttrs/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = resScale · `class1` = "point" · `type1` = "float" · `value1v` = 0.5 0 0 0 · `string1` = ""

#### `/intake/createPtAttrs/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = resScale · `class1` = "point" · `type1` = "float" · `value1v` = 0.25 0 0 0 · `string1` = ""

#### `/intake/createPtAttrs/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = resScale · `class1` = "point" · `type1` = "float" · `value1v` = 0.125 0 0 0 · `string1` = ""

#### `/intake/createPtAttrs/switch2` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate3`; 3 ← `attribcreate4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../AB_gridRes")`

#### `/intake/createPtAttrs/output0` — `output` [display, render]
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

### Network `/create_texture_bbox` (2 nodes, context Sop)


#### `/create_texture_bbox/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../intake/MAP_GRID_MASTER/sizex")` ƒ`ch("../../intake/MAP_GRID_MASTER/sizey")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/create_texture_bbox/output0` — `output` [display, render]
- inputs: 0 ← `grid3`
- parms: `outputidx` = 0

### Network `/concrete_borders` (13 nodes, context Sop)


#### `/concrete_borders/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/concrete_borders/delete5` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = "color_0_255_255 color_255_53_255 color_255_0_255" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/concrete_borders/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/concrete_borders/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/concrete_borders/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = color_255_53_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/concrete_borders/createBoundPlane1` — `subnet`
- inputs: 0 ← `delete6`

#### `/concrete_borders/createBoundPlane2` — `subnet`
- inputs: 0 ← `delete7`

#### `/concrete_borders/createBoundPlane3` — `subnet`
- inputs: 0 ← `delete8`

#### `/concrete_borders/merge1` — `merge`
- inputs: 0 ← `createBoundPlane1`; 1 ← `createBoundPlane2`; 2 ← `createBoundPlane3`

#### `/concrete_borders/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.20000000000000001 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/concrete_borders/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/concrete_borders/normal2` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/concrete_borders/RD_concrete` — `groupcreate` [display, render]
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/concrete_borders/createBoundPlane1` (4 nodes, context Sop)


#### `/concrete_borders/createBoundPlane1/connectivity1` — `connectivity`
- inputs: 0 ← `(0)`

#### `/concrete_borders/createBoundPlane1/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/concrete_borders/createBoundPlane1/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `boundtype` = "rectangle" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/concrete_borders/createBoundPlane1/foreach_end1` — `block_end` [display, render, template]
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/concrete_borders/createBoundPlane2` (4 nodes, context Sop)


#### `/concrete_borders/createBoundPlane2/connectivity1` — `connectivity`
- inputs: 0 ← `(0)`

#### `/concrete_borders/createBoundPlane2/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/concrete_borders/createBoundPlane2/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `boundtype` = "rectangle" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/concrete_borders/createBoundPlane2/foreach_end1` — `block_end` [display, render, template]
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/concrete_borders/createBoundPlane3` (4 nodes, context Sop)


#### `/concrete_borders/createBoundPlane3/connectivity1` — `connectivity`
- inputs: 0 ← `(0)`

#### `/concrete_borders/createBoundPlane3/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/concrete_borders/createBoundPlane3/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `boundtype` = "rectangle" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/concrete_borders/createBoundPlane3/foreach_end1` — `block_end` [display, render, template]
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/process_empty_blocks` (17 nodes, context Sop)


#### `/process_empty_blocks/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/process_empty_blocks/delete1` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = color_255_52_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/process_empty_blocks/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/process_empty_blocks/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/process_empty_blocks/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/process_empty_blocks/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `boundtype` = "rectangle" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/process_empty_blocks/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 9 · `filletshape` = "round" · `divisions` = 12

#### `/process_empty_blocks/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/process_empty_blocks/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = 5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = BL_resortPlanes · `outputback` = "off" · `outputsidegrp` = "off"

#### `/process_empty_blocks/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=385)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.10000000000000001 · `filletshape` = "round" · `divisions` = 4

#### `/process_empty_blocks/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/process_empty_blocks/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = " uv" · `usenewname` = "on" · `newname` = uv1

#### `/process_empty_blocks/foreach_end1` — `block_end`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/process_empty_blocks/groupdelete1` — `groupdelete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFrontSeam extrudeFront1"

#### `/process_empty_blocks/BL_resortBlocks` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/process_empty_blocks/normal1` — `normal`
- inputs: 0 ← `BL_resortBlocks`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/process_empty_blocks/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/subnet6` (13 nodes, context Sop)


#### `/subnet6/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/subnet6/delete1` — `delete`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=3347)]: `group` = color_32_32_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet6/connectivity1` — `connectivity`
- inputs: 0 ← `delete1`

#### `/subnet6/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/subnet6/bound1` — `bound`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=101)]: `boundtype` = "rectangle" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/subnet6/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -20 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/subnet6/reverse1` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/subnet6/foreach_end1` — `block_end`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/subnet6/BL_wharf` — `groupcreate`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/subnet6/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `BL_wharf`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/subnet6/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/subnet6/normal1` — `normal`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/subnet6/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/subnet7` (2 nodes, context Sop)


#### `/subnet7/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GROUP_BY_COLOR_OUT

#### `/subnet7/delete5` — `delete` [display, render]
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3347)]: `group` = color_52_0_52 · `negate` = "keep" · `range` = 0 ƒ`$N`

## Code (wrangles, Python, multi-line strings) in full
