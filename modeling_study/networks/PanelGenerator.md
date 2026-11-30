# PanelGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Panels/AB.PanelGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/PanelGenerator_2.0/AB_8_8Sop_1PanelGenerator_8_82.0`
- operator: `AB::PanelGenerator::2.0` label "AB Panel Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 20
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ncy` "Total Number" integer · default `3` · range `1! 20`
- `xOrd` "Transform Order" ordinal · default `srt` · menu: 0 `srt` Scale Rot Trans, 1 `str` Scale Trans Rot, 2 `rst` Rot Scale Trans, 3 `rts` Rot Trans Scale, 4 `tsr` Trans Scale Rot, 5 `trs` Trans Rot Scale
- `t` "Translate" vector size 3 · default `11 0 0` · range `-1 1`
- `s` "Scale" vector size 3 · default `1 1 1` · range `-1 1`
- `scale` "Uniform Scale" float · default `1` · range `0 10`
- `newgroupprefix` "Output Group Prefix" string · default `copyGroup`
- `copyattrib` "Copy Number Attribute" string · default `copynum`
- `seedx` "Seedx" integer · default `5` · range `0 10`
- `seedz` "Seedz" integer · default `7` · range `0 10`
- `seed_x_or_z` "Seed X Or Z" integer · default `4` · range `0 10`

## Node type census

`block_begin` 4, `block_end` 3, `clip` 2, `polyextrude::2.0` 2, `attribwrangle` 1, `grid` 1, `switch` 1, `compile_end` 1, `compile_begin` 1, `object_merge` 1, `null` 1, `copyxform` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (19 nodes, context Sop)


#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_01

#### `/compile_begin1` — `compile_begin`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3)]: `blockpath` = ../compile_end1 · `name` = "" · `optional` = "off" · `createbeginblock` = 0

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `compile_begin1`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end1

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/set_clip_pos_and_direction` — `attribwrangle`
- inputs: 0 ← `foreach_begin2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seedx` = ƒ`ch("../seedx")` · `seedz` = ƒ`ch("../seedz")` · `seed_x_or_z` = ƒ`ch("../seed_x_or_z")` · `spare_input0` = ../foreach_begin2_metadata1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `seedx`, `seedz`, `seed_x_or_z`, `spare_input0`, `spare_input1`, `vex_precision`

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/clip2` — `clip`
- inputs: 0 ← `set_clip_pos_and_direction`
- parms [defaults: consensus(n=6)]: `group` = "" · `clipop` = "both" · `origin` = ƒ`detail(-1,"clipcenter",0)` 0 ƒ`detail(-1,"clipcenter",2)` · `dist` = 0 · `dir` = 1 0 0 · `newg` = "off" · `above` = above_plane · `below` = below_plane · `clippts` = "on" · `spare_input0` = ../set_clip_pos_and_direction
- spare parms: `group`, `clipop`, `origin`, `dist`, `dir`, `newg`, `above`, `below`, `clippts`, `spare_input0`, `spare_input1`

#### `/clip1` — `clip`
- inputs: 0 ← `set_clip_pos_and_direction`
- parms [defaults: consensus(n=6)]: `group` = "" · `clipop` = "both" · `origin` = ƒ`detail(-1,"clipcenter",0)` 0 ƒ`detail(-1,"clipcenter",2)` · `dist` = 0 · `dir` = 0 0 1 · `newg` = "off" · `above` = above_plane · `below` = below_plane · `clippts` = "on" · `spare_input0` = ../set_clip_pos_and_direction
- spare parms: `group`, `clipop`, `origin`, `dist`, `dir`, `newg`, `above`, `below`, `clippts`, `spare_input0`, `spare_input1`

#### `/switch1` — `switch`
- inputs: 0 ← `clip2`; 1 ← `clip1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`detail(-1,'x_or_z',0)` · `spare_input0` = ../set_clip_pos_and_direction
- spare parms: `input`, `spare_input0`

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = name · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = 7 · `class` = "primitive" · `useattrib` = "on" · `attrib` = name · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/compile_end1` — `compile_end`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3)]: `docompile` = "on" · `unload` = "always" · `primarypath` = "" · `forcerecompile` = 0 · `delayillegal` = "off"

#### `/copy1` — `copyxform`
- inputs: 0 ← `grid1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../ncy")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `xOrd` = ƒ`ch("../xOrd")` · `rOrd` = "xyz" · `t` = ƒ`ch("../tx")` ƒ`ch("../ty")` ƒ`ch("../tz")` · `s` = ƒ`ch("../sx")` ƒ`ch("../sy")` ƒ`ch("../sz")` · `shear` = 0 0 0 · `scale` = ƒ`ch("../scale")` · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = ƒ`chs("../newgroupprefix")` · `docopyattrib` = "off" · `copyattrib` = ƒ`chs("../copyattrib")`

#### `/OUT_01` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `compile_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/foreach_end3` — `block_end` [display, render]
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

## Code (wrangles, Python, multi-line strings) in full

### `/set_clip_pos_and_direction` · `snippet` (attribwrangle)
```c
vector min, max, pos;
float riter, rx, rz;
int x_or_z;

getbbox(0,min,max);
v@min = min;
v@max = max;

riter = detail(-1,'iteration');

rx = onoise(@P+chi('seedx')+riter+@Frame);
rz = onoise(@P+chi('seedz')+riter+@Frame);

pos.x = fit(rx,-1,1,min.x, max.x);
pos.z = fit(rz,-1,1,min.z, max.z);

x_or_z = floor(rand(@primnum+riter+chi('seed_x_or_z'))*2);


setdetailattrib(0,'clipcenter',pos);
setdetailattrib(0,'x_or_z',x_or_z);
```
