# RetailBuildings 3.2 — network description

- source: `U:/Git/AssetBashTools/Sops/Buildings/AB.RetailBuildings.3.2.hda`
- extracted: `C:/abtmp/mx/RetailBuildings_3.2/AB_8_8Sop_1RetailBuildings_8_83.2`
- operator: `AB::RetailBuildings::3.2` label "AB Retail Buildings"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- inputlabel 5 Input #5
- inputlabel 6 Input #6
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 482
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `work_mode` "Work Mode" ordinal · default `0` · menu: 0 `0` Processing, 1 `1` Output
- `use_color2` "Use Materials" toggle · default `0` · callback ``
- `uv_layout_on` "UV Layout On" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_uv_` "Vis UV" toggle · default `0` · callback ``
- `use_color` "Use Color" toggle · default `0` · callback ``
- `sepparm2` "Separator" separator · default ``
- `add_building_base` "Add Building Base" toggle · default `0`
- `building_weidth` "Building Width" integer · default `100` · range `1! 200`
- `building_depth` "Building Depth" integer · default `50` · range `1! 200`
- `building_height` "Building Height" integer · default `10` · range `1! 10`
- `front_side_input` "Front Side Inset" integer · default `20` · range `0 40`
- `front_extrusion` "Front Facade Extrusion" integer · default `20` · range `0 40`
- `front_extrusion2` "Front Facade Height" integer · default `4` · range `0 40`
- `front_extrusion3` "Main Entrance Width" integer · default `4` · range `1! 40`
- `core_win_height` "Core Window Height" integer · default `6` · range `1! 10`
- `lower_band_height` "Lower Band Height" float · default `0.5` · range `0! 1`
- `sepparm3` "Separator" separator · default ``
- `EntranceOptions` "Entrance Options" label · default `Entrance Options`
- `decorative_style` "Decorative Style" ordinal · default `0` · menu: 0 `0` Wood Slats, 1 `1` Steel Slats
- `above_door_decor` "Above Door Decorations" ordinal · default `0` · menu: 0 `0` Middle Sign
- `add_overhang` "Add Overhang" toggle · default `1`
- `dorr_wall_offset` "Door Wall Inset" integer · default `0` · range `0! 10`
- `num_of_slats` "Number of Slats" integer · default `12` · range `1! 50`
- `sepparm4` "Separator" separator · default ``
- `DoorOptions` "Door Options" label · default `Door Options`
- `door_style` "Door Style" ordinal · default `0` · menu: 0 `0` Retail, 1 `1` Commercial, 2 `2` Residential
- `door_num` "Door Bay Number" integer · default `3` · range `1! 10`
- `door_height` "Door Height" float · default `3` · range `0.1! 10`
- `handle_side` "Handle Position" ordinal · default `0` · menu: 0 `0` Left, 1 `1` Right
- `door_stile_width` "Stile Width" float · default `0.15` · range `0.001 0.2`
- `door_base_width` "Door Base Width" float · default `0.4` · range `0.001 1`
- `sepparm` "Separator" separator · default `` · hidewhen `{ use_groups != 1 }`
- `use_groups` "Use Grouping" toggle · default `0`
- `labelparm` "Grouping Options" label · default `` · hidewhen `{ use_groups != 1 }`
- `start1` "Start" integer · default `1` · range `0 1!` · hidewhen `{ use_groups != 1 }`
- `end1` "End" integer · default `1` · range `0 1!` · hidewhen `{ use_groups != 1 }`
- `invert1` "Invert Range" toggle · default `off` · hidewhen `{ use_groups != 1 }`
- `selectamount1` "Select" integer · default `1` · range `0! 10` · joinnext · hidewhen `{ use_groups != 1 }`
- `selecttotal1` "of" integer · default `1` · range `1! 10` · hidewhen `{ use_groups != 1 }`
- `selectoffset1` "Offset" integer · default `2` · range `0 10` · hidewhen `{ use_groups != 1 }`
- `sepparm5` "Spacer" separator · default ``
- `ReturnWallOptions` "Return Wall Options" label · default `Return Wall Options`
- `return_wall_options` "Return Wall Options" ordinal · default `0` · menu: 0 `0` Wood Slats, 1 `1` Window
- `up_win_div1` "Window Div One" integer · default `6` · range `1! 10`
- `sepparm6` "Spacer" separator · default ``
- `ColorOptions` "Color Options" label · default `Color Options`
- `color` "Wood Slats" color size 3 · default `0.3 0.2376 0.1752` · range `0 1`
- `color2` "Main Stucco" color size 3 · default `0.18 0.4 0.4` · range `0 1`
- `color3` "Door Handle" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `color4` "Door Metal" color size 3 · default `0.05 0.05 0.05` · range `0 1`
- `color5` "Door Glass" color size 3 · default `0.293 1 1` · range `0 1`
- `color6` "Lower Band" color size 3 · default `0.0711 0.158 0.158` · range `0 1`
- `color7` "Window Glass" color size 3 · default `0.5 1 1` · range `0 1`
- `color8` "Window Frame" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `color9` "Overhang" color size 3 · default `0.75 0.75 0.75` · range `0 1`

## Node type census

`delete` 51, `groupcreate` 43, `color` 38, `merge` 37, `knife` 33, `null` 27, `subnet` 21, `output` 21, `polyextrude::2.0` 21, `switch` 20, `xform` 18, `reverse` 12, `primitive` 12, `groupdelete` 12, `attribdelete` 12, `fuse::2.0` 11, `object_merge` 10, `normal` 10, `grid` 9, `facet` 9, `uvunwrap` 8, `copytopoints::2.0` 7, `block_begin` 7, `block_end` 6, `uvlayout::3.0` 6, `uvtransform::2.0` 5, `bound` 3, `add` 2, `attribpromote` 2, `grouprange` 1, `partition` 1, `box` 1, `sphere` 1, `AB::DoorGenerator::4.0` 1, `connectivity` 1, `attribcreate::2.0` 1, `polyfill` 1

## Nested HDA types used

- `AB::DoorGenerator::4.0` ×1

## Networks

### Network `/ (asset root)` (22 nodes, context Sop)


#### `/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 9 · `remove` = "on" · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 10 · `pt2` = ƒ`ch("../front_side_input")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt2z")+ch("../front_extrusion")` · `pt4` = ƒ`ch("pt3x")` 0 ƒ`ch("pt3z")` · `pt5` = ƒ`ch("../CreateBuildingBase/add2/pt2x")-ch("../add3/pt3x")` 0 ƒ`ch("pt4z")` · `pt6` = ƒ`ch("pt5x")` 0 ƒ`ch("pt2z")` · `pt7` = ƒ`ch("pt6x")+ch("../add3/pt2x")` 0 ƒ`ch("pt6z")` · `pt8` = ƒ`ch("pt7x")` 0 0

