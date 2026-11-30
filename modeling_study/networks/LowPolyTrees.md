# LowPolyTrees 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.LowPolyTrees.2.0.hda`
- extracted: `C:/abtmp/mx/LowPolyTrees_2.0/AB_8_8Sop_1LowPolyTrees_8_82.0`
- operator: `AB::LowPolyTrees::2.0` label "AB Low Poly Trees"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 136
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Creation** (`folder1`)
  - `main_div` "Divisions" integer · default `25` · range `3! 100`
  - `scale` "Uniform Scale" float · default `3` · range `0 5`
  - `scale2` "Uniform Scale" float · default `1` · range `0 5`
  - `scale3` "Uniform Scale" float · default `10` · range `0 5`
  - `scale4` "Uniform Scale" float · default `0.5` · range `0 5`
  - `scale5` "Uniform Scale" float · default `1.5` · range `0 5`
  - `scale6` "Uniform Scale" float · default `0.25` · range `0 5`
  - `amount` "Amount" float · default `-2` · range `-180 180`
  - `lBound` "Low Bound" float · default `0` · range `-1 0!`
  - `hBound` "High Bound" float · default `10` · range `0! 1`
- **[group] Noises** (`folder1_1`)
  - `sepparm` "Separator" separator · default ``
  - `labelparm` "Noise 01" label · default ``
  - `ns_1_multx` "Mult X" float · default `1` · range `0 5`
  - `ns_1_multy` "Mult Y" float · default `0` · range `0 5`
  - `ns_1_multz` "Mult Z" float · default `1` · range `0 5`
  - `ns_1_freq` "Frequency" float size 3 · default `1 1 1` · range `0 10`
  - `ns_1_offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
  - `ns_1_amp` "Amplitude" float · default `1` · range `-1 1`
  - `ns_1_rough` "Roughness" float · default `0.5` · range `0 1`
  - `sepparm3` "Separator" separator · default ``
  - `labelparm3` "Noise 02" label · default ``
  - `ns_2_multx` "Mult X" float · default `0.5` · range `0 5`
  - `ns_2_multy` "Mult Y" float · default `0.1` · range `0 5`
  - `ns_2_multz` "Mult Z" float · default `0.5` · range `0 5`
  - `ns_2_freq` "Frequency" float size 3 · default `1 1 1` · range `0 10`
  - `ns_2_offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
  - `ns_2_amp` "Amplitude" float · default `1` · range `-1 1`
  - `ns_2_rough` "Roughness" float · default `0.5` · range `0 1`
  - `sepparm2` "Separator" separator · default ``
  - `labelparm2` "Noise 03" label · default ``
  - `ns_3_multx` "Mult X" float · default `2` · range `0 5`
  - `ns_3_multy` "Mult Y" float · default `3` · range `0 5`
  - `ns_3_multz` "Mult Z" float · default `2` · range `0 5`
  - `ns_3_freq` "Frequency" float size 3 · default `1 1 1` · range `0 10`
  - `ns_3_offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
  - `ns_3_amp` "Amplitude" float · default `1` · range `-1 1`
  - `ns_3_rough` "Roughness" float · default `0.5` · range `0 1`
- **[group] Colors** (`folder1_2`)
  - `trck_clr` "Trunk Color" ramp_rgb · default `2` · range `1! 10`
  - `tree_clr` "Tree Color" ramp_rgb · default `3` · range `1! 10`
  - `ao_on` "AO On" toggle · default `0`

## Node type census

`parameter` 39, `multiply` 10, `attribvop` 9, `geometryvopglobal::2.0` 9, `geometryvopoutput` 9, `xform` 9, `aanoise` 6, `add` 6, `vectofloat` 6, `importpoint` 4, `floattovec` 3, `rampparm` 3, `merge` 3, `texture` 3, `skin` 2, `null` 2, `reverse` 2, `convert` 2, `labs::calculate_occlusion` 1, `fit` 1, `colorcorrection` 1, `circle` 1, `grouprange` 1, `normal` 1, `uvunwrap` 1, `switch` 1

## Nested HDA types used

- `labs::calculate_occlusion` ×1

## Networks

### Network `/ (asset root)` (38 nodes, context Sop)


#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `rad` = 0.4 0.4 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = ƒ`ch("../main_div")` · `arc` = "closed" · `angle` = 0 360

#### `/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 4 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../scale2")`

