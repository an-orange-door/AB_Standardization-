# IndustrialBuildings 2.1 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.IndustrialBuildings.2.1.hda`
- extracted: `C:/abtmp/mx/IndustrialBuildings_2.1/AB_8_8Sop_1IndustrialBuildings_8_82.1`
- operator: `AB::IndustrialBuildings::2.1` label "AB Industrial Buildings "
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 449
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MainRes` "Resolution" ordinal · default `3` · menu: 0 `0` Low Res, 1 `1` Med Res, 2 `2` High Res
- `uv_layout` "UV Layout" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `sepparm5` "Separator" separator · default ``
- `BuildingOptions` "Building Options" label · default `Building Options`
- `BuildingStyle` "Building Style" ordinal · default `0` · menu: 0 `0` Clearstory, 1 `1` Peaked, 2 `2` Loft, 3 `3` Warehouse
- `building_depth` "Building Depth" float · default `40` · range `1! 100`
- `building_width` "Building Width" float · default `20` · range `1! 100`
- `wall_height` "Wall Height" float · default `4` · range `1! 100`
- `win_base_height` "Window Base Height" float · default `0.75` · range `0 6`
- `win_height` "Window Height" float · default `2` · range `0 6`
- `win_width` "Window Width" float · default `1` · range `0 6`
- `build_depth_modules` "Depth Divsions" integer · default `10` · range `1! 10`
- `sepparm6` "Separator" separator · default ``
- `ClearstoryOptions` "Clearstory Options" label · default `Clearstory Options` · hidewhen `{ BuildingStyle != 0 }`
- `add_inset_win` "Add Window Inset" toggle · default `1` · hidewhen `{ BuildingStyle != 0 }`
- `center_peak_height2` "Center Peak Height" float · default `12` · range `1! 100` · hidewhen `{ BuildingStyle != 0 }`
- `roof_thick` "Roof Thickness" float · default `0.1` · range `0 10` · hidewhen `{ BuildingStyle != 0 }`
- `roof_overhang` "Roof Overhang" float · default `0.5` · range `0 10` · hidewhen `{ BuildingStyle != 0 }`
- `sepparm` "Separator" separator · default `` · hidewhen `{ BuildingStyle != 0 }`
- `lower_win_opt` "Lower Window Options" label · default `` · hidewhen `{ BuildingStyle != 0 }`
- `add_winsill` "Add Window Sill" toggle · default `off` · hidewhen `{ BuildingStyle != 0 }`
- `window_type` "Window Type" ordinal · default `0` · hidewhen `{ BuildingStyle != 0 }` · menu: 0 `0` Single, 1 `1` Double , 2 `2` Double & Top Awning
- `win_wall_open_z` "Window Depth" float · default `0.4` · range `0.01 10` · hidewhen `{ BuildingStyle != 0 }`
- `win_casing_thick` "Window Casing Thickness" float · default `0.05` · range `-1 1` · hidewhen `{ BuildingStyle != 0 }`
- `win_div_y` "Window Panes Div Height" integer · default `3` · range `1! 10` · hidewhen `{ BuildingStyle != 0 }`
- `win_div_x` "Window Panes Div Width" integer · default `3` · range `1! 10` · hidewhen `{ BuildingStyle != 0 }`
- `window_main_thick` "Window Frame Depth" float · default `0.1` · range `-1 1` · hidewhen `{ BuildingStyle != 0 }`
- `sepparm4` "Separator" separator · default `` · hidewhen `{ BuildingStyle != 0 }`
- `Upper_win_opt2` "Upper Window Options" label · default `` · hidewhen `{ BuildingStyle != 0 }`
- `add_winsill2` "Add Window Sill" toggle · default `off` · hidewhen `{ BuildingStyle != 0 }`
- `window_type2` "Window Type" ordinal · default `0` · hidewhen `{ BuildingStyle != 0 }` · menu: 0 `0` Single, 1 `1` Double , 2 `2` Double & Top Awning
- `win_wall_open_z2` "Window Depth" float · default `0.4` · range `0.01 10` · hidewhen `{ BuildingStyle != 0 }`
- `win_casing_thick2` "Window Casing Thickness" float · default `0.05` · range `0.0001! 1` · hidewhen `{ BuildingStyle != 0 }`
- `win_div_y2` "Window Panes Div Height" integer · default `3` · range `1! 10` · hidewhen `{ BuildingStyle != 0 }`
- `win_div_x2` "Window Panes Div Width" integer · default `3` · range `1! 10` · hidewhen `{ BuildingStyle != 0 }`
- `window_main_thick2` "Window Frame Depth" float · default `0.1` · range `-1 1` · hidewhen `{ BuildingStyle != 0 }`
- `sepparm3` "Separator" separator · default `` · hidewhen `{ BuildingStyle != 0 }`
- `labelparm` "Color Options" label · default `` · hidewhen `{ BuildingStyle != 0 }`
- `b_walls_color` "Walls" color size 3 · default `0.1 0.1 0.1` · range `0 1` · hidewhen `{ BuildingStyle != 0 }`
- `blower_roof` "Lower Roof" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ BuildingStyle != 0 }`
- `b_roof_color` "Roof" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ BuildingStyle != 0 }`
- `sepparm7` "Separator" separator · default `` · hidewhen `{ BuildingStyle != 0 }`
- `PeakedOptions` "Peaked Options" label · default `Peaked Options` · hidewhen `{ BuildingStyle != 1 }`
- `center_peak_height` "Center Peak Height" float · default `12` · range `1! 100` · hidewhen `{ BuildingStyle != 1 }`
- `sepparm2` "Separator" separator · default `` · hidewhen `{ BuildingStyle != 1 }`
- `labelparm2` "Color Options" label · default `` · hidewhen `{ BuildingStyle != 1 }`
- `walls_color` "Walls" color size 3 · default `0.1 0.1 0.1` · range `0 1` · hidewhen `{ BuildingStyle != 1 }`
- `roof_color` "Roof Color" color size 3 · default `0.075 0.3 0.075` · range `0 1` · hidewhen `{ BuildingStyle != 1 }`
- `sepparm8` "Separator" separator · default `` · hidewhen `{ BuildingStyle != 2 }`
- `LoftOptions` "Loft Options" label · default `Loft Options` · hidewhen `{ BuildingStyle != 2 }`
- `loft_floor_num` "Floor Number" integer · default `3` · range `0! 20` · hidewhen `{ BuildingStyle != 2 }`
- `irregularity` "Irregularity" float · default `0.75` · range `0 10` · invisible `yes`
- `cluster_lots` "Cluster Lots" float · default `0` · range `0 10` · invisible `yes`
- `number_of_clusters` "Number of Clusters" integer · default `50` · range `1 200` · invisible `yes`
- `vertical_bias` "Vertical Bias" float · default `0` · range `0 10` · invisible `yes`

## Node type census

`delete` 74, `groupcreate` 45, `merge` 34, `subnet` 28, `knife` 27, `output` 26, `null` 22, `xform` 20, `groupdelete` 16, `polyextrude::2.0` 15, `switch` 15, `color` 14, `fuse::2.0` 10, `uvunwrap` 8, `normal` 7, `primitive` 6, `copytopoints::2.0` 6, `uvtransform::2.0` 6, `object_merge` 5, `reverse` 5, `add` 4, `convert` 4, `uvlayout::3.0` 4, `curve` 4, `block_end` 3, `block_begin` 3, `facet` 3, `AB::WindowGenerator::3.1` 3, `attribdelete` 3, `box` 2, `ends` 2, `skin` 2, `attribpromote` 2, `polyfill` 2, `partition` 2, `uvquickshade` 2, `attribwrangle` 2, `copyxform` 1, `hole` 1, `grouprange` 1, `mirror` 1, `join` 1, `material` 1, `bound` 1, `scatter::2.0` 1, `ray` 1, `tube` 1, `attribrandomize` 1, `boolean::2.0` 1

## Nested HDA types used

- `AB::WindowGenerator::3.1` ×3

## Networks

### Network `/ (asset root)` (26 nodes, context Sop)

- network boxes: `PROFILE_CURVES`

#### `/CreateLoft` — `subnet`

#### `/CreateClearStory` — `subnet` [display, render]

#### `/CreatePeaked` — `subnet`

#### `/i_beam_curve` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "20,0,-20 30,0,-20 30,0,-19 26,0,-19 26,0,-11 30,0,-11 30,0,-10 20,0,-10 20,0,-11 24,0,-11 24,0,-19 20,0,-19 " · `close` = "on"

#### `/i_beam_curve_out` — `null`
- inputs: 0 ← `i_beam_curve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "30,0,-15 30,0,-10 40,0,-10 40,0,-15 39,0,-15 39,0,-11 31,0,-11 31,0,-15 " · `close` = "on"

