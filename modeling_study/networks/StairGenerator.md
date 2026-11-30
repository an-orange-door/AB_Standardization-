# StairGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.StairGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/StairGenerator_1.0/AB_8_8Sop_1StairGenerator_8_81.0`
- operator: `AB::StairGenerator::1.0` label "AB Stair Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 320
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `stairType` "Stair Type" ordinal · default `0` · menu: 0 `0` Straight Single, 1 `1` Straight Multi, 2 `2` Spiral
- `stairBaseLength` "Stair Base Length" float · default `2` · range `0 10`
- `numStair` "Stair Quantity" integer · default `10` · range `1! 20`
- `stairWidth` "Stair Width" float · default `2` · range `1! 10`
- `collOn` "Collison Geo On" toggle · default `0`
- `lMapsOn` "Lightmaps On" toggle · default `0`
- **[group] Multi Stair Options** (`multiStairOption`)
  - `addLeft` "Add Left" toggle · default `0`
  - `addRight` "Add Right" toggle · default `0`
  - `addBack` "Add Back" toggle · default `0`

## Node type census

`delete` 38, `xform` 28, `null` 27, `merge` 25, `groupcreate` 22, `subnet` 21, `object_merge` 19, `switch` 13, `attribwrangle` 11, `groupdelete` 9, `copytopoints::2.0` 8, `box` 7, `copyxform` 7, `fuse::2.0` 7, `blast` 6, `color` 6, `polyextrude::2.0` 5, `uvlayout::3.0` 5, `add` 4, `reverse` 4, `normal` 4, `bound` 4, `uvunwrap` 3, `AOD::connect_and_partition::1.0` 3, `mirror` 3, `unpack` 3, `resample` 2, `circle` 2, `sweep::2.0` 2, `convert` 2, `curve` 2, `attribdelete` 2, `line` 1, `grouprange` 1, `splitpoints` 1, `primitive` 1, `uvflatten::3.0` 1, `edit` 1, `polybevel::3.0` 1, `pack` 1, `rop_geometry` 1, `file` 1, `polybridge` 1, `skin` 1, `texture` 1, `uvtransform::2.0` 1, `attribcopy` 1

## Nested HDA types used

- `AOD::connect_and_partition::1.0` ×3

## Networks

### Network `/ (asset root)` (35 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/create_landing_base` — `subnet`

#### `/STAIR_LANDING_BASE` — `null`
- inputs: 0 ← `create_landing_base`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_colliders` — `subnet`

#### `/STAIR_COLL_OUT` — `null`
- inputs: 0 ← `create_colliders`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_landing_top` — `subnet`

#### `/STAIR_LANDING_TOP` — `null`
- inputs: 0 ← `create_landing_top`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_circular_stair` — `subnet`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ASSEMBLE_OUT`opdigits(".")

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ASSEMBLE_OUT`opdigits(".")

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../ASSEMBLE_OUT`opdigits(".")

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../stairType")`

#### `/create_bannister` — `subnet`

#### `/BANNISTER_OUT` — `null`
- inputs: 0 ← `create_bannister`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_stair_tread` — `subnet`

#### `/STAIR_TREAD` — `null`
- inputs: 0 ← `create_stair_tread`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_straight_stair` — `subnet`

#### `/ASSEMBLE_OUT1` — `null`
- inputs: 0 ← `assemble_straight_stair`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_multi_stair` — `subnet`

#### `/ASSEMBLE_OUT2` — `null`
- inputs: 0 ← `assemble_multi_stair`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ASSEMBLE_OUT3` — `null`
- inputs: 0 ← `assemble_circular_stair`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete2` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_ucx* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/delete1` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_ucx* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete1`

#### `/switch_COLLISIONS_ON` — `switch`
- inputs: 0 ← `delete2`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../collOn")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_COLLISIONS_ON`
- parms: `primdel` = Cd · `dtldel` = *

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = "mainStairRail0 mainStairRail1 attatchPtStairLast attatchPtsBase bot_banPts top_banPTs"

