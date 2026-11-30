# WiresWithRings 1.0.1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.WiresWithRings.1.0.1.0.hda`
- extracted: `C:/abtmp/mx/WiresWithRings_1.0.1.0/AB_8_8Sop_1WiresWithRings_8_81.0`
- operator: `AB::WiresWithRings::1.0` label "Wires With Rings"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 102
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `main_rad` "Main Radius" float · default `1` · range `0 10`
- `tube_num` "Number of Tubes" integer · default `7` · range `1! 50`
- `tube_twist` "Tube Twist" float · default `2` · range `0 360`
- `pipe_rad` "Pipe Radius" float · default `0.2` · range `1e-05! 10`
- `divu` "U" integer · default `0` · range `0! 5`
- `divv` "V" integer · default `1` · range `0! 5`
- `use_grp` "Use Groupings" toggle · default `1` · range `0 1`
- `select` "Select _ of _" integer size 2 · default `5 7` · range `0! 100`
- `add_rings` "Add Rings" toggle · default `1` · range `0 1`

## Node type census

`delete` 11, `group` 10, `polyextrude` 6, `skin` 5, `parameter` 4, `merge` 4, `null` 4, `texture` 4, `convert` 3, `normal` 3, `sweep` 3, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `importvertex` 2, `rampparm` 2, `vectofloat` 2, `add` 2, `carve` 2, `primitive` 2, `fuse` 2, `circle` 2, `switch` 2, `groupdelete` 2, `uvcoords` 1, `floattovec` 1, `negate` 1, `luminance` 1, `aanoise` 1, `subnet` 1, `color` 1, `uvunwrap` 1, `attribpromote` 1, `line` 1, `partition` 1, `uvtransform` 1, `attribdelete` 1, `reverse` 1, `name` 1, `resample` 1, `block_end` 1, `block_begin` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (41 nodes, context Sop)


#### `/line1` — `line` [template]
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 -1 · `dist` = 292.7133483886719 · `points` = 200 · `order` = 4

#### `/uvtexture1` — `texture`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 4 · `ramp1pos` = 0 · `ramp1interp` = "catmull-rom" · `ramp2pos` = 0.06671962141990662 · `ramp2value` = 0 · `ramp2interp` = "catmull-rom" · `ramp3pos` = 0.4526066482067108 · `ramp3value` = 0.2539682686328888 · `ramp3interp` = "catmull-rom" · `ramp4pos` = 0.9372518062591553 · `ramp4value` = 0 · `ramp4interp` = "catmull-rom"
- spare parms: `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `bindgroup`, `bindgrouptype`, `bindclass`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_numcount`, `vex_threadjobsize`, `vex_precision`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../main_rad")` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../tube_num")` · `arc` = "closed" · `angle` = 0 360

#### `/MAIN_LAINE_OUT` — `null`
- inputs: 0 ← `attribvop1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `MAIN_LAINE_OUT`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = ƒ`ch("../tube_twist")` · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/carve1` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/uvtexture2` — `texture`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/uvtransform1` — `uvtransform`
- inputs: 0 ← `uvtexture2`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 0.49007147550582886 · `ramp2c` = 10 10 10 · `ramp2interp` = "linear" · `ramp3pos` = 0.9737887382507324 · `ramp3c` = 0 0 0 · `ramp3interp` = "linear"
- spare parms: `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `bindgroup`, `bindgrouptype`, `bindclass`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `freq`, `rough`, `maxoctave`, `noisetype`, `vex_numcount`, `vex_threadjobsize`, `vex_precision`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/HOSE_RINGS` — `subnet`
- inputs: 0 ← `attribvop2`

#### `/partition1` — `partition`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=51)]: `rule` = curve_$PR

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../pipe_rad")` ƒ`ch("radx")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/null1` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/sweep3` — `sweep`
- inputs: 0 ← `circle2`; 1 ← `null1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/skin3` — `skin`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/uvtexture3` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert1` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../divu")` · `divv` = ƒ`ch("../divv")` · `orderu` = 4

#### `/resample1` — `resample`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100 · `useattribs` = "off" · `allequal` = "off"

#### `/sweep2` — `sweep`
- inputs: 0 ← `circle2`; 1 ← `resample1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/group1` — `group`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `groupop` = "grprange" · `range` = 0 ƒ`$N` · `select` = ƒ`ch("../../select1")` ƒ`ch("../../select2")` · `destroyname` = ""

#### `/primitive1` — `primitive`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=73)]: `group` = group1 · `s` = 0.4 0.4 0.4 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `xformattribs` = N · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `alpha` = ƒ`$CA` · `crease` = ƒ`$CREASE` · `doweight` = "on" · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/skin2` — `skin`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/uvtexture4` — `texture`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert2` — `convert`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `orderu` = 4

#### `/switch2` — `switch`
- inputs: 0 ← `convert1`; 1 ← `convert2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_grp")`

#### `/fuse1` — `fuse`
- inputs: 0 ← `switch2`

#### `/normal2` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = Cd