#### `/reverse1` — `reverse`
- inputs: 0 ← `curve1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/c_channel_curve_out` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "40,0,-20 40,0,-10 50,0,-10 50,0,-20 " · `close` = "on"

#### `/reverse2` — `reverse`
- inputs: 0 ← `curve2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/square_profile_out` — `null`
- inputs: 0 ← `reverse2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "51,0,-20 50,0,-19 50,0,-11 51,0,-10 59,0,-10 60,0,-11 60,0,-19 59,0,-20 " · `close` = "on"

#### `/reverse3` — `reverse`
- inputs: 0 ← `curve3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/chamfered_square_profile_out1` — `null`
- inputs: 0 ← `reverse3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `i_beam_curve_out`; 1 ← `c_channel_curve_out`; 2 ← `square_profile_out`; 3 ← `chamfered_square_profile_out1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/xform4` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$ZMAX` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/ClearStory_OUT` — `null`
- inputs: 0 ← `CreateClearStory`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PEAK_OUT` — `null`
- inputs: 0 ← `CreatePeaked`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LOFT_OUT` — `null`
- inputs: 0 ← `CreateLoft`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWarehouse` — `subnet`

#### `/WAREHOUSE_OUT` — `null`
- inputs: 0 ← `CreateWarehouse`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch3` — `switch`
- inputs: 0 ← `ClearStory_OUT`; 1 ← `PEAK_OUT`; 2 ← `LOFT_OUT`; 3 ← `WAREHOUSE_OUT`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../BuildingStyle")`

#### `/transform1` — `xform`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/normal1` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/OUT` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CreateLoft` (21 nodes, context Sop)


#### `/CreateLoft/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../building_width")` ƒ`ch("../../wall_height")` ƒ`ch("../../building_depth")` · `t` = 0 0 0 · `divrate` = 4 2 ƒ`ch("../../build_depth_modules")+1`

#### `/CreateLoft/transform3` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateLoft/roof_plane` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateLoft/floor_plane` — `groupcreate`
- inputs: 0 ← `roof_plane`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateLoft/delete1` — `delete`
- inputs: 0 ← `floor_plane`
- parms [defaults: consensus(n=3347)]: `group` = "floor_plane roof_plane" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/delete2` — `delete`
- inputs: 0 ← `floor_plane`
- parms [defaults: consensus(n=3347)]: `group` = "floor_plane roof_plane" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateLoft/WALLS_OUT` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateLoft/copy1` — `copyxform`
- inputs: 0 ← `WALLS_OUT`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../loft_floor_num")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../WALLS_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = floor_num · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/CreateLoft/WALLS_ALL_OUT` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateLoft/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = roof_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0

#### `/CreateLoft/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../WALLS_ALL_OUT", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateLoft/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = floor_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/LF_roof` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateLoft/LF_ground` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateLoft/merge1` — `merge`
- inputs: 0 ← `WALLS_ALL_OUT`; 1 ← `LF_roof`; 2 ← `LF_ground`

