# ExtendedSweep 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.ExtendedSweep.2.0.hda`
- extracted: `C:/abtmp/mx/ExtendedSweep_2.0/AB_8_8Sop_1ExtendedSweep_8_82.0`
- operator: `AOD::extended_sweep::2.0` label "Extended Sweep"
- inputlabel 1 Cross Section
- inputlabel 2 Backbone
- inputlabel 3 Reference Points
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `CreateScript`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 90
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Sweep** (`stdswitcher`)
  - `normalize` "normalize X Section" toggle · default `1` · range `0 1`
  - `cluv` "Closed uv" toggle · default `1` · range `0 1`
  - `douv` "Show UV Map" toggle · default `1` · range `0 1`
  - `angle` "Angle Fix" toggle · default `on` · range `0 1`
  - `noflip` "Fix Flipping" toggle · default `off` · range `0 1`
  - `skipcoin` "Remove Coincident Points on Path" toggle · default `on` · range `0 1`
  - `aimatref` "Aim at Reference Points" toggle · default `off` · range `0 1`
  - `scale` "Scale" float · default `1` · range `-5 5`
  - `roll` "Roll" float · default `0` · range `0 360`
  - `nameType` "name type" integer · default `0` · range `0 10` · menu: 0 `0` Profile Name, 1 `1` Custom Name, 2 `2` No Name
  - `name` "name" string · default `sweep` · range `0 1` · disablewhen `{ nameType != 1 }`
  - `type` "Add Normals to" ordinal · default `typevertex` · menu: 0 `typepoint` Points, 1 `typevertex` Vertices, 2 `typeprim` Primitives, 3 `typedetail` Detail
  - `cuspangle` "Cusp Angle" float · default `33` · range `0! 180!`
  - `method` "Weighting Method" integer · default `1` · range `0! 2!` · menu: 0 `uniform` Each Vertex Equally, 1 `angle` By Vertex Angle, 2 `area` By Face Area

## Node type census

