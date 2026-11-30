# GraphicSigns 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.GraphicSigns.2.0.hda`
- extracted: `C:/abtmp/mx/GraphicSigns_2.0/AB_8_8Sop_1GraphicSigns_8_82.0`
- operator: `AB::GraphicSigns::2.0` label "AB Graphic Signs"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 143
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `sign_type` "Sign Type" ordinal · default `0` · menu: 0 `0` Info Graphics, 1 `1` Street Light, 2 `2` Roof, 3 `` Store Front
- `main_sign_width1` "Sign Width" float · default `1` · range `0.1! 10` · hidewhen `{ sign_type != 0 }`
- `main_sign_height1` "Sign Height" float · default `3` · range `0.1! 10` · hidewhen `{ sign_type != 0 }`
- `main_sign_width2` "Sign Width" float · default `1` · range `0.1! 10` · hidewhen `{ sign_type != 1 }`
- `main_sign_height2` "Sign Height" float · default `0.5` · range `0.1! 10` · hidewhen `{ sign_type != 1 }`
- `main_sign_width3` "Sign Width" float · default `1` · range `0.1! 10` · hidewhen `{ sign_type != 2 }`
- `main_sign_height3` "Sign Height" float · default `2` · range `0.1! 10` · hidewhen `{ sign_type != 2 }`
- `main_sign_width4` "Sign Width" float · default `10` · range `0.1! 10` · hidewhen `{ sign_type != 3 }`
- `main_sign_height4` "Sign Height" float · default `1` · range `0.1! 10` · hidewhen `{ sign_type != 3 }`
- `main_sign_depth1` "Sign Depth" float · default `0.05` · range `1e-05 1`
- `bev_corners` "Bevel Corners" toggle · default `0`
- `add_frame_border` "Add Frame Border" toggle · default `1`
- `frame_border_thickness` "Frame Border Thickness" float · default `0.02` · range `-1 1`
- `frame_color` "Frame" color size 3 · default `0 0 0` · range `0 1`
- `add_info_graphics` "Add Info Graphics" toggle · default `1`
- `final_scale_adjust` "Adjust Final Scale" float · default `1` · range `0 10`
- **[group] Info Graphics Options** (`folder0`)
  - `info_graphic_style` "Info Graphic Style" ordinal · default `0` · menu: 0 `0` Lines, 1 `1` Shapes, 2 `2` Custom
  - **[group] Lines** (`folder1`)
    - `add_top_info2` "Add Top Info" toggle · default `1`
    - `add_bottom_info` "Add Bottom Info" toggle · default `1`
    - `top_info_margin_top` "Top Margin" float · default `0.1` · range `0! 1!`
    - `top_lower_margin` "Lower Margin" float · default `0.9` · range `0! 1!`
    - `top_margin_right` "Right Margin" float · default `0.1` · range `0! 1!`
    - `top_left_margin` "Left Margin" float · default `0.9` · range `0! 1!`
    - `num_of_lines_top` "Top Number Of Lines" integer · default `5` · range `0! 5`
    - `top_line_size` "Top Line Size" float · default `0.95` · range `1e-05! 1!`
    - `sepparm` "Separator" separator · default ``
    - `labelparm` "Top Info Corner Options" label · default ``
    - `round_top_info_corners` "Round Top Info Corners" toggle · default `0`
    - `offset` "Distance" float · default `0.0324` · range `0! 0.1` · hidewhen `{ round_top_info_corners != 1 }`
    - `filletshape` "Shape" ordinal · default `round` · hidewhen `{ round_top_info_corners != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
    - `divisions` "Divisions" integer · default `4` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ round_top_info_corners != 1 }`
    - `top_header_color` "Top Header" color size 3 · default `1 0 0` · range `0 1`
    - `top_base_color` "Top Base" color size 3 · default `0 1 0` · range `0 1`
    - `mid_header_color` "Mid Header" color size 3 · default `0 0 1` · range `0 1`
    - `mid_base_color` "Mid Base" color size 3 · default `0 1 1` · range `0 1`
    - `top_info_color` "Top Info" color size 3 · default `0 0 0` · range `0 1`
  - **[group] Shapes** (`folder1_1`)
  - **[group] Custom** (`folder1_2`)
    - `newparameter` "Top Image" image · default ``
    - `newparameter2` "Lower Image" image · default ``
