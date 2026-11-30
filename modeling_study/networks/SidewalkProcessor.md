# SidewalkProcessor 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityHelpers/AB.SidewalkProcessor.1.0.hda`
- extracted: `C:/abtmp/mx/SidewalkProcessor_1.0/AB_8_8Sop_1SidewalkProcessor_8_81.0`
- operator: `AB::SidewalkProcessor::1.0` label "SidewalkProcessor"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 72
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `objpath1` "Object 1" oppath · default `../../SidewalksOut1`

## Node type census

`delete` 9, `attribwrangle` 7, `attribdelete` 5, `xform` 5, `facet` 4, `groupexpression` 3, `object_merge` 3, `rop_alembic` 3, `color` 3, `block_end` 2, `block_begin` 2, `fuse::2.0` 2, `grouprange` 2, `add` 2, `resample` 2, `polyextrude::2.0` 2, `null` 1, `sort` 1, `output` 1, `ends` 1, `convert` 1, `carve` 1, `normal` 1, `groupdelete` 1, `orientalongcurve` 1, `primitive` 1, `grid` 1, `mirror` 1, `boolean::2.0` 1, `groupcreate` 1, `scatteralign` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (71 nodes, context Sop)

- dots: __dot1 ← GroupMediumrims 0 1

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ƒ`chsop("../objpath1")`

#### `/null2` — `null`
- inputs: 0 ← `object_merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = GroupMediumrims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/resample1` — `resample`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "off" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/sort1` — `sort`
- inputs: 0 ← `orientalongcurve1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "off" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/KeepPts1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 20

#### `/add1` — `add`
- inputs: 0 ← `KeepPts1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 0 · `closedall` = "off"

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `add1`
- parms: `ptdel` = "BlockNumber bld_id colorid id" · `vtxdel` = uv · `primdel` = "Cd length name SidewalkWidth"

#### `/delete2` — `delete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=3347)]: `group` = KeepPts* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/delete1` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = OutsideCurve · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/facet2` — `facet`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=879)]: `tol3d` = 6 · `deldegenpoints` = "on"

#### `/ends1` — `ends`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=70)]: `closeu` = "open" · `closev` = "open"

#### `/facet1` — `facet`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/convert1` — `convert`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/output0` — `output`
- parms: `outputidx` = 0

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/primitivewrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin3`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `primitivewrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/GroupSmallPrims` — `groupexpression`
- inputs: 0 ← `foreach_end3`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@length < 12" · `mergeop1` = "replace"

#### `/delete4` — `delete`
- inputs: 0 ← `GroupSmallPrims`
- parms [defaults: consensus(n=3347)]: `group` = "group1 GroupSmallPrims" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/GroupMediumrims` — `groupexpression`
- inputs: 0 ← `delete4`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@length < 200" · `mergeop1` = "replace"

