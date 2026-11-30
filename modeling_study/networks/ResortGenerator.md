# ResortGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.ResortGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/ResortGenerator_3.0/AB_8_8Sop_1ResortGenerator_8_83.0`
- operator: `AB::ResortGenerator::3.0` label "AB Resort Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 407
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `work_mode` "Work Mode" ordinal · default `0` · menu: 0 `0` Process, 1 `1` Output · callback ``
- `uv_layout` "UV Layout On" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `newparameter` "Vis UV" toggle · default `0`
- `use_color` "Color On" toggle · default `0`
- `tool_mode` "Tool Mode" toggle · default `0`
- **[group] Processing Options** (`folder1`)
  - `building_footprint_style` "Building Style" ordinal · default `0` · menu: 0 `0` Rectilinear, 1 `1` Circular, 2 `2` Profile Base, 3 `3` Modular Based
  - `bld_typ` "Building Type" ordinal · default `0` · menu: 0 `0` Rectangular, 1 `1` Arc
  - `bld_vis_mode` "Building Vis Mode" ordinal · default `0` · menu: 0 `0` Low Res, 1 `1` High Res
  - **[group] Rectilinear** (`folder2`)
    - `sepparm2` "Separator" separator · default ``
    - `bld_footprint_x` "Building Width" integer · default `50` · range `1! 100`
    - `bld_footprint_z` "Building Depth" integer · default `30` · range `1! 100`
    - `floor_slab_overhang` "Floor Slab Overhang" float · default `4` · range `0 10`
    - `floor_slab_height` "Floor Slab Height" float · default `1` · range `0 10`
    - `bld_l_inset_1` "L Bld Inset One" integer · default `9` · range `1! 10` · hidewhen `{ bld_typ == 0 }`
    - `bld_l_inset_2` "L Bld Inset Two" integer · default `8` · range `1! 10` · hidewhen `{ bld_typ == 0 }`
    - `sepparm` "Separator" separator · default ``
    - `labelparm` "Base Height Options" label · default ``
    - `grnd_flr_hght` "Ground Floor Height" integer · default `10` · range `0 10`
    - `mid_floor_height` "Mid Floor Height" integer · default `5` · range `0 10`
    - `top_floor_height` "Top Floor Height" integer · default `5` · range `0.25! 10`
    - `num_of_floor` "Number of Floors" integer · default `20` · range `1 100`
    - **[group] Ground Floor Options** (`folder0`)
      - `add_corner_extrudes2` "Extrude Corners" toggle · default `1`
      - `dist2` "Distance" float · default `4` · range `-5 5` · invisible `yes`
      - `dist3` "Distance" float · default `-5` · range `-1 1`
    - **[group] Mid Floor Options** (`folder0_1`)
      - `MF_add_corner_extrudes` "Extrude Corners" toggle · default `1`
      - `MF_corner_extrude` "Corner Extrude Amount" float · default `1` · range `-5 5`
      - `sepparm5` "Separator" separator · default ``
      - `MF_win_frame_thick` "Window Frame Thickness" float · default `0.2` · range `-1 1`
      - `MF_win_frame_depth` "Window Frame Depth" float · default `0.3` · range `0.0001 1`
      - `sepparm4` "Separator" separator · default ``
      - `labelparm3` "Color Options" label · default ``
      - `MF_win_frames_color` "Window Frames" color size 3 · default `0.2 0.2 0.2` · range `0 1`
      - `win_glass_color2` "Window Glass" color size 3 · default `0 1 1` · range `0 1`
    - **[group] Top Floor Option** (`folder0_2`)
    - **[group] Roof Options** (`folder0_3`)
      - `RT_add_clubhouse` "Add Club House" toggle · default `1`
      - `input` "Add Club House Tool Mode" integer · default `1` · range `0! 10`
      - `CB_wall_height` "Wall Height" float · default `10` · range `1! 10`
      - `CB_win_frame_thick` "Window Frame Thickness" float · default `0.2` · range `0.001 1`
      - `CB_win_frame_depth` "Window Frame Depth" float · default `0.2` · range `1e-05! 1`
      - `sepparm3` "Separator" separator · default ``
      - `RT_color_opt_lab` "Color Options" label · default ``
      - `RTR_roof_color` "Roof Color" color size 3 · default `0.333 0.333 0.333` · range `0 1`
      - `RT_pool_water_color` "Pool Water" color size 3 · default `0 1 0.5` · range `0 1`
      - `CB_roof_sides_color` "Roof Sides" color size 3 · default `1 1 1` · range `0 1` · hidewhen `{ RT_add_clubhouse != 1 }`
      - `CB_roof_under_color` "Roof Under" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ RT_add_clubhouse != 1 }`
      - `CB_roof_top_color` "Roof Top" color size 3 · default `0.00625 0.00625 0.00625` · range `0 1` · hidewhen `{ RT_add_clubhouse != 1 }`
      - `CB_corners_color` "Corners" color size 3 · default `0.2067 0.25335 0.3` · range `0 1` · hidewhen `{ RT_add_clubhouse != 1 }`
      - `CB_win_frames_color` "Window Frames" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ RT_add_clubhouse != 1 }`
      - `CB_win_glass_color` "Window Glass" color size 3 · default `0 1 1` · range `0 1` · hidewhen `{ RT_add_clubhouse != 1 }`
    - `bld_mod_size` "Building Mod Size" integer · default `10` · range `1! 100` · invisible `yes`
- **[group] Output Options** (`folder1_1`)
  - `file_option` "File Options" ordinal · default `0` · menu: 0 `0` Alembic, 1 `1` FBX
  - **[group] Alembic Options** (`folder5`)
  - **[group] FBX** (`folder5_1`)

## Node type census