#### `/pointvop4` — `attribvop`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `multx` = ƒ`ch("../ns_2_multx")` · `multy` = ƒ`ch("../ns_2_multy")` · `multz` = ƒ`ch("../ns_2_multz")` · `freq` = ƒ`ch("../ns_2_freq1")` ƒ`ch("../ns_2_freq2")` ƒ`ch("../ns_2_freq3")` · `offset` = ƒ`ch("../ns_2_offset1")` ƒ`ch("../ns_2_offset2")` ƒ`ch("../ns_2_offset3")` · `amp` = ƒ`ch("../ns_2_amp")` · `rough` = ƒ`ch("../ns_2_rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `multx`, `multy`, `multz`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/transform2` — `xform`
- inputs: 0 ← `pointvop4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../scale3")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/transform3` — `xform`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3618)]: `group` = group1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.24 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/pointvop1` — `attribvop`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `multx` = ƒ`ch("../ns_3_multx")` · `multy` = ƒ`ch("../ns_3_multy")` · `multz` = ƒ`ch("../ns_3_multz")` · `freq` = ƒ`ch("../ns_3_freq1")` ƒ`ch("../ns_3_freq2")` ƒ`ch("../ns_3_freq3")` · `offset` = ƒ`ch("../ns_3_offset1")` ƒ`ch("../ns_3_offset2")` ƒ`ch("../ns_3_offset3")` · `amp` = ƒ`ch("../ns_3_amp")` · `rough` = ƒ`ch("../ns_3_rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `multx`, `multy`, `multz`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/null1` — `null`
- inputs: 0 ← `pointvop1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform4` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 3.4 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../scale4")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.3 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../scale5")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/pointvop2` — `attribvop`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/transform9` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../scale")`

#### `/pointvop3` — `attribvop`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `multx` = ƒ`ch("../ns_1_multx")` · `multy` = ƒ`ch("../ns_1_multy")` · `multz` = ƒ`ch("../ns_1_multz")` · `freq` = ƒ`ch("../ns_1_freq1")` ƒ`ch("../ns_1_freq2")` ƒ`ch("../ns_1_freq3")` · `offset` = ƒ`ch("../ns_1_offset1")` ƒ`ch("../ns_1_offset2")` ƒ`ch("../ns_1_offset3")` · `amp` = ƒ`ch("../ns_1_amp")` · `rough` = ƒ`ch("../ns_1_rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `multx`, `multy`, `multz`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/merge1` — `merge`
- inputs: 0 ← `pointvop3`; 1 ← `pointvop4`

#### `/skin2` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 5 · `orderu` = 4

