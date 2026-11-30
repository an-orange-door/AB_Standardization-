# SolarPanelGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.SolarPanelGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/SolarPanelGenerator_3.0/AB_8_8Sop_1SolarPanelGenerator_8_83.0`
- operator: `AB::SolarPanelGenerator::3.0` label "AB Solar Panel"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 96
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `PropTypeToolMode` "Prop Type" integer · default `0` · range `0! 10` · hidewhen `{ ToolModeOn != 1 }`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `uv_layout_on` "UV Layout" toggle · default `0`
- `light_map_uvs` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `mainpanel_width` "Main Panel Width" float · default `3` · range `0 10`
- `mainpanel_height` "Main Panel Height" float · default `1` · range `0 10`
- `mainpanel_depth` "Main Panel Depth" float · default `0.05` · range `0.0001 0.1`
- `num_of_legs` "Number of Legs" integer · default `6` · range `2! 10`
- `panel_angle` "Panel Angle" integer · default `35` · range `0 55`
- `main_panel_divisions` "Main Panel Divisions" integer · default `5` · range `1! 50`
- `main_panel_divisions2` "Second Panel Divisions" integer · default `5` · range `1! 50`
- `cols` "Solar Panel Div Vert." integer · default `4` · range `1! 50`
- `rows` "Solar Panel Div Horiz." integer · default `4` · range `1! 50`

## Node type census

`xform` 14, `null` 7, `principledshadercore` 6, `delete` 5, `polyextrude::2.0` 4, `primitive` 4, `copytopoints::2.0` 4, `merge` 4, `output` 4, `switch` 4, `subnet` 3, `grid` 3, `facet` 3, `normal` 3, `reverse` 3, `object_merge` 3, `fuse::2.0` 2, `groupcreate` 2, `color` 2, `uvunwrap` 2, `uvlayout::3.0` 2, `bound` 1, `attribwrangle` 1, `line` 1, `resample` 1, `box` 1, `boolean::2.0` 1, `matnet` 1, `material` 1, `attribcopy` 1, `uvquickshade` 1, `attribdelete` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/create_solar_panels` — `subnet`

#### `/SOLAR_OUT` — `null`
- inputs: 0 ← `create_solar_panels`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `SOLAR_OUT`
- parms: `g0` = 0

#### `/vis_uv` — `switch`
- inputs: 0 ← `SOLAR_OUT`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uvs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `vis_uv`
- parms: `vtxdel` = Cd

#### `/switch3` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `vis_uv`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/create_solar_panels` (61 nodes, context Sop)

- network boxes: `__netbox1`

#### `/create_solar_panels/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../mainpanel_width")` ƒ`ch("../../mainpanel_height")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = ƒ`ch("../../main_panel_divisions")`

#### `/create_solar_panels/GRID_OUT` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_solar_panels/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `GRID_OUT`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.058999999999999997 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_solar_panels/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_solar_panels/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_solar_panels/transform1` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_solar_panels/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../PAN_SIZE", D_XSIZE)` ƒ`bbox("../PAN_SIZE", D_ZSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../main_panel_divisions2")` · `cols` = 2

#### `/create_solar_panels/PAN_SIZE` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_solar_panels/facet1` — `facet`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/create_solar_panels/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1.2 0.95999999999999996 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_solar_panels/normal1` — `normal`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_solar_panels/primitive2` — `primitive`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_solar_panels/fuse1` — `fuse::2.0`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_solar_panels/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `primitive1`; 1 ← `fuse1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_solar_panels/delete3` — `delete`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_solar_panels/transform2` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_solar_panels/PAN_SIZE1` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_solar_panels/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../PAN_SIZE1", D_XSIZE)` ƒ`bbox("../PAN_SIZE1", D_YSIZE)` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../rows")` · `cols` = ƒ`ch("../../cols")`

#### `/create_solar_panels/transform3` — `xform`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.69999999999999996 2 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_solar_panels/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_solar_panels/transform4` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../polyextrude2/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_solar_panels/scalePts` — `groupcreate`
- inputs: 0 ← `grid3`; 1 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_solar_panels/transform5` — `xform`
- inputs: 0 ← `scalePts`
- parms [defaults: consensus(n=3618)]: `group` = scalePts · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.3 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_solar_panels/facet2` — `facet`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/create_solar_panels/primitive3` — `primitive`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=73)]: `s` = 0.90600000000000003 0.90600000000000003 0.90600000000000003 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_solar_panels/facet3` — `facet`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/create_solar_panels/reverse1` — `reverse`
- inputs: 0 ← `facet3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_solar_panels/normal2` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_solar_panels/primitive4` — `primitive`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = "" · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/create_solar_panels/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/create_solar_panels/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PANEL_GRID_OUT