`null` 13, `group` 11, `object_merge` 10, `delete` 9, `switch` 8, `xform` 4, `texture` 4, `subnet` 4, `copy` 3, `convert` 3, `merge` 2, `uvtransform::2.0` 2, `uvtransform` 2, `sweep` 2, `join` 1, `fuse` 1, `attribcreate` 1, `uvquickshade` 1, `attribdelete` 1, `groupdelete` 1, `grouprange` 1, `uvunwrap` 1, `ends` 1, `polyframe` 1, `normal` 1, `attribpromote` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (37 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/profile` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete11` — `delete`
- inputs: 0 ← `profile`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/switch9` — `switch`
- inputs: 0 ← `profile`; 1 ← `delete11`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/xform2` — `xform`
- inputs: 0 ← `switch9`
- parms [defaults: consensus(n=3618)]: `xOrd` = "trs" · `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/if($SIZEZ > if($SIZEX > $SIZEY, $SIZEX, $SIZEY),    $SIZEZ ,   if($SIZEX > $SIZEY, $SIZEX, $SIZEY)   )` ƒ`1/if($SIZEZ > if($SIZEX > $SIZEY, $SIZEX, $SIZEY),     $SIZEZ ,     if($SIZEX > $SIZEY, $SIZEX, $SIZEY) …` ƒ`1/if($SIZEZ > if($SIZEX > $SIZEY, $SIZEX, $SIZEY),     $SIZEZ ,     if($SIZEX > $SIZEY, $SIZEX, $SIZEY)     )` · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/switch12` — `switch`
- inputs: 0 ← `switch9`; 1 ← `xform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../normalize")`

#### `/xform3` — `xform`
- inputs: 0 ← `switch12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SWEEP_CURVE_OUT

#### `/xform4` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../create_end_caps/END_CAPS_OUT

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../create_main_sweep/SWEEP_OUT

#### `/merge2` — `merge`
- inputs: 0 ← `object_merge4`; 1 ← `object_merge5`

#### `/copy_MASTER` — `copy`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=38)]: `ncy` = ƒ`nprims("../subnet1/path")` · `stamp` = "on" · `param1` = copy · `val1` = ƒ`$CY` · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/PROFILE_CURVE_IN_1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PROFILE_CURVE_OUT

#### `/attribcreate1` — `attribcreate`
- inputs: 0 ← `PROFILE_CURVE_IN_1`
- parms [defaults: consensus(n=1)]: `group` = "" · `grouptype` = "guess" · `name` = closed · `varname` = "" · `class` = "primitive" · `type` = "float" · `typeinfo` = "guess" · `precision` = "32" · `size` = 1 · `default` = 0 0 0 0 · `writevalues` = "on" · `value` = ƒ`isclosed("../xform3",$PR)` 0 0 0 · `string` = ""

#### `/delete5` — `delete`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "filter" · `filter` = ƒ`isclosed("../xform3",$PR)` · `pattern` = "$CLOSED == 1" · `range` = 0 ƒ`$N`

#### `/fuse1` — `fuse`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=215)]: `gridspacing` = 0.100000001 0.100000001 0.100000001 · `accurate` = "off"

#### `/join1` — `join`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "on" · `prim` = "off" · `onlyconnected` = "off"

#### `/delete6` — `delete`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `groupop` = "filter" · `filter` = ƒ`isclosed("../xform3",$PR)` · `pattern` = "$CLOSED == 1" · `range` = 0 ƒ`$N`

#### `/group1` — `group`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=53)]: `crname` = `primgrouplist("../delete5") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = `primgrouplist("../delete5")

#### `/merge1` — `merge`
- inputs: 0 ← `group1`; 1 ← `delete6`

#### `/PROFILE_PRE_TRANS_OUT` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete7` — `delete`
- inputs: 0 ← `PROFILE_PRE_TRANS_OUT`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `pattern` = `stamp("../create_end_caps/copy3","copy",0)` · `range` = 0 ƒ`$N`

#### `/uvtexture1` — `texture`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/PROFILE_CURVE_FINAL` — `null`
- inputs: 0 ← `uvtransform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `copy_MASTER`
- parms: `g0` = 0

#### `/subnet1` — `subnet`
- inputs: 0 ← `(1)`

#### `/SWEEP_CURVE_OUT` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BBONE_CURVE_OUT` — `null`
- inputs: 0 ← `xform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PROFILE_CURVE_OUT` — `null`
- inputs: 0 ← `xform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_end_caps` — `subnet`

#### `/create_main_sweep` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `copy_MASTER`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../douv")`

#### `/process_sweep_curve` — `subnet`

#### `/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = ƒ`ch("../type")` · `cuspangle` = ƒ`ch("../cuspangle")` · `method` = ƒ`ch("../method")` · `origifzero` = "off"

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=179)]: `inname` = uv · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/OUT` — `null` [display, render]
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/subnet1` (7 nodes, context Sop)


#### `/subnet1/path` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1/delete12` — `delete`
- inputs: 0 ← `path`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet1/switch10` — `switch`
- inputs: 0 ← `path`; 1 ← `delete12`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/subnet1/delete3` — `delete`
- inputs: 0 ← `switch10`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `pattern` = `stamp("../../copy_MASTER","copy",1)` · `range` = 0 ƒ`$N`

#### `/subnet1/polyframe1` — `polyframe`
- inputs: 0 ← `delete3`

#### `/subnet1/convert2` — `convert`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/subnet1/texture2` — `texture` [display, render]
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "point" · `s` = 1 30 1

### Network `/create_end_caps` (24 nodes, context Sop)


#### `/create_end_caps/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PROFILE_CURVE_FINAL

#### `/create_end_caps/SWEEP_CURVE_IN_1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SWEEP_CURVE_OUT