- **[group] Street Light Sign** (`folder0_1`)

## Node type census

`knife` 16, `color` 15, `subnet` 12, `switch` 12, `output` 11, `groupcreate` 10, `convert` 8, `polyextrude::2.0` 7, `merge` 7, `delete` 7, `object_merge` 6, `null` 5, `polybevel::3.0` 5, `grid` 4, `facet` 4, `primitive` 4, `carve` 4, `xform` 3, `rop_fbx` 1, `rop_alembic` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (19 nodes, context Sop)


#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../main_sign_width1")` ƒ`ch("../main_sign_height1")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/assemble_sign` — `subnet`

#### `/transform1` — `xform`
- inputs: 0 ← `assemble_sign`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../final_scale_adjust")`

#### `/output0` — `output`
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

#### `/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../main_sign_width2")` ƒ`ch("../main_sign_height2")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../main_sign_width3")` ƒ`ch("../main_sign_height3")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/grid5` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../main_sign_width4")` ƒ`ch("../main_sign_height4")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/switch1` — `switch`
- inputs: 0 ← `grid2`; 1 ← `grid3`; 2 ← `grid4`; 3 ← `grid5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../sign_type")`

#### `/create_sign_base` — `subnet`
- inputs: 0 ← `switch1`

#### `/SIGN_BASE_OUT` — `null`
- inputs: 0 ← `create_sign_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_graphics_base` — `subnet`

#### `/SIGN_GRAPHICS_BASE` — `null`
- inputs: 0 ← `create_graphics_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_streetlight_base` — `subnet`

#### `/SIGN_STREETLIGHT_BASE` — `null`
- inputs: 0 ← `create_streetlight_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT

#### `/transform5` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/write_fbx` — `subnet`
- inputs: 0 ← `transform5`

#### `/write_abc` — `subnet`
- inputs: 0 ← `transform5`

### Network `/assemble_sign` (8 nodes, context Sop)


#### `/assemble_sign/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SIGN_BASE_OUT

#### `/assemble_sign/delete7` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/assemble_sign/color10` — `color`
- inputs: 0 ← `delete7`
- parms: `class` = 3 · `color` = ƒ`ch("../../frame_colorr")` ƒ`ch("../../frame_colorg")` ƒ`ch("../../frame_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/assemble_sign/create_info_graphics` — `subnet` [display, render]

#### `/assemble_sign/create_street_light` — `subnet`

#### `/assemble_sign/switch6` — `switch`
- inputs: 0 ← `create_info_graphics`; 1 ← `create_street_light`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../sign_type")`

#### `/assemble_sign/merge1` — `merge`
- inputs: 0 ← `switch6`; 1 ← `color10`

#### `/assemble_sign/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/assemble_sign/create_info_graphics` (10 nodes, context Sop)


#### `/assemble_sign/create_info_graphics/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SIGN_GRAPHICS_BASE

#### `/assemble_sign/create_info_graphics/delete1` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = sign_top_info · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_sign/create_info_graphics/top_info_create` — `subnet`
- inputs: 0 ← `delete1`

#### `/assemble_sign/create_info_graphics/delete2` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = sign_mid_infro · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_sign/create_info_graphics/top_info_create1` — `subnet`
- inputs: 0 ← `delete2`

#### `/assemble_sign/create_info_graphics/merge2` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `top_info_create`

#### `/assemble_sign/create_info_graphics/switch4` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_top_info2")`

#### `/assemble_sign/create_info_graphics/merge3` — `merge`
- inputs: 0 ← `switch4`; 1 ← `top_info_create1`

#### `/assemble_sign/create_info_graphics/switch5` — `switch`
- inputs: 0 ← `switch4`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_bottom_info")`

#### `/assemble_sign/create_info_graphics/output0` — `output` [display, render]
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

### Network `/assemble_sign/create_info_graphics/top_info_create` (10 nodes, context Sop)


