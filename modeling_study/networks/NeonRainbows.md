# NeonRainbows 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.NeonRainbows.1.0.hda`
- extracted: `C:/abtmp/mx/NeonRainbows_1.0/AB_8_8Sop_1NeonRainbows_8_81.0`
- operator: `AB::NeonRainbows::1.0` label "AB Neon Rainbows"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 42
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ext_type` "Extrude Type" ordinal · default `0` · menu: 0 `0` Line, 1 `1` Polywire
- `dist` "Ribbon Width" float · default `1` · range `0 10`
- `segs2` "Main Curve Segments" integer · default `50` · range `1! 50`
- `color_ramp` "Color Ramp" ramp_rgb · default `3` · range `1! 10`
- `divsv` "Number of Arcs" integer · default `7` · range `2! 20`
- `width_adj` "Width Adj" float · default `0.01` · range `-5 5!`
- `xform_y_adj` "Xform Y Adj" float · default `0` · range `-10 10`
- `domainu1` "First U" float · default `0` · range `0! 1!`
- `domainu2` "Second U" float · default `1` · range `0! 1!`
- `sepparm` "Separator" separator · default ``
- `radius` "Wire Radius" float · default `0.1` · range `0 10`
- `div` "Divisions" integer · default `4` · range `3! 10`
- `segs` "Segments" integer · default `1` · range `1! 10`
- `time_offset` "Time Offset" float · default `0.01` · range `0 10`
- `prim_color_on` "Use Prim Color" toggle · default `0`

## Node type census

`null` 3, `xform` 3, `switch` 3, `resample` 2, `carve` 2, `uvtransform::2.0` 2, `block_begin` 2, `line` 2, `sweep` 2, `convert` 2, `normal` 1, `block_end` 1, `timeshift` 1, `join` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `rampparm` 1, `uvcoords::2.0` 1, `texture` 1, `polyextrude::2.0` 1, `polybevel::2.0` 1, `uvunwrap` 1, `object_merge` 1, `polywire` 1, `attribpromote` 1, `circle` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (37 nodes, context Sop)


#### `/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../dist")` · `points` = 2 · `order` = 2

#### `/transform7` — `xform`
- inputs: 0 ← `line5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/INPUT_1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 200 · `arc` = "openarc" · `angle` = 0 180

#### `/switch4` — `switch`
- inputs: 0 ← `INPUT_1`; 1 ← `circle1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1/") == 0`

#### `/convert2` — `convert`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/join2` — `join`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/uvtexture2` — `texture`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEX` 1

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `color_ramp` = ƒ`ch("../color_ramp")` · `color_ramp1pos` = ƒ`ch("../color_ramp1pos")` · `color_ramp1c` = ƒ`ch("../color_ramp1cr")` ƒ`ch("../color_ramp1cg")` ƒ`ch("../color_ramp1cb")` · `color_ramp1interp` = ƒ`ch("../color_ramp1interp")` · `color_ramp2pos` = ƒ`ch("../color_ramp2pos")` · `color_ramp2c` = ƒ`ch("../color_ramp2cr")` ƒ`ch("../color_ramp2cg")` ƒ`ch("../color_ramp2cb")` · `color_ramp2interp` = ƒ`ch("../color_ramp2interp")` · `color_ramp3pos` = ƒ`ch("../color_ramp3pos")` · `color_ramp3c` = ƒ`ch("../color_ramp3cr")` ƒ`ch("../color_ramp3cg")` ƒ`ch("../color_ramp3cb")` · `color_ramp3interp` = ƒ`ch("../color_ramp3interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `color_ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/resample4` — `resample`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/sweep1` — `sweep`
- inputs: 0 ← `transform7`; 1 ← `resample4`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "on" · `fast` = "off" · `polyout` = "on"

#### `/carve3` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../divsv")` · `divsv` = ƒ`ch("../divsv")` · `allubreakpoints` = "off"

#### `/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$XMIN` 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `p` = ƒ`$XMIN` 0 0

#### `/resample1` — `resample`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../segs2")`

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../line5/dist")/ch("../carve3/divsu")+ch("../width_adj")` · `points` = 2 · `order` = 2

#### `/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CURVES_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CURVES_OUT

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `CURVES_IN`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/carve1` — `carve`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../domainu1")` · `secondu` = "on" · `domainu2` = ƒ`ch("../domainu2")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/sweep2` — `sweep`
- inputs: 0 ← `transform1`; 1 ← `carve1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "on" · `fast` = "off" · `polyout` = "off"

#### `/convert1` — `convert`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.064000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=259)]: `group` = "extrudeBackSeam extrudeFrontSeam" · `grouptype` = "edges" · `offset` = 0.0050000000000000001 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/polywire1` — `polywire`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../div")` · `segs` = ƒ`ch("../segs")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/switch2` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `polywire1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ext_type")`

#### `/transform9` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`detail("../foreach_begin1_metadata1/","iteration", 0)* ch("../xform_y_adj")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/timeshift1` — `timeshift`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`$F-(detail("../foreach_begin1_metadata1/","iteration", 0)*ch("../time_offset"))` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND`

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `timeshift1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/normal1` — `normal`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/switch1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `attribpromote1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../prim_color_on")`

#### `/OUT` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CURVES_OUT` — `null`
- inputs: 0 ← `resample1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/attribvop2` (4 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/uvcoords1` — `uvcoords::2.0`

#### `/attribvop2/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = color_ramp · `parmlabel` = "Color Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

## Code (wrangles, Python, multi-line strings) in full
