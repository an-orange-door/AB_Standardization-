# HudMaker 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.HudMaker.2.0.hda`
- extracted: `C:/abtmp/mx/HudMaker_2.0/AB_8_8Sop_1HudMaker_8_82.0`
- operator: `AB::HudMaker::2.0` label "AB Hud Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 436
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `geo_typ` "Geo Type" ordinal · default `0` · menu: 0 `0` 2D Grid, 1 `1` Carved Circles, 2 `2` Hex Patterns, 3 `3` Orbit, 4 `4` 3D Grid
- **[group] 2D Grid Options** (`_2d_grid_opt`)
- **[group] Carved Circle Options** (`_2d_grid_opt_1`)
  - `points` "Points" integer · default `14` · range `0! 50`
  - `divs` "Divisions" integer · default `100` · range `1! 50`
  - `ramp` "Parameter" ramp_rgb · default `3` · range `1! 10`
  - `primsort` "Primitive Sort" ordinal · default `byy` · menu: 0 `none` No change, 1 `byx` By X, 2 `byy` By Y, 3 `byz` By Z, 4 `rev` Reverse, 5 `seed` Random, 6 `shif` Shift, 7 `prox` Proximity to Point, 8 `vector` Along Vector, 9 `expression` By Expression, 10 `spatial` Spatial Locality, 11 `attribute` By Attribute
  - `primreverse` "Reverse Primitive Sort" toggle · default `off`
- **[group] Hex Pattern Options** (`_2d_grid_opt_2`)
- **[group] Orbit Options** (`_2d_grid_opt_3`)
  - `points2` "Points" integer · default `10` · range `0! 50`
  - `ramp2` "Parameter" ramp_rgb · default `3` · range `1! 10`
- **[group] 3D Grid** (`_2d_grid_opt_4`)
  - `grid_length` "Length" integer · default `10` · range `0 50`
  - `grid_height` "Height" integer · default `10` · range `0 50`
  - `grid_depth` "Depth" integer · default `10` · range `0 50`
  - `ColorBounds` "Bounds" color size 3 · default `1 1 1` · range `0 1`
  - `GnomonsColor` "Gnomons" color size 3 · default `1 1 1` · range `0 1`
  - `SmallDivColor` " Small Divs" color size 3 · default `1 0.383333 0` · range `0 1`
  - `ColorCenterCross` "Center Cross" color size 3 · default `1 1 1` · range `0 1`
  - `GridColor` "Grid" color size 3 · default `0.0333333 1 0` · range `0 1`

## Node type census

`xform` 51, `merge` 44, `delete` 30, `pointwrangle` 28, `null` 25, `line` 23, `copy` 23, `group` 17, `output` 13, `resample` 11, `carve` 10, `color` 10, `object_merge` 8, `math` 8, `subnet` 7, `switch` 7, `partition` 6, `connectivity` 6, `vopsop` 5, `global` 5, `bind` 5, `rampparm` 5, `vectofloat` 5, `primitive` 5, `foreach` 5, `each` 5, `constant` 5, `attribcreate::2.0` 4, `trigger` 4, `shift` 4, `blast` 3, `texture` 3, `block_begin` 3, `sphere` 3, `revolve` 2, `sort` 2, `block_end` 2, `groupcreate` 2, `attribwrangle` 2, `convert` 2, `uvproject` 2, `ends` 2, `sequence` 2, `trim` 2, `pulse` 2, `noise` 2, `polyextrude::2.0` 1, `polybevel::3.0` 1, `circle` 1, `skin` 1, `join` 1, `fuse` 1, `intersectionanalysis` 1, `copytopoints::2.0` 1, `fuse::2.0` 1, `attribdelete` 1, `chopnet` 1, `delay` 1, `filter` 1, `limit` 1, `hold` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (9 nodes, context Sop)


#### `/CarvedCircles` — `subnet` [display, render]
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4"
- spare parms: `label1`, `label2`, `label3`, `label4`

#### `/HexPattern_01` — `subnet`

#### `/GridOut` — `subnet`

#### `/Orbit` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4"
- spare parms: `label1`, `label2`, `label3`, `label4`

#### `/CreateBoxGrid` — `subnet`

#### `/chops` — `chopnet`

#### `/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `simple_view` = "off" · `carve_offset` = 1 · `grid_options` = 0
- spare parms: `copyinput`, `cacheinput`, `simple_view`, `carve_offset`, `carve_style`, `grid_height`, `grid_width`, `grid_depth`

#### `/switch2` — `switch`
- inputs: 0 ← `GridOut`; 1 ← `CarvedCircles`; 2 ← `HexPattern_01`; 3 ← `Orbit`; 4 ← `CreateBoxGrid`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../geo_typ")`

#### `/output0` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

### Network `/CarvedCircles` (36 nodes, context Sop)


#### `/CarvedCircles/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 1 · `points` = ƒ`ch("../../points")` · `order` = 4

#### `/CarvedCircles/carve4` — `carve`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CarvedCircles/primitive4` — `primitive`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=73)]: `s` = 0.8 0.8 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `xformattribs` = N · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `alpha` = ƒ`$CA` · `crease` = ƒ`$CREASE` · `doweight` = "on" · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CarvedCircles/delete2` — `delete`
- inputs: 0 ← `primitive4`
- parms [defaults: consensus(n=3347)]: `group` = 0-2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CarvedCircles/revolve1` — `revolve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 0 1 · `polys` = "off" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = ƒ`ch("../../divs")` · `order` = 4 · `cap` = "off"

#### `/CarvedCircles/xform12` — `xform`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CarvedCircles/xform13` — `xform`
- inputs: 0 ← `xform12`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CarvedCircles/xform14` — `xform`
- inputs: 0 ← `xform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CarvedCircles/carve5` — `carve`
- inputs: 0 ← `xform14`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CarvedCircles/uvtexture1` — `texture`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/CarvedCircles/vopsop6` — `vopsop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `ramp` = ƒ`ch("../../ramp")` · `ramp1pos` = ƒ`ch("../../ramp1pos")` · `ramp1c` = ƒ`ch("../../ramp1cr")` ƒ`ch("../../ramp1cg")` ƒ`ch("../../ramp1cb")` · `ramp1interp` = ƒ`ch("../../ramp1interp")` · `ramp2pos` = ƒ`ch("../../ramp2pos")` · `ramp2c` = ƒ`ch("../../ramp2cr")` ƒ`ch("../../ramp2cg")` ƒ`ch("../../ramp2cb")` · `ramp2interp` = ƒ`ch("../../ramp2interp")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `ramp`

#### `/CarvedCircles/OUT` — `null`
- inputs: 0 ← `vopsop6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CarvedCircles/sort1` — `sort`
- inputs: 0 ← `OUT`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "none" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = ƒ`ch("../../primsort")` · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = ƒ`ch("../../primreverse")` · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "off"

#### `/CarvedCircles/CURVE_OUT` — `null`
- inputs: 0 ← `sort1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CarvedCircles/partition2` — `partition`
- inputs: 0 ← `CURVE_OUT`
- parms [defaults: consensus(n=51)]: `rule` = curve$PR

#### `/CarvedCircles/blast2` — `blast`
- inputs: 0 ← `partition2`
- parms [defaults: consensus(n=1024)]: `group` = curve`stamp("../copy_rotate",nCopies,0)` · `grouptype` = "guess" · `negate` = "on"

#### `/CarvedCircles/xform15` — `xform`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 ƒ`stamp("../copy_rotate","rand_rot", 1)` · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CarvedCircles/copy_rotate` — `copy`
- inputs: 0 ← `xform15`
- parms [defaults: consensus(n=38)]: `ncy` = ƒ`nprims("../CURVE_OUT")` · `stamp` = "on" · `param1` = trans · `val1` = ƒ`fit(rand($PT * 635), 0, 1, 0.1, 0.25)` · `param2` = nCopies · `val2` = ƒ`$CY` · `param4` = rand_rot · `val4` = ƒ`fit(rand($CY * 635), 0, 1, -720, 720)` · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CarvedCircles/blast1` — `blast`
- inputs: 0 ← `copy_rotate`
- parms [defaults: consensus(n=1024)]: `group` = curve`stamp("../copy_rebuild",nCopies,0)` · `grouptype` = "guess" · `negate` = "on"

#### `/CarvedCircles/carve6` — `carve`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`stamp("../copy_rebuild", "carve1", 1)` · `secondu` = "on" · `domainu2` = ƒ`stamp("../copy_rebuild", "carve", 1)` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CarvedCircles/xform1` — `xform`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`stamp("../copy_rebuild", "trans", 0)` · `r` = 0 0 ƒ`stamp("../copy_rebuild", "trans", 0)` · `s` = 1 1 1 · `scale` = ƒ`stamp("../copy_rebuild", "scale", 0)` · `p` = 0.5 0.5 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CarvedCircles/copy_rebuild` — `copy`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=38)]: `ncy` = ƒ`nprims("../CURVE_OUT")` · `stamp` = "on" · `param1` = carve · `val1` = ƒ`chop("../../chops/TRIGGER_OUT/chan$CY")` · `param2` = nCopies · `val2` = ƒ`$CY` · `param3` = carve1 · `val3` = ƒ`chop("../../chops/TRIGGER_OUT2/chan$CY")` · `param4` = trans · `val4` = ƒ`fit(rand($CY * 635), 0, 1, 0.1,.2)` · `param5` = scale · `val5` = ƒ`fit(rand($CY * 635), 0, 1, 0.1,1)` · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CarvedCircles/transform2` — `xform`
- inputs: 0 ← `copy_rebuild`
- parms [defaults: consensus(n=3618)]: `t` = -0.5004373490810394 -0.5009936094284058 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0.5004373490810394 0.5009936094284058 0

#### `/CarvedCircles/connectivity1` — `connectivity`
- inputs: 0 ← `transform2`

#### `/CarvedCircles/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CarvedCircles/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.002034112811088562 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CarvedCircles/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CarvedCircles/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.0005 · `filletshape` = "chamfer" · `divisions` = 1

#### `/CarvedCircles/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CarvedCircles/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `polybevel1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CarvedCircles/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CarvedCircles/attribwrangle2` — `attribwrangle` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 2 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.9921568632125854 0.7215686440467834 0.15294118225574493 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.5519999861717224 0.40145453810691833 0.08509089797735214 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/CarvedCircles/CARVED_CURVES_OUT` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CarvedCircles/xform16` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CarvedCircles/output0` — `output`
- inputs: 0 ← `CARVED_CURVES_OUT`
- parms: `outputidx` = 0

#### `/CarvedCircles/transform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/CarvedCircles/vopsop6` (5 nodes, context Vop)


#### `/CarvedCircles/vopsop6/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/CarvedCircles/vopsop6/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = uv · `parmtype` = "vector" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = sop

#### `/CarvedCircles/vopsop6/vectofloat1` — `vectofloat`
- inputs: 0 ← `bind1`

#### `/CarvedCircles/vopsop6/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/CarvedCircles/vopsop6/output1` — `output`
- inputs: 8 ← `ramp1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/HexPattern_01` (29 nodes, context Sop)