#### `/CreateRoof` — `subnet`

#### `/group_walls` — `subnet`

#### `/CreateBackWalls` — `subnet`
- inputs: 0 ← `group_walls`

#### `/CreateFacade` — `subnet`
- inputs: 0 ← `group_walls`

#### `/CreateUpperDetail` — `subnet`

#### `/merge3` — `merge`
- inputs: 0 ← `CreateRoof`; 1 ← `CreateBackWalls`; 2 ← `CreateFacade`; 3 ← `CreateUpperDetail`

#### `/CreateBuildingBase` — `subnet`

#### `/BuildingBaseOut` — `null`
- inputs: 0 ← `CreateBuildingBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CeateBuildingFacadeTop` — `subnet`

#### `/BuildingFacadeTopOut` — `null`
- inputs: 0 ← `CeateBuildingFacadeTop`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BLD_FOOTPRINT` — `null`
- inputs: 0 ← `add3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean_up` — `subnet`

#### `/create_base` — `subnet`

#### `/merge1` — `merge`
- inputs: 0 ← `clean_up`; 1 ← `create_base`

#### `/switch1` — `switch`
- inputs: 0 ← `clean_up`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_building_base")`

#### `/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform1`
- parms: `vtxdel` = Cd

#### `/switchTurnColorOff` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `transform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/normal1` — `normal`
- inputs: 0 ← `switchTurnColorOff`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/BUILDING_OUT` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/CreateRoof` (17 nodes, context Sop)


#### `/CreateRoof/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/CreateRoof/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `vtxdel` = Cd

#### `/CreateRoof/fuse1` — `fuse::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoof/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/CreateRoof/roof_plane` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRoof/delete2` — `delete`
- inputs: 0 ← `roof_plane`
- parms [defaults: consensus(n=3347)]: `group` = roof_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoof/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`-ch("../../CeateBuildingFacadeTop/polyextrude4/dist")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoof/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = roofTop · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoof/color1` — `color`
- inputs: 0 ← `polyextrude6`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoof/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = roofTop · `class` = 3 · `color` = 0.02500000037252903 0.02500000037252903 0.02500000037252903 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoof/delete3` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = roofTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoof/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront patch roof_plane"

#### `/CreateRoof/delete1` — `delete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3347)]: `group` = roofTop · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoof/roof_sides` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoof/merge1` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `roof_sides`

#### `/CreateRoof/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoof/output0` — `output` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/group_walls` (3 nodes, context Sop)


#### `/group_walls/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingBaseOut

#### `/group_walls/bld_front_facade_walls` — `groupcreate` [display, render]
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/group_walls/output0` — `output`
- inputs: 0 ← `bld_front_facade_walls`
- parms: `outputidx` = 0

### Network `/CreateBackWalls` (10 nodes, context Sop)


#### `/CreateBackWalls/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = back_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBackWalls/knife1` — `knife`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../core_win_height")` 0 · `dir` = 0 1 0

#### `/CreateBackWalls/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateBackWalls/lower_band` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBackWalls/color2` — `color`
- inputs: 0 ← `lower_band`
- parms: `class` = 3 · `color` = ƒ`ch("../../color6r")` ƒ`ch("../../color6g")` ƒ`ch("../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBackWalls/knife3` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateBackWalls/walls` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBackWalls/color1` — `color`
- inputs: 0 ← `walls`
- parms: `class` = 3 · `color` = ƒ`ch("../../color2r")` ƒ`ch("../../color2g")` ƒ`ch("../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBackWalls/merge1` — `merge` [display, render]
- inputs: 0 ← `color2`; 1 ← `color1`

#### `/CreateBackWalls/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateFacade` (9 nodes, context Sop)


#### `/CreateFacade/subnet2` — `subnet`
- inputs: 0 ← `(0)`

#### `/CreateFacade/ENTRANCE_SIDES` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/create_entrance` — `subnet`

#### `/CreateFacade/ENTRANCE_LR_OUT` — `null`
- inputs: 0 ← `create_entrance`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/CreateEntrance_HR` — `subnet`

#### `/CreateFacade/EntranceHR_OUT` — `null`
- inputs: 0 ← `CreateEntrance_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/switch1` — `switch` [display, render]
- inputs: 0 ← `ENTRANCE_LR_OUT`; 1 ← `EntranceHR_OUT`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateFacade/merge2` — `merge`
- inputs: 0 ← `ENTRANCE_SIDES`; 1 ← `switch1`

#### `/CreateFacade/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/CreateFacade/subnet2` (16 nodes, context Sop)


#### `/CreateFacade/subnet2/delete3` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = back_walls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = bld_front_facade_walls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/knife1` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../../../building_weidth")/2+ch("../../../front_extrusion3")` 0 0 · `dir` = 1 0 0

#### `/CreateFacade/subnet2/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../../../building_weidth")/2-ch("../../../front_extrusion3")` 0 0 · `dir` = 1 0 0

#### `/CreateFacade/subnet2/knife3` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`ch("../../../building_weidth")/2+ch("../../../front_extrusion3")` 0 0 · `dir` = 1 0 0

#### `/CreateFacade/subnet2/knife4` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`ch("../../../building_weidth")/2-ch("../../../front_extrusion3")` 0 0 · `dir` = 1 0 0