#### `/assemble_sign/create_info_graphics/top_info_create/convert1` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/assemble_sign/create_info_graphics/top_info_create/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../../../../top_info_margin_top")` · `secondu` = "on" · `domainu2` = ƒ`ch("../../../../top_lower_margin")` · `firstv` = "on" · `domainv1` = ƒ`ch("../../../../top_margin_right")` · `secondv` = "on" · `domainv2` = ƒ`ch("../../../../top_left_margin")` · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/assemble_sign/create_info_graphics/top_info_create/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../num_of_lines_top")-1` · `divv` = 0 · `orderu` = 4

#### `/assemble_sign/create_info_graphics/top_info_create/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/assemble_sign/create_info_graphics/top_info_create/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 ƒ`ch("../../../../top_line_size")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/assemble_sign/create_info_graphics/top_info_create/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../../../offset")` · `filletshape` = ƒ`ch("../../../../filletshape")` · `divisions` = ƒ`ch("../../../../divisions")`

#### `/assemble_sign/create_info_graphics/top_info_create/switch3` — `switch`
- inputs: 0 ← `primitive1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../round_top_info_corners")`

#### `/assemble_sign/create_info_graphics/top_info_create/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/assemble_sign/create_info_graphics/top_info_create/color1` — `color`
- inputs: 0 ← `polyextrude1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../top_info_colorr")` ƒ`ch("../../../../top_info_colorg")` ƒ`ch("../../../../top_info_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/assemble_sign/create_info_graphics/top_info_create/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/assemble_sign/create_info_graphics/top_info_create1` (10 nodes, context Sop)


#### `/assemble_sign/create_info_graphics/top_info_create1/convert1` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/assemble_sign/create_info_graphics/top_info_create1/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../../../../top_info_margin_top")` · `secondu` = "on" · `domainu2` = ƒ`ch("../../../../top_lower_margin")` · `firstv` = "on" · `domainv1` = ƒ`ch("../../../../top_margin_right")` · `secondv` = "on" · `domainv2` = ƒ`ch("../../../../top_left_margin")` · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/assemble_sign/create_info_graphics/top_info_create1/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../num_of_lines_top")-1` · `divv` = 0 · `orderu` = 4

#### `/assemble_sign/create_info_graphics/top_info_create1/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/assemble_sign/create_info_graphics/top_info_create1/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 ƒ`ch("../../../../top_line_size")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/assemble_sign/create_info_graphics/top_info_create1/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../../../offset")` · `filletshape` = ƒ`ch("../../../../filletshape")` · `divisions` = ƒ`ch("../../../../divisions")`

#### `/assemble_sign/create_info_graphics/top_info_create1/switch3` — `switch`
- inputs: 0 ← `primitive1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../round_top_info_corners")`

#### `/assemble_sign/create_info_graphics/top_info_create1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/assemble_sign/create_info_graphics/top_info_create1/color1` — `color` [display, render]
- inputs: 0 ← `polyextrude1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../top_info_colorr")` ƒ`ch("../../../../top_info_colorg")` ƒ`ch("../../../../top_info_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/assemble_sign/create_info_graphics/top_info_create1/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/assemble_sign/create_street_light` (10 nodes, context Sop)


#### `/assemble_sign/create_street_light/object_merge3` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../SIGN_GRAPHICS_BASE

#### `/assemble_sign/create_street_light/delete1` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = sign_top_info · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_sign/create_street_light/top_info_create` — `subnet`
- inputs: 0 ← `delete1`

#### `/assemble_sign/create_street_light/delete2` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = sign_mid_infro · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_sign/create_street_light/top_info_create1` — `subnet`
- inputs: 0 ← `delete2`

#### `/assemble_sign/create_street_light/merge2` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `top_info_create`

#### `/assemble_sign/create_street_light/switch4` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_top_info2")`

#### `/assemble_sign/create_street_light/merge3` — `merge`
- inputs: 0 ← `switch4`; 1 ← `top_info_create1`

#### `/assemble_sign/create_street_light/switch5` — `switch`
- inputs: 0 ← `switch4`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../add_bottom_info")`