#### `/reverse1` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/uvtexture2` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/pointvop5` — `attribvop`
- inputs: 0 ← `reverse1`; 1 ← `uvtexture2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../trck_clr")` · `ramp1pos` = ƒ`ch("../trck_clr1pos")` · `ramp1c` = ƒ`ch("../trck_clr1cr")` ƒ`ch("../trck_clr1cg")` ƒ`ch("../trck_clr1cb")` · `ramp1interp` = ƒ`ch("../trck_clr1interp")` · `ramp2pos` = ƒ`ch("../trck_clr2pos")` · `ramp2c` = ƒ`ch("../trck_clr2cr")` ƒ`ch("../trck_clr2cg")` ƒ`ch("../trck_clr2cb")` · `ramp2interp` = ƒ`ch("../trck_clr2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 3.6 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../scale6")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.4 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.48 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/pointvop7` — `attribvop`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 7 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/merge9` — `merge`
- inputs: 0 ← `pointvop4`; 1 ← `null1`; 2 ← `transform4`; 3 ← `pointvop2`; 4 ← `transform6`; 5 ← `pointvop7`; 6 ← `transform8`

#### `/skin4` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/convert3` — `convert`
- inputs: 0 ← `skin4`
- comment: Referenced from convert2
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert2/group")` · `fromtype` = ƒ`ch("../convert2/fromtype")` · `totype` = ƒ`ch("../convert2/totype")` · `surftype` = ƒ`ch("../convert2/surftype")` · `lodu` = ƒ`ch("../convert2/lodu")` · `lodv` = ƒ`ch("../convert2/lodv")` · `lodtrim` = ƒ`ch("../convert2/lodtrim")` · `divu` = ƒ`ch("../convert2/divu")` · `divv` = ƒ`ch("../convert2/divv")` · `divtrim` = ƒ`ch("../convert2/divtrim")` · `orderu` = ƒ`ch("../convert2/orderu")` · `orderv` = ƒ`ch("../convert2/orderv")` · `pastecoord` = ƒ`ch("../convert2/pastecoord")` · `pasteattrib` = ƒ`ch("../convert2/pasteattrib")` · `new` = ƒ`ch("../convert2/new")` · `interphull` = ƒ`ch("../convert2/interphull")` · `offset` = ƒ`ch("../convert2/offset")`

#### `/reverse2` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/uvtexture3` — `texture`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/pointvop6` — `attribvop`
- inputs: 0 ← `reverse2`; 1 ← `uvtexture3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../tree_clr")` · `ramp1pos` = ƒ`ch("../tree_clr1pos")` · `ramp1c` = ƒ`ch("../tree_clr1cr")` ƒ`ch("../tree_clr1cg")` ƒ`ch("../tree_clr1cb")` · `ramp1interp` = ƒ`ch("../tree_clr1interp")` · `ramp2pos` = ƒ`ch("../tree_clr2pos")` · `ramp2c` = ƒ`ch("../tree_clr2cr")` ƒ`ch("../tree_clr2cg")` ƒ`ch("../tree_clr2cb")` · `ramp2interp` = ƒ`ch("../tree_clr2interp")` · `ramp3pos` = ƒ`ch("../tree_clr3pos")` · `ramp3c` = ƒ`ch("../tree_clr3cr")` ƒ`ch("../tree_clr3cg")` ƒ`ch("../tree_clr3cb")` · `ramp3interp` = ƒ`ch("../tree_clr3interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/merge5` — `merge`
- inputs: 0 ← `pointvop5`; 1 ← `pointvop6`

#### `/uvtexture1` — `texture`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `merge5`; 1 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `method` = 0 · `origifzero` = "off"

#### `/sop_calculate_occlusion1` — `labs::calculate_occlusion`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1)]: `occ_settings` = 0 · `raycount` = 128 · `maxdist` = 100 · `intensity` = 1 · `gamma` = 1 · `conewidth` = 70 · `raybias` = 0.01 · `occ_output` = 0 · `colorout` = "on" · `occattr` = occlusion · `outputramp` = 2 · `method` = "edgelength" · `influencetype` = "connectivity" · `iterations` = 2 · `blur` = 0.239 · `spacer` = "" · `spacer2` = "" · `like_btn` = 0 · `sepparm` =  · `sepparm2` =  · `sepparm3` =  · `raybbias` = 0.01 · `iterations2` = 2 · `outputramp1pos` = 0 · `outputramp1value` = 0 · `outputramp1interp` = "linear" · `outputramp2pos` = 1 · `outputramp2value` = 1 · `outputramp2interp` = "linear"

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `normal1`; 1 ← `sop_calculate_occlusion1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/switch1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `attribvop1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ao_on")`