#### `/CreateFacade/subnet2/door_wall_left` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/door_wall` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/door_wall_right` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/merge1` — `merge`
- inputs: 0 ← `door_wall_left`; 1 ← `door_wall`; 2 ← `door_wall_right`

#### `/CreateFacade/subnet2/create_side_walls` — `subnet`
- inputs: 0 ← `delete3`

#### `/CreateFacade/subnet2/subnet1` — `subnet`
- inputs: 0 ← `merge1`

#### `/CreateFacade/subnet2/subnet2` — `subnet`
- inputs: 0 ← `delete5`

#### `/CreateFacade/subnet2/merge3` — `merge`
- inputs: 0 ← `create_side_walls`; 1 ← `subnet1`; 2 ← `subnet2`

#### `/CreateFacade/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `merge3`
- parms: `outputidx` = 0

### Network `/CreateFacade/subnet2/create_side_walls` (35 nodes, context Sop)


#### `/CreateFacade/subnet2/create_side_walls/delete8` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = bld_front_facade_walls · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/create_side_walls/knife_EST_CORE_WIN_HpEIGHT3` — `knife`
- inputs: 0 ← `delete8`
- comment: Referenced from knife_EST_CORE_WIN_HpEIGHT1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originy")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originz")` · `dist` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dist")` · `dir` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/diry")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirz")` · `newg` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/newg")` · `above` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/above")` · `below` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/below")` · `clippts` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/clippts")`

#### `/CreateFacade/subnet2/create_side_walls/knife_EST_CORE_WIN_HpEIGHT4` — `knife`
- inputs: 0 ← `delete8`
- comment: Referenced from knife_EST_CORE_WIN_HpEIGHT1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/group")` · `knifeop` = "below" · `origin` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originy")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originz")` · `dist` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dist")` · `dir` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/diry")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirz")` · `newg` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/newg")` · `above` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/above")` · `below` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/below")` · `clippts` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/clippts")`

#### `/CreateFacade/subnet2/create_side_walls/knife2` — `knife`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/subnet2/create_side_walls/lower_band` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/create_side_walls/color3` — `color`
- inputs: 0 ← `lower_band`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color6r")` ƒ`ch("../../../../color6g")` ƒ`ch("../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/create_side_walls/knife3` — `knife`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/subnet2/create_side_walls/merge5` — `merge`
- inputs: 0 ← `knife3`; 1 ← `knife_EST_CORE_WIN_HpEIGHT3`

#### `/CreateFacade/subnet2/create_side_walls/walls` — `groupcreate`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/create_side_walls/color1` — `color`
- inputs: 0 ← `walls`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/create_side_walls/merge4` — `merge`
- inputs: 0 ← `color3`; 1 ← `color1`

#### `/CreateFacade/subnet2/create_side_walls/grid_slats` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`point("../foreach_begin3", 0, "sizeZ", 0)` ƒ`point("../foreach_begin3", 0, "sizeY", 0)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../../num_of_slats")+1` · `cols` = 2

#### `/CreateFacade/subnet2/create_side_walls/reverse2` — `reverse`
- inputs: 0 ← `grid_slats`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/subnet2/create_side_walls/fuse3` — `fuse::2.0`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateFacade/subnet2/create_side_walls/normal2` — `normal`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/subnet2/create_side_walls/connectivity1` — `connectivity`
- inputs: 0 ← `normal2`

#### `/CreateFacade/subnet2/create_side_walls/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateFacade/subnet2/create_side_walls/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/subnet2/create_side_walls/primitive2` — `primitive`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/subnet2/create_side_walls/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/subnet2/create_side_walls/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `grouptype` = "points" · `numattr` = 2 · `name1` = sizeZ · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_ZSIZE)` 0 0 0 · `string1` = "" · `name2` = sizeY · `value2v` = ƒ`bbox("../IN", D_YSIZE)` 0 0 0

#### `/CreateFacade/subnet2/create_side_walls/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateFacade/subnet2/create_side_walls/foreach_begin3` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateFacade/subnet2/create_side_walls/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `reverse2`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/subnet2/create_side_walls/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateFacade/subnet2/create_side_walls/facet1` — `facet`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/subnet2/create_side_walls/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 0.9 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/subnet2/create_side_walls/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.077 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/subnet2/create_side_walls/color4` — `color`
- inputs: 0 ← `polyextrude2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/create_side_walls/wood_slats` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/create_side_walls/switch1` — `switch`
- inputs: 0 ← `wood_slats`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateFacade/subnet2/create_side_walls/merge1` — `merge`
- inputs: 0 ← `switch1`; 1 ← `merge4`

#### `/CreateFacade/subnet2/create_side_walls/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = front_walls

#### `/CreateFacade/subnet2/create_side_walls/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateFacade/subnet2/create_side_walls/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

### Network `/CreateFacade/subnet2/subnet1` (35 nodes, context Sop)


#### `/CreateFacade/subnet2/subnet1/ENT_WALL_OUT` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/subnet2/subnet1/delete1` — `delete`
- inputs: 0 ← `ENT_WALL_OUT`
- parms [defaults: consensus(n=3347)]: `group` = door_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../core_win_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT5` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../core_win_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/subnet2/subnet1/merge5` — `merge`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT1`; 1 ← `knife_EST_CORE_WIN_HpEIGHT5`

#### `/CreateFacade/subnet2/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/subnet2/subnet1/knife_EST_CORE_WIN_BASE1` — `knife`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/subnet2/subnet1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../WALL_PIECE_IN", D_XSIZE)` ƒ`bbox("../WALL_PIECE_IN", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../../num_of_slats")+1` · `cols` = 2

#### `/CreateFacade/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `grid1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/subnet2/subnet1/facet1` — `facet`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/subnet2/subnet1/primitive2` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 0.9 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFacade/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude1/dist")+.02` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFacade/subnet2/subnet1/color1` — `color`
- inputs: 0 ← `transform2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet1/wood_slats` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet1/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/subnet2/subnet1/switch1` — `switch`
- inputs: 0 ← `wood_slats`; 1 ← `null1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../decorative_style")`

