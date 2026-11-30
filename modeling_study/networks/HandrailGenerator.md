# HandrailGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.HandrailGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/HandrailGenerator_3.0/AB_8_8Sop_1HandrailGenerator_8_83.0`
- operator: `AB::HandrailGenerator::3.0` label "AB Handrail Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 114
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `divs2` "Main Circular Res" integer · default `22` · range `1! 50`
- `hnd_rl_length` "Length" float · default `3` · range `1e-05! 10`
- `hnd_rl_height` "Height" float · default `1` · range `1e-05! 10`
- `hnd_rl_main_rad2` "Pipe Radius" float · default `0.075` · range `1e-05! 1`
- `hnd_rl_base_width` "Base Width" float · default `0.1` · range `0 10`
- `hnd_rl_base_width2` "Interior Base Width" float · default `0.1` · range `1e-05 10`
- `hnd_rl_base_height` "Base Height" float · default `0.1` · range `0 10`
- `hnd_rl_supp_num` "Support Number" integer · default `3` · range `1! 10`
- `main_elbow_rad` "Main Elbow Radius" float · default `0.25` · range `0.001! 10`
- `divs` "Divisions" integer · default `18` · range `1! 50`

## Node type census

`xform` 11, `delete` 8, `group` 8, `merge` 7, `copy` 6, `normal` 6, `object_merge` 5, `texture` 5, `skin` 5, `convert` 5, `fuse` 5, `groupcreate` 5, `point` 4, `null` 4, `uvtransform` 4, `reverse` 4, `circle` 3, `line` 3, `sweep` 2, `polybevel` 2, `polybevel::2.0` 2, `join` 1, `resample` 1, `sphere` 1, `uvunwrap` 1, `uvlayout` 1, `polyextrude::2.0` 1, `polyfill` 1, `knife` 1, `mirror` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (113 nodes, context Sop)


#### `/circle_ELBOWS` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = ƒ`ch("../main_elbow_rad")` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../divs")` · `arc` = "openarc" · `angle` = 0 90

#### `/xform13` — `xform`
- inputs: 0 ← `circle_ELBOWS`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` ƒ`-$CEY` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` ƒ`$CEY` ƒ`$ZMAX` · `updatenmls` = "on"

#### `/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MAIN_LINE_OUT

#### `/delete4` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = 0 · `range` = 0 ƒ`$N`

#### `/copy4` — `copy`
- inputs: 0 ← `xform13`; 1 ← `delete4`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/delete5` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = 0 · `range` = 0 ƒ`$N`

#### `/xform15` — `xform`
- inputs: 0 ← `xform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/point1` — `point`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = 0 0 -1 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/copy5` — `copy`
- inputs: 0 ← `xform15`; 1 ← `point1`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../HEIGHT_LINE_OUT

#### `/delete6` — `delete`
- inputs: 0 ← `copy5`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = `npoints("../copy5")-1` · `range` = 0 ƒ`$N`

#### `/point2` — `point`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = -1 0 0 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/copy1` — `copy`
- inputs: 0 ← `object_merge2`; 1 ← `point2`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/object_line_02` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../HEIGHT_LINE_OUT

#### `/delete10` — `delete`
- inputs: 0 ← `copy4`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = `npoints("../copy5")-1` · `range` = 0 ƒ`$N`

#### `/point3` — `point`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = -1 0 0 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/copy6` — `copy`
- inputs: 0 ← `object_line_02`; 1 ← `point3`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/merge8` — `merge`
- inputs: 0 ← `copy4`; 1 ← `object_merge7`; 2 ← `copy5`; 3 ← `copy1`; 4 ← `copy6`

#### `/join1` — `join`
- inputs: 0 ← `merge8`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/object_circle_main1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MAIN_RAD_OUT

#### `/sweep1` — `sweep`
- inputs: 0 ← `object_circle_main1`; 1 ← `join1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "off" · `fast` = "off" · `polyout` = "off"

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../hnd_rl_height")` · `points` = 2 · `order` = 4

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../hnd_rl_main_rad2")` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../divs2")` · `arc` = "closed" · `angle` = 0 360

#### `/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../hnd_rl_length")` · `points` = 2 · `order` = 4