`delete` 47, `groupcreate` 38, `color` 34, `subnet` 26, `output` 24, `polyextrude::2.0` 24, `merge` 22, `knife` 22, `null` 21, `xform` 15, `object_merge` 14, `groupdelete` 14, `switch` 14, `fuse::2.0` 9, `uvunwrap` 9, `block_end` 8, `block_begin` 8, `uvtransform::2.0` 7, `uvlayout::3.0` 7, `attribpromote` 5, `copytopoints::2.0` 4, `bound` 3, `partition` 3, `grouprange` 3, `resample` 2, `sphere` 2, `copyxform` 2, `polyfill` 2, `box` 2, `attribdelete` 2, `normal` 2, `matnet` 1, `principledshader::2.0` 1, `add` 1, `material` 1, `connectivity` 1, `attribwrangle` 1, `attribcreate::2.0` 1, `reverse` 1, `facet` 1, `sort` 1, `AB::GroupWalls::2.0` 1

## Nested HDA types used

- `AB::GroupWalls::2.0` ×1

## Networks

### Network `/ (asset root)` (12 nodes, context Sop)


#### `/mats` — `matnet`

#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `bld_footprint_x` = ƒ`ch("../bld_footprint_x")` · `bld_footprint_z` = ƒ`ch("../bld_footprint_z")` · `bld_mod_size` = ƒ`ch("../bld_mod_size")` · `bld_l_inset_1` = ƒ`ch("../bld_l_inset_1")` · `bld_l_inset_2` = ƒ`ch("../bld_l_inset_2")` · `grnd_flr_hght` = ƒ`ch("../grnd_flr_hght")` · `door_orgin_left` = 1.09 · `grn_floor_foor_width` = 3.6 · `grn_floor_door_height` = 3.61 · `mid_floor_height` = ƒ`ch("../mid_floor_height")` · `top_floor_height` = ƒ`ch("../top_floor_height")` · `num_of_floor` = ƒ`ch("../num_of_floor")`
- spare parms: `bld_footprint_x`, `bld_footprint_z`, `bld_mod_size`, `bld_l_inset_1`, `bld_l_inset_2`, `copyinput`, `cacheinput`, `grnd_flr_hght`, `door_orgin_left`, `grn_floor_foor_width`, `grn_floor_door_height`, `mid_floor_height`, `top_floor_height`, `num_of_floor`

#### `/CreateFootprint` — `subnet`

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateModules/GF_OUT

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateModules/MF_OUT

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateModules/ROOF_OUT

#### `/merge2` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge4`; 2 ← `object_merge3`

#### `/material1` — `material`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=77)]: `num_materials` = 4 · `group1` = "CB_Corners CB_roofTop CB_roofTopSides CB_roofTopUnder GF_corners MF_corners MF_floorSlabs MF_solidWalls RT_roof" · `shop_materialpath1` = "" · `group2` = "CB_winFrames GF_winFrame MF_winFrame" · `shop_materialpath2` = "" · `group3` = "CB_winGlass GF_winGlass MF_winGlass " · `shop_materialpath3` = "" · `group4` = RT_PoolWater · `shop_materialpath4` = ""

#### `/DefineFootprintModules` — `subnet`

#### `/FootprintOut` — `null`
- inputs: 0 ← `DefineFootprintModules`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateModules` — `subnet`

### Network `/mats` (1 nodes, context Vop)


#### `/mats/principledshader1` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateFootprint` (2 nodes, context Sop)


#### `/CreateFootprint/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt1` = 0 0 ƒ`ch("../../CONTROL/bld_footprint_z")*ch("../../CONTROL/bld_mod_size")` · `pt2` = ƒ`-ch("../../CONTROL/bld_footprint_x")*ch("../../CONTROL/bld_mod_size")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 0

#### `/CreateFootprint/BLD_SHAPE_OUT` — `null` [display, render]
- inputs: 0 ← `add3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/DefineFootprintModules` (27 nodes, context Sop)


#### `/DefineFootprintModules/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateFootprint/BLD_SHAPE_OUT

#### `/DefineFootprintModules/resample3` — `resample`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../CONTROL/bld_mod_size")` · `dosegs` = "off" · `segs` = 10

#### `/DefineFootprintModules/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/DefineFootprintModules/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `object_merge8`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/DefineFootprintModules/cornerPTS` — `groupcreate`
- inputs: 0 ← `resample3`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/DefineFootprintModules/color3` — `color`
- inputs: 0 ← `cornerPTS`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/DefineFootprintModules/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = cornerPTS · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/DefineFootprintModules/transform1` — `xform`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/DefineFootprintModules/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

#### `/DefineFootprintModules/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../RESORT_BLOCKS_IN

#### `/DefineFootprintModules/delete2` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = buildingPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/DefineFootprintModules/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/DefineFootprintModules/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/DefineFootprintModules/foreach_begin7` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/DefineFootprintModules/bound1` — `bound`
- inputs: 0 ← `foreach_begin7`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/DefineFootprintModules/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/DefineFootprintModules/foreach_end7` — `block_end`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/DefineFootprintModules/OUT_BBOX` — `null`
- inputs: 0 ← `foreach_end7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/DefineFootprintModules/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_BBOX

#### `/DefineFootprintModules/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/DefineFootprintModules/LOT_SIZE_IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/DefineFootprintModules/transform6` — `xform`
- inputs: 0 ← `LOT_SIZE_IN`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 0 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/DefineFootprintModules/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/DefineFootprintModules/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/DefineFootprintModules/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = resLotSizeX · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../LOT_SIZE_IN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = resLotSizeZ · `value2v` = ƒ`bbox("../LOT_SIZE_IN", D_ZSIZE)` 0 0 0

#### `/DefineFootprintModules/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/DefineFootprintModules/OUT_PTS` — `null` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateModules` (8 nodes, context Sop)


#### `/CreateModules/create_access_shafts` — `subnet` [display, render]

#### `/CreateModules/Roof` — `subnet`

#### `/CreateModules/MidFloor` — `subnet`

#### `/CreateModules/MF_OUT` — `null`
- inputs: 0 ← `MidFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/GroundFloor` — `subnet`

#### `/CreateModules/GF_OUT` — `null`
- inputs: 0 ← `GroundFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/ACCESS_SHAFTS_OUT` — `null`
- inputs: 0 ← `create_access_shafts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/ROOF_OUT` — `null`
- inputs: 0 ← `Roof`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateModules/create_access_shafts` (47 nodes, context Sop)


#### `/CreateModules/create_access_shafts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GF_OUT