#### `/HexPattern_01/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 0.5 0.5 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "openarc" · `angle` = 0 360

#### `/HexPattern_01/xform4` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 18 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/xform5` — `xform`
- inputs: 0 ← `xform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/xform6` — `xform`
- inputs: 0 ← `xform5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/xform11` — `xform`
- inputs: 0 ← `xform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.04 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/carve3` — `carve`
- inputs: 0 ← `xform11`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/HexPattern_01/resample1` — `resample`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 4 · `useattribs` = "off" · `allequal` = "off"

#### `/HexPattern_01/convert5` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/HexPattern_01/join2` — `join`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/HexPattern_01/copy_hex_01` — `copy`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=38)]: `ncy` = 20 · `t` = 0 0 ƒ`-1/$NCY` · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/HexPattern_01/uvtexture2` — `texture`
- inputs: 0 ← `copy_hex_01`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "x" · `coord` = "point" · `s` = 1 1 1

#### `/HexPattern_01/vopsop1` — `vopsop`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 1 0.745199978351593 0.2720000147819519 · `ramp1interp` = "linear" · `ramp2pos` = 0.5975903868675232 · `ramp2c` = 1 0.6499999761581421 0 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 1 0.3333333432674408 0 · `ramp3interp` = "linear"
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `ramp`

#### `/HexPattern_01/skin2` — `skin`
- inputs: 0 ← `copy_hex_01`
- parms [defaults: consensus(n=346)]: `keepshape` = "on" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/HexPattern_01/convert6` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/HexPattern_01/group1` — `group`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `groupop` = "grprange" · `range` = 0 ƒ`$N` · `select` = 1 11 · `destroyname` = ""

#### `/HexPattern_01/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HexPattern_01/primitive3` — `primitive`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=73)]: `s` = 0.76 0.76 0.76 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `xformattribs` = N · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `alpha` = ƒ`$CA` · `crease` = ƒ`$CREASE` · `doweight` = "on" · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/HexPattern_01/uvtexture4` — `texture`
- inputs: 0 ← `primitive3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "x" · `coord` = "point" · `s` = 1 1 1

#### `/HexPattern_01/vopsop4` — `vopsop`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 1 0.745199978351593 0.2720000147819519 · `ramp1interp` = "linear" · `ramp2pos` = 0.5975903868675232 · `ramp2c` = 1 0.6499999761581421 0 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 1 0.3333333432674408 0 · `ramp3interp` = "linear"
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `ramp`

#### `/HexPattern_01/xform7` — `xform`
- inputs: 0 ← `vopsop1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/merge10` — `merge`
- inputs: 0 ← `xform7`; 1 ← `vopsop4`

#### `/HexPattern_01/box_grid_out` — `subnet`

#### `/HexPattern_01/merge4` — `merge`
- inputs: 0 ← `merge10`; 1 ← `box_grid_out`

#### `/HexPattern_01/connectivity1` — `connectivity`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=108)]: `connecttype` = "point" · `createvarmap` = "on" · `varname` = $CLASS

#### `/HexPattern_01/partition1` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = curve$CLASS

#### `/HexPattern_01/foreach1` — `foreach`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=5)]: `fortype` = "group" · `forstamp` = FORVALUE · `foridxstamp` = FORIDXVALUE · `groupmask` = curve* · `attrib` = "" · `attribtol` = 0.0010000000474974513 · `numrange` = 1 10 1 · `usemaxiter` = "off" · `maxiter` = 10 · `mergeresults` = "on" · `eachpoint` = "off" · `stopcondition` = 0

#### `/HexPattern_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = width · `existing1` = "error" · `createvarmap1` = "on" · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 0.002 0 0 0 · `string1` = ""

#### `/HexPattern_01/transform1` — `xform`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/HexPattern_01/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/HexPattern_01/vopsop1` (5 nodes, context Vop)


#### `/HexPattern_01/vopsop1/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/HexPattern_01/vopsop1/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = uv · `parmtype` = "vector" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = sop

#### `/HexPattern_01/vopsop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `bind1`

#### `/HexPattern_01/vopsop1/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/HexPattern_01/vopsop1/output1` — `output`
- inputs: 8 ← `ramp1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/HexPattern_01/vopsop4` (5 nodes, context Vop)


#### `/HexPattern_01/vopsop4/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/HexPattern_01/vopsop4/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = uv · `parmtype` = "vector" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = sop

#### `/HexPattern_01/vopsop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `bind1`

#### `/HexPattern_01/vopsop4/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/HexPattern_01/vopsop4/output1` — `output`
- inputs: 8 ← `ramp1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/HexPattern_01/box_grid_out` (30 nodes, context Sop)


#### `/HexPattern_01/box_grid_out/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 1 · `points` = 7 · `order` = 4

#### `/HexPattern_01/box_grid_out/pointwrangle1` — `pointwrangle`
- inputs: 0 ← `line1`
- parms: `snippet` = "@N = {1,0 ,0};"

#### `/HexPattern_01/box_grid_out/xform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 1 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/box_grid_out/pointwrangle2` — `pointwrangle`
- inputs: 0 ← `xform4`
- parms: `snippet` = "@N = {-1,0 ,0};"

#### `/HexPattern_01/box_grid_out/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 1 · `points` = ƒ`ch("../line1/points")` · `order` = 4

#### `/HexPattern_01/box_grid_out/pointwrangle3` — `pointwrangle`
- inputs: 0 ← `line3`
- parms: `snippet` = "@N = {0,1 ,0};"

#### `/HexPattern_01/box_grid_out/xform5` — `xform`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/box_grid_out/pointwrangle4` — `pointwrangle`
- inputs: 0 ← `xform5`
- parms: `snippet` = "@N = {0,-1 ,0};"

#### `/HexPattern_01/box_grid_out/merge2` — `merge`
- inputs: 0 ← `pointwrangle1`; 1 ← `pointwrangle2`; 2 ← `pointwrangle3`; 3 ← `pointwrangle4`

#### `/HexPattern_01/box_grid_out/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.05 · `points` = 2 · `order` = 4

#### `/HexPattern_01/box_grid_out/main_lines` — `group`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/HexPattern_01/box_grid_out/null1` — `null`
- inputs: 0 ← `main_lines`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HexPattern_01/box_grid_out/copy2` — `copy`
- inputs: 0 ← `line4`; 1 ← `null1`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/HexPattern_01/box_grid_out/carve7` — `carve`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/HexPattern_01/box_grid_out/connectivity1` — `connectivity`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=108)]: `connecttype` = "point" · `createvarmap` = "on" · `varname` = $CLASS

#### `/HexPattern_01/box_grid_out/partition1` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = curve$CLASS

#### `/HexPattern_01/box_grid_out/foreach2` — `foreach`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=5)]: `fortype` = "group" · `forstamp` = FORVALUE · `foridxstamp` = FORIDXVALUE · `groupmask` = curve* · `attrib` = "" · `attribtol` = 0.0010000000474974513 · `numrange` = 1 10 1 · `usemaxiter` = "off" · `maxiter` = 10 · `mergeresults` = "on" · `eachpoint` = "off" · `stopcondition` = 0

#### `/HexPattern_01/box_grid_out/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.01 · `points` = 2 · `order` = 4

#### `/HexPattern_01/box_grid_out/copy3` — `copy`
- inputs: 0 ← `line5`; 1 ← `foreach2`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/HexPattern_01/box_grid_out/merge3` — `merge`
- inputs: 0 ← `copy2`; 1 ← `null1`; 2 ← `copy3`

#### `/HexPattern_01/box_grid_out/xform6` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/box_grid_out/merge4` — `merge`
- inputs: 0 ← `merge3`; 1 ← `xform6`

#### `/HexPattern_01/box_grid_out/xform7` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/box_grid_out/merge5` — `merge`
- inputs: 0 ← `merge4`; 1 ← `xform7`

#### `/HexPattern_01/box_grid_out/xform8` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMAX` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/box_grid_out/xform9` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/HexPattern_01/box_grid_out/merge6` — `merge`
- inputs: 0 ← `xform8`; 1 ← `xform9`

#### `/HexPattern_01/box_grid_out/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = main_lines · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HexPattern_01/box_grid_out/merge7` — `merge`
- inputs: 0 ← `delete1`; 1 ← `merge5`

#### `/HexPattern_01/box_grid_out/output0` — `output` [display, render]
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/HexPattern_01/box_grid_out/foreach2` (3 nodes, context Sop)


#### `/HexPattern_01/box_grid_out/foreach2/each1` — `each`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=5)]: `feedback` = ƒ`!ch("../mergeresults")` · `forpath` = .. · `group` = ƒ`ifs(!(!strcmp(chs("../fortype"), "group") || !strcmp(chs("../fortype"), "prim")), "", stamps("..", chs("../forstamp"), ""))` · `attrib` = ƒ`ifs(!!strcmp(chs("../fortype"), "attrib"), "", chs("../attrib"))` · `attribval` = ƒ`stamp("..", chs("../forstamp") + "1", 0)` ƒ`stamp("..", chs("../forstamp") + "2", 0)` ƒ`stamp("..", chs("../forstamp") + "3", 0)` · `attribtol` = ƒ`ch("../attribtol")` · `eachpoint` = ƒ`ch("../eachpoint")`

#### `/HexPattern_01/box_grid_out/foreach2/resample1` — `resample`
- inputs: 0 ← `each1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/HexPattern_01/box_grid_out/foreach2/delete6` — `delete` [display, render]
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../resample1")-1`" · `range` = 0 ƒ`$N`

### Network `/HexPattern_01/foreach1` (1 nodes, context Sop)


#### `/HexPattern_01/foreach1/each1` — `each` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=5)]: `feedback` = ƒ`!ch("../mergeresults")` · `forpath` = .. · `group` = ƒ`ifs(!(!strcmp(chs("../fortype"), "group") || !strcmp(chs("../fortype"), "prim")), "", stamps("..", chs("../forstamp"), ""))` · `attrib` = ƒ`ifs(!!strcmp(chs("../fortype"), "attrib"), "", chs("../attrib"))` · `attribval` = ƒ`stamp("..", chs("../forstamp") + "1", 0)` ƒ`stamp("..", chs("../forstamp") + "2", 0)` ƒ`stamp("..", chs("../forstamp") + "3", 0)` · `attribtol` = ƒ`ch("../attribtol")` · `eachpoint` = ƒ`ch("../eachpoint")`

### Network `/GridOut` (30 nodes, context Sop)


#### `/GridOut/line_main_height` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 10 · `points` = 2 · `order` = 4

#### `/GridOut/resample1` — `resample`
- inputs: 0 ← `line_main_height`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 1 · `dosegs` = "on" · `segs` = ƒ`ch("../line_main_height/dist")` · `useattribs` = "off" · `allequal` = "off"

#### `/GridOut/pointwrangle4` — `pointwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = "@N = {1,0,0};"

#### `/GridOut/xform4` — `xform`
- inputs: 0 ← `line_main_height`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../line_main_width/dist")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/GridOut/merge4` — `merge`
- inputs: 0 ← `xform4`; 1 ← `line_main_height`