#### `/delete3` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_ucx_box* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/switch2` — `switch`
- inputs: 0 ← `delete3`; 1 ← `groupdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../collOn")`

#### `/normal1` — `normal`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `normal1`; 1 ← `normal1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch3` — `switch`
- inputs: 0 ← `normal1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../lMapsOn")`

#### `/STAIR_OUT` — `null` [display, render]
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_posts` — `subnet`

#### `/MAIN_POST` — `null`
- inputs: 0 ← `create_posts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_landing_base` (24 nodes, context Sop)


#### `/create_landing_base/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `consolidatepts` = "off" · `size` = ƒ`bbox("../../create_bannister/BANN_BOUND", D_XSIZE)+.5` ƒ`ch("../../create_colliders/box1/sizey")` ƒ`ch("../../stairBaseLength")` · `t` = 0 ƒ`ch("sizey")*0.5` -1 · `divrate` = 4 4 4

#### `/create_landing_base/transform12` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$ZMIN`

#### `/create_landing_base/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_landing_base/LANDING_BASE` — `null`
- inputs: 0 ← `uvunwrap1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_landing_base/stair_landing_base` — `groupcreate`
- inputs: 0 ← `LANDING_BASE`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_landing_base/subnet5` — `subnet`

#### `/create_landing_base/box5` — `box`
- inputs: 0 ← `stair_landing_base`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/create_landing_base/collision_geo_ucx_box_Landing` — `groupcreate`
- inputs: 0 ← `box5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_landing_base/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `stair_landing_base`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_landing_base/merge9` — `merge` [display, render, template]
- inputs: 0 ← `collision_geo_ucx_box_Landing`; 1 ← `uvlayout1`

#### `/create_landing_base/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_bannister/BANN_BOUND_RIGHT

#### `/create_landing_base/delete1` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_landing_base/transform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 0 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN`

#### `/create_landing_base/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_landing_base/mirror1` — `mirror`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_landing_base/transform3` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_landing_base/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `transform3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_landing_base/delete2` — `delete`
- inputs: 0 ← `LANDING_BASE`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_landing_base/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_POST

#### `/create_landing_base/MAIN_POST_IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_landing_base/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `MAIN_POST_IN`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_landing_base/connect_and_partition1` — `AOD::connect_and_partition::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `copytopoints1`
- parms: `groupName` = mainPost

#### `/create_landing_base/transform1` — `xform`
- inputs: 0 ← `connect_and_partition1`
- parms [defaults: consensus(n=3618)]: `group` = "mainPost0 mainPost1" · `t` = 0 0 ƒ`bbox("../MAIN_POST_IN", D_XSIZE)*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_landing_base/main_post_bottom` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/create_colliders` (3 nodes, context Sop)


#### `/create_colliders/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../stairWidth")` 0.20000000298023224 0.40000000000000002 · `t` = 0 0.10000000149011612 ƒ`-ch("sizez")*0.5` · `divrate` = 4 4 4

#### `/create_colliders/STAIR_BASE_OUT` — `null`
- inputs: 0 ← `box1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_colliders/copy1` — `copyxform` [display, render]
- inputs: 0 ← `STAIR_BASE_OUT`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../numStair")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../STAIR_BASE_OUT", D_YSIZE)` ƒ`-bbox("../STAIR_BASE_OUT", D_ZSIZE)` · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = collision_geo_ucx_box · `docopyattrib` = "off" · `copyattrib` = copynum

### Network `/create_landing_top` (28 nodes, context Sop)


#### `/create_landing_top/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../create_landing_base/box2/sizex")` 0.20000000000000001 ƒ`ch("../../create_landing_base/box2/sizex")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/create_landing_top/transform5` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_landing_top/blast3` — `blast`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1024)]: `group` = 0-3 · `negate` = "off"