#### `/assemble_sign/create_street_light/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

### Network `/assemble_sign/create_street_light/top_info_create` (10 nodes, context Sop)


#### `/assemble_sign/create_street_light/top_info_create/convert1` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/assemble_sign/create_street_light/top_info_create/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../../../../top_info_margin_top")` · `secondu` = "on" · `domainu2` = ƒ`ch("../../../../top_lower_margin")` · `firstv` = "on" · `domainv1` = ƒ`ch("../../../../top_margin_right")` · `secondv` = "on" · `domainv2` = ƒ`ch("../../../../top_left_margin")` · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/assemble_sign/create_street_light/top_info_create/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../num_of_lines_top")-1` · `divv` = 0 · `orderu` = 4

#### `/assemble_sign/create_street_light/top_info_create/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/assemble_sign/create_street_light/top_info_create/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 ƒ`ch("../../../../top_line_size")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/assemble_sign/create_street_light/top_info_create/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../../../offset")` · `filletshape` = ƒ`ch("../../../../filletshape")` · `divisions` = ƒ`ch("../../../../divisions")`

#### `/assemble_sign/create_street_light/top_info_create/switch3` — `switch`
- inputs: 0 ← `primitive1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../round_top_info_corners")`

#### `/assemble_sign/create_street_light/top_info_create/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/assemble_sign/create_street_light/top_info_create/color1` — `color` [display, render]
- inputs: 0 ← `polyextrude1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../top_info_colorr")` ƒ`ch("../../../../top_info_colorg")` ƒ`ch("../../../../top_info_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/assemble_sign/create_street_light/top_info_create/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/assemble_sign/create_street_light/top_info_create1` (10 nodes, context Sop)


#### `/assemble_sign/create_street_light/top_info_create1/convert1` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/assemble_sign/create_street_light/top_info_create1/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../../../../top_info_margin_top")` · `secondu` = "on" · `domainu2` = ƒ`ch("../../../../top_lower_margin")` · `firstv` = "on" · `domainv1` = ƒ`ch("../../../../top_margin_right")` · `secondv` = "on" · `domainv2` = ƒ`ch("../../../../top_left_margin")` · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/assemble_sign/create_street_light/top_info_create1/convert2` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../num_of_lines_top")-1` · `divv` = 0 · `orderu` = 4

#### `/assemble_sign/create_street_light/top_info_create1/facet1` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/assemble_sign/create_street_light/top_info_create1/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 ƒ`ch("../../../../top_line_size")` 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/assemble_sign/create_street_light/top_info_create1/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../../../../offset")` · `filletshape` = ƒ`ch("../../../../filletshape")` · `divisions` = ƒ`ch("../../../../divisions")`

#### `/assemble_sign/create_street_light/top_info_create1/switch3` — `switch`
- inputs: 0 ← `primitive1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../round_top_info_corners")`

#### `/assemble_sign/create_street_light/top_info_create1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/assemble_sign/create_street_light/top_info_create1/color1` — `color` [display, render]
- inputs: 0 ← `polyextrude1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../top_info_colorr")` ƒ`ch("../../../../top_info_colorg")` ƒ`ch("../../../../top_info_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/assemble_sign/create_street_light/top_info_create1/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/create_sign_base` (9 nodes, context Sop)


#### `/create_sign_base/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_sign_base/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.253 · `filletshape` = "round" · `divisions` = 20

#### `/create_sign_base/switch1` — `switch`
- inputs: 0 ← `null1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../bev_corners")`

#### `/create_sign_base/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_sign_base/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../main_sign_depth1")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "on"

#### `/create_sign_base/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = ƒ`ch("../../frame_border_thickness")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_sign_base/switch2` — `switch`
- inputs: 0 ← `polyextrude4`; 1 ← `polyextrude6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_frame_border")`

#### `/create_sign_base/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_sign_base/output0` — `output` [display, render]
- inputs: 0 ← `polyextrude5`
- parms: `outputidx` = 0

### Network `/create_graphics_base` (22 nodes, context Sop)


#### `/create_graphics_base/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SIGN_BASE_OUT