#### `/GridOut/line_main_width` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 10 · `points` = 2 · `order` = 4

#### `/GridOut/delete7` — `delete`
- inputs: 0 ← `pointwrangle4`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = "0, `npoints("../pointwrangle4")-1`" · `range` = 0 ƒ`$N`

#### `/GridOut/copy5` — `copy`
- inputs: 0 ← `line_main_width`; 1 ← `delete7`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/GridOut/merge10` — `merge`
- inputs: 0 ← `merge4`; 1 ← `copy5`

#### `/GridOut/color4` — `color`
- inputs: 0 ← `merge10`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GridOut/delete6` — `delete`
- inputs: 0 ← `pointwrangle4`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../pointwrangle4")-1`" · `range` = 0 ƒ`$N`

#### `/GridOut/copy4` — `copy`
- inputs: 0 ← `line_main_width`; 1 ← `delete6`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/GridOut/color5` — `color`
- inputs: 0 ← `copy4`
- parms: `color` = 0.9 0.45 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GridOut/delete1` — `delete`
- inputs: 0 ← `copy5`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/GridOut/resample4` — `resample`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 1 · `dosegs` = "on" · `segs` = ƒ`ch("../line_main_width/dist")` · `useattribs` = "off" · `allequal` = "off"

#### `/GridOut/pointwrangle5` — `pointwrangle`
- inputs: 0 ← `resample4`
- parms: `snippet` = "@N = {0,1,0};"

#### `/GridOut/line_main_height1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../line_main_height/dist")` · `points` = 2 · `order` = 4

#### `/GridOut/delete8` — `delete`
- inputs: 0 ← `pointwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../pointwrangle5")-1`" · `range` = 0 ƒ`$N`

#### `/GridOut/copy6` — `copy`
- inputs: 0 ← `line_main_height1`; 1 ← `delete8`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/GridOut/color6` — `color`
- inputs: 0 ← `copy6`
- comment: Referenced from color5
- parms: `group` = ƒ`chs("../color5/group")` · `grouptype` = ƒ`ch("../color5/grouptype")` · `class` = ƒ`ch("../color5/class")` · `colortype` = ƒ`ch("../color5/colortype")` · `color` = ƒ`ch("../color5/colorr")` ƒ`ch("../color5/colorg")` ƒ`ch("../color5/colorb")` · `seed` = ƒ`ch("../color5/seed")` · `rampattribute` = ƒ`chs("../color5/rampattribute")` · `ramprange` = ƒ`ch("../color5/ramprange1")` ƒ`ch("../color5/ramprange2")` · `ramp1pos` = ƒ`ch("../color5/ramp1pos")` · `ramp1c` = ƒ`ch("../color5/ramp1cr")` ƒ`ch("../color5/ramp1cg")` ƒ`ch("../color5/ramp1cb")` · `ramp1interp` = ƒ`ch("../color5/ramp1interp")` · `ramp2pos` = ƒ`ch("../color5/ramp2pos")` · `ramp2c` = ƒ`ch("../color5/ramp2cr")` ƒ`ch("../color5/ramp2cg")` ƒ`ch("../color5/ramp2cb")` · `ramp2interp` = ƒ`ch("../color5/ramp2interp")`

#### `/GridOut/merge11` — `merge`
- inputs: 0 ← `color5`; 1 ← `color6`

#### `/GridOut/group1` — `group`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `groupbounding` = "on" · `size` = ƒ`ch("../line_main_width/dist")+1` 0.1 1 · `t` = ƒ`ch("../line_main_width/dist")/2` ƒ`ch("../line_main_height/dist")/2` 0 · `destroyname` = ""

#### `/GridOut/group2` — `group`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `groupbounding` = "on" · `size` = 0.1 ƒ`ch("../line_main_height/dist")` 1 · `t` = ƒ`ch("../group1/tx")` ƒ`ch("../group1/ty")` 0 · `destroyname` = ""

#### `/GridOut/delete10` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/GridOut/color7` — `color`
- inputs: 0 ← `delete10`
- parms: `color` = 0.9 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GridOut/delete9` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/GridOut/merge12` — `merge`
- inputs: 0 ← `delete9`; 1 ← `color4`; 2 ← `color7`

#### `/GridOut/transform2` — `xform`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/GridOut/xform1` — `xform` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/GridOut/output0` — `output`
- inputs: 0 ← `xform1`
- parms: `outputidx` = 0

### Network `/Orbit` (40 nodes, context Sop)


#### `/Orbit/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 1 · `points` = ƒ`ch("../../points2")` · `order` = 4

#### `/Orbit/carve4` — `carve`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/Orbit/primitive4` — `primitive`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=73)]: `s` = 0.8 0.8 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `xformattribs` = N · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `alpha` = ƒ`$CA` · `crease` = ƒ`$CREASE` · `doweight` = "on" · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/Orbit/delete2` — `delete`
- inputs: 0 ← `primitive4`
- parms [defaults: consensus(n=3347)]: `group` = 0-2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Orbit/revolve1` — `revolve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 0 1 · `polys` = "off" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 100 · `order` = 4 · `cap` = "off"

#### `/Orbit/xform12` — `xform`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/xform13` — `xform`
- inputs: 0 ← `xform12`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/xform14` — `xform`
- inputs: 0 ← `xform13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/carve1` — `carve`
- inputs: 0 ← `xform14`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.5 · `secondv` = "on" · `domainv2` = 0.5 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Orbit/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/Orbit/uvproject1` — `uvproject`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv · `group` = "" · `grouptype` = "points" · `projtype` = "texture" · `torrad` = 0.20000000298023224 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0.5 0.49901336431503296 0 · `r` = 0 0 0 · `s` = 1 0.9980267286300659 0 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.009999999776482582

#### `/Orbit/vopsop6` — `vopsop`
- inputs: 0 ← `uvproject1`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `ramp` = ƒ`ch("../../ramp2")` · `ramp1pos` = ƒ`ch("../../ramp2_1pos")` · `ramp1c` = ƒ`ch("../../ramp2_1cr")` ƒ`ch("../../ramp2_1cg")` ƒ`ch("../../ramp2_1cb")` · `ramp1interp` = ƒ`ch("../../ramp2_1interp")` · `ramp2pos` = ƒ`ch("../../ramp2_2pos")` · `ramp2c` = ƒ`ch("../../ramp2_2cr")` ƒ`ch("../../ramp2_2cg")` ƒ`ch("../../ramp2_2cb")` · `ramp2interp` = ƒ`ch("../../ramp2_2interp")` · `ramp3pos` = ƒ`ch("../../ramp2_3pos")` · `ramp3c` = ƒ`ch("../../ramp2_3cr")` ƒ`ch("../../ramp2_3cg")` ƒ`ch("../../ramp2_3cb")` · `ramp3interp` = ƒ`ch("../../ramp2_3interp")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `ramp`

#### `/Orbit/xform16` — `xform`
- inputs: 0 ← `vopsop6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/OUT` — `null`
- inputs: 0 ← `xform16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Orbit/CURVE_OUT` — `null`
- inputs: 0 ← `OUT`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Orbit/partition2` — `partition`
- inputs: 0 ← `CURVE_OUT`
- parms [defaults: consensus(n=51)]: `rule` = curve$PR

#### `/Orbit/sphere2` — `sphere`
- parms: `type` = "poly" · `surftype` = "quads" · `rad` = 0.01 0.01 0.01 · `orient` = "y" · `freq` = 2 · `rows` = 15 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "off"

#### `/Orbit/xform1` — `xform`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/color1` — `color`
- inputs: 0 ← `xform1`
- parms: `color` = 0 0.46666666865348816 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Orbit/blast2` — `blast`
- inputs: 0 ← `partition2`
- parms [defaults: consensus(n=1024)]: `group` = curve`stamp("../copy_rotate",nCopies,0)` · `grouptype` = "guess" · `negate` = "on"

#### `/Orbit/xform15` — `xform`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = ƒ`stamp("../copy_rotate","rand_rot", 1)+$F*1` 0 ƒ`stamp("../copy_rotate","rand_rot", 1)+$F*.05` · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/copy_rotate` — `copy`
- inputs: 0 ← `xform15`
- parms [defaults: consensus(n=38)]: `ncy` = ƒ`nprims("../CURVE_OUT")` · `stamp` = "on" · `param1` = "" · `val1` = ƒ`` · `param2` = nCopies · `val2` = ƒ`$CY` · `param4` = rand_rot · `val4` = ƒ`fit(rand($CY * 635), 0, 1, -720, 720)` · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/Orbit/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `copy_rotate`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = width · `existing1` = "error" · `createvarmap1` = "on" · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 0.005 0 0 0 · `string1` = "" · `name2` = time_offset · `createvarmap2` = "on" · `type2` = "int" · `precision2` = "32" · `value2v` = ƒ`$F` 0 0 0

#### `/Orbit/foreach1` — `foreach`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=5)]: `fortype` = "group" · `forstamp` = FORVALUE · `foridxstamp` = FORIDXVALUE · `groupmask` = curve* · `attrib` = "" · `attribtol` = 0.0010000000474974513 · `numrange` = 1 10 1 · `usemaxiter` = "off" · `maxiter` = 10 · `mergeresults` = "on" · `eachpoint` = "off" · `stopcondition` = 0

#### `/Orbit/copy1` — `copy`
- inputs: 0 ← `color1`; 1 ← `foreach1`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/Orbit/sphere1` — `sphere`
- parms: `type` = "nurbs" · `surftype` = "quads" · `rad` = 0.1 0.1 0.1 · `t` = 0.5 0.5 0 · `orient` = "y" · `freq` = 2 · `rows` = 15 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "off"

#### `/Orbit/xform2` — `xform`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=3618)]: `xOrd` = "rst" · `t` = 0 0 0 · `r` = 0 ƒ`$F*.5` 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/xform3` — `xform`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 40 0 -0.89 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/carve6` — `carve`
- inputs: 0 ← `xform3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/Orbit/ends2` — `ends`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/Orbit/uvproject2` — `uvproject`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=7)]: `uvattrib` = uv · `group` = "" · `grouptype` = "points" · `projtype` = "texture" · `torrad` = 0.20000000298023224 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0.5011250376701355 0.5000001192092896 0 · `r` = 90 0 0 · `s` = 0.20368459820747375 0.20480653643608093 0.20005935430526733 · `p` = 0 0 0 · `inittype` = "best" · `initbbox` = 0 · `urange` = 0 1 · `vrange` = 0 1 · `angle` = 0 · `fixseams` = "on" · `fixpolar` = "on" · `polerad` = 0.009999999776482582

#### `/Orbit/vopsop7` — `vopsop`
- inputs: 0 ← `uvproject2`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 1 0.3333333432674408 0 · `ramp1interp` = "linear" · `ramp2pos` = 0.5686746835708618 · `ramp2c` = 1 0.6499999761581421 0 · `ramp2interp` = "linear" · `ramp3pos` = 1 · `ramp3c` = 1 0.38298022747039795 0 · `ramp3interp` = "linear"
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `ramp`