#### `/CreateLoft/LR` — `subnet`

#### `/CreateLoft/MR` — `subnet` [display, render]

#### `/CreateLoft/switch1` — `switch`
- inputs: 0 ← `LR`; 1 ← `MR`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MainRes")`

#### `/CreateLoft/output0` — `output` [template]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CreateLoft/build_base_out` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateLoft/LR` (2 nodes, context Sop)


#### `/CreateLoft/LR/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../build_base_out

#### `/CreateLoft/LR/output0` — `output`
- inputs: 0 ← `object_merge1`
- parms: `outputidx` = 0

### Network `/CreateLoft/MR` (42 nodes, context Sop)


#### `/CreateLoft/MR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../build_base_out

#### `/CreateLoft/MR/x1` — `groupcreate`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateLoft/MR/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateLoft/MR/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateLoft/MR/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateLoft/MR/grouprange1` — `grouprange`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateLoft/MR/facet1` — `facet`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateLoft/MR/delete8` — `delete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/primitive3` — `primitive`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=73)]: `s` = 0.6 0.6 0.6 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateLoft/MR/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.475 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateLoft/MR/delete10` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/normal1` — `normal`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateLoft/MR/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateLoft/MR/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateLoft/MR/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`bbox("../WIN_BBOX", D_XSIZE)` · `WindowHeight` = ƒ`bbox("../WIN_BBOX", D_YSIZE)` · `CasingDepth` = ƒ`ch("../../../../../win_wall_open_z")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../../win_casing_thick")` · `WinFrameWidthRect` = 0.1228 · `sepparm3` =  · `AddExtWindowTrim` = "off" · `sepparm2` =  · `RectangularWindowType` = "3" · `sepparm4` =  · `sepparm5` =  · `WindowStyleSplitH` = "1" · `sepparm8` =  · `sepparm9` =  · `sepparm7` = 

#### `/CreateLoft/MR/foreach_begin1` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateLoft/MR/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `WindowGenerator1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateLoft/MR/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateLoft/MR/delete9` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/delete7` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/transform5` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateLoft/MR/WIN_BBOX` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateLoft/MR/merge2` — `merge`
- inputs: 0 ← `primitive3`; 1 ← `facet1`

#### `/CreateLoft/MR/hole1` — `hole`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3)]: `group` = "" · `break` = "off" · `dist` = 0.001 · `angle` = 1 · `snap` = "off" · `removeunusedpoints` = "on"

#### `/CreateLoft/MR/delete11` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/delete2` — `delete`
- inputs: 0 ← `hole1`
- parms [defaults: consensus(n=3347)]: `group` = roof_plane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/delete4` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = floor_plane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/delete3` — `delete`
- inputs: 0 ← `hole1`
- parms [defaults: consensus(n=3347)]: `group` = roof_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateLoft/MR/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = wallsSide

#### `/CreateLoft/MR/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = LF_roof · `dist` = 0 · `inset` = 0.444 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = roofTop · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateLoft/MR/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = LF_roof · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LF_roof · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = LF_roof

#### `/CreateLoft/MR/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = wallsSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/merge3` — `merge`
- inputs: 0 ← `delete11`; 1 ← `delete4`; 2 ← `delete1`

#### `/CreateLoft/MR/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateLoft/MR/IN_walls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateLoft/MR/delete14` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = wallsSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateLoft/MR/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateLoft/MR/IN_roof` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateLoft/MR/merge1` — `merge`
- inputs: 0 ← `IN_walls`; 1 ← `IN_roof`

#### `/CreateLoft/MR/merge4` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `merge1`

#### `/CreateLoft/MR/output0` — `output` [display, render]
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/CreateClearStory` (8 nodes, context Sop)


#### `/CreateClearStory/ClearStoryBase` — `subnet`

#### `/CreateClearStory/ClearStoryBase_OUT` — `null`
- inputs: 0 ← `ClearStoryBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateClearStory/ClearStory_MR` — `subnet`

#### `/CreateClearStory/ClearStoryBase_MR` — `null`
- inputs: 0 ← `ClearStory_MR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateClearStory/ClearStory_HR` — `subnet` [display, render]

#### `/CreateClearStory/ClearStoryBase_HR` — `null`
- inputs: 0 ← `ClearStory_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateClearStory/switch5` — `switch`
- inputs: 0 ← `ClearStoryBase_OUT`; 1 ← `ClearStoryBase_MR`; 2 ← `ClearStoryBase_HR`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MainRes")`

#### `/CreateClearStory/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStoryBase` (51 nodes, context Sop)


#### `/CreateClearStory/ClearStoryBase/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 9 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../../wall_height")` 0 · `pt2` = ƒ`ch("../../../building_width")*.15` ƒ`ch("pt1y")+1` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt2y")+4` 0 · `pt4` = ƒ`ch("../../../building_width")*.5` ƒ`ch("../../../center_peak_height2")` 0 · `usept5` = "off" · `pt5` = 0 0 0 · `usept6` = "off" · `pt6` = 0 0 0 · `usept7` = "off" · `pt7` = 0 0 0 · `usept8` = "off"

#### `/CreateClearStory/ClearStoryBase/color1` — `color`
- inputs: 0 ← `add1`
- parms: `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = 0 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = 2 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = 4 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/add3` — `add`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateClearStory/ClearStoryBase/transform1` — `xform`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateClearStory/ClearStoryBase/mirror4` — `mirror`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateClearStory/ClearStoryBase/convert4` — `convert`
- inputs: 0 ← `mirror4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateClearStory/ClearStoryBase/join1` — `join`
- inputs: 0 ← `convert4`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateClearStory/ClearStoryBase/ends1` — `ends`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateClearStory/ClearStoryBase/transform2` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../building_depth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateClearStory/ClearStoryBase/merge19` — `merge`
- inputs: 0 ← `ends1`; 1 ← `transform2`