#### `/create_solar_panels/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `primitive3`; 1 ← `object_merge2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_solar_panels/reverse2` — `reverse`
- inputs: 0 ← `copytopoints2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_solar_panels/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GRID_OUT

#### `/create_solar_panels/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../../mainpanel_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/create_solar_panels/reverse3` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/create_solar_panels/color2` — `color`
- inputs: 0 ← `reverse3`
- parms: `class` = 3 · `color` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_solar_panels/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_solar_panels/color1` — `color`
- inputs: 0 ← `polyextrude3`
- parms: `class` = 3 · `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_solar_panels/merge1` — `merge`
- inputs: 0 ← `color2`; 1 ← `color1`

#### `/create_solar_panels/PANEL_GRID_OUT` — `null`
- inputs: 0 ← `fuse2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_solar_panels/bound1` — `bound`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 10 10 10

#### `/create_solar_panels/transform13` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/cutter` — `groupcreate`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_solar_panels/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `cutter`

#### `/create_solar_panels/transform6` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = ƒ`ch("../../panel_angle")` 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/CUTER` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_solar_panels/delete5` — `delete`
- inputs: 0 ← `CUTER`
- parms [defaults: consensus(n=3347)]: `group` = cutter · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_solar_panels/create_legs` — `subnet`

#### `/create_solar_panels/LEGS_OUT` — `null`
- inputs: 0 ← `create_legs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_solar_panels/merge3` — `merge`
- inputs: 0 ← `delete5`; 1 ← `LEGS_OUT`

#### `/create_solar_panels/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/create_solar_panels/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3"

#### `/create_solar_panels/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/create_solar_panels/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/create_solar_panels/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../light_map_uvs")`

#### `/create_solar_panels/normal3` — `normal`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/create_solar_panels/transform7` — `xform`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/material1` — `material`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/create_solar_panels/output0` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/create_solar_panels/mats` — `matnet`

### Network `/create_solar_panels/create_legs` (17 nodes, context Sop)


#### `/create_solar_panels/create_legs/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../mainpanel_width")*0.8` · `points` = 2 · `order` = 4

#### `/create_solar_panels/create_legs/transform7` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/create_solar_panels/create_legs/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform7`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/create_solar_panels/create_legs/resample1` — `resample`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../../num_of_legs")`

#### `/create_solar_panels/create_legs/transform8` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../box1/sizey")` ƒ`-(ch("../../../mainpanel_height")*0.25)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/create_legs/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.10000000000000001 1 0.10000000000000001 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/create_solar_panels/create_legs/transform10` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/create_legs/transform9` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/create_legs/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `transform9`; 1 ← `transform8`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_solar_panels/create_legs/transform11` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../box1/sizey")` ƒ`(ch("../../../mainpanel_height")*0.25)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_solar_panels/create_legs/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform9`; 1 ← `transform11`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/create_solar_panels/create_legs/merge3` — `merge`
- inputs: 0 ← `copytopoints4`; 1 ← `copytopoints3`

#### `/create_solar_panels/create_legs/transform12` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 2 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0

#### `/create_solar_panels/create_legs/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CUTER

#### `/create_solar_panels/create_legs/delete4` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = cutter · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/create_solar_panels/create_legs/boolean1` — `boolean::2.0` [display, render]
- inputs: 0 ← `transform12`; 1 ← `delete4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/create_solar_panels/create_legs/output0` — `output`
- inputs: 0 ← `boolean1`
- parms: `outputidx` = 0

### Network `/create_solar_panels/create_light_map` (4 nodes, context Sop)


#### `/create_solar_panels/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/create_solar_panels/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/create_solar_panels/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/create_solar_panels/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/create_solar_panels/mats` (6 nodes, context Vop)


#### `/create_solar_panels/mats/RP_1` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_solar_panels/mats/RP_2` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_solar_panels/mats/RP_3` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_solar_panels/mats/RP_4` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_solar_panels/mats/RP_5` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/create_solar_panels/mats/RP_6` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

## Code (wrangles, Python, multi-line strings) in full