#### `/Orbit/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `vopsop7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = width · `existing1` = "error" · `createvarmap1` = "on" · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 0.001 0 0 0 · `string1` = ""

#### `/Orbit/merge1` — `merge`
- inputs: 0 ← `copy1`; 1 ← `attribcreate1`; 2 ← `attribcreate2`

#### `/Orbit/xform20` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1` — `subnet`

#### `/Orbit/merge8` — `merge`
- inputs: 0 ← `xform20`; 1 ← `box_grid_out1`

#### `/Orbit/transform1` — `xform`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Orbit/ORBIT_OUT` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Orbit/output0` — `output` [display, render]
- inputs: 0 ← `ORBIT_OUT`
- parms: `outputidx` = 0

### Network `/Orbit/vopsop6` (5 nodes, context Vop)


#### `/Orbit/vopsop6/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/Orbit/vopsop6/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = uv · `parmtype` = "vector" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = sop

#### `/Orbit/vopsop6/vectofloat1` — `vectofloat`
- inputs: 0 ← `bind1`

#### `/Orbit/vopsop6/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/Orbit/vopsop6/output1` — `output`
- inputs: 8 ← `ramp1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/Orbit/foreach1` (3 nodes, context Sop)


#### `/Orbit/foreach1/each1` — `each`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=5)]: `feedback` = ƒ`!ch("../mergeresults")` · `forpath` = .. · `group` = ƒ`ifs(!(!strcmp(chs("../fortype"), "group") || !strcmp(chs("../fortype"), "prim")), "", stamps("..", chs("../forstamp"), ""))` · `attrib` = ƒ`ifs(!!strcmp(chs("../fortype"), "attrib"), "", chs("../attrib"))` · `attribval` = ƒ`stamp("..", chs("../forstamp") + "1", 0)` ƒ`stamp("..", chs("../forstamp") + "2", 0)` ƒ`stamp("..", chs("../forstamp") + "3", 0)` · `attribtol` = ƒ`ch("../attribtol")` · `eachpoint` = ƒ`ch("../eachpoint")`

#### `/Orbit/foreach1/sort2` — `sort`
- inputs: 0 ← `each1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "shif" · `pointseed` = 0 · `pointoffset` = ƒ`$F` · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = time_offset · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "on" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "off"

#### `/Orbit/foreach1/delete1` — `delete` [display, render]
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = `npoints("../each1")-1 · `range` = 0 ƒ`$N`

### Network `/Orbit/vopsop7` (5 nodes, context Vop)


#### `/Orbit/vopsop7/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/Orbit/vopsop7/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = uv · `parmtype` = "vector" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = sop

#### `/Orbit/vopsop7/vectofloat1` — `vectofloat`
- inputs: 0 ← `bind1`

#### `/Orbit/vopsop7/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/Orbit/vopsop7/output1` — `output`
- inputs: 8 ← `ramp1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/Orbit/box_grid_out1` (30 nodes, context Sop)


#### `/Orbit/box_grid_out1/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 1 · `points` = 7 · `order` = 4

#### `/Orbit/box_grid_out1/pointwrangle1` — `pointwrangle`
- inputs: 0 ← `line1`
- parms: `snippet` = "@N = {1,0 ,0};"

#### `/Orbit/box_grid_out1/xform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 1 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1/pointwrangle2` — `pointwrangle`
- inputs: 0 ← `xform4`
- parms: `snippet` = "@N = {-1,0 ,0};"

#### `/Orbit/box_grid_out1/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 1 · `points` = ƒ`ch("../line1/points")` · `order` = 4

#### `/Orbit/box_grid_out1/pointwrangle3` — `pointwrangle`
- inputs: 0 ← `line3`
- parms: `snippet` = "@N = {0,1 ,0};"

#### `/Orbit/box_grid_out1/xform5` — `xform`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1/pointwrangle4` — `pointwrangle`
- inputs: 0 ← `xform5`
- parms: `snippet` = "@N = {0,-1 ,0};"

#### `/Orbit/box_grid_out1/merge2` — `merge`
- inputs: 0 ← `pointwrangle1`; 1 ← `pointwrangle2`; 2 ← `pointwrangle3`; 3 ← `pointwrangle4`

#### `/Orbit/box_grid_out1/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.05 · `points` = 2 · `order` = 4

#### `/Orbit/box_grid_out1/main_lines` — `group`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/Orbit/box_grid_out1/null1` — `null`
- inputs: 0 ← `main_lines`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Orbit/box_grid_out1/copy2` — `copy`
- inputs: 0 ← `line4`; 1 ← `null1`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/Orbit/box_grid_out1/carve7` — `carve`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/Orbit/box_grid_out1/connectivity1` — `connectivity`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=108)]: `connecttype` = "point" · `createvarmap` = "on" · `varname` = $CLASS

#### `/Orbit/box_grid_out1/partition1` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = curve$CLASS

#### `/Orbit/box_grid_out1/foreach2` — `foreach`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=5)]: `fortype` = "group" · `forstamp` = FORVALUE · `foridxstamp` = FORIDXVALUE · `groupmask` = curve* · `attrib` = "" · `attribtol` = 0.0010000000474974513 · `numrange` = 1 10 1 · `usemaxiter` = "off" · `maxiter` = 10 · `mergeresults` = "on" · `eachpoint` = "off" · `stopcondition` = 0

#### `/Orbit/box_grid_out1/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.01 · `points` = 2 · `order` = 4

#### `/Orbit/box_grid_out1/copy3` — `copy`
- inputs: 0 ← `line5`; 1 ← `foreach2`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/Orbit/box_grid_out1/merge3` — `merge`
- inputs: 0 ← `copy2`; 1 ← `null1`; 2 ← `copy3`

#### `/Orbit/box_grid_out1/xform6` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1/merge4` — `merge`
- inputs: 0 ← `merge3`; 1 ← `xform6`

#### `/Orbit/box_grid_out1/xform7` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1/merge5` — `merge`
- inputs: 0 ← `merge4`; 1 ← `xform7`

#### `/Orbit/box_grid_out1/xform8` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMAX` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1/xform9` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/Orbit/box_grid_out1/merge6` — `merge`
- inputs: 0 ← `xform8`; 1 ← `xform9`

#### `/Orbit/box_grid_out1/delete1` — `delete`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3347)]: `group` = main_lines · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Orbit/box_grid_out1/merge7` — `merge`
- inputs: 0 ← `delete1`; 1 ← `merge5`

#### `/Orbit/box_grid_out1/output0` — `output` [display, render]
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/Orbit/box_grid_out1/foreach2` (3 nodes, context Sop)


#### `/Orbit/box_grid_out1/foreach2/each1` — `each`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=5)]: `feedback` = ƒ`!ch("../mergeresults")` · `forpath` = .. · `group` = ƒ`ifs(!(!strcmp(chs("../fortype"), "group") || !strcmp(chs("../fortype"), "prim")), "", stamps("..", chs("../forstamp"), ""))` · `attrib` = ƒ`ifs(!!strcmp(chs("../fortype"), "attrib"), "", chs("../attrib"))` · `attribval` = ƒ`stamp("..", chs("../forstamp") + "1", 0)` ƒ`stamp("..", chs("../forstamp") + "2", 0)` ƒ`stamp("..", chs("../forstamp") + "3", 0)` · `attribtol` = ƒ`ch("../attribtol")` · `eachpoint` = ƒ`ch("../eachpoint")`

#### `/Orbit/box_grid_out1/foreach2/resample1` — `resample`
- inputs: 0 ← `each1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/Orbit/box_grid_out1/foreach2/delete6` — `delete` [display, render]
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../resample1")-1`" · `range` = 0 ƒ`$N`

### Network `/CreateBoxGrid` (153 nodes, context Sop)

- dots: __dot1 ← merge28 0 1; __dot2 ← group1 0 1
- network boxes: `netbox1`, `netbox2`

#### `/CreateBoxGrid/line_height` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../CONTROL/grid_height")` · `points` = 3 · `order` = 4

#### `/CreateBoxGrid/pointwrangle1` — `pointwrangle`
- inputs: 0 ← `line_height`
- parms: `snippet` = "@N = {1,0 ,0};"

#### `/CreateBoxGrid/xform4` — `xform`
- inputs: 0 ← `line_height`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../line_length/dist")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/pointwrangle2` — `pointwrangle`
- inputs: 0 ← `xform4`
- parms: `snippet` = "@N = {-1,0 ,0};"

#### `/CreateBoxGrid/line_length` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../CONTROL/grid_length")` · `points` = ƒ`ch("../line_height/points")` · `order` = 4

#### `/CreateBoxGrid/pointwrangle3` — `pointwrangle`
- inputs: 0 ← `line_length`
- parms: `snippet` = "@N = {0,1 ,0};"

#### `/CreateBoxGrid/xform5` — `xform`
- inputs: 0 ← `line_length`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../line_height/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/pointwrangle4` — `pointwrangle`
- inputs: 0 ← `xform5`
- parms: `snippet` = "@N = {0,-1 ,0};"

#### `/CreateBoxGrid/merge2` — `merge`
- inputs: 0 ← `pointwrangle3`; 1 ← `pointwrangle4`

#### `/CreateBoxGrid/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `grid_length` = ƒ`ch("../../grid_length")` · `grid_height` = ƒ`ch("../../grid_height")` · `grid_depth` = ƒ`ch("../../grid_depth")` · `gnomons_color` = ƒ`ch("../../GnomonsColorr")` ƒ`ch("../../GnomonsColorg")` ƒ`ch("../../GnomonsColorb")`
- spare parms: `copyinput`, `cacheinput`, `grid_length`, `grid_height`, `grid_depth`, `bound_color`, `gnomons_color`, `main_grid_div`

#### `/CreateBoxGrid/line_length1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../CONTROL/grid_depth")` · `points` = ƒ`ch("../line_height/points")` · `order` = 4

#### `/CreateBoxGrid/pointwrangle5` — `pointwrangle`
- inputs: 0 ← `line_length1`
- parms: `snippet` = "@N = {0,1,0};"

#### `/CreateBoxGrid/xform10` — `xform`
- inputs: 0 ← `pointwrangle5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../CONTROL/grid_height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/line_height1` — `line`
- comment: Referenced from line_height
- parms [defaults: consensus(n=191)]: `type` = ƒ`ch("../line_height/type")` · `origin` = ƒ`ch("../line_height/originx")` ƒ`ch("../line_height/originy")` ƒ`ch("../line_height/originz")` · `dir` = ƒ`ch("../line_height/dirx")` ƒ`ch("../line_height/diry")` ƒ`ch("../line_height/dirz")` · `dist` = ƒ`ch("../line_height/dist")` · `points` = ƒ`ch("../line_height/points")` · `order` = ƒ`ch("../line_height/order")`

#### `/CreateBoxGrid/pointwrangle8` — `pointwrangle`
- inputs: 0 ← `line_height1`
- parms: `snippet` = "@N = {0,0,-1};"

