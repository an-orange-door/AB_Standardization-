# BusStopGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.BusStopGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/BusStopGenerator_2.0/AB_8_8Sop_1BusStopGenerator_8_82.0`
- operator: `AB::BusStopGenerator::2.0` label "AB Bus Stops"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ViewerStateName.orig`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 162
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `uv_layout_on` "UV Layouy" toggle · default `0`
- `lightmaps_on` "Light Maps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `tool_mode_on` "Tool Mode" toggle · default `0`
- `BusStopOptions` "Bus Stop Options" label · default `Bus Stop Options`
- `cus_stop_width` "Bus Stop Width" float · default `3` · range `0.1 10`
- `cus_stop_depth` "Bus Stop Depth" float · default `2` · range `0.1! 10`
- `bus_stop_height` "Bus Stop Height" float · default `2.3` · range `1.5 4` · help: Height of the support posts. The roof sits on top of them.
- `bus_stop_roof_thick` "Roof Thickness" float · default `0.1` · range `0 10`
- `bus_stop_roof_overhang` "Roof Overhang Amount" float · default `1` · range `0 10`
- `bus_stop_roof_topinset` "Top Detail Inset" float · default `0.2` · range `0.001 1`
- `bus_stop_roof_top_det_height` "Top Detail Height" float · default `0.2` · range `1e-05 1`
- `bus_stop_top_det_bev` "Top Detail Bevel" float · default `0.2` · range `0! 1`
- `bench_height1` "Bench Height" float · default `0.45` · range `0 4`
- `bench_width_adjust` "Adjust Bench Width" float · default `0` · range `-2 4`
- `bench_top_height` "Bench Top Height" float · default `0.5` · range `0.001! 1`
- `bus_stop_bench_slats` "Number of Top Slats" integer · default `3` · range `1! 10`
- `bus_stop_bench_slats_thick` "Slat Depth" float · default `0.035` · range `0.0001! 1`
- `bus_stopadd_sign` "Add Sign" toggle · default `1`
- `sign_object` "Sign Object" oppath · default `` · hidewhen `{ bus_stopadd_sign != 1 }`
- `sepparm4` "" separator · default ``
- `labelparm4` "Colors" label · default ``
- `bus_stop_metal` "Metal" color size 3 · default `0.025 0.025 0.025` · range `0 1`
- `bus_stop_top_inset_color` "Top Detail" color size 3 · default `1 0.5 0` · range `0 1`
- `bus_stop_glass` "Glass" color size 3 · default `0 1 1` · range `0 1`
- `bus_stop_bench_seat` "Bench Seat" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `bus_stop_bench_top` "Bench Top" color size 3 · default `1 0.5 0` · range `0 1`

## Node type census

`groupcreate` 26, `xform` 16, `delete` 15, `merge` 12, `polyextrude::2.0` 12, `subnet` 7, `null` 7, `output` 7, `knife` 6, `color` 5, `groupdelete` 5, `switch` 5, `grid` 4, `bound` 4, `principledshader::2.0` 4, `copytopoints::2.0` 3, `box` 3, `attribwrangle` 2, `normal` 2, `uvunwrap` 2, `uvlayout::3.0` 2, `polybevel::3.0` 1, `reverse` 1, `facet` 1, `primitive` 1, `fuse::2.0` 1, `object_merge` 1, `attribcopy` 1, `matnet` 1, `material` 1, `uvquickshade` 1, `attribdelete` 1, `name` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/CreateBusStop` — `subnet`

#### `/ZoneNames` — `name`
- inputs: 0 ← `CreateBusStop`
- comment: Material zones (s@name) from the material groups
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `numnames` = 4 · `group1` = SP_metal · `name1` = BusStopMetal · `group2` = SP_glass · `name2` = BusStopGlass · `group3` = SP_benchTop · `name3` = BenchTop · `group4` = SP_benchBase · `name4` = BenchBase

#### `/BUS_STOP_OUT` — `null`
- inputs: 0 ← `ZoneNames`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `BUS_STOP_OUT`
- parms: `g0` = 0

#### `/switch_VIS_UVS` — `switch`
- inputs: 0 ← `BUS_STOP_OUT`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uv")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_VIS_UVS`
- parms: `vtxdel` = Cd

#### `/switch_COLOR_OFF` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `switch_VIS_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output` — `output` [display, render]
- inputs: 0 ← `switch_COLOR_OFF`
- parms: `outputidx` = 0