#### `/CreateClearStory/ClearStoryBase/skin1` — `skin`
- inputs: 0 ← `merge19`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateClearStory/ClearStoryBase/convert5` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = ƒ`ch("../../../build_depth_modules")-1` · `orderu` = 4

#### `/CreateClearStory/ClearStoryBase/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/CreateClearStory/ClearStoryBase/fuse7` — `fuse::2.0`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateClearStory/ClearStoryBase/polyfill1` — `polyfill`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreateClearStory/ClearStoryBase/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/partition1` — `partition`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu` — `subnet`
- inputs: 0 ← `polyfill1`

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateClearStory/ClearStoryBase/roof_cu` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateClearStory/ClearStoryBase/merge1` — `merge`
- inputs: 0 ← `front_back_walls_cu`; 1 ← `lower_walls_cu`; 2 ← `upper_walls_cu1`; 3 ← `roof_cu`

#### `/CreateClearStory/ClearStoryBase/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateClearStory/ClearStoryBase/delete2` — `delete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall front_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `layout` = "strip" · `spacing` = 0.1

#### `/CreateClearStory/ClearStoryBase/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/CreateClearStory/ClearStoryBase/delete3` — `delete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall front_wall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "lower_roof roof" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateClearStory/ClearStoryBase/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CreateClearStory/ClearStoryBase/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "lower_roof roof" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateClearStory/ClearStoryBase/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/CreateClearStory/ClearStoryBase/merge2` — `merge`
- inputs: 0 ← `uvtransform1`; 1 ← `uvtransform2`; 2 ← `uvtransform3`

#### `/CreateClearStory/ClearStoryBase/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateClearStory/ClearStoryBase/switch2` — `switch`
- inputs: 0 ← `merge2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../uv_layout")`

#### `/CreateClearStory/ClearStoryBase/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/CreateClearStory/ClearStoryBase/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateClearStory/ClearStoryBase/switch1` — `switch`
- inputs: 0 ← `switch2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../lightmaps_on")`

#### `/CreateClearStory/ClearStoryBase/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch1`
- parms: `g0` = 0

#### `/CreateClearStory/ClearStoryBase/switch3` — `switch`
- inputs: 0 ← `switch1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../vis_uv")`

#### `/CreateClearStory/ClearStoryBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch3`
- parms: `primdel` = Cd