#### `/create_end_caps/transform5` — `xform`
- inputs: 0 ← `SWEEP_CURVE_IN_1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/create_end_caps/sweep5` — `sweep`
- inputs: 0 ← `object_merge1`; 1 ← `SWEEP_CURVE_IN_1`; 2 ← `transform5`
- comment: Referenced from sweep1
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = ƒ`ch("../../create_main_sweep/sweep1/angle")` · `noflip` = ƒ`ch("../../create_main_sweep/sweep1/noflip")` · `skipcoin` = ƒ`ch("../../create_main_sweep/sweep1/skipcoin")` · `aimatref` = ƒ`ch("../../create_main_sweep/sweep1/aimatref")` · `usevtx` = ƒ`ch("../../create_main_sweep/sweep1/usevtx")` · `vertex` = ƒ`ch("../../create_main_sweep/sweep1/vertex")` · `xformbyattribs` = "off" · `scale` = ƒ`ch("../../create_main_sweep/sweep1/scale")` · `twist` = ƒ`ch("../../create_main_sweep/sweep1/twist")` · `roll` = ƒ`ch("../../create_main_sweep/sweep1/roll")` · `newg` = ƒ`ch("../../create_main_sweep/sweep1/newg")` · `sweepgrp` = ƒ`chs("../../create_main_sweep/sweep1/sweepgrp")` · `ptattribs` = "uv Cd Alpha v" · `skin` = "off" · `fast` = ƒ`ch("../../create_main_sweep/sweep1/fast")` · `polyout` = ƒ`ch("../../create_main_sweep/sweep1/polyout")`

#### `/create_end_caps/end_caps` — `grouprange`
- inputs: 0 ← `sweep5`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/create_end_caps/delete4` — `delete`
- inputs: 0 ← `end_caps`
- parms [defaults: consensus(n=3347)]: `group` = end_caps · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/create_end_caps/null1` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_end_caps/temp1` — `group`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `grpequal` = "`primgrouplist("../../delete7") + "_CAP_"`" · `grp1` = `opname(".") · `destroyname` = `opname(".")

#### `/create_end_caps/no_names_CAPS` — `group`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/create_end_caps/switch5` — `switch`
- inputs: 0 ← `temp1`; 1 ← `no_names_CAPS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`strlen(primgrouplist("../../PROFILE_CURVE_FINAL")) == 0`

#### `/create_end_caps/custom_name1` — `group`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=53)]: `crname` = "`chs("../../name") + "_CAP_" + padzero(3,stamp("../copy3", "copy", 0 ))`" · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = "`primgrouplist("../../delete7") `"

#### `/create_end_caps/nogroup1` — `group`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = *

#### `/create_end_caps/switch6` — `switch`
- inputs: 0 ← `switch5`; 1 ← `custom_name1`; 2 ← `nogroup1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../nameType")`

#### `/create_end_caps/delete2` — `delete`
- inputs: 0 ← `switch6`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "range" · `pattern` = 1-2 · `range` = ƒ`nprims("../../PROFILE_CURVE_FINAL")` ƒ`$N-nprims("../../PROFILE_CURVE_FINAL")` · `select` = 1 1

#### `/create_end_caps/UV_reverse` — `group`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `groupop` = "grprange" · `range` = 0 ƒ`nprims("../../PROFILE_CURVE_FINAL")-1` · `select` = 1 1 · `destroyname` = ""

#### `/create_end_caps/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `UV_reverse`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/create_end_caps/uvtexture1` — `texture`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "face" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/create_end_caps/uvtransform2` — `uvtransform`
- inputs: 0 ← `uvtexture1`
- extra files (locked/stashed data?): uvtransform2.gdelta
- parms [defaults: consensus(n=14)]: `group` = UV_reverse · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = -1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/create_end_caps/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/create_end_caps/uvreverse_delete` — `group`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = UV_reverse

#### `/create_end_caps/copy3` — `copy`
- inputs: 0 ← `uvreverse_delete`
- parms [defaults: consensus(n=38)]: `ncy` = ƒ`nprims("../../merge1")` · `stamp` = "on" · `param1` = copy · `val1` = ƒ`$CY` · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/create_end_caps/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvunwrap1`
- parms: `primdel` = closed · `dtldel` = varmap

#### `/create_end_caps/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = bev_pts