#### `/CreateFacade/subnet2/subnet1/normal1` — `normal`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/subnet2/subnet1/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/subnet2/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `primdel` = Cd

#### `/CreateFacade/subnet2/subnet1/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateFacade/subnet2/subnet1/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/subnet2/subnet1/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateFacade/subnet2/subnet1/lower_band` — `groupcreate`
- inputs: 0 ← `knife_EST_CORE_WIN_BASE1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet1/color3` — `color`
- inputs: 0 ← `lower_band`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color6r")` ƒ`ch("../../../../color6g")` ƒ`ch("../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet1/knife_EST_CORE_WIN_BASE2` — `knife`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/subnet2/subnet1/color2` — `color`
- inputs: 0 ← `knife_EST_CORE_WIN_BASE2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet1/walls` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet1/merge2` — `merge`
- inputs: 0 ← `color3`; 1 ← `walls`

#### `/CreateFacade/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `merge2`

#### `/CreateFacade/subnet2/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CreateFacade/subnet2/subnet1/delete2` — `delete`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/subnet2/subnet1/WALL_PIECE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFacade/subnet2/subnet2` (48 nodes, context Sop)


#### `/CreateFacade/subnet2/subnet2/delete7` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/subnet2/knife_EST_CORE_WIN_HpEIGHT5` — `knife`
- inputs: 0 ← `delete7`
- comment: Referenced from knife_EST_CORE_WIN_HpEIGHT1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/group")` · `knifeop` = "below" · `origin` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originy")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originz")` · `dist` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dist")` · `dir` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/diry")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirz")` · `newg` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/newg")` · `above` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/above")` · `below` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/below")` · `clippts` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/clippts")`

#### `/CreateFacade/subnet2/subnet2/knife_EST_CORE_WIN_BASE2` — `knife`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT5`
- comment: Referenced from knife_EST_CORE_WIN_BASE1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_BASE1/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/originx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/originy")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/originz")` · `dist` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/dist")` · `dir` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/dirx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/diry")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/dirz")` · `newg` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/newg")` · `above` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_BASE1/above")` · `below` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_BASE1/below")` · `clippts` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/clippts")`

#### `/CreateFacade/subnet2/subnet2/knife_EST_CORE_WIN_HpEIGHT2` — `knife`
- inputs: 0 ← `delete7`
- comment: Referenced from knife_EST_CORE_WIN_HpEIGHT1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originy")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/originz")` · `dist` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dist")` · `dir` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/diry")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirz")` · `newg` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/newg")` · `above` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/above")` · `below` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/below")` · `clippts` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_HpEIGHT1/clippts")`

#### `/CreateFacade/subnet2/subnet2/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../WALL_PIECE_IN1", D_XSIZE)` ƒ`bbox("../WALL_PIECE_IN1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../../num_of_slats")+1` · `cols` = 2

#### `/CreateFacade/subnet2/subnet2/reverse2` — `reverse`
- inputs: 0 ← `grid2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/subnet2/subnet2/facet1` — `facet`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/subnet2/subnet2/primitive3` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 0.9 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/subnet2/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `primitive3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFacade/subnet2/subnet2/transform5` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude2/dist")+.02` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFacade/subnet2/subnet2/color4` — `color`
- inputs: 0 ← `transform5`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet2/wood_slats` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet2/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../WALL_PIECE_IN1", D_XSIZE)` ƒ`bbox("../WALL_PIECE_IN1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 5 · `cols` = 5

#### `/CreateFacade/subnet2/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/subnet2/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude4/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/subnet2/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = win_glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/subnet2/subnet2/reverse3` — `reverse`
- inputs: 0 ← `polyextrude5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/subnet2/subnet2/delete8` — `delete`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=3347)]: `group` = win_glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/subnet2/color6` — `color`
- inputs: 0 ← `delete8`
- parms: `color` = ƒ`ch("../../../../color7r")` ƒ`ch("../../../../color7g")` ƒ`ch("../../../../color7b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet2/delete4` — `delete`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=3347)]: `group` = win_glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/subnet2/color7` — `color`
- inputs: 0 ← `delete4`
- parms: `color` = ƒ`ch("../../../../color8r")` ƒ`ch("../../../../color8g")` ƒ`ch("../../../../color8b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet2/window_frame` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet2/merge3` — `merge`
- inputs: 0 ← `color6`; 1 ← `window_frame`

#### `/CreateFacade/subnet2/subnet2/switch2` — `switch`
- inputs: 0 ← `wood_slats`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../return_wall_options")`

#### `/CreateFacade/subnet2/subnet2/switch5` — `switch`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT5`; 1 ← `knife_EST_CORE_WIN_BASE2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../return_wall_options")`

#### `/CreateFacade/subnet2/subnet2/normal2` — `normal`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/subnet2/subnet2/primitive2` — `primitive`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/subnet2/subnet2/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/subnet2/subnet2/attribdelete2` — `attribdelete`
- inputs: 0 ← `fuse2`
- parms: `primdel` = Cd

#### `/CreateFacade/subnet2/subnet2/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateFacade/subnet2/subnet2/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `switch2`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/subnet2/subnet2/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateFacade/subnet2/subnet2/knife_EST_CORE_WIN_BASE3` — `knife`
- inputs: 0 ← `delete7`
- comment: Referenced from knife_EST_CORE_WIN_BASE1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_BASE1/group")` · `knifeop` = "below" · `origin` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/originx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/originy")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/originz")` · `dist` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/dist")` · `dir` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/dirx")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/diry")` ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/dirz")` · `newg` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/newg")` · `above` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_BASE1/above")` · `below` = ƒ`chs("../../subnet1/knife_EST_CORE_WIN_BASE1/below")` · `clippts` = ƒ`ch("../../subnet1/knife_EST_CORE_WIN_BASE1/clippts")`