#### `/MAIN_LINE_OUT` — `null`
- inputs: 0 ← `line2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MAIN_RAD_OUT` — `null`
- inputs: 0 ← `circle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HEIGHT_LINE_OUT` — `null`
- inputs: 0 ← `line1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete1` — `delete`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `pattern` = 0 · `range` = 0 ƒ`$N`

#### `/xform3` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1+ch("../hnd_rl_base_width")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/xform4` — `xform`
- inputs: 0 ← `xform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../hnd_rl_base_height")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `xform3`; 2 ← `xform4`

#### `/skin2` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/uvtexture2` — `texture`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert_MASTER2` — `convert`
- inputs: 0 ← `uvtexture2`
- comment: Referenced from convert_MASTER
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert_MASTER/group")` · `fromtype` = ƒ`ch("../convert_MASTER/fromtype")` · `totype` = ƒ`ch("../convert_MASTER/totype")` · `surftype` = ƒ`ch("../convert_MASTER/surftype")` · `lodu` = ƒ`ch("../convert_MASTER/lodu")` · `lodv` = ƒ`ch("../convert_MASTER/lodv")` · `lodtrim` = ƒ`ch("../convert_MASTER/lodtrim")` · `divu` = ƒ`ch("../convert_MASTER/divu")` · `divv` = ƒ`ch("../convert_MASTER/divv")` · `divtrim` = ƒ`ch("../convert_MASTER/divtrim")` · `orderu` = ƒ`ch("../convert_MASTER/orderu")` · `orderv` = ƒ`ch("../convert_MASTER/orderv")` · `pastecoord` = ƒ`ch("../convert_MASTER/pastecoord")` · `pasteattrib` = ƒ`ch("../convert_MASTER/pasteattrib")` · `new` = ƒ`ch("../convert_MASTER/new")` · `interphull` = ƒ`ch("../convert_MASTER/interphull")` · `offset` = ƒ`ch("../convert_MASTER/offset")`

#### `/uvtransform2` — `uvtransform`
- inputs: 0 ← `convert_MASTER2`
- extra files (locked/stashed data?): uvtransform2.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/fuse1` — `fuse`
- inputs: 0 ← `uvtransform2`

#### `/group1` — `group`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "edge" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 66 · `destroyname` = ""

#### `/polybevel1` — `polybevel`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=6)]: `group` = group1 · `beveltype` = "highround" · `entitytype` = "edges" · `setinset` = 1 1 · `relinset` = 0.10000000000000001 · `absinset` = 0.017999999999999999 · `repetitions` = 2 · `updatenmls` = "on"

#### `/normal1` — `normal`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/main_base_left` — `group`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert_MASTER` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvtransform5` — `uvtransform`
- inputs: 0 ← `convert_MASTER`
- extra files (locked/stashed data?): uvtransform5.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/reverse2` — `reverse`
- inputs: 0 ← `uvtransform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal3` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/main_supports` — `group`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/delete7` — `delete`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `pattern` = `nprims("../sweep1")-1` · `range` = 0 ƒ`$N`

#### `/xform5` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../xform3/scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/xform6` — `xform`
- inputs: 0 ← `xform5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../xform4/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge3` — `merge`
- inputs: 0 ← `delete7`; 1 ← `xform5`; 2 ← `xform6`

#### `/skin3` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/uvtexture3` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/uvtransform3` — `uvtransform`
- inputs: 0 ← `uvtexture3`
- extra files (locked/stashed data?): uvtransform3.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/convert_MASTER1` — `convert`
- inputs: 0 ← `uvtransform3`
- comment: Referenced from convert_MASTER
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert_MASTER/group")` · `fromtype` = ƒ`ch("../convert_MASTER/fromtype")` · `totype` = ƒ`ch("../convert_MASTER/totype")` · `surftype` = ƒ`ch("../convert_MASTER/surftype")` · `lodu` = ƒ`ch("../convert_MASTER/lodu")` · `lodv` = ƒ`ch("../convert_MASTER/lodv")` · `lodtrim` = ƒ`ch("../convert_MASTER/lodtrim")` · `divu` = ƒ`ch("../convert_MASTER/divu")` · `divv` = ƒ`ch("../convert_MASTER/divv")` · `divtrim` = ƒ`ch("../convert_MASTER/divtrim")` · `orderu` = ƒ`ch("../convert_MASTER/orderu")` · `orderv` = ƒ`ch("../convert_MASTER/orderv")` · `pastecoord` = ƒ`ch("../convert_MASTER/pastecoord")` · `pasteattrib` = ƒ`ch("../convert_MASTER/pasteattrib")` · `new` = ƒ`ch("../convert_MASTER/new")` · `interphull` = ƒ`ch("../convert_MASTER/interphull")` · `offset` = ƒ`ch("../convert_MASTER/offset")`