### Network `/CreateBusStop` (76 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateBusStop/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../../cus_stop_width")` ƒ`ch("../../cus_stop_depth")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateBusStop/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `grid1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBusStop/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.2 0.2 ƒ`ch("../../bus_stop_height")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateBusStop/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBusStop/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = " 0 1" · `idattrib` = variant

#### `/CreateBusStop/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.2 0.1 ƒ`ch("../../bus_stop_height")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateBusStop/transform2` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBusStop/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "2 3" · `idattrib` = variant

#### `/CreateBusStop/knife1` — `knife`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBusStop/insideLeft` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateBusStop/frontLeft` — `groupcreate`
- inputs: 0 ← `insideLeft`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBusStop/knife2` — `knife`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBusStop/insideRight` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateBusStop/frontRight` — `groupcreate`
- inputs: 0 ← `insideRight`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBusStop/merge4` — `merge`
- inputs: 0 ← `frontLeft`; 1 ← `frontRight`

#### `/CreateBusStop/postRear` — `groupcreate`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/knife4` — `knife`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBusStop/insideLeft1` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/CreateBusStop/backLeft` — `groupcreate`
- inputs: 0 ← `insideLeft1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateBusStop/knife3` — `knife`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBusStop/insideRight1` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/CreateBusStop/backRight` — `groupcreate`
- inputs: 0 ← `insideRight1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateBusStop/merge5` — `merge`
- inputs: 0 ← `backLeft`; 1 ← `backRight`

#### `/CreateBusStop/group5` — `groupcreate`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateBusStop/merge1` — `merge`
- inputs: 0 ← `postRear`; 1 ← `group5`

#### `/CreateBusStop/group1` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBusStop/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../bus_stop_roof_thick")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/bound1` — `bound`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.05 0 0.05 · `maxpad` = 0.05 0 0.05

#### `/CreateBusStop/create_details` — `subnet`

#### `/CreateBusStop/null1` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBusStop/bus_stop_met2` — `groupcreate`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/group2` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBusStop/transform3` — `xform`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3618)]: `group` = group2 · `t` = 0 0 ƒ`ch("../../bus_stop_roof_overhang")0000000000000004` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBusStop/group3` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateBusStop/bus_stop_met1` — `groupcreate`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0 · `inset` = ƒ`ch("../../bus_stop_roof_topinset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../bus_stop_roof_top_det_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/CreateBusStop/delete2` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeSide1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = ƒ`ch("../../bus_stop_top_det_bev")` · `filletshape` = "round" · `divisions` = 1

#### `/CreateBusStop/bus_stop_top_det` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/merge3` — `merge`
- inputs: 0 ← `bus_stop_met1`; 1 ← `bus_stop_top_det`

#### `/CreateBusStop/merge2` — `merge`
- inputs: 0 ← `create_details`; 1 ← `bus_stop_met2`; 2 ← `merge3`

#### `/CreateBusStop/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "backRight extrude* group* inside* front* back*"

#### `/CreateBusStop/color1` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `group` = bus_stop_met* · `class` = 3 · `color` = ƒ`ch("../../bus_stop_metalr")` ƒ`ch("../../bus_stop_metalg")` ƒ`ch("../../bus_stop_metalb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBusStop/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = bus_stop_top_det · `class` = 3 · `color` = ƒ`ch("../../bus_stop_top_inset_colorr")` ƒ`ch("../../bus_stop_top_inset_colorg")` ƒ`ch("../../bus_stop_top_inset_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBusStop/delete3` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "backLeft frontLeft" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/delete4` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "backRight frontRight" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/delete5` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "insideLeft insideRight" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/bound2` — `bound`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=101)]: `minpad` = 0 -0.2 0 · `maxpad` = 0 -0.2 0

#### `/CreateBusStop/bound3` — `bound`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=101)]: `minpad` = 0 -0.2 0 · `maxpad` = 0 -0.2 0

#### `/CreateBusStop/bound4` — `bound`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=101)]: `minpad` = 0 -0.2 0 · `maxpad` = 0 -0.2 0