#### `/CreateBoxGrid/xform13` — `xform`
- inputs: 0 ← `pointwrangle8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../CONTROL/grid_depth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/pointwrangle9` — `pointwrangle`
- inputs: 0 ← `xform13`
- parms: `snippet` = "@N = {0,0,1};"

#### `/CreateBoxGrid/merge15` — `merge`
- inputs: 0 ← `pointwrangle8`; 1 ← `pointwrangle9`

#### `/CreateBoxGrid/height_DELETE` — `group`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/pointwrangle11` — `pointwrangle`
- inputs: 0 ← `line_length1`
- parms: `snippet` = "@N = {1,0,0};"

#### `/CreateBoxGrid/depth_DELETE1` — `group`
- inputs: 0 ← `pointwrangle11`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/merge18` — `merge`
- inputs: 0 ← `depth_DELETE1`; 1 ← `pointwrangle5`

#### `/CreateBoxGrid/pointwrangle7` — `pointwrangle`
- inputs: 0 ← `xform10`
- parms: `snippet` = "@N = {0,-1 ,0};"

#### `/CreateBoxGrid/depth_DELETE` — `group`
- inputs: 0 ← `xform10`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/pointwrangle10` — `pointwrangle`
- inputs: 0 ← `depth_DELETE`
- parms: `snippet` = "@N = {1,0 ,0};"

#### `/CreateBoxGrid/merge19` — `merge`
- inputs: 0 ← `pointwrangle7`; 1 ← `pointwrangle10`

#### `/CreateBoxGrid/merge20` — `merge`
- inputs: 0 ← `merge18`; 1 ← `merge19`

#### `/CreateBoxGrid/depth_lines` — `group`
- inputs: 0 ← `merge20`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/DEPTH_LINES_OUT` — `null`
- inputs: 0 ← `depth_lines`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/merge1` — `merge`
- inputs: 0 ← `height_DELETE`; 1 ← `DEPTH_LINES_OUT`

#### `/CreateBoxGrid/xform11` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../CONTROL/grid_length")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/right` — `group`
- inputs: 0 ← `xform11`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/xform14` — `xform`
- inputs: 0 ← `right`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/merge8` — `merge`
- inputs: 0 ← `merge1`; 1 ← `xform14`

#### `/CreateBoxGrid/merge11` — `merge`
- inputs: 0 ← `pointwrangle1`; 1 ← `pointwrangle2`

#### `/CreateBoxGrid/height_lines` — `group`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/pointwrangle6` — `pointwrangle`
- inputs: 0 ← `line_length`
- parms: `snippet` = "@N = {0,0 ,-1};"

#### `/CreateBoxGrid/pointwrangle12` — `pointwrangle`
- inputs: 0 ← `xform5`
- parms: `snippet` = "@N = {0,0,-1};"

#### `/CreateBoxGrid/merge16` — `merge`
- inputs: 0 ← `pointwrangle6`; 1 ← `pointwrangle12`

#### `/CreateBoxGrid/length_lines_TO_DELETE` — `group`
- inputs: 0 ← `merge16`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/length_lines` — `group`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/LENGTH_LINES_OUT` — `null`
- inputs: 0 ← `length_lines`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/merge21` — `merge`
- inputs: 0 ← `length_lines_TO_DELETE`; 1 ← `LENGTH_LINES_OUT`

#### `/CreateBoxGrid/merge12` — `merge`
- inputs: 0 ← `height_lines`; 1 ← `merge21`

#### `/CreateBoxGrid/front_lines` — `group`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/xform12` — `xform`
- inputs: 0 ← `front_lines`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../CONTROL/grid_depth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/front` — `group`
- inputs: 0 ← `front_lines`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/back` — `group`
- inputs: 0 ← `xform12`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.2 · `points` = 2 · `order` = 4

#### `/CreateBoxGrid/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_GNOMONS

#### `/CreateBoxGrid/copy4` — `copy`
- inputs: 0 ← `line1`; 1 ← `object_merge1`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/merge13` — `merge`
- inputs: 0 ← `front`; 1 ← `back`

#### `/CreateBoxGrid/FRONT_OUT` — `null`
- inputs: 0 ← `merge13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/SIDE_CURVES_OUT` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/merge14` — `merge`
- inputs: 0 ← `FRONT_OUT`; 1 ← `SIDE_CURVES_OUT`

#### `/CreateBoxGrid/object_merge_SMALL_DIVS` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SMALL_DIVISIONS_OUT

#### `/CreateBoxGrid/color_SMALL_DIVS` — `color`
- inputs: 0 ← `object_merge_SMALL_DIVS`
- parms: `color` = ƒ`ch("../../SmallDivColorr")` ƒ`ch("../../SmallDivColorg")` ƒ`ch("../../SmallDivColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBoxGrid/object_merge_GUIDE_BOUNDS` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../GUIDE_BOUNDS_OUT

#### `/CreateBoxGrid/color_BOUNDS` — `color`
- inputs: 0 ← `object_merge_GUIDE_BOUNDS`
- parms: `color` = ƒ`ch("../../ColorBoundsr")` ƒ`ch("../../ColorBoundsg")` ƒ`ch("../../ColorBoundsb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBoxGrid/front_gnomons` — `group`
- inputs: 0 ← `copy4`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/CreateBoxGrid/object_merge_GNOMONS` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MAIN_GNOMONS_OUT

#### `/CreateBoxGrid/color_GNOMONS` — `color`
- inputs: 0 ← `object_merge_GNOMONS`
- parms: `color` = ƒ`ch("../CONTROL/gnomons_colorr")` ƒ`ch("../CONTROL/gnomons_colorg")` ƒ`ch("../CONTROL/gnomons_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBoxGrid/delete2` — `delete`
- inputs: 0 ← `SIDE_CURVES_OUT`
- parms [defaults: consensus(n=3347)]: `group` = "depth_DELETE height_DELETE depth_DELETE1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT_GNOMONS

#### `/CreateBoxGrid/resample2` — `resample`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/CreateBoxGrid/connectivity3` — `connectivity`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=108)]: `createvarmap` = "on" · `varname` = $CLASS

#### `/CreateBoxGrid/partition3` — `partition`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=51)]: `rule` = curve$CLASS

#### `/CreateBoxGrid/foreach3` — `foreach`
- inputs: 0 ← `partition3`
- parms [defaults: consensus(n=5)]: `fortype` = "group" · `forstamp` = FORVALUE · `foridxstamp` = FORIDXVALUE · `groupmask` = curve* · `attrib` = "" · `attribtol` = 0.0010000000474974513 · `numrange` = 1 10 1 · `usemaxiter` = "off" · `maxiter` = 10 · `mergeresults` = "on" · `eachpoint` = "off" · `stopcondition` = 0

#### `/CreateBoxGrid/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.075 · `points` = 2 · `order` = 4

#### `/CreateBoxGrid/copy6` — `copy`
- inputs: 0 ← `line3`; 1 ← `foreach3`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/OUT_GNOMONS` — `null`
- inputs: 0 ← `merge14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/SMALL_DIVISIONS_OUT` — `null`
- inputs: 0 ← `copy6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/MAIN_GNOMONS_OUT` — `null`
- inputs: 0 ← `front_gnomons`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/delete4` — `delete`
- inputs: 0 ← `FRONT_OUT`
- parms [defaults: consensus(n=3347)]: `group` = length_lines_TO_DELETE · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/merge23` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete2`

#### `/CreateBoxGrid/GUIDE_BOUNDS_OUT` — `null`
- inputs: 0 ← `merge23`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LARGE_GRID_OUT

#### `/CreateBoxGrid/merge30` — `merge`
- inputs: 0 ← `object_merge6`; 1 ← `color_GNOMONS`

#### `/CreateBoxGrid/switch4` — `switch`
- inputs: 0 ← `object_merge6`; 1 ← `merge30`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBoxGrid/merge31` — `merge`
- inputs: 0 ← `switch4`; 1 ← `color_BOUNDS`

#### `/CreateBoxGrid/switch5` — `switch`
- inputs: 0 ← `switch4`; 1 ← `merge31`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBoxGrid/switch6` — `switch`
- inputs: 0 ← `switch5`; 1 ← `color_SMALL_DIVS`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateBoxGrid/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `switch6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = width · `existing1` = "error" · `createvarmap1` = "on" · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 0.01 0 0 0 · `string1` = ""

#### `/CreateBoxGrid/transform2` — `xform`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBoxGrid/GRID_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LENGTH_LINES_OUT

#### `/CreateBoxGrid/resample1` — `resample`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/CreateBoxGrid/delete1` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/delete5` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../delete5")`" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/line_HEIGHT_02` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../CONTROL/grid_height")` · `points` = 2 · `order` = 4

#### `/CreateBoxGrid/pointwrangle13` — `pointwrangle`
- inputs: 0 ← `delete6`
- parms: `snippet` = "@N = {0,1,0};"

#### `/CreateBoxGrid/copy1` — `copy`
- inputs: 0 ← `line_HEIGHT_02`; 1 ← `pointwrangle13`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../CONTROL/grid_height")` · `points` = 2 · `order` = 4

#### `/CreateBoxGrid/resample3` — `resample`
- inputs: 0 ← `line5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/CreateBoxGrid/pointwrangle14` — `pointwrangle`
- inputs: 0 ← `resample3`
- parms: `snippet` = "@N = {1,0 ,0};"

#### `/CreateBoxGrid/delete7` — `delete`
- inputs: 0 ← `pointwrangle14`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../delete5")`" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/line_LENGTH_02` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../CONTROL/grid_length")` · `points` = 2 · `order` = 4

#### `/CreateBoxGrid/copy7` — `copy`
- inputs: 0 ← `line_LENGTH_02`; 1 ← `delete7`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/merge3` — `merge`
- inputs: 0 ← `copy7`; 1 ← `copy1`

#### `/CreateBoxGrid/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../DEPTH_LINES_OUT

#### `/CreateBoxGrid/delete10` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = "depth_DELETE1 depth_DELETE" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/delete8` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/resample5` — `resample`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/CreateBoxGrid/delete11` — `delete`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../resample5")`" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/pointwrangle15` — `pointwrangle`
- inputs: 0 ← `delete11`
- parms: `snippet` = "@N = {0,1,0};"

#### `/CreateBoxGrid/copy8` — `copy`
- inputs: 0 ← `line_HEIGHT_02`; 1 ← `pointwrangle15`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/line_DEPTH_02` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../CONTROL/grid_depth")` · `points` = 2 · `order` = 4

#### `/CreateBoxGrid/pointwrangle17` — `pointwrangle`
- inputs: 0 ← `resample3`
- parms: `snippet` = "@N = {0,0 ,-1};"

#### `/CreateBoxGrid/delete13` — `delete`
- inputs: 0 ← `pointwrangle17`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../delete5")`" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/copy10` — `copy`
- inputs: 0 ← `line_DEPTH_02`; 1 ← `delete13`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/merge24` — `merge`
- inputs: 0 ← `copy8`; 1 ← `copy10`