#### `/create_end_caps/END_CAPS_OUT` — `null` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/create_main_sweep` (15 nodes, context Sop)


#### `/create_main_sweep/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../process_sweep_curve/SWEEP_CURVE_FINAL

#### `/create_main_sweep/SWEEP_CURVE_IN_3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SWEEP_CURVE_OUT

#### `/create_main_sweep/SWEEP_CURVE_IN_4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BBONE_CURVE_OUT

#### `/create_main_sweep/sweep1` — `sweep`
- inputs: 0 ← `object_merge3`; 1 ← `SWEEP_CURVE_IN_3`; 2 ← `SWEEP_CURVE_IN_4`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "each" · `angle` = ƒ`ch("../../angle")` · `noflip` = ƒ`ch("../../noflip")` · `skipcoin` = ƒ`ch("../../skipcoin")` · `aimatref` = ƒ`ch("../../aimatref")` · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = ƒ`ch("../../scale")` · `twist` = 0 · `roll` = ƒ`ch("../../roll")` · `newg` = "off" · `sweepgrp` = "" · `ptattribs` = "uv Cd Alpha v" · `skin` = "onpreserve" · `fast` = "off" · `polyout` = "on"

#### `/create_main_sweep/temp` — `group`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `grpequal` = `primgrouplist("../../process_sweep_curve/delete4")` · `grp1` = `opname(".") · `destroyname` = `opname(".")

#### `/create_main_sweep/no_names` — `group`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/create_main_sweep/switch3` — `switch`
- inputs: 0 ← `temp`; 1 ← `no_names`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`strlen(primgrouplist("../../process_sweep_curve/delete4")) == 0`

#### `/create_main_sweep/custom_name` — `group`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=53)]: `crname` = "`chs("../../name") + "_" + padzero(3,stamp("../copy2", "copy", 0 ))`" · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = "`primgrouplist("../../process_sweep_curve/delete4") `"

#### `/create_main_sweep/nogroup` — `group`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = *

#### `/create_main_sweep/switch4` — `switch`
- inputs: 0 ← `switch3`; 1 ← `custom_name`; 2 ← `nogroup`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../nameType")`

#### `/create_main_sweep/uvtransform1` — `uvtransform`
- inputs: 0 ← `switch4`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`arclen("../../subnet1/texture2",0,0,1)/ arclen("../../process_sweep_curve/texture1",0,0,1)` 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/create_main_sweep/copy2` — `copy`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=38)]: `ncy` = ƒ`nprims("../../process_sweep_curve/convert1")` · `stamp` = "on" · `param1` = copy · `val1` = ƒ`$CY` · `setpt` = * · `mulpt` = "" · `addpt` = ""

#### `/create_main_sweep/convert3` — `convert`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.00100000005 · `lodv` = 0.00100000005 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_main_sweep/SWEEP_OUT` — `null` [display]
- inputs: 0 ← `convert3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_main_sweep/SWEEP_NURBS` — `null` [render]
- inputs: 0 ← `copy2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/process_sweep_curve` (6 nodes, context Sop)


#### `/process_sweep_curve/PROFILE_CURVE_IN_2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PROFILE_CURVE_OUT

#### `/process_sweep_curve/ends1` — `ends`
- inputs: 0 ← `PROFILE_CURVE_IN_2`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/process_sweep_curve/convert1` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/process_sweep_curve/delete4` — `delete`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `pattern` = `stamp("../../create_main_sweep/copy2","copy",3)` · `range` = 0 ƒ`$N`

#### `/process_sweep_curve/texture1` — `texture`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "point" · `s` = 1 30 1 · `angle` = -90

#### `/process_sweep_curve/SWEEP_CURVE_FINAL` — `null` [display, render]
- inputs: 0 ← `texture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full

### `/xform2` · `s (expression)` (xform)
```
1/if($SIZEZ > if($SIZEX > $SIZEY, $SIZEX, $SIZEY),     $SIZEZ ,     if($SIZEX > $SIZEY, $SIZEX, $SIZEY)
     )
```