#### `/CreateBusStop/BBOX_O1` — `null`
- inputs: 0 ← `bound4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBusStop/BBOX_O2` — `null`
- inputs: 0 ← `bound2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBusStop/BBOX_O3` — `null`
- inputs: 0 ← `bound3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBusStop/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = bus_stop_glass · `class` = 3 · `color` = ƒ`ch("../../bus_stop_glassr")` ƒ`ch("../../bus_stop_glassg")` ƒ`ch("../../bus_stop_glassb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBusStop/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = bench_seat · `class` = 3 · `color` = ƒ`ch("../../bus_stop_bench_seatr")` ƒ`ch("../../bus_stop_bench_seatg")` ƒ`ch("../../bus_stop_bench_seatb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBusStop/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = bench_top · `class` = 3 · `color` = ƒ`ch("../../bus_stop_bench_topr")` ƒ`ch("../../bus_stop_bench_topg")` ƒ`ch("../../bus_stop_bench_topb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBusStop/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ƒ`chsop("../../objpath1")`

#### `/CreateBusStop/delete7` — `delete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=3347)]: `group` = attach_sign · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `delete7`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateBusStop/transform4` — `xform`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.5948495864868164 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/merge6` — `merge`
- inputs: 0 ← `color5`; 1 ← `transform5`

#### `/CreateBusStop/switch1` — `switch`
- inputs: 0 ← `color5`; 1 ← `merge6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../bus_stopadd_sign")`

#### `/CreateBusStop/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBusStop/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateBusStop/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateBusStop/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/CreateBusStop/create_light_map` — `subnet`
- inputs: 0 ← `switch3`

#### `/CreateBusStop/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `create_light_map`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../lightmaps_on")`

#### `/CreateBusStop/final_grouping` — `subnet`
- inputs: 0 ← `switch4`

#### `/CreateBusStop/normal2` — `normal`
- inputs: 0 ← `final_grouping`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateBusStop/material1` — `material`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=77)]: `num_materials` = 4 · `group1` = SP_benchBase · `shop_materialpath1` = ../mats/SP_benchBase · `group2` = SP_benchTop · `shop_materialpath2` = ../mats/SP_benchTop · `group3` = SP_glass · `shop_materialpath3` = ../mats/SP_glass · `group4` = SP_metal · `shop_materialpath4` = ../mats/SP_metal

#### `/CreateBusStop/OUT` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateBusStop/mats` — `matnet`

### Network `/CreateBusStop/create_details` (26 nodes, context Sop)


#### `/CreateBusStop/create_details/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "yz" · `size` = ƒ`bbox("../../BBOX_O1", D_ZSIZE)` ƒ`bbox("../../BBOX_O1", D_YSIZE)` · `t` = ƒ`centroid("../../BBOX_O1", D_X)` ƒ`centroid("../../BBOX_O1", D_Y)` ƒ`centroid("../../BBOX_O1", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateBusStop/create_details/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "yz" · `size` = ƒ`bbox("../../BBOX_O2", D_ZSIZE)` ƒ`bbox("../../BBOX_O2", D_YSIZE)` · `t` = ƒ`centroid("../../BBOX_O2", D_X)` ƒ`centroid("../../BBOX_O2", D_Y)` ƒ`centroid("../../BBOX_O2", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateBusStop/create_details/merge6` — `merge`
- inputs: 0 ← `grid2`; 1 ← `grid3`

#### `/CreateBusStop/create_details/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../../BBOX_O3", D_XSIZE)` ƒ`bbox("../../BBOX_O3", D_YSIZE)` · `t` = ƒ`centroid("../../BBOX_O3", D_X)` ƒ`centroid("../../BBOX_O3", D_Y)` ƒ`centroid("../../BBOX_O3", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 5

#### `/CreateBusStop/create_details/transform4` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../polyextrude6/dist")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/reverse1` — `reverse`
- inputs: 0 ← `transform4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateBusStop/create_details/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/merge7` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `polyextrude5`

#### `/CreateBusStop/create_details/delete7` — `delete`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/create_details/polyextrude6` — `polyextrude::2.0` [template]
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/transform5` — `xform`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../polyextrude6/dist")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/transform6` — `xform`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polyextrude6/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/transform9` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../polyextrude7/dist")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/transform8` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../polyextrude8/dist")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/transform7` — `xform`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../polyextrude9/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/merge8` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform8`; 2 ← `transform7`

#### `/CreateBusStop/create_details/bus_stop_glass` — `groupcreate`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/create_details/create_bench` — `subnet`
- inputs: 0 ← `transform7`

#### `/CreateBusStop/create_details/bus_stop_met3` — `groupcreate`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/create_details/sign_attatch_pt` — `subnet`
- inputs: 0 ← `transform7`

#### `/CreateBusStop/create_details/merge9` — `merge`
- inputs: 0 ← `bus_stop_glass`; 1 ← `create_bench`; 2 ← `bus_stop_met3`; 3 ← `sign_attatch_pt`

#### `/CreateBusStop/create_details/output0` — `output` [display, render]
- inputs: 0 ← `merge9`
- parms: `outputidx` = 0