#### `/create_landing_top/color6` — `color`
- inputs: 0 ← `blast3`
- parms: `group` = 0 · `class` = 1 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_landing_top/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = 1 · `class` = 1 · `color` = 0.1875 0.29999999999999999 0.074999999999999997 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_landing_top/blast4` — `blast`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1024)]: `group` = 0-3 · `negate` = "on"

#### `/create_landing_top/color2` — `color`
- inputs: 0 ← `blast4`
- parms: `group` = 0 · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_landing_top/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = 1 · `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_landing_top/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = 2 · `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_landing_top/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = 3 · `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_landing_top/merge2` — `merge`
- inputs: 0 ← `color7`; 1 ← `color5`

#### `/create_landing_top/uniquepoints1` — `splitpoints`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1)]: `group` = "" · `grouptype` = "guess" · `useattrib` = "off" · `attribname` = N · `tol` = 0.001 · `promote` = "off"

#### `/create_landing_top/primitive1` — `primitive`
- inputs: 0 ← `uniquepoints1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_landing_top/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_landing_top/delete1` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_landing_top/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `group` = 0 · `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_landing_top/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`
- parms: `group` = 1 · `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_landing_top/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribwrangle2`
- parms: `group` = 2 · `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_landing_top/attatchPtsBase` — `groupcreate`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_landing_top/merge1` — `merge`
- inputs: 0 ← `merge2`; 1 ← `attatchPtsBase`

#### `/create_landing_top/box5` — `box`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/create_landing_top/collision_geo_ucx_box_LandingTop` — `groupcreate`
- inputs: 0 ← `box5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_landing_top/merge9` — `merge` [display, render]
- inputs: 0 ← `merge1`; 1 ← `collision_geo_ucx_box_LandingTop`

#### `/create_landing_top/delete2` — `delete`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_landing_top/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_landing_top/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_POST

#### `/create_landing_top/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_landing_top/main_post_top` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/assemble_circular_stair` (31 nodes, context Sop)


#### `/assemble_circular_stair/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 3 · `order` = 4 · `divs` = 42 · `arc` = "closed" · `angle` = 0 360

#### `/assemble_circular_stair/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemble_circular_stair/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`-ch("../../stairWidth")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/assemble_circular_stair/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1.8487998247146606 1 19.901540756225586 · `t` = -0.0087935924530029297 0 9.450770378112793 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_circular_stair/delete3` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/assemble_circular_stair/box5` — `box`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.69999999999999996 0.19514590501785278 2 · `t` = 0 0.097572952508926392 4 · `divrate` = 4 4 4

#### `/assemble_circular_stair/copy2` — `copyxform`
- inputs: 0 ← `box5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy3/ncy")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../copy3/ty")` 0 · `r` = 0 ƒ`ch("../copy3/ry")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = collision_geo_ucx_box · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/assemble_circular_stair/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/assemble_circular_stair/subnet1` — `subnet`
- inputs: 0 ← `uvunwrap1`

#### `/assemble_circular_stair/merge2` — `merge`
- inputs: 0 ← `subnet1`; 1 ← `uvunwrap1`

#### `/assemble_circular_stair/copy3` — `copyxform`
- inputs: 0 ← `merge2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../numStair")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0.20000000000000001 0 · `r` = 0 7.7000000000000002 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = "" · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/assemble_circular_stair/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/assemble_circular_stair/topPts` — `groupcreate`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_circular_stair/copy4` — `copyxform`
- inputs: 0 ← `merge2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../numStair")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../copy3/ty")` 0 · `r` = 0 ƒ`ch("../copy3/ry")` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = "" · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/assemble_circular_stair/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `topPts`; 1 ← `copy4`
- parms [defaults: consensus(n=335)]: `targetgroup` = attchPts1 · `idattrib` = variant

#### `/assemble_circular_stair/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = topPts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/add1` — `add`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/assemble_circular_stair/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.050000000000000003 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/assemble_circular_stair/sweep1` — `sweep::2.0`
- inputs: 0 ← `add1`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/assemble_circular_stair/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `topPts`; 1 ← `copy4`
- parms [defaults: consensus(n=335)]: `targetgroup` = attchPts2 · `idattrib` = variant