#### `/create_graphics_base/delete6` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_graphics_base/knife1` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 1.2 0 · `dir` = 0 1 0

#### `/create_graphics_base/sign_top_header` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_graphics_base/color6` — `color`
- inputs: 0 ← `sign_top_header`
- parms: `class` = 3 · `color` = ƒ`ch("../../top_header_colorr")` ƒ`ch("../../top_header_colorg")` ƒ`ch("../../top_header_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_graphics_base/knife2` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/create_graphics_base/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0.29999999999999999 0 · `dir` = 0 1 0

#### `/create_graphics_base/sign_top_info` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_graphics_base/color7` — `color`
- inputs: 0 ← `sign_top_info`
- parms: `class` = 3 · `color` = ƒ`ch("../../top_base_colorr")` ƒ`ch("../../top_base_colorg")` ƒ`ch("../../top_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_graphics_base/knife6` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife3/originy")9999999999999999` 0 · `dir` = 0 1 0

#### `/create_graphics_base/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/create_graphics_base/sign_mid_header` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_graphics_base/color9` — `color`
- inputs: 0 ← `sign_mid_header`
- parms: `class` = 3 · `color` = ƒ`ch("../../mid_header_colorr")` ƒ`ch("../../mid_header_colorg")` ƒ`ch("../../mid_header_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_graphics_base/knife8` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife7/originy")` 0 · `dir` = 0 1 0

#### `/create_graphics_base/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 -1.2 0 · `dir` = 0 1 0

#### `/create_graphics_base/sign_mid_infro` — `groupcreate`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_graphics_base/color11` — `color`
- inputs: 0 ← `sign_mid_infro`
- parms: `class` = 3 · `color` = ƒ`ch("../../mid_base_colorr")` ƒ`ch("../../mid_base_colorg")` ƒ`ch("../../mid_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_graphics_base/knife10` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 -1.2 0 · `dir` = 0 1 0

#### `/create_graphics_base/sign_footer` — `groupcreate`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_graphics_base/color12` — `color`
- inputs: 0 ← `sign_footer`
- parms: `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_graphics_base/merge6` — `merge`
- inputs: 0 ← `color6`; 1 ← `color7`; 2 ← `color9`; 3 ← `color11`; 4 ← `color12`

#### `/create_graphics_base/output0` — `output` [display, render]
- inputs: 0 ← `merge6`
- parms: `outputidx` = 0

### Network `/create_streetlight_base` (22 nodes, context Sop)


#### `/create_streetlight_base/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SIGN_BASE_OUT

#### `/create_streetlight_base/delete6` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_streetlight_base/knife1` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 1.2 0 · `dir` = 0 1 0

#### `/create_streetlight_base/sign_top_header` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_streetlight_base/color6` — `color`
- inputs: 0 ← `sign_top_header`
- parms: `class` = 3 · `color` = ƒ`ch("../../top_header_colorr")` ƒ`ch("../../top_header_colorg")` ƒ`ch("../../top_header_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_streetlight_base/knife2` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/create_streetlight_base/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0.29999999999999999 0 · `dir` = 0 1 0

#### `/create_streetlight_base/sign_top_info` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_streetlight_base/color7` — `color`
- inputs: 0 ← `sign_top_info`
- parms: `class` = 3 · `color` = ƒ`ch("../../top_base_colorr")` ƒ`ch("../../top_base_colorg")` ƒ`ch("../../top_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_streetlight_base/knife6` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife3/originy")9999999999999999` 0 · `dir` = 0 1 0

#### `/create_streetlight_base/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/create_streetlight_base/sign_mid_header` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_streetlight_base/color9` — `color`
- inputs: 0 ← `sign_mid_header`
- parms: `class` = 3 · `color` = ƒ`ch("../../mid_header_colorr")` ƒ`ch("../../mid_header_colorg")` ƒ`ch("../../mid_header_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_streetlight_base/knife8` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 ƒ`ch("../knife7/originy")` 0 · `dir` = 0 1 0

#### `/create_streetlight_base/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 -1.2 0 · `dir` = 0 1 0