#### `/delete7` — `delete`
- inputs: 0 ← `GroupMediumrims`
- parms [defaults: consensus(n=3347)]: `group` = GroupMediumrims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/facet5` — `facet`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "off"

#### `/primitive1` — `primitive`
- inputs: 0 ← `facet5`
- parms [defaults: consensus(n=73)]: `s` = 0.9 0.9 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/resample2` — `resample`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 20 · `dosegs` = "off" · `segs` = 10

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `grouprange1`
- parms: `ptdel` = "N orient tangentu up"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 10 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/facet4` — `facet`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/normal2` — `normal`
- inputs: 0 ← `facet4`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `groupdelete1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `attribwrangle3`
- parms: `ptdel` = "orient index rand tangentu"

#### `/transform54` — `xform`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/TB_FireHydrants_02` — `rop_alembic`
- inputs: 0 ← `transform54`
- parms [defaults: consensus(n=7)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `filename` = $JOB/abc/PCB/$OS.pbc · `format` = "default" · `mkpath` = "on" · `render_full_range` = "on" · `initsim` = "off" · `use_sop_path` = "off" · `sop_path` = "" · `subdgroup` = "" · `build_from_path` = "off" · `path_attrib` = path · `root` = /obj · `objects` = * · `collapse` = "off" · `save_hidden` = "on" · `displaysop` = "off" · `partition_mode` = "no" · `partition_attribute` = "" · `camera_suffix` = Camera · `full_bounds` = "off" · `packed_transform` = "deform" · `use_instancing` = "on" · `shape_nodes` = "on" · `save_attributes` = "on" · `outputindexedarrays` = "on" · `pointAttributes` = * · `vertexAttributes` = * · `primitiveAttributes` = * · `detailAttributes` = * · `prim_to_detail_pattern` = "" · `force_prim_to_detail` = "off" · `arrayAttributes` = "" · `uvAttributes` = "" · `facesets` = "nonempty" · `uselayering` = "off" · `fullancestor` = "on" · `numnodes` = 0 · `numvizs` = 0 · `numattrs` = 0 · `numfacesets` = 0 · `numuserprops` = 0 · `motionBlur` = "off" · `samples` = 2 · `shutter` = 0 1 · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript
- spare parms: `execute`, `executebackground`, `renderdialog`, `trange`, `f`, `take`, `filename`, `format`, `mkpath`, `render_full_range`, `initsim`, `use_sop_path`, `sop_path`, `subdgroup`, `build_from_path`, `path_attrib`, `root`, `objects`, `collapse`, `save_hidden`, `displaysop`, `partition_mode`, `partition_attribute`, `full_bounds`, `packed_transform`, `use_instancing`, `shape_nodes`, `save_attributes`, `pointAttributes`, `vertexAttributes`, `primitiveAttributes`, `detailAttributes`, `prim_to_detail_pattern`, `force_prim_to_detail`, `arrayAttributes`, `uvAttributes`, `facesets`, `uselayering`, `fullancestor`, `numnodes`, `nodepath#`, `picknodepath#`, `noderule#`, `numvizs`, `vizpath#`, `pickvizpath#`, `vizrule#`, `numattrs`, `attrpath#`, `pickattrpath#`, `attrpattern#`, `attrrule#`, `numfacesets`, `facesetpath#`, `pickfacesetpath#`, `facesetpattern#`, `facesetrule#`, `numuserprops`, `userproppath#`, `pickuserproppath#`, `userproppattern#`, `userproprule#`, `motionBlur`, `samples`, `shutter`, `tprerender`, `prerender`, `lprerender`, `tpreframe`, `preframe`, `lpreframe`, `tpostframe`, `postframe`, `lpostframe`, `tpostrender`, `postrender`, `lpostrender`, `camera_suffix`, `outputindexedarrays`

#### `/delete12` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = @name=SidewalkGrids · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/add3` — `add`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 0 · `closedall` = "off"

#### `/groupexpression1` — `groupexpression`
- inputs: 0 ← `add3`
- parms: `grouptype` = "point" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@P.y > 3" · `mergeop1` = "replace"

#### `/delete13` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `delete13`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `attribwrangle8`
- parms: `ptdel` = "BlockNumber bld_id colorid id index rand" · `vtxdel` = uv · `primdel` = "Cd SidewalkWidth length name"

#### `/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `attribdelete6`
- parms: `snippet` = "@orient = quaternion(lookat(@N, {0,0,0}, {0,1,0}));" · `bindings` = 0 · `groupbindings` = 0

#### `/transform2` — `xform`
- inputs: 0 ← `attribwrangle9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100 · `updateaffectednmls` = "off"

#### `/TB_PBC_StreetLights` — `rop_alembic`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=7)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `filename` = $JOB/abc/PCB/$OS.pbc · `format` = "default" · `mkpath` = "on" · `render_full_range` = "on" · `initsim` = "off" · `use_sop_path` = "off" · `sop_path` = "" · `subdgroup` = "" · `build_from_path` = "off" · `path_attrib` = path · `root` = /obj · `objects` = * · `collapse` = "off" · `save_hidden` = "on" · `displaysop` = "off" · `partition_mode` = "no" · `partition_attribute` = "" · `camera_suffix` = Camera · `full_bounds` = "off" · `packed_transform` = "deform" · `use_instancing` = "on" · `shape_nodes` = "on" · `save_attributes` = "on" · `outputindexedarrays` = "on" · `pointAttributes` = * · `vertexAttributes` = * · `primitiveAttributes` = * · `detailAttributes` = * · `prim_to_detail_pattern` = "" · `force_prim_to_detail` = "off" · `arrayAttributes` = "" · `uvAttributes` = "" · `facesets` = "nonempty" · `uselayering` = "off" · `fullancestor` = "on" · `numnodes` = 0 · `numvizs` = 0 · `numattrs` = 0 · `numfacesets` = 0 · `numuserprops` = 0 · `motionBlur` = "off" · `samples` = 2 · `shutter` = 0 1 · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript
- spare parms: `execute`, `executebackground`, `renderdialog`, `trange`, `f`, `take`, `filename`, `format`, `mkpath`, `render_full_range`, `initsim`, `use_sop_path`, `sop_path`, `subdgroup`, `build_from_path`, `path_attrib`, `root`, `objects`, `collapse`, `save_hidden`, `displaysop`, `partition_mode`, `partition_attribute`, `full_bounds`, `packed_transform`, `use_instancing`, `shape_nodes`, `save_attributes`, `pointAttributes`, `vertexAttributes`, `primitiveAttributes`, `detailAttributes`, `prim_to_detail_pattern`, `force_prim_to_detail`, `arrayAttributes`, `uvAttributes`, `facesets`, `uselayering`, `fullancestor`, `numnodes`, `nodepath#`, `picknodepath#`, `noderule#`, `numvizs`, `vizpath#`, `pickvizpath#`, `vizrule#`, `numattrs`, `attrpath#`, `pickattrpath#`, `attrpattern#`, `attrrule#`, `numfacesets`, `facesetpath#`, `pickfacesetpath#`, `facesetpattern#`, `facesetrule#`, `numuserprops`, `userproppath#`, `pickuserproppath#`, `userproppattern#`, `userproprule#`, `motionBlur`, `samples`, `shutter`, `tprerender`, `prerender`, `lprerender`, `tpreframe`, `preframe`, `lpreframe`, `tpostframe`, `postframe`, `lpostframe`, `tpostrender`, `postrender`, `lpostrender`, `camera_suffix`, `outputindexedarrays`

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 4096 4096 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 200 · `cols` = 200

#### `/color2` — `color`
- inputs: 0 ← `grid2`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SidewalksOut

#### `/transform4` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 10 1 · `scale` = 1

#### `/mirror1` — `mirror`
- inputs: 0 ← `transform4`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.0001 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/transform5` — `xform`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude3`; 1 ← `transform5`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/delete3` — `delete`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/HeroAreasIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../HeroAreas

#### `/DeleteStreets` — `groupcreate`
- inputs: 0 ← `delete3`; 1 ← `HeroAreasIn3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color1` — `color`
- inputs: 0 ← `DeleteStreets`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color1`
- parms: `group` = DeleteStreets · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/delete14` — `delete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=3347)]: `group` = "DeleteCurves DeleteStreets" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/scatteralign2` — `scatteralign`
- inputs: 0 ← `delete14`
- parms: `mode` = "scatter" · `seed` = 5343 · `sepparm5` =  · `coverage` = 0.03 · `coveragescalemode` = "none" · `density` = 0 · `sapcing` = 0 · `spacingscalemode` = "none" · `scalefolder` = 0 · `minradius` = 2 · `maxradius` = 3 · `sepparm` =  · `orientation` = 0 0 0 · `alignmentfolder` = 1 · `initialgeomappingfolder` = 0 · `upbias` = "nobias" · `scaleblendbyattrib` = "noscaling" · `rotationfolder` = 0 · `scaleconebyattrib` = "noscaling" · `sepparm4` =  · `rotationaroundnormalfolder` = 0 · `scalebasenmlbyattrib` = "noscaling" · `noise` = 0 · `relax` = 0 · `sepparm7` =  · `radiusattrib` = scale · `sepparm2` =  · `perprotramp1pos` = 0 · `perprotramp1value` = 0 · `perprotramp1interp` = "bspline" · `perprotramp2pos` = 0.04741379991173744 · `perprotramp2value` = 0.5333330035209656 · `perprotramp2interp` = "bspline" · `perprotramp3pos` = 0.9612069725990295 · `perprotramp3value` = 0.5333333015441895 · `perprotramp3interp` = "bspline" · `perprotramp4pos` = 1 · `perprotramp4value` = 1 · `perprotramp4interp` = "bspline"

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `scatteralign2`
- parms: `snippet` = "v@scale = @pscale;" · `bindings` = 0 · `groupbindings` = 0

#### `/attribdelete7` — `attribdelete`
- inputs: 0 ← `attribwrangle4`
- parms: `ptdel` = "Cd tag orient pscale"

#### `/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `attribdelete7`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribwrangle10` — `attribwrangle` [display, render, template]
- inputs: 0 ← `attribwrangle11`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/transform6` — `xform`
- inputs: 0 ← `attribwrangle10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100

#### `/TB_PBC_StreetWeeds` — `rop_alembic`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=7)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `filename` = $JOB/abc/PCB/$OS.pbc · `format` = "default" · `mkpath` = "on" · `render_full_range` = "on" · `initsim` = "off" · `use_sop_path` = "off" · `sop_path` = "" · `subdgroup` = "" · `build_from_path` = "off" · `path_attrib` = path · `root` = /obj · `objects` = * · `collapse` = "off" · `save_hidden` = "on" · `displaysop` = "off" · `partition_mode` = "no" · `partition_attribute` = "" · `camera_suffix` = Camera · `full_bounds` = "off" · `packed_transform` = "deform" · `use_instancing` = "on" · `shape_nodes` = "on" · `save_attributes` = "on" · `outputindexedarrays` = "on" · `pointAttributes` = * · `vertexAttributes` = * · `primitiveAttributes` = * · `detailAttributes` = * · `prim_to_detail_pattern` = "" · `force_prim_to_detail` = "off" · `arrayAttributes` = "" · `uvAttributes` = "" · `facesets` = "nonempty" · `uselayering` = "off" · `fullancestor` = "on" · `numnodes` = 0 · `numvizs` = 0 · `numattrs` = 0 · `numfacesets` = 0 · `numuserprops` = 0 · `motionBlur` = "off" · `samples` = 2 · `shutter` = 0 1 · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript
- spare parms: `execute`, `executebackground`, `renderdialog`, `trange`, `f`, `take`, `filename`, `format`, `mkpath`, `render_full_range`, `initsim`, `use_sop_path`, `sop_path`, `subdgroup`, `build_from_path`, `path_attrib`, `root`, `objects`, `collapse`, `save_hidden`, `displaysop`, `partition_mode`, `partition_attribute`, `full_bounds`, `packed_transform`, `use_instancing`, `shape_nodes`, `save_attributes`, `pointAttributes`, `vertexAttributes`, `primitiveAttributes`, `detailAttributes`, `prim_to_detail_pattern`, `force_prim_to_detail`, `arrayAttributes`, `uvAttributes`, `facesets`, `uselayering`, `fullancestor`, `numnodes`, `nodepath#`, `picknodepath#`, `noderule#`, `numvizs`, `vizpath#`, `pickvizpath#`, `vizrule#`, `numattrs`, `attrpath#`, `pickattrpath#`, `attrpattern#`, `attrrule#`, `numfacesets`, `facesetpath#`, `pickfacesetpath#`, `facesetpattern#`, `facesetrule#`, `numuserprops`, `userproppath#`, `pickuserproppath#`, `userproppattern#`, `userproprule#`, `motionBlur`, `samples`, `shutter`, `tprerender`, `prerender`, `lprerender`, `tpreframe`, `preframe`, `lpreframe`, `tpostframe`, `postframe`, `lpostframe`, `tpostrender`, `postrender`, `lpostrender`, `camera_suffix`, `outputindexedarrays`