#### `/CreateFacade/subnet2/subnet2/groupdelete1` — `groupdelete`
- inputs: 0 ← `knife_EST_CORE_WIN_BASE3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/subnet2/subnet2/lower_band` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet2/color1` — `color`
- inputs: 0 ← `lower_band`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color6r")` ƒ`ch("../../../../color6g")` ƒ`ch("../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet2/merge1` — `merge`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT5`; 1 ← `knife_EST_CORE_WIN_HpEIGHT2`

#### `/CreateFacade/subnet2/subnet2/switch4` — `switch`
- inputs: 0 ← `merge1`; 1 ← `knife_EST_CORE_WIN_HpEIGHT2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../return_wall_options")`

#### `/CreateFacade/subnet2/subnet2/groupdelete2` — `groupdelete`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/subnet2/subnet2/walls` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/subnet2/subnet2/color3` — `color`
- inputs: 0 ← `walls`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/subnet2/subnet2/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color3`

#### `/CreateFacade/subnet2/subnet2/merge5` — `merge`
- inputs: 0 ← `foreach_end3`; 1 ← `merge2`

#### `/CreateFacade/subnet2/subnet2/groupdelete3` — `groupdelete`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront extrudeFront1"

#### `/CreateFacade/subnet2/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete3`
- parms: `outputidx` = 0

#### `/CreateFacade/subnet2/subnet2/delete3` — `delete`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/subnet2/subnet2/transform4` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/subnet2/subnet2/WALL_PIECE_IN1` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFacade/create_entrance` (35 nodes, context Sop)


#### `/CreateFacade/create_entrance/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../subnet2/subnet1/ENT_WALL_OUT

#### `/CreateFacade/create_entrance/delete4` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = door_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/create_entrance/knife_EST_CORE_WIN_HpEIGHT4` — `knife`
- inputs: 0 ← `delete4`
- comment: Referenced from knife_EST_CORE_WIN_HpEIGHT1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/group")` · `knifeop` = "below" · `origin` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/originx")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/originy")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/originz")` · `dist` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/dist")` · `dir` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirx")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/diry")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirz")` · `newg` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/newg")` · `above` = ƒ`chs("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/above")` · `below` = ƒ`chs("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/below")` · `clippts` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/clippts")`

#### `/CreateFacade/create_entrance/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../DOOR_WALL_IN", D_XSIZE)` ƒ`bbox("../DOOR_WALL_IN", D_YSIZE)` · `t` = ƒ`centroid("../DOOR_WALL_IN", D_X)` ƒ`centroid("../DOOR_WALL_IN", D_Y)` ƒ`centroid("../DOOR_WALL_IN", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = ƒ`ch("../../../door_num")+1`

#### `/CreateFacade/create_entrance/grouprange1` — `grouprange`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=378)]: `groupname1` = door_group · `grouptype1` = "prims" · `start1` = ƒ`ch("../../../start1")` · `end1` = ƒ`ch("../../../end1")` · `invert1` = ƒ`ch("../../../invert1")` · `selectamount1` = ƒ`ch("../../../selectamount1")` · `selecttotal1` = ƒ`ch("../../../selecttotal1")` · `selectoffset1` = ƒ`ch("../../../selectoffset1")`

#### `/CreateFacade/create_entrance/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = door_group · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/create_entrance/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/create_entrance/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = door_group · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/create_entrance/knife1` — `knife`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../door_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/create_entrance/color2` — `color`
- inputs: 0 ← `knife1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/create_entrance/merge3` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/CreateFacade/create_entrance/knife3` — `knife`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../door_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/create_entrance/color3` — `color`
- inputs: 0 ← `knife3`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/create_entrance/merge4` — `merge`
- inputs: 0 ← `merge3`; 1 ← `color3`

#### `/CreateFacade/create_entrance/transform1` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../../dorr_wall_offset")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/create_entrance/merge5` — `merge`
- inputs: 0 ← `merge4`; 1 ← `transform1`

#### `/CreateFacade/create_entrance/bound1` — `bound`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateFacade/create_entrance/group1` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateFacade/create_entrance/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateFacade/create_entrance/group3` — `groupcreate`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateFacade/create_entrance/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/create_entrance/color5` — `color`
- inputs: 0 ← `delete6`
- parms: `class` = 3 · `color` = 0.5 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/create_entrance/merge6` — `merge`
- inputs: 0 ← `color5`; 1 ← `transform1`

#### `/CreateFacade/create_entrance/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../DOOR_WIN_WALL_IN1", D_XSIZE)` ƒ`bbox("../DOOR_WIN_WALL_IN1", D_YSIZE)` · `t` = ƒ`centroid("../DOOR_WIN_WALL_IN1", D_X)` ƒ`centroid("../DOOR_WIN_WALL_IN1", D_Y)` ƒ`centroid("../DOOR_WIN_WALL_IN1", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 4

#### `/CreateFacade/create_entrance/color4` — `color`
- inputs: 0 ← `grid3`
- parms: `class` = 3 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/create_entrance/merge2` — `merge`
- inputs: 0 ← `merge6`; 1 ← `color4`

#### `/CreateFacade/create_entrance/reverse1` — `reverse`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/create_entrance/DOOR_WALL_IN1` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/create_entrance/output0` — `output` [display, render]
- inputs: 0 ← `DOOR_WALL_IN1`
- parms: `outputidx` = 0

#### `/CreateFacade/create_entrance/knife_EST_CORE_WIN_HpEIGHT5` — `knife` [template]
- inputs: 0 ← `delete4`
- comment: Referenced from knife_EST_CORE_WIN_HpEIGHT1
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/originx")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/originy")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/originz")` · `dist` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/dist")` · `dir` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirx")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/diry")` ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/dirz")` · `newg` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/newg")` · `above` = ƒ`chs("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/above")` · `below` = ƒ`chs("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/below")` · `clippts` = ƒ`ch("../../subnet2/subnet1/knife_EST_CORE_WIN_HpEIGHT1/clippts")`

#### `/CreateFacade/create_entrance/DOOR_WALL_IN` — `null`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/create_entrance/knife2` — `knife`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../door_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/create_entrance/DOOR_WIN_WALL_IN` — `null`
- inputs: 0 ← `knife2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/create_entrance/merge1` — `merge`