#### `/CreateClearStory/ClearStoryBase/color5` — `color`
- inputs: 0 ← `switch3`
- parms: `group` = "back_wall front_wall left_wall right_wall" · `class` = 3 · `color` = ƒ`ch("../../../b_walls_colorr")` ƒ`ch("../../../b_walls_colorg")` ƒ`ch("../../../b_walls_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = lower_roof · `class` = 3 · `color` = ƒ`ch("../../../blower_roofr")` ƒ`ch("../../../blower_roofg")` ƒ`ch("../../../blower_roofb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = " roof" · `class` = 3 · `color` = ƒ`ch("../../../b_roof_colorr")` ƒ`ch("../../../b_roof_colorg")` ƒ`ch("../../../b_roof_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/switch4` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `color7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../use_color")`

#### `/CreateClearStory/ClearStoryBase/material1` — `material`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "back_wall front_wall left_wall" · `shop_materialpath1` = ""

#### `/CreateClearStory/ClearStoryBase/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStoryBase/front_back_walls_cu` (9 nodes, context Sop)


#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/color5` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/back_wall` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/delete1` — `delete`
- inputs: 0 ← `back_wall`
- parms [defaults: consensus(n=3347)]: `group` = back_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/delete3` — `delete`
- inputs: 0 ← `back_wall`
- parms [defaults: consensus(n=3347)]: `group` = back_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/front_wall` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `front_wall`

#### `/CreateClearStory/ClearStoryBase/front_back_walls_cu/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStoryBase/lower_walls_cu` (9 nodes, context Sop)


#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/floor_base` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/delete1` — `delete`
- inputs: 0 ← `floor_base`
- parms [defaults: consensus(n=3347)]: `group` = floor_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/left_wall` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/right_wall` — `groupcreate`
- inputs: 0 ← `left_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/delete4` — `delete`
- inputs: 0 ← `floor_base`
- parms [defaults: consensus(n=3347)]: `group` = " floor_base" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/merge1` — `merge`
- inputs: 0 ← `right_wall`; 1 ← `delete4`

#### `/CreateClearStory/ClearStoryBase/lower_walls_cu/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStoryBase/upper_walls_cu1` (16 nodes, context Sop)


#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/left_wall` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/right_wall` — `groupcreate`
- inputs: 0 ← `left_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/delete1` — `delete`
- inputs: 0 ← `right_wall`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall right_wall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/lower_roof` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/delete5` — `delete`
- inputs: 0 ← `right_wall`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall right_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = left_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/left_wall_upper` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = right_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/right_wall_upper` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/merge2` — `merge`
- inputs: 0 ← `left_wall_upper`; 1 ← `right_wall_upper`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/merge1` — `merge`
- inputs: 0 ← `lower_roof`; 1 ← `merge2`

#### `/CreateClearStory/ClearStoryBase/upper_walls_cu1/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStoryBase/roof_cu` (4 nodes, context Sop)


#### `/CreateClearStory/ClearStoryBase/roof_cu/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStoryBase/roof_cu/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStoryBase/roof_cu/roof` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStoryBase/roof_cu/output0` — `output` [display, render]
- inputs: 0 ← `roof`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_MR` (9 nodes, context Sop)


#### `/CreateClearStory/ClearStory_MR/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ClearStoryBase_OUT

#### `/CreateClearStory/ClearStory_MR/delete6` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall right_wall left_wall_upper right_wall_upper" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall` — `subnet`
- inputs: 0 ← `object_merge2`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall` — `subnet`
- inputs: 0 ← `object_merge2`

#### `/CreateClearStory/ClearStory_MR/RoofMain` — `subnet`
- inputs: 0 ← `delete6`

#### `/CreateClearStory/ClearStory_MR/RoofLower` — `subnet` [display, render]
- inputs: 0 ← `delete6`

#### `/CreateClearStory/ClearStory_MR/front_back_walls` — `subnet`
- inputs: 0 ← `delete6`

#### `/CreateClearStory/ClearStory_MR/merge1` — `merge`
- inputs: 0 ← `lower_window_wall`; 1 ← `upper_window_wall`; 2 ← `RoofMain`; 3 ← `RoofLower`; 4 ← `front_back_walls`

#### `/CreateClearStory/ClearStory_MR/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_MR/lower_window_wall` (39 nodes, context Sop)


#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall right_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall right_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife3` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../win_base_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../win_base_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../win_base_height")+ch("../../../../win_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife8` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/merge1` — `merge`
- inputs: 0 ← `knife3`; 1 ← `knife8`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife12` — `knife`
- inputs: 0 ← `merge1`
- comment: Referenced from knife5
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife5/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife5/originx")` ƒ`ch("../knife5/originy")` ƒ`ch("../knife5/originz")` · `dist` = ƒ`ch("../knife5/dist")` · `dir` = ƒ`ch("../knife5/dirx")` ƒ`ch("../knife5/diry")` ƒ`ch("../knife5/dirz")` · `newg` = ƒ`ch("../knife5/newg")` · `above` = ƒ`chs("../knife5/above")` · `below` = ƒ`chs("../knife5/below")` · `clippts` = ƒ`ch("../knife5/clippts")`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife11` — `knife`
- inputs: 0 ← `knife12`
- comment: Referenced from knife7
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife7/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife7/originx")` ƒ`ch("../knife7/originy")` ƒ`ch("../knife7/originz")` · `dist` = ƒ`ch("../knife7/dist")` · `dir` = ƒ`ch("../knife7/dirx")` ƒ`ch("../knife7/diry")` ƒ`ch("../knife7/dirz")` · `newg` = ƒ`ch("../knife7/newg")` · `above` = ƒ`chs("../knife7/above")` · `below` = ƒ`chs("../knife7/below")` · `clippts` = ƒ`ch("../knife7/clippts")`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/winWall1` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife6` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife4` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../win_base_height")+ch("../../../../win_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife9` — `knife`
- inputs: 0 ← `knife4`
- comment: Referenced from knife5
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife5/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife5/originx")` ƒ`ch("../knife5/originy")` ƒ`ch("../knife5/originz")` · `dist` = ƒ`ch("../knife5/dist")` · `dir` = ƒ`ch("../knife5/dirx")` ƒ`ch("../knife5/diry")` ƒ`ch("../knife5/dirz")` · `newg` = ƒ`ch("../knife5/newg")` · `above` = ƒ`chs("../knife5/above")` · `below` = ƒ`chs("../knife5/below")` · `clippts` = ƒ`ch("../knife5/clippts")`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/knife10` — `knife`
- inputs: 0 ← `knife9`
- comment: Referenced from knife7
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife7/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife7/originx")` ƒ`ch("../knife7/originy")` ƒ`ch("../knife7/originz")` · `dist` = ƒ`ch("../knife7/dist")` · `dir` = ƒ`ch("../knife7/dirx")` ƒ`ch("../knife7/diry")` ƒ`ch("../knife7/dirz")` · `newg` = ƒ`ch("../knife7/newg")` · `above` = ƒ`chs("../knife7/above")` · `below` = ƒ`chs("../knife7/below")` · `clippts` = ƒ`ch("../knife7/clippts")`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/merge2` — `merge`
- inputs: 0 ← `knife6`; 1 ← `knife10`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/merge3` — `merge`
- inputs: 0 ← `knife11`; 1 ← `winWall1`; 2 ← `merge2`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete5` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = winWall1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.241 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = windowPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/switch1` — `switch`
- inputs: 0 ← `delete5`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../add_inset_win")`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete4` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = winWall1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `delete4`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/facet1` — `facet`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete6` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = windowPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/window_plane` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/delete7` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = windowPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/wall` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/merge5` — `merge`
- inputs: 0 ← `window_plane`; 1 ← `wall`

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `merge5`; 1 ← `fuse1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateClearStory/ClearStory_MR/lower_window_wall/output0` — `output` [display, render, template]
- inputs: 0 ← `copytopoints1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_MR/upper_window_wall` (40 nodes, context Sop)


#### `/CreateClearStory/ClearStory_MR/upper_window_wall/reverse1` — `reverse`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete1` — `delete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall_upper right_wall_upper" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall_upper right_wall_upper" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../win_base_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../win_base_height")+ch("../../../../win_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife3` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../win_base_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife4` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../win_base_height")+ch("../../../../win_height")` 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife6` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife7` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`-ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife8` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`-ch("../../../../win_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/merge1` — `merge`
- inputs: 0 ← `knife3`; 1 ← `knife8`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife9` — `knife`
- inputs: 0 ← `knife4`
- comment: Referenced from knife5
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife5/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife5/originx")` ƒ`ch("../knife5/originy")` ƒ`ch("../knife5/originz")` · `dist` = ƒ`ch("../knife5/dist")` · `dir` = ƒ`ch("../knife5/dirx")` ƒ`ch("../knife5/diry")` ƒ`ch("../knife5/dirz")` · `newg` = ƒ`ch("../knife5/newg")` · `above` = ƒ`chs("../knife5/above")` · `below` = ƒ`chs("../knife5/below")` · `clippts` = ƒ`ch("../knife5/clippts")`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife10` — `knife`
- inputs: 0 ← `knife9`
- comment: Referenced from knife7
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife7/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife7/originx")` ƒ`ch("../knife7/originy")` ƒ`ch("../knife7/originz")` · `dist` = ƒ`ch("../knife7/dist")` · `dir` = ƒ`ch("../knife7/dirx")` ƒ`ch("../knife7/diry")` ƒ`ch("../knife7/dirz")` · `newg` = ƒ`ch("../knife7/newg")` · `above` = ƒ`chs("../knife7/above")` · `below` = ƒ`chs("../knife7/below")` · `clippts` = ƒ`ch("../knife7/clippts")`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/merge2` — `merge`
- inputs: 0 ← `knife6`; 1 ← `knife10`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife12` — `knife`
- inputs: 0 ← `merge1`
- comment: Referenced from knife5
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife5/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife5/originx")` ƒ`ch("../knife5/originy")` ƒ`ch("../knife5/originz")` · `dist` = ƒ`ch("../knife5/dist")` · `dir` = ƒ`ch("../knife5/dirx")` ƒ`ch("../knife5/diry")` ƒ`ch("../knife5/dirz")` · `newg` = ƒ`ch("../knife5/newg")` · `above` = ƒ`chs("../knife5/above")` · `below` = ƒ`chs("../knife5/below")` · `clippts` = ƒ`ch("../knife5/clippts")`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/knife11` — `knife`
- inputs: 0 ← `knife12`
- comment: Referenced from knife7
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife7/group")` · `knifeop` = "both" · `origin` = ƒ`ch("../knife7/originx")` ƒ`ch("../knife7/originy")` ƒ`ch("../knife7/originz")` · `dist` = ƒ`ch("../knife7/dist")` · `dir` = ƒ`ch("../knife7/dirx")` ƒ`ch("../knife7/diry")` ƒ`ch("../knife7/dirz")` · `newg` = ƒ`ch("../knife7/newg")` · `above` = ƒ`chs("../knife7/above")` · `below` = ƒ`chs("../knife7/below")` · `clippts` = ƒ`ch("../knife7/clippts")`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/winWall1` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/merge3` — `merge`
- inputs: 0 ← `knife11`; 1 ← `winWall1`; 2 ← `merge2`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete4` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = winWall1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete5` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = winWall1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.241 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = windowPlane · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/switch1` — `switch`
- inputs: 0 ← `delete5`; 1 ← `polyextrude1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `delete4`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/facet1` — `facet`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/transform3` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete6` — `delete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3347)]: `group` = windowPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/window_plane_upper` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/delete7` — `delete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3347)]: `group` = windowPlane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/wall` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/merge5` — `merge`
- inputs: 0 ← `window_plane_upper`; 1 ← `wall`

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/copytopoints1` — `copytopoints::2.0` [display, render]
- inputs: 0 ← `merge5`; 1 ← `fuse1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateClearStory/ClearStory_MR/upper_window_wall/output0` — `output`
- inputs: 0 ← `copytopoints1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_MR/RoofMain` (11 nodes, context Sop)