## Code (wrangles, Python, multi-line strings) in full

### `/primitivewrangle1` · `snippet` (attribwrangle)
```c
// Get the two point numbers for this primitive
int pts[] = primpoints(0, @primnum);

// Safety check: only process if we have exactly 2 points
if (len(pts) == 2)
{
    vector p0 = point(0, "P", pts[0]);
    vector p1 = point(0, "P", pts[1]);

    // Length in object/world units (if no object-level xform)
    f@length = distance(p0, p1);
}
else
{
    // Fallback: use built-in perimeter if something isn't 2-point
    f@length = primintrinsic(0, "measuredperimeter", @primnum);
}
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
string assets[] = {
      "StaticMesh'/Game/Megascans/3D_Assets/Fire_Hydrant_00/uiuhbegfa_LOD0.uiuhbegfa_LOD0'",
      "StaticMesh'/Game/Megascans/3D_Assets/Fire_Hydrant_01/uiohdaofa_LOD0.uiohdaofa_LOD0'",
      "StaticMesh'/Game/Megascans/3D_Assets/Fire_Hydrant_02/uh4ocfafa_LOD0.uh4ocfafa_LOD0'"
  };

  i@index = floor(@rand * len(assets));
  s@unreal_instance = assets[@index];
  s@sub_type = "fire_hydrant";
```