#### `/CreateModules/create_access_shafts/sideShaftExt` — `groupcreate` [display, render]
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../../GF_OUT", D_XSIZE)` 100 10 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/create_access_shafts/delete1` — `delete`
- inputs: 0 ← `sideShaftExt`
- parms [defaults: consensus(n=3347)]: `group` = sideShaftExt · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/create_access_shafts/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/create_access_shafts/y1` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2149)]: `group` = y1 · `dist` = ƒ`ch("../../../floor_slab_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/create_access_shafts/delete3` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/create_access_shafts/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../../mid_floor_height")+ch("../../../floor_slab_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/create_access_shafts/MF_MOD_OUT1` — `null`
- inputs: 0 ← `polyextrude5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/create_access_shafts/copy2` — `copyxform`
- inputs: 0 ← `MF_MOD_OUT1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../num_of_floor")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../MF_MOD_OUT1", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateModules/create_access_shafts/fuse1` — `fuse::2.0`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateModules/create_access_shafts/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/CreateModules/create_access_shafts/y2` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=2149)]: `group` = y2 · `dist` = 4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = topSide

#### `/CreateModules/create_access_shafts/color5` — `color`
- inputs: 0 ← `polyextrude6`
- parms: `class` = 3 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/create_access_shafts/knife1` — `knife`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateModules/create_access_shafts/x1` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/color1` — `color`
- inputs: 0 ← `x1`
- parms: `group` = x1 · `class` = 3 · `color` = 0.1875 0.30000001192092896 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/create_access_shafts/knife2` — `knife`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateModules/create_access_shafts/x2` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/color2` — `color`
- inputs: 0 ← `x2`
- parms: `group` = x2 · `class` = 3 · `color` = 0.1875 0.30000001192092896 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/create_access_shafts/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/CreateModules/create_access_shafts/delete5` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "topSide x1 x2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/create_access_shafts/x3` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/x4` — `groupcreate`
- inputs: 0 ← `x3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/y3` — `groupcreate`
- inputs: 0 ← `x4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/delete6` — `delete`
- inputs: 0 ← `y3`
- parms [defaults: consensus(n=3347)]: `group` = "x3 x4 y3" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/create_access_shafts/delete4` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = "topSide x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/create_access_shafts/merge4` — `merge`
- inputs: 0 ← `delete6`; 1 ← `delete4`

#### `/CreateModules/create_access_shafts/MF_OUT` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/create_access_shafts/color7` — `color`
- inputs: 0 ← `polyextrude4`
- parms: `class` = 3 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/create_access_shafts/knife3` — `knife`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateModules/create_access_shafts/x5` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/knife4` — `knife`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateModules/create_access_shafts/x6` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/merge5` — `merge`
- inputs: 0 ← `x5`; 1 ← `x6`

#### `/CreateModules/create_access_shafts/y4` — `groupcreate`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/y5` — `groupcreate`
- inputs: 0 ← `y4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/delete7` — `delete`
- inputs: 0 ← `y5`
- parms [defaults: consensus(n=3347)]: `group` = "y4 y5  x5 x6" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/create_access_shafts/x7` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/x8` — `groupcreate`
- inputs: 0 ← `x7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateModules/create_access_shafts/color6` — `color`
- inputs: 0 ← `x8`
- parms: `group` = "x7 x8" · `class` = 3 · `color` = 0.1875 0.30000001192092896 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/create_access_shafts/GF_OUT` — `null`
- inputs: 0 ← `color6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/create_access_shafts/merge3` — `merge`
- inputs: 0 ← `GF_OUT`; 1 ← `MF_OUT`

#### `/CreateModules/create_access_shafts/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/create_access_shafts/RS_sideShafts` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/create_access_shafts/output0` — `output`
- inputs: 0 ← `RS_sideShafts`
- parms: `outputidx` = 0

### Network `/CreateModules/Roof` (12 nodes, context Sop)


#### `/CreateModules/Roof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROOF_OUT

#### `/CreateModules/Roof/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CLUBHOUSE_OUT

#### `/CreateModules/Roof/merge4` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateModules/Roof/switch_ADD_CLUBHOUSE` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../RT_add_clubhouse")`

#### `/CreateModules/Roof/switch_ADD_CLUBHOUSE1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../input")`

#### `/CreateModules/Roof/switch1` — `switch`
- inputs: 0 ← `switch_ADD_CLUBHOUSE`; 1 ← `switch_ADD_CLUBHOUSE1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../tool_mode")`

#### `/CreateModules/Roof/transform6` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/Roof/output0` — `output` [display, render]
- inputs: 0 ← `transform6`
- parms: `outputidx` = 0

#### `/CreateModules/Roof/create_roof_pool` — `subnet`

#### `/CreateModules/Roof/ROOF_OUT` — `null`
- inputs: 0 ← `create_roof_pool`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/Roof/create_clubhouse` — `subnet`

#### `/CreateModules/Roof/CLUBHOUSE_OUT` — `null`
- inputs: 0 ← `create_clubhouse`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateModules/Roof/create_roof_pool` (35 nodes, context Sop)


#### `/CreateModules/Roof/create_roof_pool/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`(ch("../../../../bld_footprint_x")*10)+ch("../../../../floor_slab_overhang")` ƒ`ch("../../../../floor_slab_height")` ƒ`(ch("../../../../bld_footprint_z")*10)+ch("../../../../floor_slab_overhang")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateModules/Roof/create_roof_pool/transform1` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/Roof/create_roof_pool/transform5` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/Roof/create_roof_pool/knife1` — `knife`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`(ch("../../../../bld_footprint_x")*10)*.25` 0 0 · `dir` = 1 0 0

#### `/CreateModules/Roof/create_roof_pool/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`-(ch("../../../../bld_footprint_x")*10)*.25` 0 0 · `dir` = 1 0 0

#### `/CreateModules/Roof/create_roof_pool/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 ƒ`-(ch("../../../../bld_footprint_z")*10)*.25` · `dir` = 0 0 1

#### `/CreateModules/Roof/create_roof_pool/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 ƒ`(ch("../../../../bld_footprint_z")*10)*.25` · `dir` = 0 0 1

#### `/CreateModules/Roof/create_roof_pool/y1` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateModules/Roof/create_roof_pool/delete1` — `delete`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_roof_pool/poolPlane` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`(ch("../../../../bld_footprint_x")*10)*.55` 100 ƒ`(ch("../../../../bld_footprint_z")*10)*.55` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_roof_pool/delete2` — `delete`
- inputs: 0 ← `poolPlane`
- parms [defaults: consensus(n=3347)]: `group` = poolPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_roof_pool/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_roof_pool/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_roof_pool/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_roof_pool/color1` — `color`
- inputs: 0 ← `delete4`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../RT_pool_water_colorr")` ƒ`ch("../../../../RT_pool_water_colorg")` ƒ`ch("../../../../RT_pool_water_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_roof_pool/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_roof_pool/groupdelete4` — `groupdelete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/Roof/create_roof_pool/color2` — `color`
- inputs: 0 ← `groupdelete4`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../RTR_roof_colorr")` ƒ`ch("../../../../RTR_roof_colorg")` ƒ`ch("../../../../RTR_roof_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_roof_pool/delete3` — `delete`
- inputs: 0 ← `poolPlane`
- parms [defaults: consensus(n=3347)]: `group` = poolPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_roof_pool/selectRoofTiles` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "1 3 6" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_roof_pool/ROOF_TILES` — `null`
- inputs: 0 ← `selectRoofTiles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/Roof/create_roof_pool/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `ROOF_TILES`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../../../../floor_slab_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_roof_pool/reverse1` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateModules/Roof/create_roof_pool/color3` — `color`
- inputs: 0 ← `reverse1`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_roof_pool/merge2` — `merge`
- inputs: 0 ← `color2`; 1 ← `color1`; 2 ← `color3`

#### `/CreateModules/Roof/create_roof_pool/delete6` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = poolPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_roof_pool/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/Roof/create_roof_pool/RT_roof` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_roof_pool/delete7` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = poolPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_roof_pool/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/Roof/create_roof_pool/RT_PoolWater` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_roof_pool/merge1` — `merge`
- inputs: 0 ← `RT_roof`; 1 ← `RT_PoolWater`

#### `/CreateModules/Roof/create_roof_pool/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateModules/Roof/create_roof_pool/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=301)]: `t` = 0 2 0 · `s` = 1 1 1