#### `/create_streetlight_base/sign_mid_infro` — `groupcreate`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_streetlight_base/color11` — `color`
- inputs: 0 ← `sign_mid_infro`
- parms: `class` = 3 · `color` = ƒ`ch("../../mid_base_colorr")` ƒ`ch("../../mid_base_colorg")` ƒ`ch("../../mid_base_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_streetlight_base/knife10` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 -1.2 0 · `dir` = 0 1 0

#### `/create_streetlight_base/sign_footer` — `groupcreate`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_streetlight_base/color12` — `color`
- inputs: 0 ← `sign_footer`
- parms: `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_streetlight_base/merge6` — `merge`
- inputs: 0 ← `color6`; 1 ← `color7`; 2 ← `color9`; 3 ← `color11`; 4 ← `color12`

#### `/create_streetlight_base/output0` — `output` [display, render]
- inputs: 0 ← `merge6`
- parms: `outputidx` = 0

### Network `/write_fbx` (1 nodes, context Sop)


#### `/write_fbx/RFX_water_tank_` — `rop_fbx`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=21)]: `execute` = ƒ`ch("../../RFX_city_sign__execute")` · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = ""

### Network `/write_abc` (1 nodes, context Sop)


#### `/write_abc/RFX_water_tank_` — `rop_alembic`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=7)]: `execute` = ƒ`ch("../../RFX_city_sign__execute2")` · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `filename` = "" · `format` = "default" · `mkpath` = "on" · `render_full_range` = "on" · `initsim` = "off" · `use_sop_path` = "off" · `sop_path` = "" · `subdgroup` = "" · `build_from_path` = "off" · `path_attrib` = path · `root` = /obj · `objects` = * · `collapse` = "off" · `save_hidden` = "on" · `displaysop` = "off" · `partition_mode` = "no" · `partition_attribute` = "" · `full_bounds` = "off" · `packed_transform` = "deform" · `use_instancing` = "on" · `shape_nodes` = "on" · `save_attributes` = "on" · `pointAttributes` = * · `vertexAttributes` = * · `primitiveAttributes` = * · `detailAttributes` = * · `prim_to_detail_pattern` = "" · `force_prim_to_detail` = "off" · `arrayAttributes` = "" · `uvAttributes` = "" · `facesets` = "nonempty" · `uselayering` = "off" · `fullancestor` = "on" · `numnodes` = 0 · `numvizs` = 0 · `numattrs` = 0 · `numfacesets` = 0 · `numuserprops` = 0 · `motionBlur` = "off" · `samples` = 2 · `shutter` = 0 1
- spare parms: `execute`, `executebackground`, `renderdialog`, `trange`, `f`, `take`, `filename`, `format`, `mkpath`, `render_full_range`, `initsim`, `use_sop_path`, `sop_path`, `subdgroup`, `build_from_path`, `path_attrib`, `root`, `objects`, `collapse`, `save_hidden`, `displaysop`, `partition_mode`, `partition_attribute`, `full_bounds`, `packed_transform`, `use_instancing`, `shape_nodes`, `save_attributes`, `pointAttributes`, `vertexAttributes`, `primitiveAttributes`, `detailAttributes`, `prim_to_detail_pattern`, `force_prim_to_detail`, `arrayAttributes`, `uvAttributes`, `facesets`, `uselayering`, `fullancestor`, `numnodes`, `nodepath#`, `picknodepath#`, `noderule#`, `numvizs`, `vizpath#`, `pickvizpath#`, `vizrule#`, `numattrs`, `attrpath#`, `pickattrpath#`, `attrpattern#`, `attrrule#`, `numfacesets`, `facesetpath#`, `pickfacesetpath#`, `facesetpattern#`, `facesetrule#`, `numuserprops`, `userproppath#`, `pickuserproppath#`, `userproppattern#`, `userproprule#`, `motionBlur`, `samples`, `shutter`, `tprerender`, `prerender`, `lprerender`, `tpreframe`, `preframe`, `lpreframe`, `tpostframe`, `postframe`, `lpostframe`, `tpostrender`, `postrender`, `lpostrender`

## Code (wrangles, Python, multi-line strings) in full