### `/attribwrangle8` · `snippet` (attribwrangle)
```c
string assets[] = {
      "StaticMesh'/Game/Prop/Kit_StreetLamp_A/Mesh/SM_StreetLamp_A_Pole_Large.SM_StreetLamp_A_Pole_Large'"
  };

  i@index = floor(@rand * len(assets));
  s@unreal_instance = assets[@index];
  s@sub_type = "StreetLights";
```

### `/attribwrangle11` · `snippet` (attribwrangle)
```c
@N = {0.0, 1.0, 0.0};
```

### `/attribwrangle10` · `snippet` (attribwrangle)
```c
string assets[] = {
      "StaticMesh'/Game/Megascans/3D_Plants/Basket_Grass_00/Var1_LOD0_1.Var1_LOD0_1'",
      "StaticMesh'/Game/Megascans/3D_Plants/Basket_Grass_01/Var1_LOD0_1.Var1_LOD0_1'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var11_vdknbbuha_11.Deadshrub_02_LOD0_Var11_vdknbbuha_11'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var12_vdknbbuha_12.Deadshrub_02_LOD0_Var12_vdknbbuha_12'",
      "StaticMesh'/Game/Megascans/3D_Plants/Toad_Rush_vdtmcbeia/Toad_Rush_LOD0_Var10_vdtmcbeia_10.Toad_Rush_LOD0_Var10_vdtmcbeia_10'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var3_vdknbbuha_3.Deadshrub_02_LOD0_Var3_vdknbbuha_3'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var5_vdknbbuha_5.Deadshrub_02_LOD0_Var5_vdknbbuha_5'",
      "StaticMesh'/Game/Megascans/3D_Plants/Deadshrub_02_vdknbbuha/Deadshrub_02_LOD0_Var6_vdknbbuha_6.Deadshrub_02_LOD0_Var6_vdknbbuha_6'",
      "StaticMesh'/Game/Megascans/3D_Plants/Dry_Grass_tbbqejqr/Dry_Grass_LOD0_Var1_tbbqejqr_1.Dry_Grass_LOD0_Var1_tbbqejqr_1'"
  };

  i@index = floor(@rand * len(assets));
  s@unreal_instance = assets[@index];
  s@sub_type = "StreetWeeds";
```