#### `/CreateModules/Roof/create_roof_pool/output0` — `output` [display, render]
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/Roof/create_clubhouse` (26 nodes, context Sop)


#### `/CreateModules/Roof/create_clubhouse/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../create_roof_pool/ROOF_TILES

#### `/CreateModules/Roof/create_clubhouse/transform3` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner` — `subnet`
- inputs: 0 ← `transform3`

#### `/CreateModules/Roof/create_clubhouse/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `BB_resampleWithCorner`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../CB_wall_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_clubhouse/attribpromote1` — `attribpromote`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/CreateModules/Roof/create_clubhouse/y2` — `groupcreate`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateModules/Roof/create_clubhouse/y3` — `groupcreate`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateModules/Roof/create_clubhouse/delete5` — `delete`
- inputs: 0 ← `y3`
- parms [defaults: consensus(n=3347)]: `group` = "y2 y3" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/partition1` — `partition`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateModules/Roof/create_clubhouse/attribdelete1` — `attribdelete`
- inputs: 0 ← `partition1`
- parms: `primdel` = Cd

#### `/CreateModules/Roof/create_clubhouse/RT_windows` — `subnet`
- inputs: 0 ← `attribdelete1`

#### `/CreateModules/Roof/create_clubhouse/RT_corners` — `subnet`
- inputs: 0 ← `attribdelete1`

#### `/CreateModules/Roof/create_clubhouse/RT_roof` — `subnet`
- inputs: 0 ← `y3`

#### `/CreateModules/Roof/create_clubhouse/merge5` — `merge`
- inputs: 0 ← `RT_corners`; 1 ← `RT_roof`

#### `/CreateModules/Roof/create_clubhouse/merge3` — `merge`
- inputs: 0 ← `RT_windows`; 1 ← `merge5`

#### `/CreateModules/Roof/create_clubhouse/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateModules/Roof/create_clubhouse/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/Roof/create_clubhouse/switch_ADD_UV_LAYOUT` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../BD_industrial_buildings1/uv_layout")`