#### `/assemble_circular_stair/delete4` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = topPts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/add2` — `add`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/assemble_circular_stair/sweep2` — `sweep::2.0`
- inputs: 0 ← `add2`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/assemble_circular_stair/merge3` — `merge`
- inputs: 0 ← `sweep1`; 1 ← `sweep2`

#### `/assemble_circular_stair/convert1` — `convert`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/assemble_circular_stair/reverse2` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/assemble_circular_stair/stairs` — `groupcreate`
- inputs: 0 ← `copy3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_circular_stair/merge1` — `merge` [display, render]
- inputs: 0 ← `reverse2`; 1 ← `stairs`; 2 ← `copy2`

#### `/assemble_circular_stair/grouprange1` — `grouprange`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/assemble_circular_stair/delete2` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/assemble_circular_stair/subnet1` (15 nodes, context Sop)


#### `/assemble_circular_stair/subnet1/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/assemble_circular_stair/subnet1/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/subnet1/add1` — `add`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/assemble_circular_stair/subnet1/resample1` — `resample`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/assemble_circular_stair/subnet1/delete3` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/subnet1/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};   " · `bindings` = 0 · `groupbindings` = 0

#### `/assemble_circular_stair/subnet1/attchPts1` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_circular_stair/subnet1/delete4` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = "2 3" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/subnet1/add2` — `add`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/assemble_circular_stair/subnet1/resample2` — `resample`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/assemble_circular_stair/subnet1/delete5` — `delete`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_circular_stair/subnet1/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `delete5`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};   " · `bindings` = 0 · `groupbindings` = 0

#### `/assemble_circular_stair/subnet1/attchPts2` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_circular_stair/subnet1/merge1` — `merge` [display, render]
- inputs: 0 ← `attchPts1`; 1 ← `attchPts2`

### Network `/create_bannister` (20 nodes, context Sop)


#### `/create_bannister/bannister_base_create` — `subnet`

#### `/create_bannister/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BCURVE1

#### `/create_bannister/create_attatchPts` — `subnet`
- inputs: 0 ← `bannister_base_create`

#### `/create_bannister/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `create_attatchPts`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_bannister/skin1` — `skin`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/create_bannister/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/create_bannister/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/create_bannister/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 ƒ`ch("../../numStair")/2` 1

#### `/create_bannister/reverse1` — `reverse`
- inputs: 0 ← `uvtransform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_bannister/merge1` — `merge`
- inputs: 0 ← `bannister_base_create`; 1 ← `reverse1`

#### `/create_bannister/transform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../stairWidth")*0.5` -0.40000000000000002 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_bannister/copy5` — `copyxform`
- inputs: 0 ← `transform3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-ch("../../stairWidth")` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = mainStairRail · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/create_bannister/normal2` — `normal` [display, render]
- inputs: 0 ← `copy5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_bannister/bannister_curve_001` — `subnet`

#### `/create_bannister/BCURVE1` — `null`
- inputs: 0 ← `bannister_curve_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_bannister/bound1` — `bound`
- inputs: 0 ← `copy5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/create_bannister/BANN_BOUND` — `null`
- inputs: 0 ← `bound1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_bannister/bound2` — `bound`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/create_bannister/bound3` — `bound`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=101)]: `orientedbbox` = "on" · `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/create_bannister/BANN_BOUND_RIGHT` — `null`
- inputs: 0 ← `bound3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_bannister/bannister_base_create` (4 nodes, context Sop)


#### `/create_bannister/bannister_base_create/bannister_detail_01` — `subnet`