#### `/CreateFacade/create_entrance/DOOR_WIN_WALL_IN1` — `null`
- inputs: 0 ← `knife_EST_CORE_WIN_HpEIGHT5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFacade/CreateEntrance_HR` (11 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../ENTRANCE_LR_OUT

#### `/CreateFacade/CreateEntrance_HR/attribpromote1` — `attribpromote`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "vertex" · `outclass` = "primitive" · `method` = "mean"

#### `/CreateFacade/CreateEntrance_HR/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateFacade/CreateEntrance_HR/door_spacers` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateFacade/CreateEntrance_HR/delete1` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/doors` — `subnet` [display, render]
- inputs: 0 ← `delete1`

#### `/CreateFacade/CreateEntrance_HR/windows_above_door` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door` — `subnet`
- inputs: 0 ← `partition1`

#### `/CreateFacade/CreateEntrance_HR/merge4` — `merge`
- inputs: 0 ← `door_spacers`; 1 ← `doors`; 2 ← `windows_above_door`; 3 ← `entrance_sides`; 4 ← `entrance_above_door`

#### `/CreateFacade/CreateEntrance_HR/output0` — `output`
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/CreateFacade/CreateEntrance_HR/door_spacers` (34 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/door_spacers/delete4` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../WALL_PIECE_IN", D_XSIZE)` ƒ`bbox("../WALL_PIECE_IN", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../../num_of_slats")+1` · `cols` = 2

#### `/CreateFacade/CreateEntrance_HR/door_spacers/reverse1` — `reverse`
- inputs: 0 ← `grid1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/CreateEntrance_HR/door_spacers/facet2` — `facet`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/primitive2` — `primitive`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=73)]: `s` = 1 0.9 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude1/dist")+.02` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFacade/CreateEntrance_HR/door_spacers/color1` — `color`
- inputs: 0 ← `transform2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/wood_slats` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/door_spacers/WALL_PIECE_IN1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/switch1` — `switch`
- inputs: 0 ← `wood_slats`; 1 ← `WALL_PIECE_IN1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../decorative_style")`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/facet1` — `facet`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/door_spacers/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateFacade/CreateEntrance_HR/door_spacers/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/CreateEntrance_HR/door_spacers/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateFacade/CreateEntrance_HR/door_spacers/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../delete4