#### `/CreateClearStory/ClearStory_MR/RoofMain/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/RoofMain/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../roof_thick")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 0.1 0 · `pivotxformsection` = 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofMain/x1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 33

#### `/CreateClearStory/ClearStory_MR/RoofMain/x2` — `groupcreate` [display, render]
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 33

#### `/CreateClearStory/ClearStory_MR/RoofMain/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2149)]: `group` = "x1 x2" · `dist` = ƒ`ch("../../../../roof_overhang")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofMain/z1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateClearStory/ClearStory_MR/RoofMain/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateClearStory/ClearStory_MR/RoofMain/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=2149)]: `group` = "z1 z2" · `dist` = ƒ`ch("../../../../roof_overhang")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofMain/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStory_MR/RoofMain/roof_upper` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/RoofMain/output0` — `output`
- inputs: 0 ← `roof_upper`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_MR/RoofLower` (16 nodes, context Sop)


#### `/CreateClearStory/ClearStory_MR/RoofLower/delete7` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = lower_roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/RoofLower/knife1` — `knife`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/RoofLower/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.1 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofLower/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStory_MR/RoofLower/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = ƒ`ch("../../RoofMain/polyextrude3/dist")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.155 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofLower/knife2` — `knife`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateClearStory/ClearStory_MR/RoofLower/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.1 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofLower/group2` — `groupcreate`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateClearStory/ClearStory_MR/RoofLower/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = ƒ`ch("../../RoofMain/polyextrude3/dist")0000000000000001` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 ƒ`ch("../polyextrude3/translatey")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofLower/merge1` — `merge`
- inputs: 0 ← `polyextrude3`; 1 ← `polyextrude5`

#### `/CreateClearStory/ClearStory_MR/RoofLower/group3` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateClearStory/ClearStory_MR/RoofLower/group4` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateClearStory/ClearStory_MR/RoofLower/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=2149)]: `group` = "group3 group4" · `dist` = ƒ`ch("../../RoofMain/polyextrude3/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_MR/RoofLower/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateClearStory/ClearStory_MR/RoofLower/lower_roof` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_MR/RoofLower/output0` — `output` [display, render]
- inputs: 0 ← `lower_roof`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_MR/front_back_walls` (2 nodes, context Sop)


#### `/CreateClearStory/ClearStory_MR/front_back_walls/delete8` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall front_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_MR/front_back_walls/output0` — `output` [display, render]
- inputs: 0 ← `delete8`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_HR` (11 nodes, context Sop)


#### `/CreateClearStory/ClearStory_HR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ClearStoryBase_MR