#### `/create_bannister/bannister_base_create/copy3` — `copyxform` [display, render]
- inputs: 0 ← `bannister_detail_01`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../../numStair")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../../../create_colliders/STAIR_BASE_OUT", D_YSIZE)` ƒ`-bbox("../../../create_colliders/STAIR_BASE_OUT", D_ZSIZE)` · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = "" · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/create_bannister/bannister_base_create/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `copy3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/create_bannister/bannister_base_create/switch_UV_LAYOUT_ON` — `switch`
- inputs: 0 ← `copy3`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/create_bannister/bannister_base_create/bannister_detail_01` (17 nodes, context Sop)


#### `/create_bannister/bannister_base_create/bannister_detail_01/file2` — `file`
- extra files (locked/stashed data?): file2.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/gothic/stairs/bannister_details/GT_bannister_detail_001_LR_v002.bgeo.sc · `index` = ƒ`$FF-ch("f1")`

#### `/create_bannister/bannister_base_create/bannister_detail_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `file2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet2` — `subnet`
- inputs: 0 ← `groupdelete1`

#### `/create_bannister/bannister_base_create/bannister_detail_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1` — `subnet`
- inputs: 0 ← `groupdelete1`

#### `/create_bannister/bannister_base_create/bannister_detail_01/groupdelete3` — `groupdelete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_bannister/bannister_base_create/bannister_detail_01/delete2` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = bot_banPts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_bannister/bannister_base_create/bannister_detail_01/transform3` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_bannister/bannister_base_create/bannister_detail_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/delete1` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = top_banPTs · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_bannister/bannister_base_create/bannister_detail_01/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/create_bannister/bannister_base_create/bannister_detail_01/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/merge2` — `merge`
- inputs: 0 ← `fuse2`; 1 ← `fuse3`

#### `/create_bannister/bannister_base_create/bannister_detail_01/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge2`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_bannister/bannister_base_create/bannister_detail_01/merge1` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `groupdelete3`; 2 ← `attribwrangle1`

#### `/create_bannister/bannister_base_create/bannister_detail_01/OUT` — `null` [display, render]
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/GT_bannister_detail_001_LR_v002` — `rop_geometry`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../../../../create_bannister/bannister_base_create/bannister_detail_01/OUT · `sopoutput` = $JOB/bgeo/arch/gothic/stairs/bannister_details/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

### Network `/create_bannister/bannister_base_create/bannister_detail_01/subnet2` (2 nodes, context Sop)


#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet2/blast1` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0-3 · `negate` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet2/bot_banPts` — `groupcreate` [display, render]
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "259 369" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/create_bannister/bannister_base_create/bannister_detail_01/subnet1` (6 nodes, context Sop)


#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0-3 · `negate` = "on"

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "0 2" · `negate` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 3 · `srcgroup` = "p3-7 p5-1" · `dstgroup` = "p6-2 p0-4"

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = "3 6" · `dist` = 0.017452113330364227 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = "9 11 13 15" · `negate` = "off"

#### `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/top_banPTs` — `groupcreate` [display, render]
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "0 2" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/create_bannister/create_attatchPts` (5 nodes, context Sop)


#### `/create_bannister/create_attatchPts/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = bot_banPts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N` · `removegrp` = "off"

#### `/create_bannister/create_attatchPts/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_bannister/create_attatchPts/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = top_banPTs · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/create_bannister/create_attatchPts/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = `(chs("../../../numStair")-1)` · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N` · `removegrp` = "off"

#### `/create_bannister/create_attatchPts/merge1` — `merge` [display, render]
- inputs: 0 ← `delete2`; 1 ← `delete6`

### Network `/create_bannister/bannister_curve_001` (4 nodes, context Sop)


#### `/create_bannister/bannister_curve_001/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,-0.05,-0.125 0,-0.025,-0.125 0,-0.025,-0.15 0,0,-0.175 0,0.025,-0.15 0,0.05,-0.15 0,0.05,-0.125 0,0.075,-0.125 0,0.075,-0.05 0,0.1,-0.05 0,0.1,0.05 0,0.075,0.05 0,0.075,0.125 0,0.05,0.125 0,0.05,0.15 0,0.025,0.15 0,0.000528471,0.177295 0,-0.025,0.15 0,-0.025,0.125 0,-0.05,0.125 0,-0.05,-0.125 " · `close` = "on" · `order` = 2