#### `/CreateBoxGrid/xform6` — `xform`
- inputs: 0 ← `merge24`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../CONTROL/grid_length")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/merge26` — `merge`
- inputs: 0 ← `merge24`; 1 ← `xform6`

#### `/CreateBoxGrid/delete9` — `delete`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/resample6` — `resample`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/CreateBoxGrid/delete12` — `delete`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../resample6")`" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/pointwrangle16` — `pointwrangle`
- inputs: 0 ← `delete12`
- parms: `snippet` = "@N = {1,0,0};"

#### `/CreateBoxGrid/copy9` — `copy`
- inputs: 0 ← `line_LENGTH_02`; 1 ← `pointwrangle16`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/pointwrangle18` — `pointwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@N = {0,0 ,-1};"

#### `/CreateBoxGrid/delete14` — `delete`
- inputs: 0 ← `pointwrangle18`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../pointwrangle18")`" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/copy11` — `copy`
- inputs: 0 ← `line_DEPTH_02`; 1 ← `delete14`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/CreateBoxGrid/merge25` — `merge`
- inputs: 0 ← `copy9`; 1 ← `copy11`

#### `/CreateBoxGrid/xform7` — `xform`
- inputs: 0 ← `merge25`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../CONTROL/grid_height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/merge27` — `merge`
- inputs: 0 ← `merge25`; 1 ← `xform7`

#### `/CreateBoxGrid/xform1` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../CONTROL/grid_depth")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/CreateBoxGrid/merge4` — `merge`
- inputs: 0 ← `merge3`; 1 ← `xform1`

#### `/CreateBoxGrid/merge28` — `merge`
- inputs: 0 ← `merge26`; 1 ← `merge27`; 2 ← `merge4`

#### `/CreateBoxGrid/resample4` — `resample`
- inputs: 0 ← `merge28`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10 · `useattribs` = "off" · `allequal` = "off"

#### `/CreateBoxGrid/carve1` — `carve`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateBoxGrid/fuse1` — `fuse`
- inputs: 0 ← `carve1`

#### `/CreateBoxGrid/primitive1` — `primitive`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=73)]: `s` = 0.51 0.51 0.51 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `xformattribs` = N · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `alpha` = ƒ`$CA` · `crease` = ƒ`$CREASE` · `doweight` = "on" · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateBoxGrid/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `primitive1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBoxGrid/color_GRID` — `color`
- inputs: 0 ← `primitive1`
- parms: `color` = ƒ`ch("../../GridColorr")` ƒ`ch("../../GridColorg")` ƒ`ch("../../GridColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBoxGrid/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = 0.4 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateBoxGrid/intersectionanalysis1` — `intersectionanalysis`
- inputs: 0 ← `merge28`
- parms [defaults: consensus(n=3)]: `agroup` = "" · `bgroup` = "" · `useproxtol` = "on" · `proxtol` = 0.01 · `detectverts` = "off" · `outputsegs` = "off" · `useinputnumattrib` = "off" · `inputnumattrib` = sourceinput · `useprimnumattrib` = "off" · `primnumattrib` = sourceprim · `useprimuvwattrib` = "off" · `primuvwattrib` = sourceprimuv · `useptnumattrib` = "off" · `ptnumattrib` = sourceptnum

#### `/CreateBoxGrid/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `intersectionanalysis1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateBoxGrid/group1` — `groupcreate`
- inputs: 0 ← `color_GRID`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateBoxGrid/delete16` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.05 · `deldegenpoints` = "on"

#### `/CreateBoxGrid/primitive2` — `primitive`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=73)]: `s` = 1 1 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateBoxGrid/connectivity1` — `connectivity`
- inputs: 0 ← `primitive2`

#### `/CreateBoxGrid/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateBoxGrid/transform1` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateBoxGrid/foreach_end1` — `block_end`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateBoxGrid/color_GRID1` — `color`
- inputs: 0 ← `foreach_end1`
- parms: `color` = ƒ`ch("../../ColorCenterCrossr")` ƒ`ch("../../ColorCenterCrossg")` ƒ`ch("../../ColorCenterCrossb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateBoxGrid/attribdelete1` — `attribdelete`
- inputs: 0 ← `color_GRID1`
- parms: `primdel` = class

#### `/CreateBoxGrid/delete15` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateBoxGrid/merge29` — `merge`
- inputs: 0 ← `attribdelete1`; 1 ← `delete15`

#### `/CreateBoxGrid/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge29`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateBoxGrid/LARGE_GRID_OUT` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateBoxGrid/output0` — `output` [display, render]
- inputs: 0 ← `GRID_OUT`
- parms: `outputidx` = 0

#### `/CreateBoxGrid/switch3` — `switch`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/CreateBoxGrid/foreach3` (2 nodes, context Sop)


#### `/CreateBoxGrid/foreach3/each1` — `each`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=5)]: `feedback` = ƒ`!ch("../mergeresults")` · `forpath` = .. · `group` = ƒ`ifs(!(!strcmp(chs("../fortype"), "group") || !strcmp(chs("../fortype"), "prim")), "", stamps("..", chs("../forstamp"), ""))` · `attrib` = ƒ`ifs(!!strcmp(chs("../fortype"), "attrib"), "", chs("../attrib"))` · `attribval` = ƒ`stamp("..", chs("../forstamp") + "1", 0)` ƒ`stamp("..", chs("../forstamp") + "2", 0)` ƒ`stamp("..", chs("../forstamp") + "3", 0)` · `attribtol` = ƒ`ch("../attribtol")` · `eachpoint` = ƒ`ch("../eachpoint")`