#### `/fuse2` — `fuse`
- inputs: 0 ← `convert_MASTER1`

#### `/group2` — `group`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "edge" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 66 · `destroyname` = ""

#### `/polybevel2` — `polybevel`
- inputs: 0 ← `group2`
- comment: Referenced from polybevel1
- parms [defaults: consensus(n=6)]: `group` = group2 · `beveltype` = ƒ`ch("../polybevel1/beveltype")` · `entitytype` = ƒ`ch("../polybevel1/entitytype")` · `setinset` = 1 1 · `relinset` = ƒ`ch("../polybevel1/relinset")` · `absinset` = ƒ`ch("../polybevel1/absinset")` · `repetitions` = ƒ`ch("../polybevel1/repetitions")` · `updatenmls` = ƒ`ch("../polybevel1/updatenmls")`

#### `/reverse3` — `reverse`
- inputs: 0 ← `polybevel2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal2` — `normal`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/main_base_right` — `group`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = ƒ`ch("../circle2/radx")+.15` ƒ`ch("radx")` ƒ`ch("radx")` · `orient` = "x" · `freq` = 2 · `rows` = 30 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/group5` — `groupcreate`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupbounding` = "on" · `size` = ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` · `t` = 0.40000000000000002 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/group6` — `groupcreate`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupbounding` = "on" · `size` = ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` · `t` = ƒ`-ch("../group5/tx")` 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/delete11` — `delete`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=3347)]: `group` = "group5 group6" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/edge_grp_01` — `groupcreate`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` · `t` = ƒ`ch("../group5/tx")` 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `dominedgeangle` = "on" · `minedgeangle` = 0 · `domaxedgeangle` = "on" · `maxedgeangle` = 181.40000000000001

#### `/edge_grp_02` — `groupcreate`
- inputs: 0 ← `edge_grp_01`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` ƒ`ch("../sphere1/radx")*2` · `t` = ƒ`-ch("../group5/tx")` 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `dominedgeangle` = "on" · `minedgeangle` = 0 · `domaxedgeangle` = "on" · `maxedgeangle` = 181.40000000000001

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edge_grp_02`
- parms [defaults: consensus(n=2149)]: `group` = edge_grp_01 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0.10000000000000001 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/polyfill1` — `polyfill`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=158)]: `group` = extrudeFrontSeam · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/fuse4` — `fuse`
- inputs: 0 ← `polyfill1`

#### `/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/knife1` — `knife`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/mirror1` — `mirror`
- inputs: 0 ← `knife1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/normal6` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../line1/dist")+ch("../circle_ELBOWS/radx")` · `points` = 2 · `order` = 4

#### `/copy9` — `copy`
- inputs: 0 ← `normal6`; 1 ← `line3`
- parms [defaults: consensus(n=38)]: `templateGrp` = 0 · `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../circle2/radx")*.9` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../circle2/divs")` · `arc` = "closed" · `angle` = 0 360

#### `/sweep2` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `line3`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "off" · `fast` = "off" · `polyout` = "off"

#### `/delete8` — `delete`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/xform10` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1+ch("../hnd_rl_base_width2")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/xform9` — `xform`
- inputs: 0 ← `xform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../hnd_rl_base_height")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge9` — `merge`
- inputs: 0 ← `delete8`; 1 ← `xform10`; 2 ← `xform9`