#### `/create_bannister/bannister_curve_001/transform6` — `xform`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`-$YMIN` 0

#### `/create_bannister/bannister_curve_001/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = -0.375 0.80000001192092896 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_bannister/bannister_curve_001/transform2` — `xform` [display, render]
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 90 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

### Network `/create_stair_tread` (10 nodes, context Sop)


#### `/create_stair_tread/stair_tread_001` — `subnet`

#### `/create_stair_tread/copy2` — `copyxform`
- inputs: 0 ← `stair_tread_001`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../../numStair")` · `pack` = "on" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../../create_colliders/STAIR_BASE_OUT", D_YSIZE)` ƒ`-bbox("../../create_colliders/STAIR_BASE_OUT", D_ZSIZE)` · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = stairTreads · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/create_stair_tread/copyPt` — `subnet`
- inputs: 0 ← `copy2`

#### `/create_stair_tread/merge1` — `merge`
- inputs: 0 ← `copy2`; 1 ← `copyPt`

#### `/create_stair_tread/unpack1` — `unpack`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = * · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on"

#### `/create_stair_tread/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `unpack1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/create_stair_tread/pack1` — `pack`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "off" · `packedfragments` = "on" · `transfer_attributes` = * · `transfer_groups` = *

#### `/create_stair_tread/switch1` — `switch`
- inputs: 0 ← `merge1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_stair_tread/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = stairTreads*

#### `/create_stair_tread/stairTreads` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/create_stair_tread/stair_tread_001` (7 nodes, context Sop)


#### `/create_stair_tread/stair_tread_001/subnet1` — `subnet`

#### `/create_stair_tread/stair_tread_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = 3 · `grouptype` = "points" · `offset` = 0.012 · `filletshape` = "round" · `divisions` = 1

#### `/create_stair_tread/stair_tread_001/switch1` — `switch`
- inputs: 0 ← `subnet1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_stair_tread/stair_tread_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`-ch("../../../stairWidth")` · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_stair_tread/stair_tread_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/create_stair_tread/stair_tread_001/transform1` — `xform`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_stair_tread/stair_tread_001/transform2` — `xform` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/create_stair_tread/stair_tread_001/subnet1` (3 nodes, context Sop)


#### `/create_stair_tread/stair_tread_001/subnet1/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0.05,0,0 0.05,0.15,0 0,0.15,0 0,0.2,0 0.4,0.2,0 " · `close` = "off"

#### `/create_stair_tread/stair_tread_001/subnet1/transform8` — `xform`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=3618)]: `t` = -0.05000000074505806 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_stair_tread/stair_tread_001/subnet1/edit9` — `edit` [display, render]
- inputs: 0 ← `transform8`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 4 · `grouptype` = "points" · `t` = 0.050000011920928955 0 0 · `s` = 1 1 1 · `p` = 0.34999999403953552 0.20000000298023224 0 · `leadislandhint` = 4 · `distmetric` = "surface"

### Network `/create_stair_tread/copyPt` (9 nodes, context Sop)


#### `/create_stair_tread/copyPt/unpack1` — `unpack`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = * · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on"

#### `/create_stair_tread/copyPt/delete1` — `delete`
- inputs: 0 ← `unpack1`
- parms [defaults: consensus(n=3347)]: `group` = "stairTreads`(chs("../../copy2/ncy")-1)` " · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stair_tread/copyPt/topLast` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/create_stair_tread/copyPt/delete2` — `delete`
- inputs: 0 ← `topLast`
- parms [defaults: consensus(n=3347)]: `group` = topLast · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_stair_tread/copyPt/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/create_stair_tread/copyPt/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_stair_tread/copyPt/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};   " · `bindings` = 0 · `groupbindings` = 0