#### `/CreateClearStory/ClearStory_HR/null1` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows` — `subnet`
- inputs: 0 ← `null1`

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows` — `subnet`
- inputs: 0 ← `null1`

#### `/CreateClearStory/ClearStory_HR/merge1` — `merge`
- inputs: 0 ← `CreateLowerWindows`; 1 ← `CreateUpperWindows`

#### `/CreateClearStory/ClearStory_HR/delete4` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "window_plane_upper window_plane" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateClearStory/ClearStory_HR/delete6` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = lower_roof · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/walls` — `subnet`
- inputs: 0 ← `delete4`

#### `/CreateClearStory/ClearStory_HR/merge2` — `merge` [display, render]
- inputs: 0 ← `merge1`; 1 ← `UpperRoofDetails`; 2 ← `delete6`; 3 ← `walls`

#### `/CreateClearStory/ClearStory_HR/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_HR/CreateLowerWindows` (12 nodes, context Sop)


#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = window_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/normal1` — `normal`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`bbox("../WIN_BBOX", D_XSIZE)` · `WindowHeight` = ƒ`bbox("../WIN_BBOX", D_YSIZE)` · `CasingDepth` = ƒ`ch("../../../../win_wall_open_z")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../win_casing_thick")` · `sepparm3` =  · `AddExtWindowTrim` = "off" · `sepparm2` =  · `RectangularWindowType` = "1" · `sepparm4` =  · `sepparm5` =  · `WindowStyleSplitH` = "2" · `sepparm8` =  · `sepparm9` =  · `sepparm7` = 

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/foreach_begin1` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `WindowGenerator1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/delete2` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/WIN_BBOX` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateClearStory/ClearStory_HR/CreateLowerWindows/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_HR/CreateUpperWindows` (12 nodes, context Sop)


#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = window_plane_upper · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/normal1` — `normal`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/WindowGenerator1` — `AB::WindowGenerator::3.1`
- nested HDA instance, locked (matches definition)
- parms: `WindowWidth` = ƒ`bbox("../WIN_BBOX", D_XSIZE)` · `WindowHeight` = ƒ`bbox("../WIN_BBOX", D_YSIZE)` · `CasingDepth` = ƒ`ch("../../../../win_wall_open_z")` · `sepparm` =  · `CasingWidth` = ƒ`ch("../../../../win_casing_thick")` · `sepparm3` =  · `AddExtWindowTrim` = "off" · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `sepparm8` =  · `sepparm9` =  · `sepparm7` = 

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/foreach_begin1` — `block_begin`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `WindowGenerator1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/delete2` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/WIN_BBOX` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateClearStory/ClearStory_HR/CreateUpperWindows/output0` — `output`
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/CreateClearStory/ClearStory_HR/UpperRoofDetails` (22 nodes, context Sop)

- dots: __dot1 ← (__dot2) 0 1; __dot2 ← delete5 0 1; __dot3 ← delete5 0 1; __dot4 ← fuse1 0 1; __dot5 ← attribwrangle1 0 1

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = roof_upper · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/y1` — `groupcreate`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 46

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/delete2` — `delete`
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -20 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/reverse1` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.1 · `height` = 1 · `cols` = 12

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/ray2` — `ray`
- inputs: 0 ← `(__dot5)`; 1 ← `(__dot4)`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `ray2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `attribwrangle2`
- parms: `name` = pscale · `min` = 1 0 0 0 · `max` = 4 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 4082 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `tube1`; 1 ← `attribrandomize1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/boolean1` — `boolean::2.0`
- inputs: 0 ← `reverse1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `subtractchoices` = "bminusa" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/vents` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/merge1` — `merge`
- inputs: 0 ← `vents`; 1 ← `(__dot1)`

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/bound1` — `bound`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/scatter1` — `scatter::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=36)]: `npts` = 10 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreateClearStory/ClearStory_HR/UpperRoofDetails/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `scatter1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateClearStory/ClearStory_HR/walls` (6 nodes, context Sop)


#### `/CreateClearStory/ClearStory_HR/walls/delete7` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = back_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/walls/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = front_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/walls/knife1` — `knife` [display, render]
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 3 0 · `dir` = 0 1 0

#### `/CreateClearStory/ClearStory_HR/walls/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateClearStory/ClearStory_HR/walls/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `delete7`; 2 ← `delete2`

#### `/CreateClearStory/ClearStory_HR/walls/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreatePeaked` (7 nodes, context Sop)


#### `/CreatePeaked/create_peaked_base` — `subnet` [display, render]

#### `/CreatePeaked/PEAK_OUT_LR` — `null`
- inputs: 0 ← `create_peaked_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePeaked/subnet1` — `subnet`

#### `/CreatePeaked/PEAK_OUT_MR` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePeaked/PEAK_OUT_HR` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePeaked/switch1` — `switch`
- inputs: 0 ← `PEAK_OUT_LR`; 1 ← `PEAK_OUT_MR`; 2 ← `PEAK_OUT_HR`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreatePeaked/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreatePeaked/create_peaked_base` (30 nodes, context Sop)


#### `/CreatePeaked/create_peaked_base/subnet1` — `subnet`

#### `/CreatePeaked/create_peaked_base/partition1` — `partition`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreatePeaked/create_peaked_base/lower_walls_cu` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreatePeaked/create_peaked_base/roof_cu` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreatePeaked/create_peaked_base/merge1` — `merge`
- inputs: 0 ← `lower_walls_cu`; 1 ← `roof_cu`; 2 ← `front_back_walls_cu`

#### `/CreatePeaked/create_peaked_base/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreatePeaked/create_peaked_base/delete2` — `delete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall front_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `layout` = "strip" · `spacing` = 0.1

#### `/CreatePeaked/create_peaked_base/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/CreatePeaked/create_peaked_base/delete3` — `delete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall front_wall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "lower_roof roof" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreatePeaked/create_peaked_base/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CreatePeaked/create_peaked_base/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = "lower_roof roof" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreatePeaked/create_peaked_base/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/CreatePeaked/create_peaked_base/merge2` — `merge`
- inputs: 0 ← `uvtransform1`; 1 ← `uvtransform2`; 2 ← `uvtransform3`

#### `/CreatePeaked/create_peaked_base/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreatePeaked/create_peaked_base/switch2` — `switch`
- inputs: 0 ← `merge2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../uv_layout")`