#### `/CreateFacade/CreateEntrance_HR/door_spacers/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/door_spacers/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/CreateEntrance_HR/door_spacers/knife1` — `knife`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/CreateEntrance_HR/door_spacers/lower_band` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/door_spacers/color3` — `color`
- inputs: 0 ← `lower_band`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color6r")` ƒ`ch("../../../../color6g")` ƒ`ch("../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/knife2` — `knife`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/CreateEntrance_HR/door_spacers/color2` — `color`
- inputs: 0 ← `knife2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/door_spacers/walls` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/door_spacers/merge2` — `merge`
- inputs: 0 ← `color3`; 1 ← `walls`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/merge1` — `merge` [display, render]
- inputs: 0 ← `foreach_end2`; 1 ← `merge2`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CreateFacade/CreateEntrance_HR/door_spacers/delete1` — `delete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/CreateEntrance_HR/door_spacers/WALL_PIECE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFacade/CreateEntrance_HR/doors` (23 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/doors/delete9` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/doors/DoorGenerator1` — `AB::DoorGenerator::4.0`
- nested HDA instance, locked (matches definition)
- parms: `MasterDoorStyle` = "1" · `handle_side` = "1" · `door_bank_sytle` = "1" · `RS_DoorWidth` = ƒ`bbox("../DOOR_PLANE",D_XSIZE)*.5` · `sepparm2` =  · `CM_DoorWidth` = ƒ`bbox("../DOOR_PLANE",D_XSIZE)*.5` · `CM_DoorHeight` = ƒ`bbox("../DOOR_PLANE",D_YSIZE)` · `sepparm3` =  · `sepparm4` =  · `sepparm5` =  · `sepparm` = 

#### `/CreateFacade/CreateEntrance_HR/doors/transform2` — `xform`
- inputs: 0 ← `DoorGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/CreateEntrance_HR/doors/color1` — `color`
- inputs: 0 ← `transform2`
- parms: `group` = door_handle · `class` = 3 · `color` = ƒ`ch("../../../../color3r")` ƒ`ch("../../../../color3g")` ƒ`ch("../../../../color3b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/doors/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = door_glass · `class` = 3 · `color` = ƒ`ch("../../../../color5r")` ƒ`ch("../../../../color5g")` ƒ`ch("../../../../color5b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/doors/color2` — `color`
- inputs: 0 ← `color3`
- parms: `group` = " door_style_bottom door_style_left door_style_right door_style_top" · `class` = 3 · `color` = ƒ`ch("../../../../color4r")` ƒ`ch("../../../../color4g")` ƒ`ch("../../../../color4b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/doors/facet1` — `facet`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/CreateEntrance_HR/doors/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/CreateEntrance_HR/doors/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/CreateEntrance_HR/doors/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/CreateEntrance_HR/doors/copytopoints1` — `copytopoints::2.0` [display, render]
- inputs: 0 ← `color2`; 1 ← `fuse1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/CreateEntrance_HR/doors/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/doors/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateFacade/CreateEntrance_HR/doors/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/doors/attribpromote1` — `attribpromote`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateFacade/CreateEntrance_HR/doors/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFacade/CreateEntrance_HR/doors/walls` — `groupcreate`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/doors/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `walls`

#### `/CreateFacade/CreateEntrance_HR/doors/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/doors/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/CreateFacade/CreateEntrance_HR/doors/delete1` — `delete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/doors/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/CreateEntrance_HR/doors/DOOR_PLANE` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFacade/CreateEntrance_HR/windows_above_door` (16 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/windows_above_door/delete10` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_255 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete10`
- parms: `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../polyextrude1/inset")0000000000000001` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = -0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/delete2` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/win_glass` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/color1` — `color`
- inputs: 0 ← `win_glass`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color7r")` ƒ`ch("../../../../color7g")` ƒ`ch("../../../../color7b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/delete1` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/win_frame` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/color2` — `color`
- inputs: 0 ← `win_frame`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color8r")` ƒ`ch("../../../../color8g")` ƒ`ch("../../../../color8b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateFacade/CreateEntrance_HR/windows_above_door/output0` — `output` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/CreateFacade/CreateEntrance_HR/entrance_sides` (36 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/entrance_sides/delete11` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_128_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../WALL_PIECE_IN", D_ZSIZE)` ƒ`bbox("../WALL_PIECE_IN", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../../num_of_slats")+1` · `cols` = 2

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/reverse1` — `reverse`
- inputs: 0 ← `grid1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/facet2` — `facet`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/primitive2` — `primitive`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=73)]: `s` = 1 0.9 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../polyextrude1/dist")+.02` 0 0.07 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/color1` — `color`
- inputs: 0 ← `transform2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../colorr")` ƒ`ch("../../../../colorg")` ƒ`ch("../../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/wood_slats` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/WALL_PIECE_IN1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/switch1` — `switch`
- inputs: 0 ← `wood_slats`; 1 ← `WALL_PIECE_IN1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../decorative_style")`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/facet1` — `facet`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/x1` — `groupcreate`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/delete2` — `delete`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=3347)]: `group` = "x1 x2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/normal1` — `normal`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/primitive1` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete11`
- parms: `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/knife1` — `knife`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/lower_band` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/color3` — `color`
- inputs: 0 ← `lower_band`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color6r")` ƒ`ch("../../../../color6g")` ƒ`ch("../../../../color6b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/knife2` — `knife`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../../../../lower_band_height")` 0 · `dir` = 0 1 0

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/color2` — `color`
- inputs: 0 ← `knife2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/walls` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/merge2` — `merge`
- inputs: 0 ← `color3`; 1 ← `walls`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/merge1` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `merge2`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/output1` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/delete1` — `delete`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=3347)]: `group` = x1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/CreateEntrance_HR/entrance_sides/WALL_PIECE_IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFacade/CreateEntrance_HR/entrance_above_door` (26 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete12` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_128 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1` — `subnet`
- inputs: 0 ← `delete12`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/merge5` — `merge`
- inputs: 0 ← `delete12`; 1 ← `subnet1`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge5`
- parms: `ptdel` = N · `primdel` = Cd

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/walls` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/color1` — `color`
- inputs: 0 ← `walls`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color2r")` ƒ`ch("../../../../color2g")` ƒ`ch("../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/bound1` — `bound`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.9 0.2 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/color2` — `color`
- inputs: 0 ← `polyextrude1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../color9r")` ƒ`ch("../../../../color9g")` ƒ`ch("../../../../color9b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/overhang` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/merge1` — `merge`
- inputs: 0 ← `color1`; 1 ← `overhang`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/switch3` — `switch`
- inputs: 0 ← `color1`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../add_overhang")`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/output0` — `output` [display, render]
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/switch1` — `switch`
- inputs: 0 ← `box1`; 1 ← `sphere1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete2` — `delete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=3347)]: `group` = above_door_pts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/copytopoints1` — `copytopoints::2.0`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete3` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = aboveDoorCtrPTS · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete4` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete5` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = aboveDoorLeftRightPTS · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete6` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = aboveDoorCtrPTS · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/switch2` — `switch`
- inputs: 0 ← `delete3`; 1 ← `delete2`; 2 ← `delete5`; 3 ← `delete6`
- parms [defaults: consensus(n=1222)]: `input` = 4

### Network `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1` (12 nodes, context Sop)


#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/normal1` — `normal`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/facet1` — `facet`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/fuse1` — `fuse::2.0` [template]
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/delete13` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = "0 2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/delete14` — `delete`
- parms [defaults: consensus(n=3347)]: `group` = "0 2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/aboveDoorLeftRightPTS` — `groupcreate`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/delete1` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/aboveDoorCtrPTS` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/merge5` — `merge`
- inputs: 0 ← `aboveDoorLeftRightPTS`; 1 ← `aboveDoorCtrPTS`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/switch1` — `switch`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../above_door_decor")`

#### `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/above_door_pts` — `groupcreate` [display, render]
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/CreateUpperDetail` (4 nodes, context Sop)


#### `/CreateUpperDetail/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BuildingFacadeTopOut

#### `/CreateUpperDetail/walls` — `groupcreate`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateUpperDetail/color1` — `color`
- inputs: 0 ← `walls`
- parms: `class` = 3 · `color` = ƒ`ch("../../color2r")` ƒ`ch("../../color2g")` ƒ`ch("../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateUpperDetail/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CreateBuildingBase` (11 nodes, context Sop)


#### `/CreateBuildingBase/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT

#### `/CreateBuildingBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../building_height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBuildingBase/color2` — `color`
- inputs: 0 ← `polyextrude2`
- parms: `class` = 3 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBuildingBase/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`-ch("../../building_depth")` · `pt2` = ƒ`ch("../../building_weidth")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 0

#### `/CreateBuildingBase/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../building_height")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBuildingBase/reverse1` — `reverse`
- inputs: 0 ← `polyextrude7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBuildingBase/color3` — `color`
- inputs: 0 ← `reverse1`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBuildingBase/back_walls` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBuildingBase/front_walls` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBuildingBase/merge2` — `merge` [display, render]
- inputs: 0 ← `back_walls`; 1 ← `front_walls`

#### `/CreateBuildingBase/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/CeateBuildingFacadeTop` (9 nodes, context Sop)


#### `/CeateBuildingFacadeTop/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BLD_FOOTPRINT

#### `/CeateBuildingFacadeTop/delete1` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = "0 1 7 8" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CeateBuildingFacadeTop/transform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../building_height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CeateBuildingFacadeTop/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`ch("../../front_extrusion2")` 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CeateBuildingFacadeTop/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CeateBuildingFacadeTop/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CeateBuildingFacadeTop/color4` — `color`
- inputs: 0 ← `polyextrude4`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../../CreateBuildingBase/color2/group")` · `grouptype` = ƒ`ch("../../CreateBuildingBase/color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../../CreateBuildingBase/color2/deleteallcolorattribs")` · `class` = ƒ`ch("../../CreateBuildingBase/color2/class")` · `colortype` = ƒ`ch("../../CreateBuildingBase/color2/colortype")` · `color` = ƒ`ch("../../CreateBuildingBase/color2/colorr")` ƒ`ch("../../CreateBuildingBase/color2/colorg")` ƒ`ch("../../CreateBuildingBase/color2/colorb")` · `seed` = ƒ`ch("../../CreateBuildingBase/color2/seed")` · `rampattribute` = ƒ`chs("../../CreateBuildingBase/color2/rampattribute")` · `ramprange` = ƒ`ch("../../CreateBuildingBase/color2/ramprange1")` ƒ`ch("../../CreateBuildingBase/color2/ramprange2")` · `ramp1pos` = ƒ`ch("../../CreateBuildingBase/color2/ramp1pos")` · `ramp1c` = ƒ`ch("../../CreateBuildingBase/color2/ramp1cr")` ƒ`ch("../../CreateBuildingBase/color2/ramp1cg")` ƒ`ch("../../CreateBuildingBase/color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../../CreateBuildingBase/color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../../CreateBuildingBase/color2/ramp2pos")` · `ramp2c` = ƒ`ch("../../CreateBuildingBase/color2/ramp2cr")` ƒ`ch("../../CreateBuildingBase/color2/ramp2cg")` ƒ`ch("../../CreateBuildingBase/color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../../CreateBuildingBase/color2/ramp2interp")`

#### `/CeateBuildingFacadeTop/reverse2` — `reverse` [display, render]
- inputs: 0 ← `color4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CeateBuildingFacadeTop/output0` — `output`
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/clean_up` (37 nodes, context Sop)


#### `/clean_up/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BUILDING_OUT

#### `/clean_up/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "walls lower_band" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/clean_up/delete3` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "walls lower_band" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/clean_up/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/clean_up/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = wood_slats · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/clean_up/delete5` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = wood_slats · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/clean_up/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/clean_up/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/clean_up/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/clean_up/Out_1001` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean_up/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/clean_up/switch2` — `switch`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/clean_up/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/clean_up/Out_1002` — `null`
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean_up/delete1` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = overhang · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/clean_up/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/clean_up/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/clean_up/switch3` — `switch`
- inputs: 0 ← `uvunwrap4`; 1 ← `uvlayout4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/clean_up/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/clean_up/Out_1003` — `null`
- inputs: 0 ← `uvtransform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean_up/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = overhang · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/clean_up/delete7` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = "roofTop roof_sides" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/clean_up/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/clean_up/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/clean_up/switch4` — `switch`
- inputs: 0 ← `uvunwrap3`; 1 ← `uvlayout3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/clean_up/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = 1 1 1

#### `/clean_up/Out_1004` — `null`
- inputs: 0 ← `uvtransform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean_up/delete8` — `delete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3347)]: `group` = "roofTop roof_sides" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/clean_up/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/clean_up/switch5` — `switch`
- inputs: 0 ← `delete8`; 1 ← `uvlayout5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/clean_up/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = 1 1 1

#### `/clean_up/Out_1005` — `null`
- inputs: 0 ← `uvtransform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean_up/merge7` — `merge`
- inputs: 0 ← `Out_1001`; 1 ← `Out_1002`; 2 ← `Out_1003`; 3 ← `Out_1004`; 4 ← `Out_1005`

#### `/clean_up/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1061)]: `group1` = "color* extrudeFront extrudeFront1 back_walls"