#### `/create_stair_tread/copyPt/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/create_stair_tread/copyPt/attatchPtStairLast` — `groupcreate` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/assemble_straight_stair` (26 nodes, context Sop)


#### `/assemble_straight_stair/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIR_LANDING_BASE

#### `/assemble_straight_stair/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIR_COLL_OUT

#### `/assemble_straight_stair/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIR_TREAD

#### `/assemble_straight_stair/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BANNISTER_OUT

#### `/assemble_straight_stair/merge1` — `merge`
- inputs: 0 ← `object_merge7`; 1 ← `object_merge4`; 2 ← `object_merge6`

#### `/assemble_straight_stair/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_POST

#### `/assemble_straight_stair/POSTS_IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_straight_stair/merge7` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `POSTS_IN`

#### `/assemble_straight_stair/merge4` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge7`

#### `/assemble_straight_stair/switch_ADD_BOTTOM_LANDING` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/assemble_straight_stair/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIR_TREAD

#### `/assemble_straight_stair/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `merge7`; 1 ← `object_merge9`
- parms [defaults: consensus(n=335)]: `sourcegrouptype` = "prims" · `targetgroup` = attatchPtStairLast · `idattrib` = variant

#### `/assemble_straight_stair/delete3` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = main_post · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_straight_stair/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = "mainPost0 mainPost1 main_post main_post_bottom attatchPtStairLast"

#### `/assemble_straight_stair/main_post_top` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_straight_stair/delete2` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = main_post · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/assemble_straight_stair/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = stair_landing_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_straight_stair/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/assemble_straight_stair/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/assemble_straight_stair/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/assemble_straight_stair/landing_attach` — `groupcreate`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/assemble_straight_stair/merge8` — `merge`
- inputs: 0 ← `main_post_top`; 1 ← `delete2`; 2 ← `landing_attach`

#### `/assemble_straight_stair/LANDING_BASE` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_straight_stair/merge6` — `merge`
- inputs: 0 ← `merge4`; 1 ← `LANDING_BASE`

#### `/assemble_straight_stair/switch_ADD_TOP_LANDING` — `switch`
- inputs: 0 ← `switch_ADD_BOTTOM_LANDING`; 1 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/assemble_straight_stair/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `switch_ADD_TOP_LANDING`
- parms [defaults: consensus(n=1061)]: `group1` = seam1

### Network `/assemble_multi_stair` (38 nodes, context Sop)


#### `/assemble_multi_stair/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIR_LANDING_TOP

#### `/assemble_multi_stair/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../ASSEMBLE_OUT1

#### `/assemble_multi_stair/unpack1` — `unpack`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = "" · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on"

#### `/assemble_multi_stair/null1` — `null`
- inputs: 0 ← `unpack1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_multi_stair/delete8` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = landing_attach · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge4`; 1 ← `delete8`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/assemble_multi_stair/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = attatchPtsBase · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/transform1` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemble_multi_stair/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` ƒ`ch("../../create_colliders/box1/sizey")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemble_multi_stair/delete3` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/transform7` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../PT1", D_X)` ƒ`centroid("../PT1", D_Y)` ƒ`centroid("../PT1", D_Z)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemble_multi_stair/PT1` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_multi_stair/PT2` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_multi_stair/PT3` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_multi_stair/transform8` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../PT2", D_X)` ƒ`centroid("../PT2", D_Y)` ƒ`centroid("../PT2", D_Z)` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/assemble_multi_stair/mirror1` — `mirror`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/assemble_multi_stair/reverse1` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/assemble_multi_stair/merge6` — `merge`
- inputs: 0 ← `transform7`; 1 ← `null1`

#### `/assemble_multi_stair/switch1` — `switch`
- inputs: 0 ← `null1`; 1 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../addLeft")`