#### `/CreateBoxGrid/foreach3/delete1` — `delete` [display, render]
- inputs: 0 ← `each1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `entity` = "point" · `pattern` = "0, `npoints("../each1")-1`" · `range` = 0 ƒ`$N`

### Network `/chops` (41 nodes, context Chop)


#### `/chops/trigger3` — `trigger`
- extra files (locked/stashed data?): trigger3.chop
- parms [defaults: consensus(n=4)]: `threshold` = "on" · `threshup` = 0 · `threshdown` = 0 · `retrigger` = 0 · `mintrigger` = 0 · `triggeron` = "increase" · `delay` = 0 · `attack` = 0 · `ashape` = "halfcos" · `peak` = 1 · `peaklen` = 0 · `decay` = 3 · `dshape` = "halfcos" · `sustain` = 0 · `release` = 1 · `rshape` = "halfcos" · `channame` = chan1 · `rate` = 30 · `complete` = "on" · `remainder` = "extend" · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.44999998807907104 · `gcolorstep` = 0.05

#### `/chops/constant4` — `constant`
- extra files (locked/stashed data?): constant4.chop
- parms [defaults: consensus(n=6)]: `name0` = chan[0-`nprims("../../CarvedCircles/CURVE_OUT")-1`] · `value0` = 1 · `name1` = "" · `value1` = 0 · `name2` = "" · `value2` = 0 · `name3` = "" · `value3` = 0 · `name4` = "" · `value4` = 0 · `name5` = "" · `value5` = 0 · `name6` = "" · `value6` = 0 · `name7` = "" · `value7` = 0 · `name8` = "" · `value8` = 0 · `name9` = "" · `value9` = 0 · `name10` = "" · `value10` = 0 · `name11` = "" · `value11` = 0 · `name12` = "" · `value12` = 0 · `name13` = "" · `value13` = 0 · `name14` = "" · `value14` = 0 · `name15` = "" · `value15` = 0 · `name16` = "" · `value16` = 0 · `name17` = "" · `value17` = 0 · `name18` = "" · `value18` = 0 · `name19` = "" · `value19` = 0 · `name20` = "" · `value20` = 0 · `name21` = "" · `value21` = 0 · `name22` = "" · `value22` = 0 · `name23` = "" · `value23` = 0 · `name24` = "" · `value24` = 0 · `name25` = "" · `value25` = 0 · `name26` = "" · `value26` = 0 · `name27` = "" · `value27` = 0 · `name28` = "" · `value28` = 0 · `name29` = "" · `value29` = 0 · `name30` = "" · `value30` = 0 · `name31` = "" · `value31` = 0 · `name32` = "" · `value32` = 0 · `name33` = "" · `value33` = 0 · `name34` = "" · `value34` = 0 · `name35` = "" · `value35` = 0 · `name36` = "" · `value36` = 0 · `name37` = "" · `value37` = 0 · `name38` = "" · `value38` = 0 · `name39` = "" · `value39` = 0 · `snap` = 0 · `first` = 0 · `current` = "on" · `single` = "off" · `start` = 1 · `end` = 1440 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/math15` — `math`
- inputs: 0 ← `trigger3`
- extra files (locked/stashed data?): math15.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 1 · `postoff` = 0 · `fromrange` = 0 ƒ`icmax(0,0)` · `torange` = 1 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.44999998807907104 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/constant5` — `constant`
- extra files (locked/stashed data?): constant5.chop
- parms [defaults: consensus(n=6)]: `name0` = chan1 · `value0` = 1 · `name1` = "" · `value1` = 0 · `name2` = "" · `value2` = 0 · `name3` = "" · `value3` = 0 · `name4` = "" · `value4` = 0 · `name5` = "" · `value5` = 0 · `name6` = "" · `value6` = 0 · `name7` = "" · `value7` = 0 · `name8` = "" · `value8` = 0 · `name9` = "" · `value9` = 0 · `name10` = "" · `value10` = 0 · `name11` = "" · `value11` = 0 · `name12` = "" · `value12` = 0 · `name13` = "" · `value13` = 0 · `name14` = "" · `value14` = 0 · `name15` = "" · `value15` = 0 · `name16` = "" · `value16` = 0 · `name17` = "" · `value17` = 0 · `name18` = "" · `value18` = 0 · `name19` = "" · `value19` = 0 · `name20` = "" · `value20` = 0 · `name21` = "" · `value21` = 0 · `name22` = "" · `value22` = 0 · `name23` = "" · `value23` = 0 · `name24` = "" · `value24` = 0 · `name25` = "" · `value25` = 0 · `name26` = "" · `value26` = 0 · `name27` = "" · `value27` = 0 · `name28` = "" · `value28` = 0 · `name29` = "" · `value29` = 0 · `name30` = "" · `value30` = 0 · `name31` = "" · `value31` = 0 · `name32` = "" · `value32` = 0 · `name33` = "" · `value33` = 0 · `name34` = "" · `value34` = 0 · `name35` = "" · `value35` = 0 · `name36` = "" · `value36` = 0 · `name37` = "" · `value37` = 0 · `name38` = "" · `value38` = 0 · `name39` = "" · `value39` = 0 · `snap` = 0 · `first` = 0 · `current` = "on" · `single` = "off" · `start` = 1 · `end` = 1440 · `rate` = 30 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.44999998807907104 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/sequence1` — `sequence`
- inputs: 0 ← `math15`; 1 ← `constant5`
- extra files (locked/stashed data?): sequence1.chop
- parms [defaults: consensus(n=2)]: `blendmethod` = "pre" · `blendfunc` = "cos" · `blendregion` = 0 · `blendbias` = 0 · `match` = "index" · `matchfailure` = "ignore" · `step` = 0 · `stepscope` = * · `blendscope` = * · `transscope` = "" "" "" · `quatrot` = "off" · `shortrot` = "off" · `rotscope` = *r? · `cyclelen` = 360 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/shift3` — `shift`
- inputs: 0 ← `sequence1`
- extra files (locked/stashed data?): shift3.chop
- parms [defaults: consensus(n=4)]: `reference` = "refstart" · `relative` = "abs" · `start` = 0 · `end` = 0 · `scroll` = ƒ`stamp("../copy4",shift,0)` · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0.44999998807907104 · `gcolorstep` = 0.05

#### `/chops/trim1` — `trim` [render]
- inputs: 0 ← `shift3`
- extra files (locked/stashed data?): trim1.chop
- parms [defaults: consensus(n=2)]: `relative` = "abs" · `start` = 1 · `end` = 1440 · `discard` = "trimExt" · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0 · `gcolorstep` = 0.05

#### `/chops/copy4` — `copy`
- inputs: 0 ← `constant4`; 1 ← `trim1`
- extra files (locked/stashed data?): copy4.chop
- parms [defaults: consensus(n=3)]: `method` = "trigger" · `output` = "match" · `threshold` = 0 · `remainder` = "crop" · `keep` = "on" · `cook` = "on" · `param1` = shift · `val1` = ƒ`$C*ch("../../CONTROL/carve_offset")` · `param2` = "" · `val2` = 0 · `param3` = "" · `val3` = 0 · `param4` = "" · `val4` = 0 · `param5` = "" · `val5` = 0 · `param6` = "" · `val6` = 0 · `param7` = "" · `val7` = 0 · `param8` = "" · `val8` = 0 · `param9` = "" · `val9` = 0 · `param10` = "" · `val10` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/TRIGGER_OUT` — `null`
- inputs: 0 ← `copy4`
- extra files (locked/stashed data?): TRIGGER_OUT.chop
- parms: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/trigger4` — `trigger`
- extra files (locked/stashed data?): trigger4.chop
- parms [defaults: consensus(n=4)]: `threshold` = "on" · `threshup` = 0 · `threshdown` = 0 · `retrigger` = 0 · `mintrigger` = 0 · `triggeron` = "increase" · `delay` = 0 · `attack` = 0 · `ashape` = "halfcos" · `peak` = 1 · `peaklen` = 0 · `decay` = 1.1295000000000002 · `dshape` = "halfcos" · `sustain` = 0 · `release` = 0 · `rshape` = "halfcos" · `channame` = chan1 · `rate` = 24 · `complete` = "on" · `remainder` = "extend" · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.44999998807907104 · `gcolorstep` = 0.05

#### `/chops/constant6` — `constant`
- extra files (locked/stashed data?): constant6.chop
- parms [defaults: consensus(n=6)]: `name0` = chan[0-`nprims("../../CarvedCircles/CURVE_OUT")-1`] · `value0` = 1 · `name1` = "" · `value1` = 0 · `name2` = "" · `value2` = 0 · `name3` = "" · `value3` = 0 · `name4` = "" · `value4` = 0 · `name5` = "" · `value5` = 0 · `name6` = "" · `value6` = 0 · `name7` = "" · `value7` = 0 · `name8` = "" · `value8` = 0 · `name9` = "" · `value9` = 0 · `name10` = "" · `value10` = 0 · `name11` = "" · `value11` = 0 · `name12` = "" · `value12` = 0 · `name13` = "" · `value13` = 0 · `name14` = "" · `value14` = 0 · `name15` = "" · `value15` = 0 · `name16` = "" · `value16` = 0 · `name17` = "" · `value17` = 0 · `name18` = "" · `value18` = 0 · `name19` = "" · `value19` = 0 · `name20` = "" · `value20` = 0 · `name21` = "" · `value21` = 0 · `name22` = "" · `value22` = 0 · `name23` = "" · `value23` = 0 · `name24` = "" · `value24` = 0 · `name25` = "" · `value25` = 0 · `name26` = "" · `value26` = 0 · `name27` = "" · `value27` = 0 · `name28` = "" · `value28` = 0 · `name29` = "" · `value29` = 0 · `name30` = "" · `value30` = 0 · `name31` = "" · `value31` = 0 · `name32` = "" · `value32` = 0 · `name33` = "" · `value33` = 0 · `name34` = "" · `value34` = 0 · `name35` = "" · `value35` = 0 · `name36` = "" · `value36` = 0 · `name37` = "" · `value37` = 0 · `name38` = "" · `value38` = 0 · `name39` = "" · `value39` = 0 · `snap` = 0 · `first` = 0 · `current` = "on" · `single` = "off" · `start` = 1 · `end` = 1440 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/math16` — `math`
- inputs: 0 ← `trigger4`
- extra files (locked/stashed data?): math16.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 1 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 1 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.44999998807907104 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/constant7` — `constant`
- extra files (locked/stashed data?): constant7.chop
- parms [defaults: consensus(n=6)]: `name0` = chan1 · `value0` = 1 · `name1` = "" · `value1` = 0 · `name2` = "" · `value2` = 0 · `name3` = "" · `value3` = 0 · `name4` = "" · `value4` = 0 · `name5` = "" · `value5` = 0 · `name6` = "" · `value6` = 0 · `name7` = "" · `value7` = 0 · `name8` = "" · `value8` = 0 · `name9` = "" · `value9` = 0 · `name10` = "" · `value10` = 0 · `name11` = "" · `value11` = 0 · `name12` = "" · `value12` = 0 · `name13` = "" · `value13` = 0 · `name14` = "" · `value14` = 0 · `name15` = "" · `value15` = 0 · `name16` = "" · `value16` = 0 · `name17` = "" · `value17` = 0 · `name18` = "" · `value18` = 0 · `name19` = "" · `value19` = 0 · `name20` = "" · `value20` = 0 · `name21` = "" · `value21` = 0 · `name22` = "" · `value22` = 0 · `name23` = "" · `value23` = 0 · `name24` = "" · `value24` = 0 · `name25` = "" · `value25` = 0 · `name26` = "" · `value26` = 0 · `name27` = "" · `value27` = 0 · `name28` = "" · `value28` = 0 · `name29` = "" · `value29` = 0 · `name30` = "" · `value30` = 0 · `name31` = "" · `value31` = 0 · `name32` = "" · `value32` = 0 · `name33` = "" · `value33` = 0 · `name34` = "" · `value34` = 0 · `name35` = "" · `value35` = 0 · `name36` = "" · `value36` = 0 · `name37` = "" · `value37` = 0 · `name38` = "" · `value38` = 0 · `name39` = "" · `value39` = 0 · `snap` = 0 · `first` = 0 · `current` = "on" · `single` = "off" · `start` = 1 · `end` = 1440 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.44999998807907104 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/sequence2` — `sequence`
- inputs: 0 ← `math16`; 1 ← `constant7`
- extra files (locked/stashed data?): sequence2.chop
- parms [defaults: consensus(n=2)]: `blendmethod` = "pre" · `blendfunc` = "cos" · `blendregion` = 0 · `blendbias` = 0 · `match` = "index" · `matchfailure` = "ignore" · `step` = 0 · `stepscope` = * · `blendscope` = * · `transscope` = "" "" "" · `quatrot` = "off" · `shortrot` = "off" · `rotscope` = *r? · `cyclelen` = 360 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/shift4` — `shift`
- inputs: 0 ← `sequence2`
- extra files (locked/stashed data?): shift4.chop
- parms [defaults: consensus(n=4)]: `reference` = "refstart" · `relative` = "abs" · `start` = 0 · `end` = 0 · `scroll` = ƒ`stamp("../copy5",shift,0)` · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0.44999998807907104 · `gcolorstep` = 0.05

#### `/chops/trim2` — `trim` [render]
- inputs: 0 ← `shift4`
- extra files (locked/stashed data?): trim2.chop
- parms [defaults: consensus(n=2)]: `relative` = "abs" · `start` = 1 · `end` = 1440 · `discard` = "trimExt" · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0 · `gcolorstep` = 0.05

#### `/chops/copy5` — `copy`
- inputs: 0 ← `constant6`; 1 ← `trim2`
- extra files (locked/stashed data?): copy5.chop
- parms [defaults: consensus(n=3)]: `method` = "trigger" · `output` = "match" · `threshold` = 0 · `remainder` = "crop" · `keep` = "on" · `cook` = "on" · `param1` = shift · `val1` = ƒ`$C*ch("../../CONTROL/carve_offset")` · `param2` = "" · `val2` = 0 · `param3` = "" · `val3` = 0 · `param4` = "" · `val4` = 0 · `param5` = "" · `val5` = 0 · `param6` = "" · `val6` = 0 · `param7` = "" · `val7` = 0 · `param8` = "" · `val8` = 0 · `param9` = "" · `val9` = 0 · `param10` = "" · `val10` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/TRIGGER_OUT1` — `null`
- inputs: 0 ← `copy5`
- extra files (locked/stashed data?): TRIGGER_OUT1.chop
- parms: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/delay1` — `delay`
- inputs: 0 ← `copy4`
- extra files (locked/stashed data?): delay1.chop
- parms [defaults: consensus(n=1)]: `numcopies` = 1 · `remainder` = "crop" · `delay1` = 2 · `gain1` = 1 · `delay2` = 1 · `gain2` = 1 · `delay3` = 1 · `gain3` = 1 · `delay4` = 1 · `gain4` = 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/TRIGGER_OUT2` — `null`
- inputs: 0 ← `delay1`
- extra files (locked/stashed data?): TRIGGER_OUT2.chop
- parms: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/pulse1` — `pulse`
- extra files (locked/stashed data?): pulse1.chop
- parms [defaults: consensus(n=2)]: `number` = 5 · `interp` = "nointerp" · `width` = 0 · `limit` = "nolimit" · `min` = 0 · `max` = 1 · `lastpulse` = "off" · `pulse0` = 1 · `pulse1` = 1 · `pulse2` = 1 · `pulse3` = 1 · `pulse4` = 1 · `pulse5` = 1 · `pulse6` = 1 · `pulse7` = 1 · `pulse8` = 1 · `pulse9` = 1 · `pulse10` = 1 · `pulse11` = 1 · `pulse12` = 1 · `pulse13` = 1 · `pulse14` = 1 · `pulse15` = 1 · `pulse16` = 1 · `pulse17` = 1 · `pulse18` = 1 · `pulse19` = 1 · `pulse20` = 1 · `pulse21` = 1 · `pulse22` = 1 · `pulse23` = 1 · `pulse24` = 1 · `pulse25` = 1 · `pulse26` = 1 · `pulse27` = 1 · `pulse28` = 1 · `pulse29` = 1 · `pulse30` = 1 · `pulse31` = 1 · `channelname` = chan1 · `start` = 0 · `end` = 1280 · `rate` = 30 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/pulse2` — `pulse` [render]
- extra files (locked/stashed data?): pulse2.chop
- parms [defaults: consensus(n=2)]: `number` = 16 · `interp` = "nointerp" · `width` = 0 · `limit` = "nolimit" · `min` = 0 · `max` = 1 · `lastpulse` = "off" · `pulse0` = 1 · `pulse1` = 1 · `pulse2` = 1 · `pulse3` = 1 · `pulse4` = 1 · `pulse5` = 1 · `pulse6` = 1 · `pulse7` = 1 · `pulse8` = 1 · `pulse9` = 1 · `pulse10` = 1 · `pulse11` = 1 · `pulse12` = 1 · `pulse13` = 1 · `pulse14` = 1 · `pulse15` = 1 · `pulse16` = 1 · `pulse17` = 1 · `pulse18` = 1 · `pulse19` = 1 · `pulse20` = 1 · `pulse21` = 1 · `pulse22` = 1 · `pulse23` = 1 · `pulse24` = 1 · `pulse25` = 1 · `pulse26` = 1 · `pulse27` = 1 · `pulse28` = 1 · `pulse29` = 1 · `pulse30` = 1 · `pulse31` = 1 · `channelname` = chan1 · `start` = 1 · `end` = 660 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.44999998807907104 0 · `gcolorstep` = 0.05