#### `/clean_up/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "N sizeY sizeZ" · `primdel` = Cd

#### `/clean_up/normal1` — `normal` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/clean_up/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/create_base` (32 nodes, context Sop)


#### `/create_base/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BUILDING_OUT

#### `/create_base/bound2` — `bound`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 2 0 2 · `maxpad` = 2 0 2

#### `/create_base/delete1` — `delete`
- inputs: 0 ← `bound2`
- parms [defaults: consensus(n=3347)]: `group` = 4 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_base/reverse1` — `reverse`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../CONC_BASE_OUT", D_XSIZE)` 4 · `t` = ƒ`centroid("../CONC_BASE_OUT", D_X)` 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/create_base/CONC_BASE_OUT` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_base/transform1` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../CONC_BASE_OUT", D_ZMAX)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/reverse2` — `reverse`
- inputs: 0 ← `CONC_BASE_OUT`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_base/knife1` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`(ch("../../building_weidth")*0.5)+ch("../../front_side_input")` 0 0 · `dir` = 1 0 0

#### `/create_base/transform5` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `group` = "0 1" · `grouptype` = "points" · `t` = 0 -2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/knife3` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../../building_weidth")*0.5)+ch("../../front_side_input")` 0 0 · `dir` = 1 0 0

#### `/create_base/knife2` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = ƒ`(ch("../../building_weidth")*0.5)-ch("../../front_side_input")` 0 0 · `dir` = 1 0 0

#### `/create_base/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = ƒ`(ch("../../building_weidth")*0.5)-ch("../../front_side_input")` 0 0 · `dir` = 1 0 0

#### `/create_base/transform4` — `xform`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=3618)]: `group` = "0 1" · `grouptype` = "points" · `t` = 0 -2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_base/merge6` — `merge`
- inputs: 0 ← `transform5`; 1 ← `knife2`; 2 ← `transform4`

#### `/create_base/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/create_base/reverse4` — `reverse`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_base/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -2.6 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_base/group1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/create_base/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_base/merge4` — `merge`
- inputs: 0 ← `polyextrude1`; 1 ← `delete6`

#### `/create_base/knife5` — `knife`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`-ch("../polyextrude1/dist")` 0 · `dir` = 0 1 0

#### `/create_base/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_base/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_base/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_base/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/create_base/normal1` — `normal`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/create_base/concrete_base` — `groupcreate`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_base/color1` — `color`
- inputs: 0 ← `concrete_base`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_base/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