#### `/CreateModules/Roof/create_clubhouse/color4` — `color`
- inputs: 0 ← `switch_ADD_UV_LAYOUT`
- parms: `group` = CB_roofTopSides · `class` = 3 · `color` = ƒ`ch("../../../../CB_roof_sides_colorr")` ƒ`ch("../../../../CB_roof_sides_colorg")` ƒ`ch("../../../../CB_roof_sides_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/color6` — `color`
- inputs: 0 ← `color4`
- parms: `group` = CB_roofTopUnder · `class` = 3 · `color` = ƒ`ch("../../../../CB_roof_under_colorr")` ƒ`ch("../../../../CB_roof_under_colorg")` ƒ`ch("../../../../CB_roof_under_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = CB_Corners · `class` = 3 · `color` = ƒ`ch("../../../../CB_corners_colorr")` ƒ`ch("../../../../CB_corners_colorg")` ƒ`ch("../../../../CB_corners_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = CB_roofTop · `class` = 3 · `color` = ƒ`ch("../../../../CB_roof_top_colorr")` ƒ`ch("../../../../CB_roof_top_colorg")` ƒ`ch("../../../../CB_roof_top_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = CB_winFrames · `class` = 3 · `color` = ƒ`ch("../../../../CB_win_frames_colorr")` ƒ`ch("../../../../CB_win_frames_colorg")` ƒ`ch("../../../../CB_win_frames_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/color10` — `color`
- inputs: 0 ← `color9`
- parms: `group` = CB_winGlass · `class` = 3 · `color` = ƒ`ch("../../../../CB_win_glass_colorr")` ƒ`ch("../../../../CB_win_glass_colorg")` ƒ`ch("../../../../CB_win_glass_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=301)]: `t` = 1 2 0 · `s` = 1 1 1

#### `/CreateModules/Roof/create_clubhouse/output0` — `output` [display, render]
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner` (10 nodes, context Sop)


#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = selectRoofTiles · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/bound1` — `bound`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=101)]: `minpad` = -3 0 -3 · `maxpad` = -3 0 -3

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/delete6` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/resample1` — `resample`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10 · `allequal` = "off" · `last` = "on"

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/sphere1` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `delete6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/corner_pts` — `groupcreate`
- inputs: 0 ← `resample1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/color1` — `color`
- inputs: 0 ← `corner_pts`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = corner_pts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/output0` — `output` [display, render]
- inputs: 0 ← `color2`
- parms: `outputidx` = 0

### Network `/CreateModules/Roof/create_clubhouse/RT_windows` (11 nodes, context Sop)


#### `/CreateModules/Roof/create_clubhouse/RT_windows/delete6` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/RT_windows/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateModules/Roof/create_clubhouse/RT_windows/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../CB_win_frame_thick")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_clubhouse/RT_windows/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../../../../CB_win_frame_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = CB_winGlass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/Roof/create_clubhouse/RT_windows/foreach_end1` — `block_end`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateModules/Roof/create_clubhouse/RT_windows/delete10` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = CB_winGlass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/RT_windows/delete11` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = CB_winGlass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/RT_windows/CB_winFrames` — `groupcreate`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_clubhouse/RT_windows/merge5` — `merge`
- inputs: 0 ← `delete11`; 1 ← `CB_winFrames`

#### `/CreateModules/Roof/create_clubhouse/RT_windows/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1061)]: `group1` = "color_0_0_0 extrudeFront"

#### `/CreateModules/Roof/create_clubhouse/RT_windows/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreateModules/Roof/create_clubhouse/RT_corners` (4 nodes, context Sop)


#### `/CreateModules/Roof/create_clubhouse/RT_corners/delete7` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/RT_corners/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/Roof/create_clubhouse/RT_corners/CB_Corners` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/Roof/create_clubhouse/RT_corners/output0` — `output` [display, render]
- inputs: 0 ← `CB_Corners`
- parms: `outputidx` = 0

### Network `/CreateModules/Roof/create_clubhouse/RT_roof` (5 nodes, context Sop)


#### `/CreateModules/Roof/create_clubhouse/RT_roof/delete8` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = y2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/RT_roof/bound1` — `bound`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=101)]: `minpad` = 1 0 1 · `maxpad` = 1 0 1

#### `/CreateModules/Roof/create_clubhouse/RT_roof/delete9` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/Roof/create_clubhouse/RT_roof/polyextrude8` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = CB_roofTop · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = CB_roofTopUnder · `outputsidegrp` = "on" · `sidegrp` = CB_roofTopSides

#### `/CreateModules/Roof/create_clubhouse/RT_roof/output0` — `output`
- inputs: 0 ← `polyextrude8`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor` (8 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_LR` — `subnet`

#### `/CreateModules/MidFloor/MF_MOD_OUT` — `null`
- inputs: 0 ← `MF_MOD_LR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/MidFloor/MF_MOD_HR` — `subnet`

#### `/CreateModules/MidFloor/MF_MOD_OUT_HR` — `null`
- inputs: 0 ← `MF_MOD_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/MidFloor/switch1` — `switch`
- inputs: 0 ← `MF_MOD_OUT`; 1 ← `MF_MOD_OUT_HR`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../bld_vis_mode")`

#### `/CreateModules/MidFloor/copy1` — `copyxform`
- inputs: 0 ← `switch1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../num_of_floor")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../MF_MOD_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateModules/MidFloor/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=1061)]: `group1` = z1

#### `/CreateModules/MidFloor/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_LR` (9 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR` — `subnet`

#### `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab` — `subnet`

#### `/CreateModules/MidFloor/MF_MOD_LR/merge1` — `merge`
- inputs: 0 ← `create_floorSlab`; 1 ← `MF_LR`

#### `/CreateModules/MidFloor/MF_MOD_LR/transform2` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/MidFloor/MF_MOD_LR/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../grnd_flr_hght")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/MidFloor/MF_MOD_LR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateModules/MidFloor/MF_MOD_LR/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/MidFloor/MF_MOD_LR/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../uv_layout")`

#### `/CreateModules/MidFloor/MF_MOD_LR/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_LR/MF_LR` (45 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../../FootprintOut

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../../mid_floor_height")` 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = midFloor

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/attribpromote2` — `attribpromote`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/attribpromote4` — `attribpromote`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "min"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/partition1` — `partition`
- inputs: 0 ← `attribpromote4`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete1` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `delete1`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete8` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete9` — `delete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1` — `subnet`
- inputs: 0 ← `delete9`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/doorGroup` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 10

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete4` — `delete`
- inputs: 0 ← `doorGroup`
- parms [defaults: consensus(n=3347)]: `group` = doorGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/normal1` — `normal`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/foreach_begin1` — `block_begin`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/transform3` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `subnet1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete3` — `delete`
- inputs: 0 ← `doorGroup`
- parms [defaults: consensus(n=3347)]: `group` = doorGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/solidWallGroup` — `grouprange`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 3

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete6` — `delete`
- inputs: 0 ← `solidWallGroup`
- parms [defaults: consensus(n=3347)]: `group` = solidWallGroup · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/color2` — `color`
- inputs: 0 ← `delete6`
- parms: `class` = 3 · `color` = 0.07500000298023224 0.30000001192092896 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/groupdelete2` — `groupdelete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/MF_solidWalls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete5` — `delete`
- inputs: 0 ← `solidWallGroup`
- parms [defaults: consensus(n=3347)]: `group` = solidWallGroup · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/color3` — `color`
- inputs: 0 ← `delete5`
- parms: `class` = 3 · `color` = 0.30000001192092896 0.30000001192092896 0.07500000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/groupdelete3` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_winGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_winFrame

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/merge1` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `MF_solidWalls`; 2 ← `polyextrude4`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../MF_corner_extrude")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/y1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 2

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 2

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete7` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/switch1` — `switch`
- inputs: 0 ← `delete2`; 1 ← `delete7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../MF_add_corner_extrudes")`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/MF_corners` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `MF_corners`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/groupdelete4` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "midFloor color_255_0_0"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/color4` — `color`
- inputs: 0 ← `groupdelete4`
- parms: `group` = "MF_corners MF_solidWalls" · `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = MF_winFrame · `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = MF_winGlass · `class` = 3 · `color` = 0.07500000298023224 0.30000001192092896 0.30000001192092896 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/output0` — `output` [display, render]
- inputs: 0 ← `color6`
- parms: `outputidx` = 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/sort1` — `sort`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

### Network `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1` (20 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/transform1` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 3 0 · `dir` = 0 1 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/DOOR_WALL_IN` — `null`
- inputs: 0 ← `knife2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife4` — `knife`
- inputs: 0 ← `DOOR_WALL_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)-2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)` 0 0 · `dir` = 1 0 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)+2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/color1` — `color`
- inputs: 0 ← `knife6`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/group1` — `groupcreate` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/delete7` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../knife2/originy")` 0 · `dir` = 0 1 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_winGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_winFrame

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife3` — `knife`
- inputs: 0 ← `DOOR_WALL_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)-2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)+2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/merUe2` — `merge`
- inputs: 0 ← `knife3`; 1 ← `color1`; 2 ← `knife7`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `merUe2`
- comment: Referenced from polyextrude4
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude4/group")` · `splittype` = ƒ`ch("../polyextrude4/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude4/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude4/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude4/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude4/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude4/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude4/dist")` · `inset` = ƒ`ch("../polyextrude4/inset")` · `twist` = ƒ`ch("../polyextrude4/twist")` · `divs` = ƒ`ch("../polyextrude4/divs")` · `spinetype` = ƒ`ch("../polyextrude4/spinetype")` · `xformfront` = ƒ`ch("../polyextrude4/xformfront")` · `xformspace` = ƒ`ch("../polyextrude4/xformspace")` · `rst` = ƒ`ch("../polyextrude4/rst")` · `xyz` = ƒ`ch("../polyextrude4/xyz")` · `translate` = ƒ`ch("../polyextrude4/translatex")` ƒ`ch("../polyextrude4/translatey")` ƒ`ch("../polyextrude4/translatez")` · `rotate` = ƒ`ch("../polyextrude4/rotatex")` ƒ`ch("../polyextrude4/rotatey")` ƒ`ch("../polyextrude4/rotatez")` · `scale` = ƒ`ch("../polyextrude4/scalex")` ƒ`ch("../polyextrude4/scaley")` ƒ`ch("../polyextrude4/scalez")` · `shear` = ƒ`ch("../polyextrude4/shear1")` ƒ`ch("../polyextrude4/shear2")` ƒ`ch("../polyextrude4/shear3")` · `pivot` = ƒ`ch("../polyextrude4/pivotx")` ƒ`ch("../polyextrude4/pivoty")` ƒ`ch("../polyextrude4/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude4/pivotrotatex")` ƒ`ch("../polyextrude4/pivotrotatey")` ƒ`ch("../polyextrude4/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude4/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude4/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude4/prexform_translatex")` ƒ`ch("../polyextrude4/prexform_translatey")` ƒ`ch("../polyextrude4/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude4/prexform_rotatex")` ƒ`ch("../polyextrude4/prexform_rotatey")` ƒ`ch("../polyextrude4/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude4/prexform_scalex")` ƒ`ch("../polyextrude4/prexform_scaley")` ƒ`ch("../polyextrude4/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude4/prexform_shear1")` ƒ`ch("../polyextrude4/prexform_shear2")` ƒ`ch("../polyextrude4/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude4/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude4/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude4/frontgrp")` · `outputback` = ƒ`ch("../polyextrude4/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude4/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude4/backgrp")` · `outputside` = ƒ`ch("../polyextrude4/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude4/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude4/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude4/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude4/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude4/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude4/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude4/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude4/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude4/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude4/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude4/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude4/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude4/cuspback")` · `genuvs` = ƒ`ch("../polyextrude4/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude4/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude4/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude4/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude4/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude4/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude4/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude4/interpolation")` · `spacing` = ƒ`ch("../polyextrude4/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude4/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude4/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude4/frontblend")` · `backblend` = ƒ`ch("../polyextrude4/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude4/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude4/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude4/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude4/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude4/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude4/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude4/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude4/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude4/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude4/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude4/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude4/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude4/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude4/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude4/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude4/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude4/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude4/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude4/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude4/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude4/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude4/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude4/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude4/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude4/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude4/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude4/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude4/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude4/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude4/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude4/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude4/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude4/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude4/twistramp2interp")`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/merge2` — `merge`
- inputs: 0 ← `polyextrude5`; 1 ← `polyextrude4`

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_255_0 group1 midFloor doorGroup"

#### `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab` (5 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`(ch("../../../../../bld_footprint_x")*10)+ch("../../../../../floor_slab_overhang")` ƒ`ch("../../../../../floor_slab_height")` ƒ`(ch("../../../../../bld_footprint_z")*10)+ch("../../../../../floor_slab_overhang")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab/color1` — `color`
- inputs: 0 ← `transform1`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab/MF_floorSlabs` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/MidFloor/MF_MOD_LR/create_floorSlab/output0` — `output` [display, render]
- inputs: 0 ← `MF_floorSlabs`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_HR` (9 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_HR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MF_MOD_OUT

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_MOD_OUT1` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows` — `subnet`
- inputs: 0 ← `MF_MOD_OUT1`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls` — `subnet`
- inputs: 0 ← `MF_MOD_OUT1`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls` — `subnet`
- inputs: 0 ← `MF_MOD_OUT1`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/CreateModules/MidFloor/MF_MOD_HR/merge2` — `merge`
- inputs: 0 ← `MF_create_door_walls`; 1 ← `MF_create_solidWalls`; 2 ← `MF_create_windows`; 3 ← `MF_create_corners`; 4 ← `MF_create_floor_slabs`

#### `/CreateModules/MidFloor/MF_MOD_HR/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows` (14 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_winWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/facet1` — `facet`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/foreach_begin1` — `block_begin`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../MF_win_frame_thick")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_windowFrame

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("../../../../../MF_win_frame_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = MF_windowGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = MF_windowFrame

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/foreach_end1` — `block_end`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/color1` — `color`
- inputs: 0 ← `foreach_end1`
- parms: `group` = MF_windowFrame · `class` = 3 · `color` = ƒ`ch("../../../../../MF_win_frames_colorr")` ƒ`ch("../../../../../MF_win_frames_colorg")` ƒ`ch("../../../../../MF_win_frames_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = MF_windowGlass · `class` = 3 · `color` = ƒ`ch("../../../../../win_glass_color2r")` ƒ`ch("../../../../../win_glass_color2g")` ƒ`ch("../../../../../win_glass_color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/groupdelete1` — `groupdelete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1061)]: `group1` = extrudeFront

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../uv_layout")`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/uvtransform1` — `uvtransform::2.0` [display, render]
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 2 1 0 · `s` = 1 1 1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_windows/output0` — `output`
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls` (6 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_doorWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../uv_layout")`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_door_walls/output0` — `output` [display, render]
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls` (6 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_solidWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../uv_layout")`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 1 1 0 · `s` = 1 1 1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_solidWalls/output0` — `output` [display, render]
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners` (7 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_corners · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../uv_layout")`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 3 1 0 · `s` = 1 1 1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_corners/output0` — `output` [display, render]
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs` (8 nodes, context Sop)


#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "MF_corners MF_doorWalls MF_solidWalls MF_winWalls color_255_0_0 midFloor" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/MF_floorSlabs` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/color2` — `color`
- inputs: 0 ← `MF_floorSlabs`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../uv_layout")`

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 4 1 0 · `s` = 1 1 1

#### `/CreateModules/MidFloor/MF_MOD_HR/MF_create_floor_slabs/output0` — `output` [display, render]
- inputs: 0 ← `uvtransform1`
- parms: `outputidx` = 0

### Network `/CreateModules/GroundFloor` (5 nodes, context Sop)


#### `/CreateModules/GroundFloor/GF_LR` — `subnet` [display, render]

#### `/CreateModules/GroundFloor/GF_HR` — `subnet`

#### `/CreateModules/GroundFloor/switch1` — `switch`
- inputs: 0 ← `GF_LR`; 1 ← `GF_HR`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../bld_vis_mode")`

#### `/CreateModules/GroundFloor/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = "color_255_0_0 color_255_255_0 groundFloor"

#### `/CreateModules/GroundFloor/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreateModules/GroundFloor/GF_LR` (42 nodes, context Sop)


#### `/CreateModules/GroundFloor/GF_LR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../FootprintOut

#### `/CreateModules/GroundFloor/GF_LR/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../../../grnd_flr_hght")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = groundFloor

#### `/CreateModules/GroundFloor/GF_LR/attribpromote3` — `attribpromote`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/CreateModules/GroundFloor/GF_LR/attribpromote5` — `attribpromote`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "min"

#### `/CreateModules/GroundFloor/GF_LR/partition1` — `partition`
- inputs: 0 ← `attribpromote5`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateModules/GroundFloor/GF_LR/delete1` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../dist3")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateModules/GroundFloor/GF_LR/y1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateModules/GroundFloor/GF_LR/y2` — `groupcreate`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateModules/GroundFloor/GF_LR/delete3` — `delete`
- inputs: 0 ← `y2`
- parms [defaults: consensus(n=3347)]: `group` = "y1 y2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/switch1` — `switch`
- inputs: 0 ← `partition1`; 1 ← `delete3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../add_corner_extrudes2")`

#### `/CreateModules/GroundFloor/GF_LR/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_255_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/GF_corners` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/GroundFloor/GF_LR/color3` — `color`
- inputs: 0 ← `GF_corners`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/GroundFloor/GF_LR/GF_walls` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateModules/GroundFloor/GF_LR/grouprange1` — `grouprange`
- inputs: 0 ← `GF_walls`
- parms [defaults: consensus(n=378)]: `groupname1` = GF_doorWalls · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/CreateModules/GroundFloor/GF_LR/delete4` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = GF_doorWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/subnet1` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateModules/GroundFloor/GF_LR/normal1` — `normal`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateModules/GroundFloor/GF_LR/foreach_begin1` — `block_begin`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateModules/GroundFloor/GF_LR/transform3` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateModules/GroundFloor/GF_LR/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateModules/GroundFloor/GF_LR/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateModules/GroundFloor/GF_LR/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateModules/GroundFloor/GF_LR/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `subnet1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateModules/GroundFloor/GF_LR/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateModules/GroundFloor/GF_LR/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = GF_doorWalls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.4 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = GF_winGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_winFrame

#### `/CreateModules/GroundFloor/GF_LR/merge2` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `polyextrude3`

#### `/CreateModules/GroundFloor/GF_LR/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "GF_doorWalls GF_walls color_255_255_0 groundFloor group1"

#### `/CreateModules/GroundFloor/GF_LR/color1` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `group` = GF_winFrame · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/GroundFloor/GF_LR/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = GF_winGlass · `class` = 3 · `color` = 0.2225620001554489 0.43299999833106995 0.43299999833106995 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/GroundFloor/GF_LR/merge3` — `merge`
- inputs: 0 ← `GF_walls`; 1 ← `color3`

#### `/CreateModules/GroundFloor/GF_LR/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateModules/GroundFloor/GF_LR/polyfill1` — `polyfill`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreateModules/GroundFloor/GF_LR/delete6` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `vtxdel` = Cd

#### `/CreateModules/GroundFloor/GF_LR/color4` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `group` = GF_winFrame · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/GroundFloor/GF_LR/merge1` — `merge`
- inputs: 0 ← `color3`; 1 ← `color2`; 2 ← `color4`

#### `/CreateModules/GroundFloor/GF_LR/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateModules/GroundFloor/GF_LR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateModules/GroundFloor/GF_LR/output0` — `output` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/CreateModules/GroundFloor/GF_LR/subnet1` (21 nodes, context Sop)


#### `/CreateModules/GroundFloor/GF_LR/subnet1/group1` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/subnet1/delete7` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateModules/GroundFloor/GF_LR/subnet1/transform1` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 4 0 · `dir` = 0 1 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/DOOR_WALL_IN` — `null`
- inputs: 0 ← `knife2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife4` — `knife`
- inputs: 0 ← `DOOR_WALL_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)-2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)` 0 0 · `dir` = 1 0 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)+2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/color1` — `color`
- inputs: 0 ← `knife6`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 4 0 · `dir` = 0 1 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.4 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = GF_winGlass · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = GF_winFrame

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife3` — `knife`
- inputs: 0 ← `DOOR_WALL_IN`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)-2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`centroid("../DOOR_WALL_IN", D_X)+2` 0 0 · `dir` = 1 0 0