### Network `/CreateBusStop/create_details/create_bench` (14 nodes, context Sop)


#### `/CreateBusStop/create_details/create_bench/delete8` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/create_details/create_bench/knife5` — `knife`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateBusStop/create_details/create_bench/box3` — `box`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateBusStop/create_details/create_bench/delete9` — `delete`
- inputs: 0 ← `box3`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/create_details/create_bench/transform10` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBusStop/create_details/create_bench/knife6` — `knife`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0.2 0 · `dir` = 0 1 0

#### `/CreateBusStop/create_details/create_bench/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.75 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/create_bench/transform11` — `xform`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../../bench_height1")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBusStop/create_details/create_bench/transform1` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `group` = 4 · `t` = ƒ`ch("../../../../bench_width_adjust")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateBusStop/create_details/create_bench/bench_seat` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/create_details/create_bench/create_top` — `subnet`
- inputs: 0 ← `transform1`

#### `/CreateBusStop/create_details/create_bench/merge1` — `merge`
- inputs: 0 ← `bench_seat`; 1 ← `create_top`

#### `/CreateBusStop/create_details/create_bench/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CreateBusStop/create_details/create_bench/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateBusStop/create_details/create_bench/create_top` (10 nodes, context Sop)


#### `/CreateBusStop/create_details/create_bench/create_top/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/create_details/create_bench/create_top/transform2` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.1 0 · `r` = 0 0 0 · `s` = 1 1 0.1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CreateBusStop/create_details/create_bench/create_top/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../bench_top_height")` · `inset` = 0 · `divs` = ƒ`ch("../../../../../bus_stop_bench_slats")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/create_bench/create_top/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/CreateBusStop/create_details/create_bench/create_top/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/create_details/create_bench/create_top/facet1` — `facet`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateBusStop/create_details/create_bench/create_top/primitive1` — `primitive`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=73)]: `s` = 1 0.9 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateBusStop/create_details/create_bench/create_top/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../bus_stop_bench_slats_thick")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateBusStop/create_details/create_bench/create_top/bench_top` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/create_details/create_bench/create_top/output0` — `output` [display, render]
- inputs: 0 ← `bench_top`
- parms: `outputidx` = 0

### Network `/CreateBusStop/create_details/sign_attatch_pt` (4 nodes, context Sop)


#### `/CreateBusStop/create_details/sign_attatch_pt/transform1` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../polyextrude4/inset")*0.75` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBusStop/create_details/sign_attatch_pt/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateBusStop/create_details/sign_attatch_pt/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = @N={0.0,0.0,1.0}; · `bindings` = 0 · `groupbindings` = 0

#### `/CreateBusStop/create_details/sign_attatch_pt/attach_sign` — `groupcreate` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

### Network `/CreateBusStop/create_light_map` (4 nodes, context Sop)


#### `/CreateBusStop/create_light_map/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/CreateBusStop/create_light_map/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/CreateBusStop/create_light_map/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/CreateBusStop/create_light_map/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/CreateBusStop/final_grouping` (15 nodes, context Sop)


#### `/CreateBusStop/final_grouping/null2` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBusStop/final_grouping/delete8` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = bench_seat · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/final_grouping/delete9` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = bench_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/final_grouping/delete10` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = bus_stop_glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/final_grouping/delete11` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = "bus_stop_met1 bus_stop_met2 bus_stop_met3 bus_stop_top_det postRear" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBusStop/final_grouping/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBusStop/final_grouping/SP_benchBase` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/final_grouping/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBusStop/final_grouping/SP_benchTop` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/final_grouping/groupdelete4` — `groupdelete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBusStop/final_grouping/SP_glass` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/final_grouping/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateBusStop/final_grouping/SP_metal` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBusStop/final_grouping/merge7` — `merge` [display, render]
- inputs: 0 ← `SP_benchBase`; 1 ← `SP_benchTop`; 2 ← `SP_glass`; 3 ← `SP_metal`

#### `/CreateBusStop/final_grouping/output0` — `output`
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/CreateBusStop/mats` (4 nodes, context Vop)


#### `/CreateBusStop/mats/SP_benchBase` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePackedColor` = "on" · `rough` = 0.7 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateBusStop/mats/SP_benchTop` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePackedColor` = "on" · `rough` = 0.7 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateBusStop/mats/SP_glass` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePackedColor` = "on" · `rough` = 0.7 · `transparency` = 0.9 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateBusStop/mats/SP_metal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePackedColor` = "on" · `rough` = 0.7 · `metallic` = 1 · `transparency` = 0.9 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