#### `/assemble_multi_stair/reverse2` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = stairTreads · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/assemble_multi_stair/delete10` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_ucx_box* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/merge3` — `merge`
- inputs: 0 ← `delete10`; 1 ← `switch1`

#### `/assemble_multi_stair/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../addRight")`

#### `/assemble_multi_stair/merge4` — `merge`
- inputs: 0 ← `transform8`; 1 ← `switch2`

#### `/assemble_multi_stair/switch3` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../addBack")`

#### `/assemble_multi_stair/merge1` — `merge`
- inputs: 0 ← `switch3`; 1 ← `copytopoints1`

#### `/assemble_multi_stair/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/assemble_multi_stair/STAIR_MOD_02` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/assemble_multi_stair/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../STAIR_MOD_02

#### `/assemble_multi_stair/delete6` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_ucx_box* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/assemble_multi_stair/connect_and_partition1` — `AOD::connect_and_partition::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `groupdelete1`
- parms: `groupName` = collision_geo_ucx_box

#### `/assemble_multi_stair/delete7` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_ucx_box* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/assemble_multi_stair/attribdelete1` — `attribdelete`
- inputs: 0 ← `connect_and_partition1`
- parms: `ptdel` = class · `dtldel` = *

#### `/assemble_multi_stair/merge2` — `merge`
- inputs: 0 ← `delete7`; 1 ← `attribdelete1`

#### `/assemble_multi_stair/delete9` — `delete`
- inputs: 0 ← `STAIR_MOD_02`
- parms [defaults: consensus(n=3347)]: `group` = main_post_bottom · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/create_posts` (26 nodes, context Sop)


#### `/create_posts/post_create1` — `subnet`

#### `/create_posts/switch1` — `switch`
- inputs: 0 ← `post_create1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/create_posts/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/create_posts/POST_OUT` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_posts/bound1` — `bound`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/create_posts/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_posts/POST_BOUND_OUT` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_posts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../create_bannister/BANN_BOUND_RIGHT

#### `/create_posts/delete2` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = 5 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_posts/transform2` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 0 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN`

#### `/create_posts/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_posts/mirror1` — `mirror`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/create_posts/transform3` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_posts/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `transform3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_posts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../POST_OUT

#### `/create_posts/MAIN_POST_IN` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_posts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `MAIN_POST_IN`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_posts/connect_and_partition1` — `AOD::connect_and_partition::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `copytopoints1`
- parms: `groupName` = mainPost

#### `/create_posts/transform4` — `xform`
- inputs: 0 ← `connect_and_partition1`
- parms [defaults: consensus(n=3618)]: `group` = "mainPost0 mainPost1" · `t` = 0 0 ƒ`bbox("../MAIN_POST_IN", D_XSIZE)*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_posts/mainPostFront` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_posts/transform6` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_posts/transform5` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `group` = "mainPost0 mainPost1" · `t` = 0 0 ƒ`bbox("../../STAIR_LANDING_BASE", D_ZSIZE)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_posts/mainPostBack` — `groupcreate`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_posts/merge1` — `merge`
- inputs: 0 ← `mainPostFront`; 1 ← `mainPostBack`

#### `/create_posts/main_post_bottom` — `groupcreate` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_posts/object_merge3` — `object_merge` [template]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../STAIR_LANDING_BASE

### Network `/create_posts/post_create1` (6 nodes, context Sop)


#### `/create_posts/post_create1/box4` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.40000000000000002 1.5 0.39999999105930328 · `t` = 0 0.75 0.60000002384185791 · `divrate` = 4 4 4

#### `/create_posts/post_create1/transform2` — `xform`
- inputs: 0 ← `box4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/create_posts/post_create1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_posts/post_create1/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `rect_center0` = 0.49976933002471924 0.57164359837770462 · `rect_size0` = 0.97791993618011475 0.83264921605587006

#### `/create_posts/post_create1/normal3` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_posts/post_create1/main_post` — `groupcreate` [display, render]
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

## Code (wrangles, Python, multi-line strings) in full
