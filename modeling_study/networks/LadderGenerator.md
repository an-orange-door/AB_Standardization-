# LadderGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.LadderGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/LadderGenerator_2.0/AB_8_8Sop_1LadderGenerator_8_82.0`
- operator: `AB::LadderGenerator::2.0` label "AB Ladder Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 93
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `LadderStyle` "Ladder Style" ordinal · default `0` · menu: 0 `0` Metal Simple, 1 `1` Wood Basic
- `CollisionOn` "Collision On" toggle · default `0`
- `sepparm` "Separator" separator · default `` · hidewhen `{ LadderStyle != 0 }`
- `ladder_height` "Height" float · default `1` · range `0 10` · hidewhen `{ LadderStyle != 0 }`
- `parapet_height` "Parapet Height" float · default `1` · range `0 10` · hidewhen `{ LadderStyle != 0 }`
- `ladder_width` "Ladder Width" float · default `1` · range `0 10` · hidewhen `{ LadderStyle != 0 }`
- `ladder_depth` "Ladder Depth" float · default `1` · range `0 10` · hidewhen `{ LadderStyle != 0 }`
- `radius` "Wire Radius" float · default `0.02` · range `0 10` · hidewhen `{ LadderStyle != 0 }`
- `div` "Divisions" integer · default `12` · range `3! 10` · hidewhen `{ LadderStyle != 0 }`
- `segs` "Segments" integer · default `1` · range `1! 10` · hidewhen `{ LadderStyle != 0 }`
- `sepparm2` "Separator" separator · default `` · hidewhen `{ LadderStyle != 1 }`
- `WoodBasicLadderOptions` "Wood Basic Options" label · default `Wood Basic Options` · hidewhen `{ LadderStyle != 1 }`
- `LadderHeight` "Ladder Height" float · default `4.6` · range `0 10` · hidewhen `{ LadderStyle != 1 }`
- `LadderWidth` "Ladder Width" float · default `1.5` · range `0 10` · hidewhen `{ LadderStyle != 1 }`

## Node type census

`xform` 9, `parameter` 8, `block_begin` 5, `attribwrangle` 4, `merge` 4, `groupcreate` 4, `add` 3, `line` 3, `output` 3, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `block_end` 3, `subnet` 2, `resample` 2, `polywire` 2, `grouprange` 2, `delete` 2, `groupdelete` 2, `switch` 2, `aanoise` 2, `box` 2, `polybevel::3.0` 2, `null` 2, `uvunwrap` 2, `attribcreate::2.0` 2, `connectivity` 2, `polybevel::2.0` 1, `copytopoints` 1, `boolean::2.0` 1, `fuse` 1, `attribdelete` 1, `normal` 1, `copytopoints::2.0` 1, `bound` 1, `object_merge` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (4 nodes, context Sop)


#### `/Ladder_01` — `subnet`

#### `/Ladder_02` — `subnet` [display, render]

#### `/switch1` — `switch`
- inputs: 0 ← `Ladder_01`; 1 ← `Ladder_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../LadderStyle")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Ladder_01` (20 nodes, context Sop)


#### `/Ladder_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../line1/dist")+.5` 0 · `pt2` = 0 ƒ`ch("pt1y")` ƒ`ch("../../ladder_depth")` · `pt3` = 0 ƒ`ch("../line1/dist")-ch("../../parapet_height")` ƒ`ch("../../ladder_depth")`

#### `/Ladder_01/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=259)]: `group` = "1 2" · `grouptype` = "points" · `offset` = 0.065000000000000002 · `filletshape` = "chamfer" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/Ladder_01/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../../ladder_height")` · `points` = 2 · `order` = 4

#### `/Ladder_01/resample1` — `resample`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.40000000000000002 · `dosegs` = "off" · `segs` = 10

#### `/Ladder_01/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = @N={1,0,0}; · `bindings` = 0 · `groupbindings` = 0

#### `/Ladder_01/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../ladder_width")` · `points` = 2 · `order` = 4

#### `/Ladder_01/grouprange1` — `grouprange`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/Ladder_01/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Ladder_01/copytopoints1` — `copytopoints`
- inputs: 0 ← `line2`; 1 ← `delete1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/Ladder_01/transform1` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../line2/dist")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_01/merge2` — `merge`
- inputs: 0 ← `polybevel1`; 1 ← `transform1`

#### `/Ladder_01/polywire1` — `polywire`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../div")` · `segs` = ƒ`ch("../../segs")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Ladder_01/polywire3` — `polywire`
- inputs: 0 ← `merge2`
- comment: Referenced from polywire1
- parms [defaults: consensus(n=68)]: `group` = ƒ`chs("../polywire1/group")` · `radius` = ƒ`ch("../polywire1/radius")` · `jointcorrect` = ƒ`ch("../polywire1/jointcorrect")` · `maxscale` = ƒ`ch("../polywire1/maxscale")` · `smooth` = ƒ`ch("../polywire1/smooth")` · `div` = ƒ`ch("../polywire1/div")` · `segs` = ƒ`ch("../polywire1/segs")` · `segscale` = ƒ`ch("../polywire1/segscale1")` ƒ`ch("../polywire1/segscale2")` · `dotexture` = ƒ`ch("../polywire1/dotexture")` · `uoff` = ƒ`ch("../polywire1/uoff")` · `textu` = ƒ`ch("../polywire1/textu1")` ƒ`ch("../polywire1/textu2")` · `textv` = ƒ`ch("../polywire1/textv1")` ƒ`ch("../polywire1/textv2")` · `upenable` = ƒ`ch("../polywire1/upenable")` · `upvector` = ƒ`ch("../polywire1/upvectorx")` ƒ`ch("../polywire1/upvectory")` ƒ`ch("../polywire1/upvectorz")`