#### `/CreatePeaked/create_peaked_base/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/CreatePeaked/create_peaked_base/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreatePeaked/create_peaked_base/switch1` — `switch`
- inputs: 0 ← `switch2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../lightmaps_on")`

#### `/CreatePeaked/create_peaked_base/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switch1`
- parms: `g0` = 0

#### `/CreatePeaked/create_peaked_base/switch3` — `switch`
- inputs: 0 ← `switch1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../vis_uv")`

#### `/CreatePeaked/create_peaked_base/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch3`
- parms: `primdel` = Cd

#### `/CreatePeaked/create_peaked_base/color5` — `color`
- inputs: 0 ← `switch3`
- parms: `group` = "back_wall front_wall left_wall right_wall" · `class` = 3 · `color` = ƒ`ch("../../../walls_colorr")` ƒ`ch("../../../walls_colorg")` ƒ`ch("../../../walls_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePeaked/create_peaked_base/color7` — `color` [display, render]
- inputs: 0 ← `color5`
- parms: `group` = " roof" · `class` = 3 · `color` = ƒ`ch("../../../roof_colorr")` ƒ`ch("../../../roof_colorg")` ƒ`ch("../../../roof_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePeaked/create_peaked_base/switch4` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `color7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../use_color")`

#### `/CreatePeaked/create_peaked_base/output0` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

### Network `/CreatePeaked/create_peaked_base/subnet1` (20 nodes, context Sop)


#### `/CreatePeaked/create_peaked_base/subnet1/add_create_front_elevation_shape` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt0` = ƒ`-ch("pt4x")` 0 0 · `weight0` = 0.1709244664121546 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../../../../wall_height")` 0 · `pt2` = 0 ƒ`ch("../../../../center_peak_height")` 0 · `pt3` = ƒ`-ch("pt1x")` ƒ`ch("pt1y")` 0 · `pt4` = ƒ`ch("../../../../building_width")*0.5` 0 0 · `pt5` = ƒ`ch("pt0x")` ƒ`ch("pt0y")` ƒ`ch("pt0z")`

#### `/CreatePeaked/create_peaked_base/subnet1/color3` — `color`
- inputs: 0 ← `add_create_front_elevation_shape`
- parms: `group` = 0 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePeaked/create_peaked_base/subnet1/color1` — `color`
- inputs: 0 ← `color3`
- parms: `group` = "0 4" · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePeaked/create_peaked_base/subnet1/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = 2 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePeaked/create_peaked_base/subnet1/fuse7` — `fuse::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePeaked/create_peaked_base/subnet1/add1` — `add`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreatePeaked/create_peaked_base/subnet1/ends1` — `ends`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreatePeaked/create_peaked_base/subnet1/convert4` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreatePeaked/create_peaked_base/subnet1/transform1` — `xform`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../../building_depth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePeaked/create_peaked_base/subnet1/merge19` — `merge`
- inputs: 0 ← `convert4`; 1 ← `transform1`

#### `/CreatePeaked/create_peaked_base/subnet1/skin1` — `skin`
- inputs: 0 ← `merge19`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreatePeaked/create_peaked_base/subnet1/convert5` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = ƒ`ch("../../../../build_depth_modules")-1` · `orderu` = 4

#### `/CreatePeaked/create_peaked_base/subnet1/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "min"

#### `/CreatePeaked/create_peaked_base/subnet1/transform3` — `xform`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreatePeaked/create_peaked_base/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePeaked/create_peaked_base/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreatePeaked/create_peaked_base/subnet1/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/subnet1/delete2` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/subnet1/merge1` — `merge` [display, render]
- inputs: 0 ← `delete1`; 1 ← `delete2`

#### `/CreatePeaked/create_peaked_base/subnet1/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreatePeaked/create_peaked_base/lower_walls_cu` (8 nodes, context Sop)


#### `/CreatePeaked/create_peaked_base/lower_walls_cu/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/floor_base` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/delete5` — `delete`
- inputs: 0 ← `floor_base`
- parms [defaults: consensus(n=3347)]: `group` = floor_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/delete4` — `delete`
- inputs: 0 ← `floor_base`
- parms [defaults: consensus(n=3347)]: `group` = " floor_base" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/left_wall` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/right_wall` — `groupcreate`
- inputs: 0 ← `left_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/merge1` — `merge`
- inputs: 0 ← `right_wall`; 1 ← `delete4`

#### `/CreatePeaked/create_peaked_base/lower_walls_cu/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreatePeaked/create_peaked_base/roof_cu` (3 nodes, context Sop)


#### `/CreatePeaked/create_peaked_base/roof_cu/delete2` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/roof_cu/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePeaked/create_peaked_base/roof_cu/roof` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/CreatePeaked/create_peaked_base/front_back_walls_cu` (9 nodes, context Sop)


#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_153_102_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/color5` — `color`
- inputs: 0 ← `groupdelete3`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/back_wall` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/delete1` — `delete`
- inputs: 0 ← `back_wall`
- parms [defaults: consensus(n=3347)]: `group` = back_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/delete4` — `delete`
- inputs: 0 ← `back_wall`
- parms [defaults: consensus(n=3347)]: `group` = back_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/front_wall` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 0 · `angle` = 0

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `front_wall`

#### `/CreatePeaked/create_peaked_base/front_back_walls_cu/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreatePeaked/subnet1` (1 nodes, context Sop)


#### `/CreatePeaked/subnet1/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../PEAK_OUT_LR

### Network `/CreateWarehouse` (2 nodes, context Sop)


#### `/CreateWarehouse/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../../building_width")` ƒ`ch("../../wall_height")` ƒ`ch("../../building_depth")` · `t` = 0 0 0 · `divrate` = 2 2 ƒ`ch("../../build_depth_modules")+1`

#### `/CreateWarehouse/transform3` — `xform` [display, render]
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

## Code (wrangles, Python, multi-line strings) in full