#### `/chops/trigger1` — `trigger`
- inputs: 0 ← `pulse2`
- extra files (locked/stashed data?): trigger1.chop
- parms [defaults: consensus(n=4)]: `threshold` = "on" · `threshup` = 0 · `threshdown` = 0 · `retrigger` = 0 · `mintrigger` = 0 · `triggeron` = "increase" · `delay` = 0 · `attack` = 0.113 · `ashape` = "halfcos" · `peak` = 1 · `peaklen` = 0.1 · `decay` = 1.131 · `dshape` = "halfcos" · `sustain` = 0 · `release` = 0.3 · `rshape` = "halfcos" · `channame` = chan1 · `rate` = 24 · `complete` = "on" · `remainder` = "extend" · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/shift1` — `shift`
- inputs: 0 ← `trigger1`
- extra files (locked/stashed data?): shift1.chop
- parms [defaults: consensus(n=4)]: `reference` = "refstart" · `relative` = "abs" · `start` = 0 · `end` = 0 · `scroll` = 1 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.44999998807907104 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/math4` — `math`
- inputs: 0 ← `shift1`
- extra files (locked/stashed data?): math4.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 3.3 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 0 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.44999998807907104 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/math5` — `math`
- inputs: 0 ← `math4`
- extra files (locked/stashed data?): math5.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 1 · `gain` = 1 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 0 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.44999998807907104 · `gcolorstep` = 0.05

#### `/chops/PULSE_01_OUT` — `null`
- inputs: 0 ← `math5`
- extra files (locked/stashed data?): PULSE_01_OUT.chop
- parms: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/noise1` — `noise`
- extra files (locked/stashed data?): noise1.chop
- parms [defaults: consensus(n=3)]: `function` = "sparse" · `seed` = 10 · `period` = 10 · `harmon` = 4 · `spread` = 2 · `rough` = 0.737 · `exp` = 1 · `numint` = 2 · `amp` = 0.1 · `xOrd` = "srt" · `rOrd` = "xyz" · `trans` = 0 0 0 · `rotate` = 0 0 0 · `scale` = 1 1 1 · `pivot` = 0 0 0 · `constraint` = "none" · `constrstart` = 0 · `constrend` = 0 · `constrmean` = 0 · `normal` = "on" · `channelname` = chan1 · `range` = "user" · `start` = 1 · `end` = 660 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/limit1` — `limit`
- inputs: 0 ← `noise1`
- extra files (locked/stashed data?): limit1.chop
- parms [defaults: consensus(n=1)]: `type` = "clamp" · `min` = 0 · `max` = 1 · `positive` = "off" · `norm` = "off" · `quantvalue` = "off" · `vstep` = 0.1 · `voffset` = 0 · `quantindex` = "off" · `istep` = 0.1 · `ioffset` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.44999998807907104 0 · `gcolorstep` = 0.05

#### `/chops/filter1` — `filter`
- inputs: 0 ← `limit1`
- extra files (locked/stashed data?): filter1.chop
- parms [defaults: consensus(n=1)]: `type` = "gauss" · `effect` = 1 · `width` = 0.9 · `spike` = 0.1 · `passes` = 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.44999998807907104 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/math1` — `math`
- inputs: 0 ← `filter1`
- extra files (locked/stashed data?): math1.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 11.8 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 0 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/math3` — `math` [display]
- inputs: 0 ← `math4`; 1 ← `math1`
- extra files (locked/stashed data?): math3.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "add" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 1 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 0 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/constant1` — `constant`
- extra files (locked/stashed data?): constant1.chop
- parms [defaults: consensus(n=6)]: `name0` = rx[0-`npoints("../../../POINTS_OUT")-1`] · `value0` = 1 · `name1` = ry[0-`npoints("../../../POINTS_OUT")-1`] · `value1` = 1 · `name2` = rz[0-`npoints("../../../POINTS_OUT")-1`] · `value2` = 1 · `name3` = "" · `value3` = 0 · `name4` = "" · `value4` = 0 · `name5` = "" · `value5` = 0 · `name6` = "" · `value6` = 0 · `name7` = "" · `value7` = 0 · `name8` = "" · `value8` = 0 · `name9` = "" · `value9` = 0 · `name10` = "" · `value10` = 0 · `name11` = "" · `value11` = 0 · `name12` = "" · `value12` = 0 · `name13` = "" · `value13` = 0 · `name14` = "" · `value14` = 0 · `name15` = "" · `value15` = 0 · `name16` = "" · `value16` = 0 · `name17` = "" · `value17` = 0 · `name18` = "" · `value18` = 0 · `name19` = "" · `value19` = 0 · `name20` = "" · `value20` = 0 · `name21` = "" · `value21` = 0 · `name22` = "" · `value22` = 0 · `name23` = "" · `value23` = 0 · `name24` = "" · `value24` = 0 · `name25` = "" · `value25` = 0 · `name26` = "" · `value26` = 0 · `name27` = "" · `value27` = 0 · `name28` = "" · `value28` = 0 · `name29` = "" · `value29` = 0 · `name30` = "" · `value30` = 0 · `name31` = "" · `value31` = 0 · `name32` = "" · `value32` = 0 · `name33` = "" · `value33` = 0 · `name34` = "" · `value34` = 0 · `name35` = "" · `value35` = 0 · `name36` = "" · `value36` = 0 · `name37` = "" · `value37` = 0 · `name38` = "" · `value38` = 0 · `name39` = "" · `value39` = 0 · `snap` = 0 · `first` = 0 · `current` = "on" · `single` = "off" · `start` = 1 · `end` = 660 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0 0 · `gcolorstep` = 0.05

#### `/chops/noise2` — `noise`
- extra files (locked/stashed data?): noise2.chop
- parms [defaults: consensus(n=3)]: `function` = "int" · `seed` = ƒ`stamp("../copy1",seed,0)` · `period` = 1 · `harmon` = 3 · `spread` = 2 · `rough` = 0.5 · `exp` = 1 · `numint` = 2 · `amp` = 1 · `xOrd` = "srt" · `rOrd` = "xyz" · `trans` = 0 0 0 · `rotate` = 0 0 0 · `scale` = 1 1 1 · `pivot` = 0 0 0 · `constraint` = "none" · `constrstart` = 0 · `constrend` = 0 · `constrmean` = 0 · `normal` = "on" · `channelname` = chan1 · `range` = "user" · `start` = 1 · `end` = 660 · `rate` = 24 · `left` = "hold" · `right` = "hold" · `defval` = 0 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.44999998807907104 0 · `gcolorstep` = 0.05

#### `/chops/hold1` — `hold`
- inputs: 0 ← `noise2`; 1 ← `pulse2`
- extra files (locked/stashed data?): hold1.chop
- parms [defaults: consensus(n=1)]: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.8999999761581421 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/copy1` — `copy`
- inputs: 0 ← `constant1`; 1 ← `hold1`
- extra files (locked/stashed data?): copy1.chop
- parms [defaults: consensus(n=3)]: `method` = "trigger" · `output` = "match" · `threshold` = 0 · `remainder` = "crop" · `keep` = "on" · `cook` = "on" · `param1` = seed · `val1` = ƒ`fit01(rand($C+23.23),0,999)` · `param2` = "" · `val2` = 0 · `param3` = "" · `val3` = 0 · `param4` = "" · `val4` = 0 · `param5` = "" · `val5` = 0 · `param6` = "" · `val6` = 0 · `param7` = "" · `val7` = 0 · `param8` = "" · `val8` = 0 · `param9` = "" · `val9` = 0 · `param10` = "" · `val10` = 0 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0.44999998807907104 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/trigger2` — `trigger`
- inputs: 0 ← `pulse2`
- extra files (locked/stashed data?): trigger2.chop
- parms [defaults: consensus(n=4)]: `threshold` = "on" · `threshup` = 0 · `threshdown` = 0 · `retrigger` = 0 · `mintrigger` = 0 · `triggeron` = "increase" · `delay` = 0 · `attack` = 0.113 · `ashape` = "halfcos" · `peak` = 1 · `peaklen` = 0.1 · `decay` = 1.314 · `dshape` = "halfcos" · `sustain` = 0 · `release` = 0.3 · `rshape` = "halfcos" · `channame` = chan1 · `rate` = 24 · `complete` = "on" · `remainder` = "extend" · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/shift2` — `shift`
- inputs: 0 ← `trigger2`
- extra files (locked/stashed data?): shift2.chop
- parms [defaults: consensus(n=4)]: `reference` = "refstart" · `relative` = "abs" · `start` = 0 · `end` = 0 · `scroll` = 1 · `scope` = * · `srselect` = "max" · `units` = "frames" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.44999998807907104 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/math6` — `math`
- inputs: 0 ← `copy1`; 1 ← `shift2`
- extra files (locked/stashed data?): math6.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "mul" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 1 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 0 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.8999999761581421 0 · `gcolorstep` = 0.05

#### `/chops/math7` — `math`
- inputs: 0 ← `math6`
- extra files (locked/stashed data?): math7.chop
- parms [defaults: consensus(n=9)]: `preop` = "off" · `chanop` = "off" · `chopop` = "off" · `postop` = "off" · `match` = "index" · `matchfailure` = "ignore" · `align` = "none" · `preoff` = 0 · `gain` = 180 · `postoff` = 0 · `fromrange` = 0 1 · `torange` = 0 1 · `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0 0.8999999761581421 · `gcolorstep` = 0.05

#### `/chops/ROT_01_OUT` — `null`
- inputs: 0 ← `math7`
- extra files (locked/stashed data?): ROT_01_OUT.chop
- parms: `scope` = * · `srselect` = "max" · `units` = "seconds" · `timeslice` = "off" · `unload` = "off" · `export` = ../../../.. · `gcolor` = 0 0.44999998807907104 0.8999999761581421 · `gcolorstep` = 0.05

## Code (wrangles, Python, multi-line strings) in full

### `/CarvedCircles/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CarvedCircles/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