#### `/TREE_OUT` — `null` [display, render]
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/pointvop4` (18 nodes, context Vop)


#### `/pointvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop4/input1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multx · `parmlabel` = "Mult X" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/pointvop4/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/pointvop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/pointvop4/mult_x` — `multiply`
- inputs: 0 ← `input1`; 1 ← `vectofloat1`

#### `/pointvop4/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multy · `parmlabel` = "Mult Y" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/mult_y` — `multiply`
- inputs: 0 ← `parm1`; 1 ← `vectofloat1` (out 1)

#### `/pointvop4/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multz · `parmlabel` = "Mult Z" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop4/multiply1` — `multiply`
- inputs: 0 ← `input2`; 1 ← `vectofloat1` (out 2)

#### `/pointvop4/floattovec1` — `floattovec`
- inputs: 0 ← `mult_x`; 1 ← `mult_y`; 2 ← `multiply1`

#### `/pointvop4/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/pointvop4/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/pointvop1` (18 nodes, context Vop)


#### `/pointvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop1/input1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multx · `parmlabel` = "Mult X" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/pointvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/pointvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/pointvop1/mult_x` — `multiply`
- inputs: 0 ← `input1`; 1 ← `vectofloat1`

#### `/pointvop1/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multy · `parmlabel` = "Mult Y" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/mult_y` — `multiply`
- inputs: 0 ← `parm1`; 1 ← `vectofloat1` (out 1)

#### `/pointvop1/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multz · `parmlabel` = "Mult Z" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop1/multiply1` — `multiply`
- inputs: 0 ← `input2`; 1 ← `vectofloat1` (out 2)

#### `/pointvop1/floattovec1` — `floattovec`
- inputs: 0 ← `mult_x`; 1 ← `mult_y`; 2 ← `multiply1`

#### `/pointvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/pointvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/pointvop2` (10 nodes, context Vop)


#### `/pointvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop2/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop2/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop2/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop2/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop2/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop2/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = subnet · `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/pointvop2/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/pointvop2/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/pointvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/pointvop3` (18 nodes, context Vop)


#### `/pointvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop3/input1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multx · `parmlabel` = "Mult X" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/pointvop3/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/pointvop3/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/pointvop3/mult_x` — `multiply`
- inputs: 0 ← `input1`; 1 ← `vectofloat1`

#### `/pointvop3/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multy · `parmlabel` = "Mult Y" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/mult_y` — `multiply`
- inputs: 0 ← `parm1`; 1 ← `vectofloat1` (out 1)

#### `/pointvop3/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = multz · `parmlabel` = "Mult Z" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop3/multiply1` — `multiply`
- inputs: 0 ← `input2`; 1 ← `vectofloat1` (out 2)

#### `/pointvop3/floattovec1` — `floattovec`
- inputs: 0 ← `mult_x`; 1 ← `mult_y`; 2 ← `multiply1`

#### `/pointvop3/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/pointvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/pointvop5` (5 nodes, context Vop)


#### `/pointvop5/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop5/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = uv

#### `/pointvop5/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/pointvop5/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/pointvop5/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/pointvop7` (10 nodes, context Vop)


#### `/pointvop7/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop7/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop7/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop7/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop7/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop7/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/pointvop7/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = subnet · `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/pointvop7/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/pointvop7/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/pointvop7/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/pointvop6` (5 nodes, context Vop)


#### `/pointvop6/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/pointvop6/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = uv

#### `/pointvop6/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/pointvop6/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/pointvop6/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/attribvop2` (7 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = uv

#### `/attribvop2/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop2/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop2/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 0.2 0.2 0.2 · `amp` = 1 · `rough` = 0.743

#### `/attribvop2/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/attribvop1` (6 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1 · `attribute` = Cd

#### `/attribvop1/fit1` — `fit`
- inputs: 0 ← `importpoint1`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/attribvop1/colorcorrection1` — `colorcorrection`
- inputs: 0 ← `geometryvopglobal1` (out 6); 3 ← `fit1`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `colorcorrection1`

#### `/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `geometryvopglobal1` (out 6)

## Code (wrangles, Python, multi-line strings) in full