#### `/skin4` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/uvtexture5` — `texture`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert_MASTER4` — `convert`
- inputs: 0 ← `uvtexture5`
- comment: Referenced from convert_MASTER
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert_MASTER/group")` · `fromtype` = ƒ`ch("../convert_MASTER/fromtype")` · `totype` = ƒ`ch("../convert_MASTER/totype")` · `surftype` = ƒ`ch("../convert_MASTER/surftype")` · `lodu` = ƒ`ch("../convert_MASTER/lodu")` · `lodv` = ƒ`ch("../convert_MASTER/lodv")` · `lodtrim` = ƒ`ch("../convert_MASTER/lodtrim")` · `divu` = ƒ`ch("../convert_MASTER/divu")` · `divv` = ƒ`ch("../convert_MASTER/divv")` · `divtrim` = ƒ`ch("../convert_MASTER/divtrim")` · `orderu` = ƒ`ch("../convert_MASTER/orderu")` · `orderv` = ƒ`ch("../convert_MASTER/orderv")` · `pastecoord` = ƒ`ch("../convert_MASTER/pastecoord")` · `pasteattrib` = ƒ`ch("../convert_MASTER/pasteattrib")` · `new` = ƒ`ch("../convert_MASTER/new")` · `interphull` = ƒ`ch("../convert_MASTER/interphull")` · `offset` = ƒ`ch("../convert_MASTER/offset")`

#### `/reverse1` — `reverse`
- inputs: 0 ← `convert_MASTER4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/fuse5` — `fuse`
- inputs: 0 ← `reverse1`

#### `/edge_bevel_1` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `domaxedgeangle` = "on" · `maxedgeangle` = 105

#### `/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `edge_bevel_1`
- parms [defaults: consensus(n=259)]: `group` = edge_bevel_1 · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/normal4` — `normal`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/interior_base` — `group`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/skin5` — `skin`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/uvtexture4` — `texture`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/uvtransform4` — `uvtransform`
- inputs: 0 ← `uvtexture4`
- extra files (locked/stashed data?): uvtransform4.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/convert_MASTER3` — `convert`
- inputs: 0 ← `uvtransform4`
- comment: Referenced from convert_MASTER
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert_MASTER/group")` · `fromtype` = ƒ`ch("../convert_MASTER/fromtype")` · `totype` = ƒ`ch("../convert_MASTER/totype")` · `surftype` = ƒ`ch("../convert_MASTER/surftype")` · `lodu` = ƒ`ch("../convert_MASTER/lodu")` · `lodv` = ƒ`ch("../convert_MASTER/lodv")` · `lodtrim` = ƒ`ch("../convert_MASTER/lodtrim")` · `divu` = ƒ`ch("../convert_MASTER/divu")` · `divv` = ƒ`ch("../convert_MASTER/divv")` · `divtrim` = ƒ`ch("../convert_MASTER/divtrim")` · `orderu` = ƒ`ch("../convert_MASTER/orderu")` · `orderv` = ƒ`ch("../convert_MASTER/orderv")` · `pastecoord` = ƒ`ch("../convert_MASTER/pastecoord")` · `pasteattrib` = ƒ`ch("../convert_MASTER/pasteattrib")` · `new` = ƒ`ch("../convert_MASTER/new")` · `interphull` = ƒ`ch("../convert_MASTER/interphull")` · `offset` = ƒ`ch("../convert_MASTER/offset")`

#### `/reverse4` — `reverse`
- inputs: 0 ← `convert_MASTER3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal5` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/interior_supports` — `group`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/merge10` — `merge`
- inputs: 0 ← `interior_base`; 1 ← `interior_supports`

#### `/merge4` — `merge`
- inputs: 0 ← `copy9`; 1 ← `merge10`

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MAIN_LINE_OUT

#### `/resample1` — `resample`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../hnd_rl_supp_num")-1` · `useattribs` = "off" · `allequal` = "off"

#### `/xform8` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.70999999999999996 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/point4` — `point`
- inputs: 0 ← `xform8`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = -1 0 0 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/copy7` — `copy`
- inputs: 0 ← `merge4`; 1 ← `point4`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/null1` — `null`
- inputs: 0 ← `copy7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge2` — `merge`
- inputs: 0 ← `main_base_left`; 1 ← `main_supports`; 2 ← `main_base_right`; 3 ← `null1`

#### `/group4` — `group`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = group*

#### `/xform1` — `xform`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 90 0 90 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/xform2` — `xform`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/uvlayout1` — `uvlayout` [display, render]
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=3)]: `group` = "" · `packing` = "oneframe" · `scale` = 1 · `padding` = 10 · `paddingboundary` = "off" · `correctareas` = "off" · `axisalignislands` = "on" · `optimizewastedspace` = "on"

#### `/fuse3` — `fuse`

## Code (wrangles, Python, multi-line strings) in full