#### `/Ladder_01/boolean1` — `boolean::2.0`
- inputs: 0 ← `polywire1`; 1 ← `polywire3`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "off" · `useaaseamedges` = "on" · `usebbseamedges` = "on" · `useabseamedges` = "on"

#### `/Ladder_01/fuse1` — `fuse`
- inputs: 0 ← `boolean1`

#### `/Ladder_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = N

#### `/Ladder_01/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Ladder_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Ladder_01/ladder` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Ladder_01/output0` — `output` [display, render]
- inputs: 0 ← `ladder`
- parms: `outputidx` = 0

### Network `/Ladder_02` (50 nodes, context Sop)


#### `/Ladder_02/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`ch("../Control/LadderHeight")` · `points` = 2 · `order` = 4

#### `/Ladder_02/transform4` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Ladder_02/resample1` — `resample`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.59999999999999998 · `dosegs` = "off" · `segs` = 10

#### `/Ladder_02/CopyPts1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/Ladder_02/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `CopyPts1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Ladder_02/attribvop1` — `attribvop`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/Ladder_02/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = ƒ`ch("../Control/LadderWidth")` 0.20000000000000001 0.10000000000000001 · `t` = 0 0 0 · `divrate` = 8 2 2

#### `/Ladder_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/Ladder_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 6

#### `/Ladder_02/transform1` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Ladder_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LadderRung

#### `/Ladder_02/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/Ladder_02/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `attribcreate1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = CopyPts1 · `idattrib` = name

#### `/Ladder_02/attribvop2` — `attribvop`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`

#### `/Ladder_02/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.10000000000000001 ƒ`ch("../Control/LadderHeight")` 0.20000000000000001 · `t` = 0 0 0 · `divrate` = 2 10 2

#### `/Ladder_02/EdgeBev2` — `groupcreate`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/Ladder_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 6

#### `/Ladder_02/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Ladder_02/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LadderSupports

#### `/Ladder_02/transform2` — `xform`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`(ch("../Control/LadderWidth")*0.5)-.2` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/transform3` — `xform`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../transform2/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/merge1` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/Ladder_02/transform5` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/attribvop3` — `attribvop`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`

#### `/Ladder_02/foreach_end1` — `block_end`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/Ladder_02/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `LadderHeight` = ƒ`ch("../../LadderHeight")` · `LadderWidth` = ƒ`ch("../../LadderWidth")`
- spare parms: `copyinput`, `cacheinput`, `LadderHeight`, `LadderWidth`

#### `/Ladder_02/transform6` — `xform`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/merge2` — `merge`
- inputs: 0 ← `transform6`; 1 ← `attribvop3`

#### `/Ladder_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Ladder_02/connectivity1` — `connectivity`
- inputs: 0 ← `groupdelete1`

#### `/Ladder_02/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/Ladder_02/bound1` — `bound`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Ladder_02/group1` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = "collision_geo_simple_box_`detail("../foreach_begin2_metadata1", "iteration", 0)`" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Ladder_02/foreach_end2` — `block_end`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/Ladder_02/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/Ladder_02/connectivity2` — `connectivity`
- inputs: 0 ← `groupdelete1`

#### `/Ladder_02/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/Ladder_02/foreach_begin2_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/Ladder_02/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`; 1 ← `foreach_begin2_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Ladder_02/foreach_end3` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/Ladder_02/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `foreach_end3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = 3 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.12800000607967377 0.099328003823757172 0.070656009018421173 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 0.38302752375602722 · `Ramp_Color2c` = 0.17399999499320984 0.13502399623394012 0.09604799747467041 · `Ramp_Color2interp` = "linear" · `Ramp_Color3pos` = 1 · `Ramp_Color3c` = 0.44800001382827759 0.347648024559021 0.24729602038860321 · `Ramp_Color3interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/Ladder_02/merge3` — `merge`
- inputs: 0 ← `attribwrangle3`; 1 ← `foreach_end2`

#### `/Ladder_02/delete1` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = collision_geo_simple_box* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Ladder_02/switch2` — `switch`
- inputs: 0 ← `delete1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CollisionOn")`

#### `/Ladder_02/transform9` — `xform`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/transform7` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Ladder_02/LadderOut` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Ladder_02/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LadderOut

#### `/Ladder_02/output0` — `output` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `outputidx` = 0

### Network `/Ladder_02/attribvop1` (2 nodes, context Vop)


#### `/Ladder_02/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Ladder_02/attribvop1/geometryvopoutput1` — `geometryvopoutput`

### Network `/Ladder_02/attribvop2` (8 nodes, context Vop)


#### `/Ladder_02/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Ladder_02/attribvop2/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop2/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop2/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.075999999999999998 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop2/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.33300000000000002 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop2/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 0.075999999999999998 · `rough` = 0.33300000000000002

#### `/Ladder_02/attribvop2/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/Ladder_02/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/Ladder_02/attribvop3` (8 nodes, context Vop)


#### `/Ladder_02/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/Ladder_02/attribvop3/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop3/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop3/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 0.075999999999999998 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop3/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.33300000000000002 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/Ladder_02/attribvop3/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 0.075999999999999998 · `rough` = 0.33300000000000002

#### `/Ladder_02/attribvop3/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/Ladder_02/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

## Code (wrangles, Python, multi-line strings) in full

### `/Ladder_02/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/Ladder_02/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