#### `/reverse1` — `reverse`
- inputs: 0 ← `attribdelete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/hose` — `group`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/merge1` — `merge`
- inputs: 0 ← `hose`; 1 ← `HOSE_RINGS`

#### `/switch1` — `switch`
- inputs: 0 ← `hose`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_rings")`

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/name1` — `name`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = hose · `name1` = hose

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/normal1` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/HOSE_SYSTEM_OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (9 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/uv` — `importvertex`
- parms: `signature` = v · `opinput` = opinput:0 · `attribute` = uv

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `uv`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 1 ← `ramp1`

#### `/attribvop1/negate1` — `negate`
- inputs: 0 ← `floattovec1`
- parms [defaults: consensus(n=8)]: `signature` = v

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `negate1`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

#### `/attribvop1/uvcoords1` — `uvcoords`

### Network `/attribvop2` (12 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0.05 0.05 0.05 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop2/importvertex1` — `importvertex`
- parms: `signature` = v · `opinput` = opinput:0 · `attribute` = uv

#### `/attribvop2/vectofloat1` — `vectofloat`
- inputs: 0 ← `importvertex1`

#### `/attribvop2/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop2/luminance1` — `luminance`
- inputs: 0 ← `ramp1`

#### `/attribvop2/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop2/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop2/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/attribvop2/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 3 ← `luminance1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = ƒ`ch('../freq/float3def1')` ƒ`ch('../freq/float3def2')` ƒ`ch('../freq/float3def3')` · `offset` = 1.5 1.5 1.5 · `amp` = 1 · `rough` = ƒ`ch('../rough/floatdef')` · `maxoctave` = ƒ`ch('../maxoctave/intdef')` · `noisetype` = ƒ`chs('../noisetype/stringdef')`

#### `/attribvop2/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`; 3 ← `luminance1`

### Network `/HOSE_RINGS` (39 nodes, context Sop)


#### `/HOSE_RINGS/skin2` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/HOSE_RINGS/carve2` — `carve`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "off"

#### `/HOSE_RINGS/delete1` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "range" · `range` = 0 ƒ`$N` · `select` = 6 8

#### `/HOSE_RINGS/primitive1` — `primitive`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=73)]: `s` = 1.21 1.21 1.21 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `xformattribs` = N · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `alpha` = ƒ`$CA` · `crease` = ƒ`$CREASE` · `doweight` = "on" · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/HOSE_RINGS/skin3` — `skin`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "on"

#### `/HOSE_RINGS/convert1` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/HOSE_RINGS/polyextrude1` — `polyextrude`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 -0.7 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = 0 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "off" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "on" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/HOSE_RINGS/delete3` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/polyextrude4` — `polyextrude`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 0 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = -0.17 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "off" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "on" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/HOSE_RINGS/delete6` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/group4` — `group`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = *

#### `/HOSE_RINGS/polyextrude6` — `polyextrude`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 0.2 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = -0.07 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "off" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "off" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/HOSE_RINGS/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/group2` — `group`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = *

#### `/HOSE_RINGS/polyextrude2` — `polyextrude`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 0 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = -0.3 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "off" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "on" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/HOSE_RINGS/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/group3` — `group`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = *

#### `/HOSE_RINGS/polyextrude3` — `polyextrude`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 0.4 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = 0 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "off" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "on" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/HOSE_RINGS/delete8` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/group5` — `group`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = *

#### `/HOSE_RINGS/group6` — `group`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `groupop` = "grprange" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/HOSE_RINGS/polyextrude5` — `polyextrude`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=9)]: `group` = group6 · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 -0.3 · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = -0.07 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "off" · `outputside` = "on" · `delzeroareasides` = "off" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.999999747378752e-6 · `newg` = "off" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/HOSE_RINGS/delete11` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = group6 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/merge3` — `merge`
- inputs: 0 ← `polyextrude6`; 1 ← `delete11`

#### `/HOSE_RINGS/color1` — `color`
- inputs: 0 ← `merge3`
- parms: `color` = 0 0.9 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/HOSE_RINGS/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/delete7` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/delete10` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = group6 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/delete9` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/HOSE_RINGS/merge1` — `merge`
- inputs: 0 ← `delete10`; 1 ← `delete9`; 2 ← `delete7`; 3 ← `delete5`

#### `/HOSE_RINGS/hose_ring_glow` — `group`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/HOSE_RINGS/hose_ring` — `group`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "on" · `range` = 0 ƒ`$N` · `destroyname` = ""

#### `/HOSE_RINGS/merge2` — `merge`
- inputs: 0 ← `hose_ring_glow`; 1 ← `hose_ring`

#### `/HOSE_RINGS/attribpromote1` — `attribpromote`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/HOSE_RINGS/fuse1` — `fuse`
- inputs: 0 ← `attribpromote1`

#### `/HOSE_RINGS/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/HOSE_RINGS/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/HOSE_RINGS/group1` — `group`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=53)]: `crname` = `opname(".") · `entity` = "primitive" · `groupnumber` = "off" · `range` = 0 ƒ`$N` · `destroyname` = "extrudeSide group6"

#### `/HOSE_RINGS/OUT_HOSE_RING` — `null` [display, render]
- inputs: 0 ← `group1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