#### `/CreateModules/GroundFloor/GF_LR/subnet1/merUe2` — `merge`
- inputs: 0 ← `knife3`; 1 ← `color1`; 2 ← `knife7`

#### `/CreateModules/GroundFloor/GF_LR/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `merUe2`
- comment: Referenced from polyextrude4
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude4/group")` · `splittype` = ƒ`ch("../polyextrude4/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude4/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude4/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude4/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude4/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude4/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude4/dist")` · `inset` = ƒ`ch("../polyextrude4/inset")` · `twist` = ƒ`ch("../polyextrude4/twist")` · `divs` = ƒ`ch("../polyextrude4/divs")` · `spinetype` = ƒ`ch("../polyextrude4/spinetype")` · `xformfront` = ƒ`ch("../polyextrude4/xformfront")` · `xformspace` = ƒ`ch("../polyextrude4/xformspace")` · `rst` = ƒ`ch("../polyextrude4/rst")` · `xyz` = ƒ`ch("../polyextrude4/xyz")` · `translate` = ƒ`ch("../polyextrude4/translatex")` ƒ`ch("../polyextrude4/translatey")` ƒ`ch("../polyextrude4/translatez")` · `rotate` = ƒ`ch("../polyextrude4/rotatex")` ƒ`ch("../polyextrude4/rotatey")` ƒ`ch("../polyextrude4/rotatez")` · `scale` = ƒ`ch("../polyextrude4/scalex")` ƒ`ch("../polyextrude4/scaley")` ƒ`ch("../polyextrude4/scalez")` · `shear` = ƒ`ch("../polyextrude4/shear1")` ƒ`ch("../polyextrude4/shear2")` ƒ`ch("../polyextrude4/shear3")` · `pivot` = ƒ`ch("../polyextrude4/pivotx")` ƒ`ch("../polyextrude4/pivoty")` ƒ`ch("../polyextrude4/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude4/pivotrotatex")` ƒ`ch("../polyextrude4/pivotrotatey")` ƒ`ch("../polyextrude4/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude4/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude4/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude4/prexform_translatex")` ƒ`ch("../polyextrude4/prexform_translatey")` ƒ`ch("../polyextrude4/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude4/prexform_rotatex")` ƒ`ch("../polyextrude4/prexform_rotatey")` ƒ`ch("../polyextrude4/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude4/prexform_scalex")` ƒ`ch("../polyextrude4/prexform_scaley")` ƒ`ch("../polyextrude4/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude4/prexform_shear1")` ƒ`ch("../polyextrude4/prexform_shear2")` ƒ`ch("../polyextrude4/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude4/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude4/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude4/frontgrp")` · `outputback` = ƒ`ch("../polyextrude4/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude4/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude4/backgrp")` · `outputside` = ƒ`ch("../polyextrude4/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude4/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude4/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude4/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude4/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude4/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude4/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude4/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude4/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude4/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude4/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude4/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude4/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude4/cuspback")` · `genuvs` = ƒ`ch("../polyextrude4/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude4/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude4/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude4/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude4/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude4/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude4/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude4/interpolation")` · `spacing` = ƒ`ch("../polyextrude4/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude4/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude4/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude4/frontblend")` · `backblend` = ƒ`ch("../polyextrude4/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude4/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude4/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude4/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude4/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude4/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude4/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude4/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude4/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude4/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude4/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude4/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude4/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude4/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude4/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude4/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude4/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude4/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude4/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude4/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude4/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude4/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude4/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude4/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude4/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude4/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude4/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude4/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude4/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude4/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude4/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude4/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude4/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude4/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude4/twistramp2interp")`

#### `/CreateModules/GroundFloor/GF_LR/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateModules/GroundFloor/GF_LR/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateModules/GroundFloor/GF_LR/subnet1/merge2` — `merge`
- inputs: 0 ← `fuse1`; 1 ← `fuse2`

#### `/CreateModules/GroundFloor/GF_LR/subnet1/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateModules/GroundFloor/GF_LR/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/CreateModules/GroundFloor/GF_HR` (1 nodes, context Sop)


#### `/CreateModules/GroundFloor/GF_HR/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../GF_LR

## Code (wrangles, Python, multi-line strings) in full
