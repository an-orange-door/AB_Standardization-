# ModulesClassical 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModulesClassical.2.0.hda`
- extracted: `C:/abtmp/mx/ModulesClassical_2.0/AB_8_8Sop_1ModulesClassical_8_81.0`
- operator: `AB::ModulesClassical::1.0` label "AB Modules Classical"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1182
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ModuleChoiceSwitch` "Module Choice" integer · default `0` · range `0! 10`
- `GFAdjustWindowSides` "GF Adj Window Sides" float · default `0` · range `0! 1!`
- `GFAdjustWindowBottom` "GF Adj Window Bottom" float · default `0` · range `0! 1!`
- `GFAdjustWindowBottom2` "GF Adj Window Top" float · default `0` · range `0! 1!`

## Node type census

`polyextrude::2.0` 143, `knife` 122, `edit` 92, `blast` 87, `subnet` 75, `xform` 71, `merge` 65, `null` 59, `groupcreate` 49, `output` 42, `delete` 37, `polysplit::2.0` 29, `normal` 28, `uvunwrap` 27, `switch` 22, `attribcreate::2.0` 22, `object_merge` 21, `reverse` 20, `fuse` 16, `mirror` 15, `polybevel::2.0` 15, `color` 12, `groupdelete` 11, `uvlayout::3.0` 11, `circle` 9, `polybridge` 8, `dissolve::2.0` 7, `attribdelete` 7, `copyxform` 7, `grid` 6, `curve` 6, `fuse::2.0` 5, `uvtransform::2.0` 5, `block_end` 4, `block_begin` 4, `line` 4, `grouprange` 3, `join` 3, `convert` 3, `connectivity` 2, `file` 2, `grouppromote` 1, `copytopoints::2.0` 1, `AOD::MOD::FireEscapeMaker::1.5` 1, `uvquickshade` 1, `polybevel::3.0` 1

## Nested HDA types used

- `AOD::MOD::FireEscapeMaker::1.5` ×1

## Networks

### Network `/ (asset root)` (50 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/GroundFloorModule` — `subnet`

#### `/GroundFloorModuleOut` — `null`
- inputs: 0 ← `GroundFloorModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MidFloorModule` — `subnet`

#### `/MidFloorModuleOut` — `null`
- inputs: 0 ← `MidFloorModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TopFloorModule` — `subnet`

#### `/TopFloorModuleOut` — `null`
- inputs: 0 ← `TopFloorModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../Module_001

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../Module_002

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../Module_003

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ModuleChoiceSwitch")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 3

#### `/CL_CreateModule_001` — `subnet`

#### `/Module_001` — `null`
- inputs: 0 ← `CL_CreateModule_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002` — `subnet`

#### `/Module_002` — `null`
- inputs: 0 ← `CL_CreateModule_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003` — `subnet`

#### `/Module_003` — `null`
- inputs: 0 ← `CL_CreateModule_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1` — `subnet`

#### `/edit7` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "4-5 8 12 17 20 32-35 46-51 60-68 71" · `grouptype` = "points" · `t` = 0 -0.060003966093063354 0 · `s` = 1 1 1 · `p` = 0.125 -0.39499601721763611 -0.021931525319814682 · `leadislandhint` = 71 · `distmetric` = "surface"

#### `/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 58e0:0.459339 · `pathtype` = "quadcut"

#### `/edit8` — `edit`
- inputs: 0 ← `polysplit18`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 72-83 · `grouptype` = "points" · `t` = 0 0.00024318695068359375 0 · `s` = 1 1 1 · `p` = 0.125 -0.32024317979812622 -0.021931525319814682 · `leadislandhint` = 83 · `distmetric` = "surface"

#### `/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 58e0:0.080960 · `pathtype` = "quadcut"

#### `/edit9` — `edit`
- inputs: 0 ← `polysplit20`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "54 71" · `grouptype` = "prims" · `t` = 0 0 6.7370012402534485e-05 · `s` = 1 1 1 · `p` = 0.12504054605960846 -0.33000198006629944 -0.035000000149011612 · `leadislandhint` = 71 · `distmetric` = "surface"

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=2149)]: `group` = "54 71" · `dist` = -0.0050673708319664001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=744)]: `splitloc` = 8e0:0.503972 · `pathtype` = "quadcut"

#### `/edit10` — `edit`
- inputs: 0 ← `polysplit21`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = p120-119 · `grouptype` = "edges" · `t` = 0 0 0.012923266738653183 · `s` = 1 1 1 · `p` = 0.125 -0.1250109076499939 -0.019999999552965164 · `leadislandhint` = p120-119 · `distmetric` = "surface"

#### `/blast4` — `blast`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=1024)]: `group` = "84-85 92-93" · `negate` = "off"

#### `/fuse6` — `fuse::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/EdgeBev2` — `groupcreate`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 90

#### `/EdgeBev3` — `groupcreate`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = p120-119 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = "EdgeBev2 EdgeBev3" · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 12

#### `/blast11` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = "26-29 38 42-44 48-49 56-61 68-71 78-95 2060-2755" · `negate` = "on"

#### `/color5` — `color`
- inputs: 0 ← `blast11`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/blast7` — `blast`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=1024)]: `group` = "84-85 92-93" · `negate` = "on"

#### `/color6` — `color`
- inputs: 0 ← `blast7`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/blast10` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = "26-29 38 42-44 48-49 56-61 68-71 78-95 2060-2755" · `negate` = "off"

#### `/color3` — `color`
- inputs: 0 ← `blast10`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge8` — `merge`
- inputs: 0 ← `color5`; 1 ← `color6`; 2 ← `color3`

#### `/null1` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform3` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.25 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge5` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform3`

#### `/transform4` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = -0.5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge6` — `merge`
- inputs: 0 ← `merge5`; 1 ← `transform4`

#### `/transform5` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.49999997019767761 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge7` — `merge`
- inputs: 0 ← `merge6`; 1 ← `transform5`

#### `/copy3` — `copyxform`
- inputs: 0 ← `merge7`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 1 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/copy4` — `copyxform`
- inputs: 0 ← `copy3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 1 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/transform6` — `xform`
- inputs: 0 ← `copy4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `transform6`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly"

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

### Network `/GroundFloorModule` (7 nodes, context Sop)


#### `/GroundFloorModule/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 6 · `t` = 5 3 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/GroundFloorModule/knife1` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -2 0.5 0 · `dir` = 0 1 0

#### `/GroundFloorModule/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.10000000149011612 4 0 · `dir` = 0 1 0

#### `/GroundFloorModule/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.5 6.2000002861022949 0 · `dir` = 1 0 0

#### `/GroundFloorModule/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 6.3000001907348633 0 · `dir` = 1 0 0

#### `/GroundFloorModule/knife9` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.5 7 0 · `dir` = 1 0 0

#### `/GroundFloorModule/knife10` — `knife` [display, render]
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.5 7 0 · `dir` = 1 0 0

### Network `/MidFloorModule` (13 nodes, context Sop)


#### `/MidFloorModule/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 4 · `t` = 5 12 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/MidFloorModule/knife11` — `knife`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -2 0.5 0 · `dir` = 0 1 0

#### `/MidFloorModule/knife12` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.10000000149011612 4 0 · `dir` = 0 1 0

#### `/MidFloorModule/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.5 6.2000002861022949 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife14` — `knife`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 6.3000001907348633 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife15` — `knife`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.5 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.5 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.2999999523162842 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife18` — `knife`
- inputs: 0 ← `knife17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.7000000476837158 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife19` — `knife`
- inputs: 0 ← `knife18`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.3000001907348633 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife20` — `knife`
- inputs: 0 ← `knife19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.7000002861022949 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife21` — `knife`
- inputs: 0 ← `knife20`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -1 11 0 · `dir` = 0 1 0

#### `/MidFloorModule/knife22` — `knife` [display, render]
- inputs: 0 ← `knife21`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -1 13 0 · `dir` = 0 1 0

### Network `/TopFloorModule` (14 nodes, context Sop)


#### `/TopFloorModule/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 5 25 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/TopFloorModule/knife23` — `knife`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -2 0.5 0 · `dir` = 0 1 0

#### `/TopFloorModule/knife29` — `knife`
- inputs: 0 ← `knife23`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.10000000149011612 4 0 · `dir` = 0 1 0

#### `/TopFloorModule/knife24` — `knife`
- inputs: 0 ← `knife29`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.5 6.2000002861022949 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife30` — `knife`
- inputs: 0 ← `knife24`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 6.3000001907348633 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife25` — `knife`
- inputs: 0 ← `knife30`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.5 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife31` — `knife`
- inputs: 0 ← `knife25`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.5 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife32` — `knife`
- inputs: 0 ← `knife31`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.2999999523162842 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife26` — `knife`
- inputs: 0 ← `knife32`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.7000000476837158 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife33` — `knife`
- inputs: 0 ← `knife26`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.3000001907348633 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife27` — `knife`
- inputs: 0 ← `knife33`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.7000002861022949 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife34` — `knife`
- inputs: 0 ← `knife27`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -2 21 0 · `dir` = 0 1 0

#### `/TopFloorModule/knife28` — `knife`
- inputs: 0 ← `knife34`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -1 27 0 · `dir` = 0 1 0

#### `/TopFloorModule/reverse1` — `reverse` [display, render]
- inputs: 0 ← `knife28`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/CL_CreateModule_001` (26 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor` — `subnet`

#### `/CL_CreateModule_001/GroundFloorOut` — `null`
- inputs: 0 ← `CL_CreateGroundFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../GroundFloorOut

#### `/CL_CreateModule_001/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MidFloorOut

#### `/CL_CreateModule_001/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../TopFloorOut

#### `/CL_CreateModule_001/merge1` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge3`; 2 ← `object_merge4`

#### `/CL_CreateModule_001/CL_CreateMidFloor` — `subnet`

#### `/CL_CreateModule_001/MidFloorOut` — `null`
- inputs: 0 ← `CL_CreateMidFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor` — `subnet`

#### `/CL_CreateModule_001/TopFloorOut` — `null`
- inputs: 0 ← `CL_CreateTopFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/OUT` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/mirror1` — `mirror`
- parms: `group` = "" · `origin` = 10 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_001/mirror2` — `mirror`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `origin` = 0 0 -10.5 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GroundFloorOut

#### `/CL_CreateModule_001/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorOut

#### `/CL_CreateModule_001/transform1` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../CL_CreateGroundFloor", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/copy1` — `copyxform`
- inputs: 0 ← `IN`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 6 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../IN", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CL_CreateModule_001/MidFloorHeightOut` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorOut

#### `/CL_CreateModule_001/transform2` — `xform`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MidFloorHeightOut", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `MidFloorHeightOut`; 2 ← `transform2`

#### `/CL_CreateModule_001/GroundFloorPtsOut` — `null`
- inputs: 0 ← `CL_CreateGroundFloor` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/copy2` — `copyxform` [display, render]
- inputs: 0 ← `merge2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 10 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CL_CreateModule_001/FireEscapeMaker1` — `AOD::MOD::FireEscapeMaker::1.5`
- nested HDA instance, locked (matches definition)
- parms: `up_support_height` = 1.2 · `num_of_floors` = 9 · `sepparm` =  · `execute` = ƒ`ch("../../RFX_city_sign__execute2")` · `execute2` = ƒ`ch("../../RFX_city_sign__execute")`

#### `/CL_CreateModule_001/transform3` — `xform`
- inputs: 0 ← `FireEscapeMaker1`
- parms [defaults: consensus(n=3618)]: `t` = 3.8928736448287964 0.57162666320800781 -0.17731714248657227 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 1.0000001192092896 6.5500001907348633 0.31499999761581421

### Network `/CL_CreateModule_001/CL_CreateGroundFloor` (15 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut` — `subnet`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/WindowLowerAdjPts` — `groupcreate`
- inputs: 0 ← `ModuleOut`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "28-29 33 37 41 43 50-58 77" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/WindowUpperAdjPts` — `groupcreate`
- inputs: 0 ← `WindowLowerAdjPts`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "30-31 34 38 40 42 78-88" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/WindowLeftAdjPts` — `groupcreate`
- inputs: 0 ← `WindowUpperAdjPts`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "32-35 40-41 59-61 65-68" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/WindowRightAdjPts` — `groupcreate`
- inputs: 0 ← `WindowLeftAdjPts`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "36-39 42-43 62-64 69-72" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/transform1` — `xform`
- inputs: 0 ← `WindowRightAdjPts`
- parms [defaults: consensus(n=3618)]: `group` = WindowLeftAdjPts · `t` = ƒ`ch("../../../GFAdjustWindowSides")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `group` = WindowRightAdjPts · `t` = ƒ`-ch("../transform1/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `group` = WindowLowerAdjPts · `t` = 0 ƒ`ch("../../../GFAdjustWindowBottom")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `group` = WindowUpperAdjPts · `t` = 0 ƒ`-ch("../../../GFAdjustWindowBottom2")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/mirror1` — `mirror`
- inputs: 0 ← `transform4`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.01 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_001/CL_CreateGroundFloor/null1` — `null`
- inputs: 0 ← `mirror1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp` — `subnet` [display, render]
- inputs: 0 ← `null1`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/output0` — `output`
- inputs: 0 ← `FinalCleanUp`
- parms: `outputidx` = 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1` — `subnet`
- inputs: 0 ← `null1`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/output1` — `output`
- inputs: 0 ← `CreateAttachPts1`
- parms: `outputidx` = 1

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut` (4 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2` — `subnet`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.data, edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p86-87 p86-85-84-88" · `grouptype` = "edges" · `t` = -0.015717029571533203 -0.084918737411499023 -0.026417732238769531 · `s` = 1 1 1 · `p` = 4.5157170295715332 3.8849186897277832 -0.37358227372169495 · `leadislandhint` = p84-88 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/groupdelete1` — `groupdelete`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2` (17 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1` — `subnet`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e3:0.928000 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/edit1` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p101-102 p101-103" · `grouptype` = "edges" · `t` = -0.088000237941741943 0 0 · `s` = 1 1 1 · `p` = 0.78800022602081299 0.49999988079071045 -0.40000000596046448 · `leadislandhint` = p101-103 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 77e2:0.060241 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/edit2` — `edit`
- inputs: 0 ← `polysplit2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p104-105 p106-104" · `grouptype` = "edges" · `t` = 0.028915882110595703 0 0 · `s` = 1 1 1 · `p` = 4.2710843086242676 0.49999994039535522 -0.40000000596046448 · `leadislandhint` = p106-104 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = p61-66 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.5 0 · `pivot` = 0 0 0.050000011920928955 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e3:0.075501 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/edit3` — `edit`
- inputs: 0 ← `polysplit3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p109-110 p111-109 p112-111" · `grouptype` = "edges" · `t` = -0.10200393199920654 0 0 · `s` = 1 1 1 · `p` = 0.80200409889221191 4 -0.40000000596046448 · `leadislandhint` = p112-111 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 82e0:0.927602 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/edit4` — `edit`
- inputs: 0 ← `polysplit4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p113-114 p115-113 p116-115" · `grouptype` = "edges" · `t` = 0.075112819671630859 0 0 · `s` = 1 1 1 · `p` = 4.2248873710632324 4 -0.40000000596046448 · `leadislandhint` = p116-115 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/knife1` — `knife`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 0 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=744)]: `splitloc` = 20e0:0.902235 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/edit5` — `edit`
- inputs: 0 ← `polysplit5`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 79-84 · `grouptype` = "points" · `t` = 0 0.12262463569641113 0 · `s` = 1 1 1 · `p` = 0.50000011920928955 3.677375316619873 -0.40000000596046448 · `leadislandhint` = 84 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 53e0:0.952623 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/edit6` — `edit`
- inputs: 0 ← `polysplit6`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 85-89 · `grouptype` = "points" · `t` = 0.015717029571533203 0.04126286506652832 0.026417732238769531 · `s` = 1 1 1 · `p` = 4.5 3.8436558246612549 -0.40000000596046448 · `leadislandhint` = 89 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/blast2` — `blast` [display, render]
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = "4 22" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/output0` — `output`
- inputs: 0 ← `blast2`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1` (21 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2` — `subnet`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1024)]: `group` = "108-114 268" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "p138-136 p133-139" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.165260910987854 · `pivot` = -0.0048093795776367188 0.25059926509857178 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "p377-376 p379-378" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.16131383180618286 · `pivot` = -0.0048093795776367188 0.25059926509857178 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e1:0.078406 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 384-389 · `grouptype` = "points" · `t` = 0 -0.0744209885597229 0 · `s` = 1 1 1 · `p` = 0.50000011920928955 0.77442085742950439 -0.40000000596046448 · `leadislandhint` = 389 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = p91-88-89-90-97

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=744)]: `splitloc` = 318e0:0.067728 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polysplit2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p365-366-367-368 p369-365 p370-369 p371-370 p372-371" · `grouptype` = "edges" · `t` = 0 -0.037047922611236572 0 · `s` = 1 1 1 · `p` = 4.5 0.73704791069030762 -0.40000000596046448 · `leadislandhint` = p372-371 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "142-152 154-161 182-190 194-198 202-205 207-208 212-214 217-224 228-230 240-244 247 256 259-262 267-268 274-280 286-288 291-294" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "30-33 46-53 60-61 65-66" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "42 46-50" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=160)]: `group` = "p48-49-61 p52-53-63 p54-55 p54-62-70 p50-51 p50-57-68"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = "p40-41-48 p45-50 p45-44"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/dissolve4` — `dissolve::2.0`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=160)]: `group` = "p40-41 p40-46 p42-43 p42-48"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `dissolve4`
- parms [defaults: consensus(n=1024)]: `group` = "45-50 65-66 93-96 135 137-138 153 164" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "152 154" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast7` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = "40-42 44-149 151-152" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/blast8` — `blast` [display, render]
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=1024)]: `group` = 73 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `blast8`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2` (2 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1` — `subnet` [display, render]
- extra files (locked/stashed data?): subnet1.data

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1` (31 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../../../../../../GroundFloorModuleOut

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=2149)]: `group` = "3-4 9-10" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = "15 21" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "12 14" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/group1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 23-24 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = "0-2 4-6 8-10" · `dist` = -0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = 14-15 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window` — `subnet`
- inputs: 0 ← `polyextrude3`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1` — `subnet`
- inputs: 0 ← `polyextrude3`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `make_window1`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/merge2` — `merge`
- inputs: 0 ← `make_window`; 1 ← `transform1`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=744)]: `splitloc` = 18e0:0.512194 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 56e0:0.899965 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=1024)]: `group` = "55 57" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=2149)]: `group` = "p73-71 p68-70" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.49995890911668539 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = p76-70-40-43-42-41-73-75 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -2.4000001400709152 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p79-78 p80-79 p81-80 p82-81 p83-82 p84-83 p85-84" · `grouptype` = "edges" · `t` = 0 0 1.8500001430511475 · `s` = 1 1 1 · `p` = 7.5 2.0000205039978027 -2.6000001430511475 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/CL_001_gf_walls` — `groupcreate`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `CL_001_gf_walls`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/merge3` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `merge2`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 -1 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `knife2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/transform2` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.20000000298023224 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 0.20000000298023224

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/knife3` — `knife`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 5 -1 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/reverse2` — `reverse`
- inputs: 0 ← `knife4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/transform3` — `xform`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.20000000298023224 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 0.20000000298023224

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/merge1` — `merge` [display, render, template]
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window` (24 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/blast5` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 14-15 · `negate` = "on"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/delete1` — `delete`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.69999998807907104 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.10000000149011612 3.7999999523162842 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.69999998807907104 3.7000000476837158 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.3000001907348633 4 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.2000000476837158 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.80000001192092896 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1.6000000238418579 2.9000000953674316 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.4500000476837158 2.5 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.5499999523162842 2.5 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2149)]: `group` = "4 10 13 16 18-19 21 23-24" · `dist` = 0.16526097059249878 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "16 18-19 22 24" · `dist` = 0.16131383180618286 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = CL_001_gf_GF_glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/delete2` — `delete` [display, render]
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = CL_01_GF_glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/bev_edges` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 92

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `bev_edges`
- parms [defaults: consensus(n=259)]: `group` = bev_edges · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/delete3` — `delete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = CL_01_GF_glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/switch1` — `switch`
- inputs: 0 ← `polybevel1`; 1 ← `delete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../../../../../../res_change")`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/CL_001_gf_window_frame` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `CL_001_gf_window_frame`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/merge2` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 bev_edges"

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1` (27 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/blast5` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 14-15 · `negate` = "on"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/delete1` — `delete`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.69999998807907104 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.10000000149011612 3.7999999523162842 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.69999998807907104 3.7000000476837158 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.3000001907348633 4 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.2000000476837158 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.80000001192092896 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1.6000000238418579 2.9000000953674316 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.4500000476837158 2.5 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.5499999523162842 2.5 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2149)]: `group` = "4 10 13 16 18-19 21 23-24" · `dist` = 0.16526097059249878 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "16 18-19 22 24" · `dist` = 0.16131383180618286 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = CL_001_gf_GF_glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/delete2` — `delete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = CL_01_GF_glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/blast1` — `blast`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1024)]: `group` = "14 26 36 49" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "p29-43-60 p61-47-13" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.19938015937805176 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/edit1` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "28 64-66" · `grouptype` = "points" · `t` = 0 -0.00030982494354248047 0 · `s` = 1 1 1 · `p` = 2.5499999523162842 0.50030982494354248 -0.36328738927841187 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/bev_edges` — `groupcreate`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 92

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `bev_edges`
- parms [defaults: consensus(n=259)]: `group` = bev_edges · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/delete3` — `delete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3347)]: `group` = CL_01_GF_glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/switch1` — `switch`
- inputs: 0 ← `polybevel1`; 1 ← `edit1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../../../../../../res_change")`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/CL_001_gf_window_frame` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `CL_001_gf_window_frame`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/merge2` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/make_window1/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 bev_edges"

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp` (6 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/OUT` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1` — `subnet`
- inputs: 0 ← `OUT`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2` — `subnet`
- inputs: 0 ← `OUT`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/merge1` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `subnet1`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1` (13 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `tabs` = 2 2 2 2 · `srcgroup` = "p40-41 p131-132" · `dstgroup` = "p43-42 p130-129" · `usemeshprimgroup` = "on"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/delete1` — `delete`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=3347)]: `group` = bridgemeshprims · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/connectivity1` — `connectivity`
- inputs: 0 ← `groupdelete1`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = AttachWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = AttachHeight · `value2v` = ƒ`bbox("../IN", D_YSIZE)` 0 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/foreach_end1` — `block_end`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `primdel` = class

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/edit1` — `edit`
- inputs: 0 ← `attribdelete1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-7 · `grouptype` = "points" · `t` = 0 0 -0.034739077091217041 · `s` = 1 1 1 · `p` = 5.6999998092651367 3.7999999523162842 -0.56526094675064087 · `leadislandhint` = 7 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/GF_WindowPlanes` — `groupcreate`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/color1` — `color` [display, render]
- inputs: 0 ← `GF_WindowPlanes`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet1/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2` (8 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/GF_Walls` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/blast1` — `blast`
- inputs: 0 ← `GF_Walls`
- parms [defaults: consensus(n=1024)]: `group` = "6 12 15 50-51" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "67 73 76 111-112" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "77-78 105 120-121" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/edit1` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = p68-69-72-82-70-71 · `grouptype` = "edges" · `t` = 0.5 0 0 · `s` = 1 1 1 · `p` = 5 5 0 · `leadislandhint` = p70-71 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/edit2` — `edit`
- inputs: 0 ← `edit1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "37-40 120-123" · `grouptype` = "points" · `t` = 0 0 -0.034739077091217041 · `s` = 1 1 1 · `p` = 4.9999995231628418 2.25 -0.56526094675064087 · `leadislandhint` = 123 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/color1` — `color` [display, render]
- inputs: 0 ← `edit2`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/FinalCleanUp/subnet2/output0` — `output`
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1` (17 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/LowerWallLeft` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "32 35 34" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/LowerWallRight` — `groupcreate`
- inputs: 0 ← `LowerWallLeft`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "100-101 98" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/UpperWallLeft` — `groupcreate`
- inputs: 0 ← `LowerWallRight`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "38 41-42" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/UpperWallRight` — `groupcreate`
- inputs: 0 ← `UpperWallLeft`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "104 107-108" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/delete1` — `delete`
- inputs: 0 ← `UpperWallRight`
- parms [defaults: consensus(n=3347)]: `group` = *Wall* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = "WindowLeftAdjPts WindowRightAdjPts"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/grouppromote1` — `grouppromote`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=4)]: `promotions` = 1 · `enable1` = "on" · `fromtype1` = "prims" · `totype1` = "points" · `group1` = * · `newname1` = * · `preserve1` = "off" · `onlyboundary1` = "off" · `includeunshared1` = "on" · `useconnectivityattrib1` = "off" · `connectivityattrib1` = uv · `primsbyattribbndpts1` = "off" · `onlyfull1` = "off" · `removedegen1` = "off" · `toattrib1` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/connectivity1` — `connectivity`
- inputs: 0 ← `grouppromote1`

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `numattr` = 2 · `name1` = AttachWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = "" · `name2` = AttachHeight · `value2v` = ƒ`bbox("../IN", D_YSIZE)` 0 0 0

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/transform5` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `vtxdel` = uv · `primdel` = class

#### `/CL_CreateModule_001/CL_CreateGroundFloor/CreateAttachPts1/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateMidFloor` (28 nodes, context Sop)

- dots: __dot1 ← merge4 0 1

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/CL_CreateModule_001/CL_CreateMidFloor/normal1` — `normal`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/delete1` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = "MF_window_frame MF_window_glass MF_window_trim" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateMidFloor/delete2` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = MF_window_glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateMidFloor/blast3` — `blast`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1024)]: `group` = 2-7 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/edit3` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "prims" · `t` = 0 0 0.057820409536361694 · `s` = 1 1 1 · `p` = 1.4000000953674316 7.5999999046325684 -0.40000000596046448 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/delete3` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = MF_window_trim · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateMidFloor/color2` — `color`
- inputs: 0 ← `edit3`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3` — `subnet`

#### `/CL_CreateModule_001/CL_CreateMidFloor/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CL_CreateModule_001/CL_CreateMidFloor/normal2` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/color3` — `color`
- inputs: 0 ← `normal2`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateMidFloor/merge2` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/CL_CreateModule_001/CL_CreateMidFloor/group1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CL_CreateModule_001/CL_CreateMidFloor/delete4` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateMidFloor/blast4` — `blast`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1024)]: `group` = "19 27" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "18-19 75-77 84" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "4 8 16-19 28-29 32-33 41 45 52-53 59 63 71-74 83-84 87-88 96 100 107-108" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/merge6` — `merge`
- inputs: 0 ← `blast6`; 1 ← `delete1`

#### `/CL_CreateModule_001/CL_CreateMidFloor/color1` — `color`
- inputs: 0 ← `merge6`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateMidFloor/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 2.2000000000000002 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateMidFloor/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `transform2`

#### `/CL_CreateModule_001/CL_CreateMidFloor/transform3` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateMidFloor/merge5` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `transform3`

#### `/CL_CreateModule_001/CL_CreateMidFloor/merge3` — `merge`
- inputs: 0 ← `color1`; 1 ← `merge5`

#### `/CL_CreateModule_001/CL_CreateMidFloor/transform4` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0

#### `/CL_CreateModule_001/CL_CreateMidFloor/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform4`
- parms: `dtldel` = *

#### `/CL_CreateModule_001/CL_CreateMidFloor/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateMidFloor/subnet1` (3 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet1/file1` — `file`
- extra files (locked/stashed data?): file1.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/clas/mf/CL_MF_001_base_master_v001/CL_MF_001_base_master_v001.bgeo.sc · `index` = ƒ`$FF-1`

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet1/transform1` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = 0 6 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateMidFloor/subnet3` (18 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2` — `subnet`
- extra files (locked/stashed data?): subnet2.data

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/fuse1` — `fuse`
- inputs: 0 ← `polysplit1`

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=744)]: `splitloc` = 52e1:0.318459 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/edit1` — `edit`
- inputs: 0 ← `polysplit2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p86-87 p88-86 p89-88 p90-89 p91-90 p92-91 p93-92 p94-93 p95-94" · `grouptype` = "edges" · `t` = -0.013900637626647949 0 0 · `s` = 0 1 1 · `p` = 0.55419671535491943 8.3801097869873047 -0.23294064402580261 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 59e0:0.483796 · `pathtype` = "quadcut"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polybridge1` — `polybridge`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p44-42-47-50-55 · `dstgroup` = "p80-85 p75-80 p98-75 p87-98"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = p55-56 · `dist` = 0.004923596978187561 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/edit2` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 106 · `grouptype` = "points" · `t` = -0.018827199935913086 0 -0.004923596978187561 · `s` = 1 1 1 · `p` = 0.55912327766418457 7.760218620300293 -0.1725803017616272 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/fuse2` — `fuse`
- inputs: 0 ← `edit2`

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/blast1` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = "1 5 7-12 16-18" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/blast2` — `blast`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=1024)]: `group` = "1 5 7-12 16-18" · `negate` = "on"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/mirror1` — `mirror`
- inputs: 0 ← `blast1`
- parms: `group` = "" · `origin` = 1.3999999999999999 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/merge1` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `blast2`

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/blast7` — `blast`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1024)]: `group` = "0 4 75 79" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=2149)]: `group` = "p99-140-139-138-98 p48-8 p49-48 p50-49 p9-50" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.099998950958251953 0 · `pivot` = -0.04999995231628418 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/polyextrude3` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "p209-208 p210-209 p211-210 p212-211 p214-213 p215-214 p216-215 p217-216" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.11162260174751282 · `pivot` = -0.050000190734863281 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/output0` — `output`
- inputs: 0 ← `polyextrude3`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2` (4 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/file1` — `file`
- extra files (locked/stashed data?): file1.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/clas/mf/CL_MF_001_base_master_v001/CL_MF_001_base_master_v001.bgeo.sc · `index` = ƒ`$FF-1`

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/transform1` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = 0 6 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/normal1` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1` — `subnet` [display, render]
- inputs: 0 ← `normal1`

### Network `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1` (28 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = MF_window_frame · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "1-2 4-6 10-12" · `dist` = 0.11087344586849213 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = "0-28 140-163" · `negate` = "on"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1.3999999761581421 7.875 -0.28875195980072021 · `dir` = 6.1232342629258393e-17 1 0

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "38 48" · `dist` = 0.069741725921630859 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = 51-52 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p72-75 p78-77" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1.4000000953674316 7.75 -0.23294064402580261 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=259)]: `group` = "p72-75 p78-77" · `grouptype` = "edges" · `offset` = 0.080000000000000002 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "p93-72 p95-72 p94-95 p83-94" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.60005306964872762 0 0 · `scale` = 0 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = 3 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = "p73-82 p92-82 p93-92 p104-93" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.35228824615478516 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 25 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.60000002384185791 7.8800654411315918 -0.34418869018554688 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = 25 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = "p105-104 p106-105 p107-106 p108-107 p83-28" · `dist` = -0.20272067199237293 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "2-3 11-17 21 26 28 31-32 41-44 46 50 52 54 61-66 68 72-74" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.25 8.0500001907348633 -0.28875195980072021 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=1024)]: `group` = "2-3 11-17 21 26 28 31-32 41-44 46 50 52 54 61-66 68 72-74" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "5-8 12-13" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1.3500000238418579 8.5500001907348633 -0.34418869018554688 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "5-8 12-13" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p17-5 p26-17" · `dstgroup` = p2-24-25

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast7` — `blast`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=1024)]: `group` = "26 35" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=1024)]: `group` = "24 33" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2149)]: `group` = "p50-30 p54-50 p55-54 p49-55 p57-49" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.36186671257019043 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "48e2 49e2 50e2 51e2 52e2 " · `grouptype` = "edges" · `t` = 0.28213033080101008 0 0 · `s` = 0 1 1 · `p` = 0.21769493818283081 7.8801093101501465 -0.17750391364097595 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = "48e2 49e2 50e2 51e2 52e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.11107469350085439 0 -8.4042549133300781e-05 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "53e2 54e2 55e2 56e2 57e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude8`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "53e2 54e2 55e2 56e2 57e2 " · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.49990934133529663 7.8801097869873047 -0.28857862949371338 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=2149)]: `group` = "53e2 54e2 55e2 56e2 57e2 " · `dist` = 0.11222825199365616 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateMidFloor/subnet3/subnet2/subnet1/edit7` — `edit` [display, render]
- inputs: 0 ← `polyextrude9`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "58e2 59e2 60e2 61e2 62e2 " · `grouptype` = "edges" · `t` = 0 0 0.0012500584125518799 · `s` = 1 1 1 · `p` = 0.49999427795410156 7.8801097869873047 -0.40080684423446655 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_001/CL_CreateTopFloor` (27 nodes, context Sop)

- dots: __dot1 ← groupdelete3 0 1

#### `/CL_CreateModule_001/CL_CreateTopFloor/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../TopFloorModuleOut

#### `/CL_CreateModule_001/CL_CreateTopFloor/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = "1 12 20 22" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "0-1 3 8 10-11 19-20 22" · `dist` = ƒ`ch("../../CL_CreateGroundFloor/ModuleOut/subnet2/subnet1/subnet2/subnet1/polyextrude3/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/transform4` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 -1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateTopFloor/TF_Walls` — `groupcreate`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/color1` — `color`
- inputs: 0 ← `TF_Walls`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2` — `subnet` [display, render]

#### `/CL_CreateModule_001/CL_CreateTopFloor/null1` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/WindowPrims` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "14 16 15 17" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/delete5` — `delete`
- inputs: 0 ← `WindowPrims`
- parms [defaults: consensus(n=3347)]: `group` = WindowPrims · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateTopFloor/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CL_CreateModule_001/CL_CreateTopFloor/IN` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = WindowWidth · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/CL_CreateModule_001/CL_CreateTopFloor/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = WindowHeight · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../IN", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/CL_CreateModule_001/CL_CreateTopFloor/normal2` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CL_CreateModule_001/CL_CreateTopFloor/transform8` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CL_CreateModule_001/CL_CreateTopFloor/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CL_CreateModule_001/CL_CreateTopFloor/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `null1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CL_CreateModule_001/CL_CreateTopFloor/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CL_CreateModule_001/CL_CreateTopFloor/gr` — `merge`
- inputs: 0 ← `color1`; 1 ← `foreach_end2`

#### `/CL_CreateModule_001/CL_CreateTopFloor/transform9` — `xform`
- inputs: 0 ← `gr`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateTopFloor/OUT` — `null`
- inputs: 0 ← `transform9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/delete7` — `delete`
- inputs: 0 ← `WindowPrims`
- parms [defaults: consensus(n=3347)]: `group` = WindowPrims · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateTopFloor/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_001/CL_CreateTopFloor/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_001/CL_CreateTopFloor/subnet2` (52 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.20000000000000001 · `order` = 4 · `divs` = 48 · `arc` = "closed" · `angle` = 0 360

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/transform3` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 1.3999999761581421 6.1500000953674316 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.29999999999999999 · `order` = 4 · `divs` = 48 · `arc` = "closed" · `angle` = 0 360

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 1.1000000238418579 5.75 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 2.3903293609619141 1.4771404266357422 1 · `t` = 0.59516465663909912 5.0114297866821289 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/knife1` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 1.3999999761581421 6.3499999046325684 0 · `dir` = 1 0 0

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/mirror1` — `mirror`
- inputs: 0 ← `knife1`
- parms: `group` = "" · `origin` = 1.3999999761581421 6.5 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/group3` — `groupcreate`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 2.1780108213424683 1.267608642578125 1 · `t` = 1.2413819432258606 5.1338043212890625 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -4.5499999523162842 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/knife2` — `knife`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1.3999999761581421 1.3000000715255737 0 · `dir` = 0 1 0

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p102-109 · `dstgroup` = p108-101

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p99-106 · `dstgroup` = p112-105

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/merge1` — `merge`
- inputs: 0 ← `polyextrude2`; 1 ← `polybridge2`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.20000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/fuse2` — `fuse`
- inputs: 0 ← `transform4`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "195-208 404-416" · `grouptype` = "points" · `t` = 0.0035707950592041016 0.30000019073486328 0 · `s` = 1 1 1 · `p` = 2 1.1999998092651367 -0.30000001192092896 · `leadislandhint` = 416 · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.40000000000000002 · `order` = 4 · `divs` = 48 · `arc` = "closed" · `angle` = 0 360

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1` — `subnet`
- inputs: 0 ← `circle2`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/blast5` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "115 117-141" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=2149)]: `group` = "p54-53 p55-54 p50-55 p51-50 p52-51" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.20000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = p6-5-4-3-2-1-0-57-52-152 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.59999999999999998 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/edit7` — `edit`
- inputs: 0 ← `polyextrude14`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p24-23-22-21-20-19-18 p58-24 p53-58 p147-53" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.71185046434402466 3.6592569351196289 -2.9166278767145393e-12 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=2149)]: `group` = "p24-23-22-21-20-19-18 p58-24 p53-58 p147-53" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -1.1708282828330994 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/edit8` — `edit`
- inputs: 0 ← `polyextrude15`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p17-16 p18-17 p16-15-14-13-12-11-10-9-8-7-6" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1.3999999761581421 6.4362568855285645 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=2149)]: `group` = "p17-16 p18-17 p16-15-14-13-12-11-10-9-8-7-6" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/edit9` — `edit`
- inputs: 0 ← `polyextrude16`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p6-162 p163-18" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1.3991081714630127 6.3185138702392578 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=2149)]: `group` = "p6-162 p163-18" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.68148612976074219 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/blast1` — `blast`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=1024)]: `group` = "0-27 57-87 116-152" · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/merge3` — `merge`
- inputs: 0 ← `edit1`; 1 ← `blast1`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/switch1` — `switch`
- inputs: 0 ← `merge3`; 1 ← `blast1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../res_change")`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/color3` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/TF_win_frame` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/blast6` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "115 117-141" · `negate` = "on"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast6`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = p39-38-37-36-35-34-33-32-31-30-29-27-28

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/color1` — `color`
- inputs: 0 ← `uvunwrap1`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/TF_glass` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/blast2` — `blast`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=1024)]: `group` = "0-27 57-87 116-152" · `negate` = "on"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/color2` — `color`
- inputs: 0 ← `uvunwrap3`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/TF_win_wall` — `groupcreate`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/merge2` — `merge`
- inputs: 0 ← `TF_glass`; 1 ← `TF_win_frame`; 2 ← `TF_win_wall`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/transform1` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/transform6` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/output0` — `output`
- inputs: 0 ← `transform6`
- parms: `outputidx` = 0

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/OUT` — `null` [display, render]
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1` (14 nodes, context Sop)


#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 1.3999999761581421 5.75 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2.0099999999999998

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.20000000000000001 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `polyextrude11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/group1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1.7999999523162842 1.4871597290039062 1 · `t` = 1.3999999761581421 5.0564203262329102 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/group2` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 4.2765533924102783 6.2781085968017578 1 · `t` = 1.6382766962051392 2.6390542984008789 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = 0 · `inset` = 0 · `divs` = 2 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.0037851333618164062 -4.5500004291534424 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude14`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = p86-80 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.7945365309715271 1.3499999046325684 2.9166261419910633e-12 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/polybridge2` — `polybridge`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p86-80 · `dstgroup` = p75-81

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/fuse3` — `fuse`
- inputs: 0 ← `polybridge2`

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2149)]: `group` = "24-48 50 53 55-56" · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=1024)]: `group` = 88-114 · `negate` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=2149)]: `group` = "p108-114 p111-61-62-64-66-68-70-72-74-76-78-80-82-84-86-88-90-92-94-96-98-100-102-104-106-108 p114-111" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_001/CL_CreateTopFloor/subnet2/subnet1/polyextrude17` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = "88e2 89e2 90e2 91e2 92e2 93e2 94e2 95e2 96e2 97e2 98e2 99e2 100e2 101e2 102e2 103e2 104e2 105e2 106e2 107e2 108e2 109e2 110e2 111e2 112e2 113e2 114e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 1.3999999761581279 0 0 · `scale` = 0 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_002` (18 nodes, context Sop)


#### `/CL_CreateModule_002/main_tile_create` — `subnet`

#### `/CL_CreateModule_002/MAIN_TILE_OUT` — `null`
- inputs: 0 ← `main_tile_create`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor` — `subnet`

#### `/CL_CreateModule_002/GroundFloorOut` — `null`
- inputs: 0 ← `CreateGroundFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GroundFloorOut

#### `/CL_CreateModule_002/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidFloorOut

#### `/CL_CreateModule_002/transform1` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../GroundFloorOut", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/IN` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/copy1` — `copyxform`
- inputs: 0 ← `IN`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../IN", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CL_CreateModule_002/MidFloorAssembleOut` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopFloorOut1

#### `/CL_CreateModule_002/transform2` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MidFloorAssembleOut", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `MidFloorAssembleOut`; 2 ← `transform2`

#### `/CL_CreateModule_002/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CL_CreateModule_002/CreateMidFloor` — `subnet`

#### `/CL_CreateModule_002/MidFloorOut` — `null`
- inputs: 0 ← `CreateMidFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor` — `subnet`

#### `/CL_CreateModule_002/TopFloorOut1` — `null`
- inputs: 0 ← `CreateTopFloor`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_002/main_tile_create` (2 nodes, context Sop)


#### `/CL_CreateModule_002/main_tile_create/subnet2` — `subnet`

#### `/CL_CreateModule_002/main_tile_create/output0` — `output` [display, render]
- inputs: 0 ← `subnet2`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/main_tile_create/subnet2` (9 nodes, context Sop)


#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1` — `subnet`

#### `/CL_CreateModule_002/main_tile_create/subnet2/knife1` — `knife`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1 6 0.05000000074505806 · `dir` = 1 0 0

#### `/CL_CreateModule_002/main_tile_create/subnet2/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6 0.05000000074505806 · `dir` = -1 6.1232342629258393e-17 0

#### `/CL_CreateModule_002/main_tile_create/subnet2/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 11.40000057220459 0.05000000074505806 · `dir` = 6.1232342629258393e-17 1 0

#### `/CL_CreateModule_002/main_tile_create/subnet2/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 8.5 0.05000000074505806 · `dir` = 6.1232342629258393e-17 1 0

#### `/CL_CreateModule_002/main_tile_create/subnet2/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 6 6 0.05000000074505806 · `dir` = -1 6.1232342629258393e-17 0

#### `/CL_CreateModule_002/main_tile_create/subnet2/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9 6 0.05000000074505806 · `dir` = -1 6.1232342629258393e-17 0

#### `/CL_CreateModule_002/main_tile_create/subnet2/polyextrude3` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = "64 83" · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/main_tile_create/subnet2/output0` — `output`
- inputs: 0 ← `polyextrude3`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/main_tile_create/subnet2/subnet1` (9 nodes, context Sop)


#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../../../GroundFloorModuleOut

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=2149)]: `group` = "3-4 9-10" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = "15 21" · `negate` = "off"

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "12 14" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/group1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 23-24 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = "0-2 4-6 8-10" · `dist` = -0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 14-23 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 3.7249999046325684 -0.15000000596046448 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 14-23 · `negate` = "off"

#### `/CL_CreateModule_002/main_tile_create/subnet2/subnet1/edit3` — `edit` [display, render]
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "6-7 10 14 18 22 28-29 34-35 40-41 48-49 56-57" · `grouptype` = "points" · `t` = 0 0.050000190734863281 0 · `s` = 1 1 1 · `p` = 5 6.75 0.05000000074505806 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateGroundFloor` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall` — `subnet`

#### `/CL_CreateModule_002/CreateGroundFloor/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_TILE_OUT

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR` — `subnet`
- inputs: 0 ← `object_merge2`

#### `/CL_CreateModule_002/CreateGroundFloor/PilastersOut` — `null`
- inputs: 0 ← `pilasters_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall` — `subnet`
- inputs: 0 ← `CreateWindowWall`

#### `/CL_CreateModule_002/CreateGroundFloor/MainWallsOut` — `null`
- inputs: 0 ← `CreateMainWall`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/edit1` — `edit`
- inputs: 0 ← `MainWallsOut`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "115-116 166-168 197 272-273 323-325 354" · `grouptype` = "points" · `t` = 0 -0.30000001192092896 0 · `s` = 1 1 1 · `p` = 5 1 -0.10000000149011612 · `leadislandhint` = 354 · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower` — `subnet`
- inputs: 0 ← `CreateWindowWall`

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper` — `subnet`

#### `/CL_CreateModule_002/CreateGroundFloor/merge1` — `merge`
- inputs: 0 ← `CreateMainWall` (out 1); 1 ← `CreateWindowLower`; 2 ← `CreaterWindowSillUpper`

#### `/CL_CreateModule_002/CreateGroundFloor/MainWallsOut1` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/merge6` — `merge`
- inputs: 0 ← `PilastersOut`; 1 ← `edit1`; 2 ← `MainWallsOut1`

#### `/CL_CreateModule_002/CreateGroundFloor/transform1` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.20000000298023224 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 0.20000000298023224

#### `/CL_CreateModule_002/CreateGroundFloor/group1` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateGroundFloor/GF` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_002/CreateGroundFloor/output0` — `output` [display, render]
- inputs: 0 ← `GF`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall` (2 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/output0` — `output` [display, render]
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1` (4 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window` — `subnet`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/transform1` — `xform`
- inputs: 0 ← `lower_window`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/edit4` — `edit` [display, render]
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-156 · `grouptype` = "points" · `t` = 0 0.050000190734863281 0 · `s` = 1 1 1 · `p` = 2.5 6.75 -0.10000000149011612 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/output0` — `output`
- inputs: 0 ← `edit4`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window` (25 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.5 1.497958242893219 · `t` = 2.5 5 0 · `r` = 0 -0 0 · `scale` = 1 · `order` = 2 · `divs` = 48 · `arc` = "openarc" · `angle` = 0 180

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/grouprange1` — `grouprange`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ARC_OUT", D_XMIN)` ƒ`bbox("../ARC_OUT", D_YMIN)-4` 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../circle1/radx")*2` · `points` = 2 · `order` = 2

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/ARC_OUT` — `null`
- inputs: 0 ← `grouprange1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/merge2` — `merge`
- inputs: 0 ← `ARC_OUT`; 1 ← `line1`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/join1` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "off" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "on" · `prim` = "off" · `onlyconnected` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/WIN_CURVE_OUT` — `null`
- inputs: 0 ← `join1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/convert1` — `convert`
- inputs: 0 ← `WIN_CURVE_OUT`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000596046448 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "p49-48-47-46-45-44-43-42-41-40-39-38-37-36-35 p13-12-11-10-9-8-7-6-5-4-3-2-1-0-50" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -2.4952783584594727 0 0 · `scale` = 2 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/edit3` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p116-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-117 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 6.3120913505554199 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = p116-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-117 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1.0332999229431152 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/edit4` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p102-49-50-131 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 1 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = p102-49-50-131 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "104e2 105e2 106e2 " · `dist` = -0.00086677074432373047 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.050000000000000003 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "107e2 108e2 109e2 " · `dist` = -0.0051451265767920671 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.20000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "p161-157 p165-161 p160-164-168" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "p165-171 p166-165 p167-166 p168-167 p172-168" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/edit5` — `edit`
- inputs: 0 ← `polyextrude12`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p179-178-177-176 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 0.75 0.20000000298023224 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p179-178-177-176 · `dist` = 0.10000000149011612 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = "122e2 123e2 124e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.25 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "125e2 126e2 127e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.050000008195638657 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = p191-190 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.10000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = p192-191-194-193-190-189 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.049978462047874928 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowWall/subnet1/lower_window/edit6` — `edit` [display, render]
- inputs: 0 ← `polyextrude17`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "185-192 195-196 199-200" · `grouptype` = "points" · `t` = 0 0.125 0 · `s` = 1 1 1 · `p` = 2.5 0.5 0.050010766834020615 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR` (20 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5` — `subnet`
- inputs: 0 ← `(0)`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4` — `subnet`
- inputs: 0 ← `subnet5`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/merge4` — `merge`
- inputs: 0 ← `subnet4`; 1 ← `subnet5`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 7 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/blast8` — `blast`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1024)]: `group` = "5 11-20 76-79 88-100 126-136 140-147 188-191 200-209 219-222 228 234-243 299-302 311-323 349-359 363-370 411-414 423-432 442-445 451 457-466 522-525 534-546 572-582 586-593 634-637 646-655 665-668 676 678 689-708 819-826 837-870 920-931 935 937-952 1025-1026 1035-1038 1055-1072" · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/blast9` — `blast`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=1024)]: `group` = "10-11 97 101-102 149 168-169 255 259-260 307 326-327 413 417-418 465 492-496 612 660 665-668" · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/edit2` — `edit`
- inputs: 0 ← `blast9`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-4 6-8 152-156 158-160 304-308 310-312 456-463 465 467-471" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 7.5 0.05000000074505806 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/blast10` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "0-4 6-8 152-156 158-160 304-308 310-312 456-463 465 467-471" · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/edit3` — `edit`
- inputs: 0 ← `merge4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "50 318" · `grouptype` = "points" · `t` = -0.021897315979003906 0 0 · `s` = 1 1 1 · `p` = 9.7218971252441406 8 0.20000000298023224 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/merge7` — `merge`
- inputs: 0 ← `blast10`; 1 ← `edit3`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../uv_layout_on")`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/reverse4` — `reverse`
- inputs: 0 ← `uvtransform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/normal4` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CL_002_PilastersHR

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5` (8 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4` — `subnet`
- inputs: 0 ← `(0)`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=259)]: `group` = "p87-84-85-109-159-158-125-86-82-83 p81-78-79-108-157-156-124-80-76-77 p75-72-73-107-155-154-123-74-70-71 p69-66-67-106-153-152-122-68-64-65 p63-60-61-105-151-150-121-62-58-59 p57-54-55-104-149-148-120-56-52-53 p51-48-49-103-147-146-119-50-46-47 p45-42-43-102-145-144-118-44-40-41 p39-36-37-101-143-142-117-38-34-35 p32-30-31-100-141-140-116-33-28-29" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/edit2` — `edit`
- inputs: 0 ← `polybevel2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "31 33 37-38 43-44 49-50 55-56 61-62 67-68 73-74 79-80 85-86 100-109 116-125" · `grouptype` = "points" · `t` = 0 0 -0.018130123615264893 · `s` = 1 1 1 · `p` = 5 3.75 0.20000001788139343 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=259)]: `group` = p89-88-92-115-135-134-99-91-90-93 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/edit3` — `edit`
- inputs: 0 ← `polybevel3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "99-109 115-125 134-135 140-159" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1.05 1 1 · `p` = 5 4 0.13510416448116302 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/fuse2` — `fuse`
- inputs: 0 ← `edit3`

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = p97-374-99-367-164-109-177-184-108-197-204-107-217-224-106-237-244-105-257-264-104-277-284-103-297-304-102-317-324-101-337-344-100-357-132-133-354-116-347-334-117-327-314-118-307-294-119-287-274-120-267-254-121-247-234-122-227-214-123-207-194-124-187-174-125-167-364-115-377-113-97 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/edit4` — `edit` [display, render]
- inputs: 0 ← `polybevel4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "101 109-110 113-114 116 118 120 122 124 126 128 130 132 139 146 155 162 171 178 187 194 203 210 219 226 235 242 251 258 267 274 283 290 298 307 312-346 415-449" · `grouptype` = "points" · `t` = -0.019110202789306641 0 0 · `s` = 1 1 1 · `p` = 5.3176703453063965 0.8551628589630127 0.14100000262260437 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/blast4` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "4-5 12-13 20-22 40-42 45-46 75" · `negate` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife7` — `knife`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 1 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 1.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 2 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife10` — `knife`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 2.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife12` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 4 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife14` — `knife`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 4.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife15` — `knife`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 5.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife18` — `knife`
- inputs: 0 ← `knife17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife19` — `knife`
- inputs: 0 ← `knife18`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.7000000000000002 4.25 0.05000000074505806 · `dir` = 1 0 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife20` — `knife`
- inputs: 0 ← `knife19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.2999999999999998 4.25 0.05000000074505806 · `dir` = -1 6.1232342629258393e-17 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/knife21` — `knife`
- inputs: 0 ← `knife20`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 1.2 0.05000000074505806 · `dir` = 6.1232342629258393e-17 1 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet5/subnet4/polyextrude1` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `knife21`
- parms [defaults: consensus(n=2149)]: `group` = 76-87 · `dist` = 0.11799999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4` (5 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4/knife7` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 0 0 · `dir` = 1 0 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4/transform2` — `xform`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 0

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4/mirror2` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateGroundFloor/pilasters_HR/subnet4/merge5` — `merge` [display, render]
- inputs: 0 ← `transform3`; 1 ← `mirror2`

### Network `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall` (24 nodes, context Sop)

- dots: __dot1 ← merge4 0 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/blast1` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../MAIN_TILE_OUT

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/blast3` — `blast`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=1024)]: `group` = "4-5 12-13 20-22 40-42 45-46 75" · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 32 · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "5-8 10-31 33 42-50 54-61" · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/transform2` — `xform`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/merge4` — `merge`
- inputs: 0 ← `blast5`; 1 ← `blast1`; 2 ← `transform2`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/null1` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/blast6` — `blast`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1024)]: `group` = "88 142-174 224 278-310" · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/reverse1` — `reverse`
- inputs: 0 ← `switch3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CL_002_Walls

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/blast7` — `blast`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1024)]: `group` = "88 142-174 224 278-310" · `negate` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/reverse3` — `reverse`
- inputs: 0 ← `blast7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/output0` — `output`
- inputs: 0 ← `attribcreate2`
- parms: `outputidx` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowLowerSill

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/output1` — `output` [display, render]
- inputs: 0 ← `attribcreate3`
- parms: `outputidx` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/uvlayout2` — `uvlayout::3.0`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateMainWall/switch4` — `switch`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeFront extrudeBackSeam" · `grouptype` = 4 · `offset` = 0.025000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/switch_ADD_BEVELS` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/transform3` — `xform`
- inputs: 0 ← `switch_ADD_BEVELS`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/merge7` — `merge`
- inputs: 0 ← `switch_ADD_BEVELS`; 1 ← `transform3`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/reverse2` — `reverse`
- inputs: 0 ← `merge7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/delete1` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/delete2` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlassLower

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlassLower

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/normal3` — `normal` [display, render]
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreateWindowLower/output0` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper` (8 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2` — `subnet`

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 49 · `grouptype` = "points" · `t` = 0 0.00018787384033203125 -0.10023351071868092 · `s` = 1 1 1 · `p` = 4.4934186935424805 6.7001891136169434 0.098363816738128662 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/fuse1` — `fuse`
- inputs: 0 ← `edit1`

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/mirror1` — `mirror`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/WindowSillUpper` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/output0` — `output` [display, render]
- inputs: 0 ← `WindowSillUpper`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2` (11 nodes, context Sop)


#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,6,0.2 0,6,0.5 0,6.15,0.5 0,6.15,0.65 0,6.2,0.7 0,6.45,0.7 0,6.45,0.85 0,6.5,0.85 0,6.5,0.2 0,6,0.2 " · `close` = "on"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/edit2` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-1 9" · `grouptype` = "points" · `t` = 0 -0.049560546875 -0.0010281801223754883 · `s` = 1 1 1 · `p` = 0 7.4995608329772949 0.35102817416191101 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 3.9934186935424805 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 11 · `dist` = 0.50658082962036133 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/blast3` — `blast`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = 21 · `negate` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = 19 · `dist` = 0.20046737790107727 · `inset` = 0 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = 36 · `dist` = 0.65000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/fuse1` — `fuse`
- inputs: 0 ← `polyextrude8`

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateGroundFloor/CreaterWindowSillUpper/subnet2/polyextrude10` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = 42 · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_002/CreateMidFloor` (25 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall` — `subnet`

#### `/CL_CreateModule_002/CreateMidFloor/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_TILE_OUT

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR` — `subnet`
- inputs: 0 ← `object_merge2`

#### `/CL_CreateModule_002/CreateMidFloor/PilastersOut` — `null`
- inputs: 0 ← `pilasters_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/group2` — `groupcreate`
- inputs: 0 ← `PilastersOut`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall` — `subnet`
- inputs: 0 ← `CreateWindowWall`

#### `/CL_CreateModule_002/CreateMidFloor/MainWallsOut` — `null`
- inputs: 0 ← `CreateMainWall`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/edit1` — `edit`
- inputs: 0 ← `MainWallsOut`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "115-116 166-168 197 272-273 323-325 354" · `grouptype` = "points" · `t` = 0 -0.30000001192092896 0 · `s` = 1 1 1 · `p` = 5 1 -0.10000000149011612 · `leadislandhint` = 354 · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower` — `subnet`
- inputs: 0 ← `CreateWindowWall`

#### `/CL_CreateModule_002/CreateMidFloor/merge1` — `merge`
- inputs: 0 ← `CreateMainWall` (out 1); 1 ← `CreateWindowLower`

#### `/CL_CreateModule_002/CreateMidFloor/MainWallsOut1` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/merge6` — `merge`
- inputs: 0 ← `group2`; 1 ← `edit1`; 2 ← `MainWallsOut1`

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper` — `subnet`

#### `/CL_CreateModule_002/CreateMidFloor/transform1` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.20000000298023224 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 0.20000000298023224

#### `/CL_CreateModule_002/CreateMidFloor/group1` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CL_CreateModule_002/CreateMidFloor/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateMidFloor/knife1` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 11 8 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/delete2` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateMidFloor/delete3` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateMidFloor/knife2` — `knife`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 10.971761703491211 10.007694244384766 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/mirror1` — `mirror`
- inputs: 0 ← `knife2`
- parms: `group` = "" · `origin` = 10 10 0 · `dist` = 0 · `dir` = 0 1 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateMidFloor/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `mirror1`

#### `/CL_CreateModule_002/CreateMidFloor/transform2` — `xform` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateMidFloor/MF` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_002/CreateMidFloor/output0` — `output`
- inputs: 0 ← `MF`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall` (2 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/output0` — `output` [display, render]
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1` (4 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window` — `subnet`

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/transform1` — `xform`
- inputs: 0 ← `lower_window`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/edit4` — `edit` [display, render]
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-156 · `grouptype` = "points" · `t` = 0 0.050000190734863281 0 · `s` = 1 1 1 · `p` = 2.5 6.75 -0.10000000149011612 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/output0` — `output`
- inputs: 0 ← `edit4`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window` (25 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.5 1.497958242893219 · `t` = 2.5 5 0 · `r` = 0 -0 0 · `scale` = 1 · `order` = 2 · `divs` = 48 · `arc` = "openarc" · `angle` = 0 180

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/grouprange1` — `grouprange`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ARC_OUT", D_XMIN)` ƒ`bbox("../ARC_OUT", D_YMIN)-4` 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../circle1/radx")*2` · `points` = 2 · `order` = 2

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/ARC_OUT` — `null`
- inputs: 0 ← `grouprange1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/merge2` — `merge`
- inputs: 0 ← `ARC_OUT`; 1 ← `line1`

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/join1` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "off" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "on" · `prim` = "off" · `onlyconnected` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/WIN_CURVE_OUT` — `null`
- inputs: 0 ← `join1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/convert1` — `convert`
- inputs: 0 ← `WIN_CURVE_OUT`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000596046448 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "p49-48-47-46-45-44-43-42-41-40-39-38-37-36-35 p13-12-11-10-9-8-7-6-5-4-3-2-1-0-50" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -2.4952783584594727 0 0 · `scale` = 2 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/edit3` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p116-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-117 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 6.3120913505554199 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = p116-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-117 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1.0332999229431152 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/edit4` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p102-49-50-131 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 1 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = p102-49-50-131 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "104e2 105e2 106e2 " · `dist` = -0.00086677074432373047 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.050000000000000003 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "107e2 108e2 109e2 " · `dist` = -0.0051451265767920671 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.20000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "p161-157 p165-161 p160-164-168" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "p165-171 p166-165 p167-166 p168-167 p172-168" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/edit5` — `edit`
- inputs: 0 ← `polyextrude12`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p179-178-177-176 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 0.75 0.20000000298023224 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p179-178-177-176 · `dist` = 0.10000000149011612 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = "122e2 123e2 124e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.25 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "125e2 126e2 127e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.050000008195638657 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = p191-190 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.10000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = p192-191-194-193-190-189 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.049978462047874928 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowWall/subnet1/lower_window/edit6` — `edit` [display, render]
- inputs: 0 ← `polyextrude17`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "185-192 195-196 199-200" · `grouptype` = "points" · `t` = 0 0.125 0 · `s` = 1 1 1 · `p` = 2.5 0.5 0.050010766834020615 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateMidFloor/pilasters_HR` (20 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5` — `subnet`
- inputs: 0 ← `(0)`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4` — `subnet`
- inputs: 0 ← `subnet5`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/merge4` — `merge`
- inputs: 0 ← `subnet4`; 1 ← `subnet5`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 7 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/blast8` — `blast`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1024)]: `group` = "5 11-20 76-79 88-100 126-136 140-147 188-191 200-209 219-222 228 234-243 299-302 311-323 349-359 363-370 411-414 423-432 442-445 451 457-466 522-525 534-546 572-582 586-593 634-637 646-655 665-668 676 678 689-708 819-826 837-870 920-931 935 937-952 1025-1026 1035-1038 1055-1072" · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/blast9` — `blast`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=1024)]: `group` = "10-11 97 101-102 149 168-169 255 259-260 307 326-327 413 417-418 465 492-496 612 660 665-668" · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/edit2` — `edit`
- inputs: 0 ← `blast9`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-4 6-8 152-156 158-160 304-308 310-312 456-463 465 467-471" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 7.5 0.05000000074505806 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/blast10` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "0-4 6-8 152-156 158-160 304-308 310-312 456-463 465 467-471" · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/edit3` — `edit`
- inputs: 0 ← `merge4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "50 318" · `grouptype` = "points" · `t` = -0.021897315979003906 0 0 · `s` = 1 1 1 · `p` = 9.7218971252441406 8 0.20000000298023224 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/merge7` — `merge`
- inputs: 0 ← `blast10`; 1 ← `edit3`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../uv_layout_on")`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/reverse4` — `reverse`
- inputs: 0 ← `uvtransform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/normal4` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CL_002_PilastersHR

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5` (8 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4` — `subnet`
- inputs: 0 ← `(0)`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=259)]: `group` = "p87-84-85-109-159-158-125-86-82-83 p81-78-79-108-157-156-124-80-76-77 p75-72-73-107-155-154-123-74-70-71 p69-66-67-106-153-152-122-68-64-65 p63-60-61-105-151-150-121-62-58-59 p57-54-55-104-149-148-120-56-52-53 p51-48-49-103-147-146-119-50-46-47 p45-42-43-102-145-144-118-44-40-41 p39-36-37-101-143-142-117-38-34-35 p32-30-31-100-141-140-116-33-28-29" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/edit2` — `edit`
- inputs: 0 ← `polybevel2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "31 33 37-38 43-44 49-50 55-56 61-62 67-68 73-74 79-80 85-86 100-109 116-125" · `grouptype` = "points" · `t` = 0 0 -0.018130123615264893 · `s` = 1 1 1 · `p` = 5 3.75 0.20000001788139343 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=259)]: `group` = p89-88-92-115-135-134-99-91-90-93 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/edit3` — `edit`
- inputs: 0 ← `polybevel3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "99-109 115-125 134-135 140-159" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1.05 1 1 · `p` = 5 4 0.13510416448116302 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/fuse2` — `fuse`
- inputs: 0 ← `edit3`

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = p97-374-99-367-164-109-177-184-108-197-204-107-217-224-106-237-244-105-257-264-104-277-284-103-297-304-102-317-324-101-337-344-100-357-132-133-354-116-347-334-117-327-314-118-307-294-119-287-274-120-267-254-121-247-234-122-227-214-123-207-194-124-187-174-125-167-364-115-377-113-97 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/edit4` — `edit` [display, render]
- inputs: 0 ← `polybevel4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "101 109-110 113-114 116 118 120 122 124 126 128 130 132 139 146 155 162 171 178 187 194 203 210 219 226 235 242 251 258 267 274 283 290 298 307 312-346 415-449" · `grouptype` = "points" · `t` = -0.019110202789306641 0 0 · `s` = 1 1 1 · `p` = 5.3176703453063965 0.8551628589630127 0.14100000262260437 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/blast4` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "4-5 12-13 20-22 40-42 45-46 75" · `negate` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife7` — `knife`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 1 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 1.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 2 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife10` — `knife`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 2.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife12` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 4 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife14` — `knife`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 4.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife15` — `knife`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 5.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife18` — `knife`
- inputs: 0 ← `knife17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife19` — `knife`
- inputs: 0 ← `knife18`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.7000000000000002 4.25 0.05000000074505806 · `dir` = 1 0 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife20` — `knife`
- inputs: 0 ← `knife19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.2999999999999998 4.25 0.05000000074505806 · `dir` = -1 6.1232342629258393e-17 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/knife21` — `knife`
- inputs: 0 ← `knife20`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 1.2 0.05000000074505806 · `dir` = 6.1232342629258393e-17 1 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet5/subnet4/polyextrude1` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `knife21`
- parms [defaults: consensus(n=2149)]: `group` = 76-87 · `dist` = 0.11799999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4` (5 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4/knife7` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 0 0 · `dir` = 1 0 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4/transform2` — `xform`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 0

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4/mirror2` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateMidFloor/pilasters_HR/subnet4/merge5` — `merge` [display, render]
- inputs: 0 ← `transform3`; 1 ← `mirror2`

### Network `/CL_CreateModule_002/CreateMidFloor/CreateMainWall` (24 nodes, context Sop)

- dots: __dot1 ← merge4 0 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/blast1` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../MAIN_TILE_OUT

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/blast3` — `blast`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=1024)]: `group` = "4-5 12-13 20-22 40-42 45-46 75" · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 32 · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "5-8 10-31 33 42-50 54-61" · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/transform2` — `xform`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/merge4` — `merge`
- inputs: 0 ← `blast5`; 1 ← `blast1`; 2 ← `transform2`

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/null1` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/blast6` — `blast`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1024)]: `group` = "88 142-174 224 278-310" · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/reverse1` — `reverse`
- inputs: 0 ← `switch3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CL_002_Walls

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/blast7` — `blast`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1024)]: `group` = "88 142-174 224 278-310" · `negate` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/reverse3` — `reverse`
- inputs: 0 ← `blast7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/output0` — `output`
- inputs: 0 ← `attribcreate2`
- parms: `outputidx` = 0

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowLowerSill

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/output1` — `output` [display, render]
- inputs: 0 ← `attribcreate3`
- parms: `outputidx` = 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/uvlayout2` — `uvlayout::3.0`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateMidFloor/CreateMainWall/switch4` — `switch`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeFront extrudeBackSeam" · `grouptype` = 4 · `offset` = 0.025000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/switch_ADD_BEVELS` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/transform3` — `xform`
- inputs: 0 ← `switch_ADD_BEVELS`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/merge7` — `merge`
- inputs: 0 ← `switch_ADD_BEVELS`; 1 ← `transform3`

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/reverse2` — `reverse`
- inputs: 0 ← `merge7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/delete1` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/delete2` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlassLower

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlassLower

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/normal3` — `normal` [display, render]
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreateWindowLower/output0` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper` (8 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2` — `subnet`

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 49 · `grouptype` = "points" · `t` = 0 0.00018787384033203125 -0.10023351071868092 · `s` = 1 1 1 · `p` = 4.4934186935424805 6.7001891136169434 0.098363816738128662 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/fuse1` — `fuse`
- inputs: 0 ← `edit1`

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/mirror1` — `mirror`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/WindowSillUpper` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/output0` — `output` [display, render]
- inputs: 0 ← `WindowSillUpper`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2` (11 nodes, context Sop)


#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,6,0.2 0,6,0.5 0,6.15,0.5 0,6.15,0.65 0,6.2,0.7 0,6.45,0.7 0,6.45,0.85 0,6.5,0.85 0,6.5,0.2 0,6,0.2 " · `close` = "on"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/edit2` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-1 9" · `grouptype` = "points" · `t` = 0 -0.049560546875 -0.0010281801223754883 · `s` = 1 1 1 · `p` = 0 7.4995608329772949 0.35102817416191101 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 3.9934186935424805 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 11 · `dist` = 0.50658082962036133 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/blast3` — `blast`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = 21 · `negate` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = 19 · `dist` = 0.20046737790107727 · `inset` = 0 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = 36 · `dist` = 0.65000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/fuse1` — `fuse`
- inputs: 0 ← `polyextrude8`

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateMidFloor/CreaterWindowSillUpper/subnet2/polyextrude10` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = 42 · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_002/CreateTopFloor` (25 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall` — `subnet`

#### `/CL_CreateModule_002/CreateTopFloor/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MAIN_TILE_OUT

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR` — `subnet`
- inputs: 0 ← `object_merge2`

#### `/CL_CreateModule_002/CreateTopFloor/PilastersOut` — `null`
- inputs: 0 ← `pilasters_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/group2` — `groupcreate`
- inputs: 0 ← `PilastersOut`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall` — `subnet`
- inputs: 0 ← `CreateWindowWall`

#### `/CL_CreateModule_002/CreateTopFloor/MainWallsOut` — `null`
- inputs: 0 ← `CreateMainWall`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/edit1` — `edit`
- inputs: 0 ← `MainWallsOut`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "115-116 166-168 197 272-273 323-325 354" · `grouptype` = "points" · `t` = 0 -0.30000001192092896 0 · `s` = 1 1 1 · `p` = 5 1 -0.10000000149011612 · `leadislandhint` = 354 · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower` — `subnet`
- inputs: 0 ← `CreateWindowWall`

#### `/CL_CreateModule_002/CreateTopFloor/merge1` — `merge`
- inputs: 0 ← `CreateMainWall` (out 1); 1 ← `CreateWindowLower`

#### `/CL_CreateModule_002/CreateTopFloor/MainWallsOut1` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/merge6` — `merge`
- inputs: 0 ← `group2`; 1 ← `edit1`; 2 ← `MainWallsOut1`

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper` — `subnet`

#### `/CL_CreateModule_002/CreateTopFloor/transform1` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.20000000298023224 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 0.20000000298023224

#### `/CL_CreateModule_002/CreateTopFloor/group1` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CL_CreateModule_002/CreateTopFloor/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateTopFloor/knife1` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 11 8 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/delete2` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateTopFloor/delete3` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateTopFloor/knife2` — `knife`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 10.971761703491211 10.007694244384766 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/mirror1` — `mirror`
- inputs: 0 ← `knife2`
- parms: `group` = "" · `origin` = 10 10 0 · `dist` = 0 · `dir` = 0 1 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateTopFloor/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `mirror1`

#### `/CL_CreateModule_002/CreateTopFloor/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateTopFloor/TF` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_002/CreateTopFloor/output0` — `output` [display, render]
- inputs: 0 ← `TF`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall` (2 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/output0` — `output` [display, render]
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1` (4 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window` — `subnet`

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/transform1` — `xform`
- inputs: 0 ← `lower_window`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/edit4` — `edit` [display, render]
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 132-156 · `grouptype` = "points" · `t` = 0 0.050000190734863281 0 · `s` = 1 1 1 · `p` = 2.5 6.75 -0.10000000149011612 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/output0` — `output`
- inputs: 0 ← `edit4`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window` (25 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 1.5 1.497958242893219 · `t` = 2.5 5 0 · `r` = 0 -0 0 · `scale` = 1 · `order` = 2 · `divs` = 48 · `arc` = "openarc" · `angle` = 0 180

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/grouprange1` — `grouprange`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `origin` = ƒ`bbox("../ARC_OUT", D_XMIN)` ƒ`bbox("../ARC_OUT", D_YMIN)-4` 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../circle1/radx")*2` · `points` = 2 · `order` = 2

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/ARC_OUT` — `null`
- inputs: 0 ← `grouprange1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/merge2` — `merge`
- inputs: 0 ← `ARC_OUT`; 1 ← `line1`

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/join1` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "off" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "on" · `prim` = "off" · `onlyconnected` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/WIN_CURVE_OUT` — `null`
- inputs: 0 ← `join1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/convert1` — `convert`
- inputs: 0 ← `WIN_CURVE_OUT`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000596046448 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "p49-48-47-46-45-44-43-42-41-40-39-38-37-36-35 p13-12-11-10-9-8-7-6-5-4-3-2-1-0-50" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -2.4952783584594727 0 0 · `scale` = 2 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/edit3` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p116-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-117 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 6.3120913505554199 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = p116-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-117 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1.0332999229431152 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/edit4` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p102-49-50-131 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 1 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = p102-49-50-131 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "104e2 105e2 106e2 " · `dist` = -0.00086677074432373047 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.050000000000000003 0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "107e2 108e2 109e2 " · `dist` = -0.0051451265767920671 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.20000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "p161-157 p165-161 p160-164-168" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "p165-171 p166-165 p167-166 p168-167 p172-168" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.20000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/edit5` — `edit`
- inputs: 0 ← `polyextrude12`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p179-178-177-176 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5 0.75 0.20000000298023224 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p179-178-177-176 · `dist` = 0.10000000149011612 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = "122e2 123e2 124e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.25 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "125e2 126e2 127e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.050000008195638657 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = p191-190 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.10000000000000001 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = p192-191-194-193-190-189 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.049978462047874928 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowWall/subnet1/lower_window/edit6` — `edit` [display, render]
- inputs: 0 ← `polyextrude17`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "185-192 195-196 199-200" · `grouptype` = "points" · `t` = 0 0.125 0 · `s` = 1 1 1 · `p` = 2.5 0.5 0.050010766834020615 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateTopFloor/pilasters_HR` (20 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5` — `subnet`
- inputs: 0 ← `(0)`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4` — `subnet`
- inputs: 0 ← `subnet5`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/merge4` — `merge`
- inputs: 0 ← `subnet4`; 1 ← `subnet5`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 7 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/blast8` — `blast`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1024)]: `group` = "5 11-20 76-79 88-100 126-136 140-147 188-191 200-209 219-222 228 234-243 299-302 311-323 349-359 363-370 411-414 423-432 442-445 451 457-466 522-525 534-546 572-582 586-593 634-637 646-655 665-668 676 678 689-708 819-826 837-870 920-931 935 937-952 1025-1026 1035-1038 1055-1072" · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/blast9` — `blast`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=1024)]: `group` = "10-11 97 101-102 149 168-169 255 259-260 307 326-327 413 417-418 465 492-496 612 660 665-668" · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/edit2` — `edit`
- inputs: 0 ← `blast9`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-4 6-8 152-156 158-160 304-308 310-312 456-463 465 467-471" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 7.5 0.05000000074505806 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/blast10` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "0-4 6-8 152-156 158-160 304-308 310-312 456-463 465 467-471" · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/edit3` — `edit`
- inputs: 0 ← `merge4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "50 318" · `grouptype` = "points" · `t` = -0.021897315979003906 0 0 · `s` = 1 1 1 · `p` = 9.7218971252441406 8 0.20000000298023224 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/merge7` — `merge`
- inputs: 0 ← `blast10`; 1 ← `edit3`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../uv_layout_on")`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/normal1` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/reverse4` — `reverse`
- inputs: 0 ← `uvtransform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/normal4` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CL_002_PilastersHR

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/OUT` — `null` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5` (8 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4` — `subnet`
- inputs: 0 ← `(0)`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=259)]: `group` = "p87-84-85-109-159-158-125-86-82-83 p81-78-79-108-157-156-124-80-76-77 p75-72-73-107-155-154-123-74-70-71 p69-66-67-106-153-152-122-68-64-65 p63-60-61-105-151-150-121-62-58-59 p57-54-55-104-149-148-120-56-52-53 p51-48-49-103-147-146-119-50-46-47 p45-42-43-102-145-144-118-44-40-41 p39-36-37-101-143-142-117-38-34-35 p32-30-31-100-141-140-116-33-28-29" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/edit2` — `edit`
- inputs: 0 ← `polybevel2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "31 33 37-38 43-44 49-50 55-56 61-62 67-68 73-74 79-80 85-86 100-109 116-125" · `grouptype` = "points" · `t` = 0 0 -0.018130123615264893 · `s` = 1 1 1 · `p` = 5 3.75 0.20000001788139343 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=259)]: `group` = p89-88-92-115-135-134-99-91-90-93 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/edit3` — `edit`
- inputs: 0 ← `polybevel3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "99-109 115-125 134-135 140-159" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1.05 1 1 · `p` = 5 4 0.13510416448116302 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/fuse2` — `fuse`
- inputs: 0 ← `edit3`

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = p97-374-99-367-164-109-177-184-108-197-204-107-217-224-106-237-244-105-257-264-104-277-284-103-297-304-102-317-324-101-337-344-100-357-132-133-354-116-347-334-117-327-314-118-307-294-119-287-274-120-267-254-121-247-234-122-227-214-123-207-194-124-187-174-125-167-364-115-377-113-97 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/edit4` — `edit` [display, render]
- inputs: 0 ← `polybevel4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "101 109-110 113-114 116 118 120 122 124 126 128 130 132 139 146 155 162 171 178 187 194 203 210 219 226 235 242 251 258 267 274 283 290 298 307 312-346 415-449" · `grouptype` = "points" · `t` = -0.019110202789306641 0 0 · `s` = 1 1 1 · `p` = 5.3176703453063965 0.8551628589630127 0.14100000262260437 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/blast4` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "4-5 12-13 20-22 40-42 45-46 75" · `negate` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife7` — `knife`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 1 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 1.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 2 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife10` — `knife`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 2.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife12` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 3.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife13` — `knife`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 4 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife14` — `knife`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 4.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife15` — `knife`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 5.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife18` — `knife`
- inputs: 0 ← `knife17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4 6.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife19` — `knife`
- inputs: 0 ← `knife18`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.7000000000000002 4.25 0.05000000074505806 · `dir` = 1 0 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife20` — `knife`
- inputs: 0 ← `knife19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.2999999999999998 4.25 0.05000000074505806 · `dir` = -1 6.1232342629258393e-17 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/knife21` — `knife`
- inputs: 0 ← `knife20`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 1.2 0.05000000074505806 · `dir` = 6.1232342629258393e-17 1 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet5/subnet4/polyextrude1` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `knife21`
- parms [defaults: consensus(n=2149)]: `group` = 76-87 · `dist` = 0.11799999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4` (5 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4/knife7` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 5 0 0 · `dir` = 1 0 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4/transform2` — `xform`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 0

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4/mirror2` — `mirror`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateTopFloor/pilasters_HR/subnet4/merge5` — `merge` [display, render]
- inputs: 0 ← `transform3`; 1 ← `mirror2`

### Network `/CL_CreateModule_002/CreateTopFloor/CreateMainWall` (24 nodes, context Sop)

- dots: __dot1 ← merge4 0 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/blast1` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../MAIN_TILE_OUT

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/blast3` — `blast`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=1024)]: `group` = "4-5 12-13 20-22 40-42 45-46 75" · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 32 · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "5-8 10-31 33 42-50 54-61" · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/transform2` — `xform`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/merge4` — `merge`
- inputs: 0 ← `blast5`; 1 ← `blast1`; 2 ← `transform2`

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/null1` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/blast6` — `blast`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1024)]: `group` = "88 142-174 224 278-310" · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/reverse1` — `reverse`
- inputs: 0 ← `switch3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = CL_002_Walls

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/blast7` — `blast`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1024)]: `group` = "88 142-174 224 278-310" · `negate` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/reverse3` — `reverse`
- inputs: 0 ← `blast7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/output0` — `output`
- inputs: 0 ← `attribcreate2`
- parms: `outputidx` = 0

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowLowerSill

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/output1` — `output` [display, render]
- inputs: 0 ← `attribcreate3`
- parms: `outputidx` = 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/uvlayout2` — `uvlayout::3.0`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_002/CreateTopFloor/CreateMainWall/switch4` — `switch`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower` (17 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeFront extrudeBackSeam" · `grouptype` = 4 · `offset` = 0.025000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/switch_ADD_BEVELS` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/transform3` — `xform`
- inputs: 0 ← `switch_ADD_BEVELS`
- parms [defaults: consensus(n=3618)]: `t` = 5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/merge7` — `merge`
- inputs: 0 ← `switch_ADD_BEVELS`; 1 ← `transform3`

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/reverse2` — `reverse`
- inputs: 0 ← `merge7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/delete1` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/delete2` — `delete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlassLower

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlassLower

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/normal3` — `normal` [display, render]
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreateWindowLower/output0` — `output`
- inputs: 0 ← `normal3`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper` (8 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2` — `subnet`

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 49 · `grouptype` = "points" · `t` = 0 0.00018787384033203125 -0.10023351071868092 · `s` = 1 1 1 · `p` = 4.4934186935424805 6.7001891136169434 0.098363816738128662 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/fuse1` — `fuse`
- inputs: 0 ← `edit1`

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/mirror1` — `mirror`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `origin` = 5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/WindowSillUpper` — `attribcreate::2.0`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = $OS

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/output0` — `output` [display, render]
- inputs: 0 ← `WindowSillUpper`
- parms: `outputidx` = 0

### Network `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2` (11 nodes, context Sop)


#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,6,0.2 0,6,0.5 0,6.15,0.5 0,6.15,0.65 0,6.2,0.7 0,6.45,0.7 0,6.45,0.85 0,6.5,0.85 0,6.5,0.2 0,6,0.2 " · `close` = "on"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/edit2` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-1 9" · `grouptype` = "points" · `t` = 0 -0.049560546875 -0.0010281801223754883 · `s` = 1 1 1 · `p` = 0 7.4995608329772949 0.35102817416191101 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 3.9934186935424805 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 11 · `dist` = 0.50658082962036133 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/blast3` — `blast`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = 21 · `negate` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = 19 · `dist` = 0.20046737790107727 · `inset` = 0 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = 36 · `dist` = 0.65000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/fuse1` — `fuse`
- inputs: 0 ← `polyextrude8`

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = 35 · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_002/CreateTopFloor/CreaterWindowSillUpper/subnet2/polyextrude10` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = 42 · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/CL_CreateModule_003` (6 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1` — `subnet`

#### `/CL_CreateModule_003/subnet2` — `subnet`
- inputs: 0 ← `subnet1`

#### `/CL_CreateModule_003/CL_GF_03_MAIN` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/subnet4` — `subnet`
- inputs: 0 ← `subnet1`

#### `/CL_CreateModule_003/CL_GF_03_DOOR` — `null`
- inputs: 0 ← `subnet4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/merge1` — `merge` [display, render]
- inputs: 0 ← `CL_GF_03_MAIN`; 1 ← `CL_GF_03_DOOR`

### Network `/CL_CreateModule_003/subnet1` (19 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1/CreateDoorTrim` — `subnet`

#### `/CL_CreateModule_003/subnet1/CreateWallBase` — `subnet`

#### `/CL_CreateModule_003/subnet1/knife1` — `knife`
- inputs: 0 ← `CreateWallBase`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 14 1.5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_003/subnet1/null1` — `null`
- inputs: 0 ← `knife1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/subnet1/normal2` — `normal`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_003/subnet1/null2` — `null`
- inputs: 0 ← `CreateDoorTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/subnet1/merge1` — `merge`
- inputs: 0 ← `normal2`; 1 ← `null2`

#### `/CL_CreateModule_003/subnet1/transform2` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/null3` — `null`
- inputs: 0 ← `CreateDoorTrim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/subnet1/transform3` — `xform`
- inputs: 0 ← `null3`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/CL_CreateModule_003/subnet1/normal1` — `normal`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_003/subnet1/group2` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 7.5 2 22.686674118041992 · `t` = 15 0.5 -5.3433370590209961 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/delete1` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/normal4` — `normal`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CL_CreateModule_003/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `merge1`; 1 ← `normal1`; 2 ← `normal4`

#### `/CL_CreateModule_003/subnet1/CONTROL` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `opening_style` = "1"
- spare parms: `copyinput`, `cacheinput`, `opening_style`

#### `/CL_CreateModule_003/subnet1/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `merge2`
- parms: `g0` = 0

#### `/CL_CreateModule_003/subnet1/switch1` — `switch`
- inputs: 0 ← `merge2`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../vis_ub")`

### Network `/CL_CreateModule_003/subnet1/CreateDoorTrim` (22 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 10 · `points` = 2 · `order` = 4

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/transform7` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 2.5 2.5 0 · `r` = 0 0 31 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = 0.5 0.5 · `t` = 2.5 1.25 0 · `r` = 0 0 0 · `scale` = 2.5 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/transform15` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 2.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/copy5` — `copyxform`
- inputs: 0 ← `transform7`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 6 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 ƒ`-74.5/6` · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 2.5 2.5 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/merge6` — `merge`
- inputs: 0 ← `copy5`; 1 ← `circle1`; 2 ← `transform15`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct` — `subnet`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01` — `subnet`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02` — `subnet`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/switch3` — `switch`
- inputs: 0 ← `top_trim_01`; 1 ← `top_trim_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CreateWallBase/switch1/input")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/merge10` — `merge`
- inputs: 0 ← `side_construct`; 1 ← `switch3`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/reverse1` — `reverse`
- inputs: 0 ← `merge10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/null2` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/transform8` — `xform` [display, render]
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 2.5 0 0.10000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/CL_003_gf_trim` — `groupcreate`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/OUT` — `null`
- inputs: 0 ← `CL_003_gf_trim`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct` (21 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.94999999999999996 0.44999999366700649 · `t` = 0 0.24999999720603228 0 · `r` = 0 -0 0 · `rows` = 2 · `cols` = 2

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.050000000000000003 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/knife1` — `knife`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = -1 -6.1232342629258393e-17 1.8797564276726287e-16

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/brick_left` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/knife2` — `knife`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = -1 -6.1232342629258393e-17 1.8797564276726287e-16

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/brick_right` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/merge2` — `merge`
- inputs: 0 ← `brick_left`; 1 ← `brick_right`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/null1` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/transform3` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/transform16` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.5 0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/crn_top` — `groupcreate`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/transform4` — `xform`
- inputs: 0 ← `crn_top`
- parms [defaults: consensus(n=3618)]: `t` = 0.97499999403953552 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$ZMIN`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create` — `subnet`
- inputs: 0 ← `transform3`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/merge4` — `merge`
- inputs: 0 ← `transform3`; 1 ← `corner_create`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/switch2` — `switch`
- inputs: 0 ← `merge4`; 1 ← `corner_create`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/crn_bot` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/merge3` — `merge`
- inputs: 0 ← `transform4`; 1 ← `crn_top`; 2 ← `crn_bot`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_all` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/copy6` — `copyxform`
- inputs: 0 ← `corner_all`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 1 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/mirror3` — `mirror` [display, render]
- inputs: 0 ← `copy6`
- parms: `group` = "" · `origin` = 2.5 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

### Network `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create` (6 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create/transform4` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 1 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create/delete1` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = brick_right · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create/delete2` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = brick_right · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create/transform5` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` ƒ`$YMAX` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create/merge4` — `merge`
- inputs: 0 ← `delete2`; 1 ← `transform5`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/side_construct/corner_create/polybridge1` — `polybridge` [display, render]
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p23-21-19-18-20 p22-20" · `dstgroup` = p11-9-7-6-8-10

### Network `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01` (17 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "2.25,5,0 2.15,6,0 2.85,6,0 2.75,5,0 " · `close` = "on"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "1.625,5.025,0 1.475,5.475,0 0.025,5.475,0 0.025,5.025,0 " · `close` = "on"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/curve4` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "1.675,5.025,0 2.2,5.025,0 2.1,5.975,0 0.025,5.975,0 0.025,5.525,0 1.5,5.525,0 1.675,5.025,0 " · `close` = "on"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/edit1` — `edit`
- inputs: 0 ← `curve3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 2-3 · `grouptype` = "points" · `t` = 0.47499999962747097 0 0 · `s` = 1 1 1 · `p` = 0.02500000037252903 5.25 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- comment: Referenced from polyextrude4
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../../side_construct/polyextrude4/group")` · `splittype` = ƒ`ch("../../side_construct/polyextrude4/splittype")` · `usesplitgroup` = ƒ`ch("../../side_construct/polyextrude4/usesplitgroup")` · `splitgroup` = ƒ`chs("../../side_construct/polyextrude4/splitgroup")` · `extrusionmode` = ƒ`ch("../../side_construct/polyextrude4/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../../side_construct/polyextrude4/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../../side_construct/polyextrude4/ptnormalattrib")` · `dist` = ƒ`ch("../../side_construct/polyextrude4/dist")` · `inset` = ƒ`ch("../../side_construct/polyextrude4/inset")` · `twist` = ƒ`ch("../../side_construct/polyextrude4/twist")` · `divs` = ƒ`ch("../../side_construct/polyextrude4/divs")` · `spinetype` = ƒ`ch("../../side_construct/polyextrude4/spinetype")` · `xformfront` = ƒ`ch("../../side_construct/polyextrude4/xformfront")` · `xformspace` = ƒ`ch("../../side_construct/polyextrude4/xformspace")` · `rst` = ƒ`ch("../../side_construct/polyextrude4/rst")` · `xyz` = ƒ`ch("../../side_construct/polyextrude4/xyz")` · `translate` = ƒ`ch("../../side_construct/polyextrude4/translatex")` ƒ`ch("../../side_construct/polyextrude4/translatey")` ƒ`ch("../../side_construct/polyextrude4/translatez")` · `rotate` = ƒ`ch("../../side_construct/polyextrude4/rotatex")` ƒ`ch("../../side_construct/polyextrude4/rotatey")` ƒ`ch("../../side_construct/polyextrude4/rotatez")` · `scale` = ƒ`ch("../../side_construct/polyextrude4/scalex")` ƒ`ch("../../side_construct/polyextrude4/scaley")` ƒ`ch("../../side_construct/polyextrude4/scalez")` · `shear` = ƒ`ch("../../side_construct/polyextrude4/shear1")` ƒ`ch("../../side_construct/polyextrude4/shear2")` ƒ`ch("../../side_construct/polyextrude4/shear3")` · `pivot` = ƒ`ch("../../side_construct/polyextrude4/pivotx")` ƒ`ch("../../side_construct/polyextrude4/pivoty")` ƒ`ch("../../side_construct/polyextrude4/pivotz")` · `pivotrotate` = ƒ`ch("../../side_construct/polyextrude4/pivotrotatex")` ƒ`ch("../../side_construct/polyextrude4/pivotrotatey")` ƒ`ch("../../side_construct/polyextrude4/pivotrotatez")` · `prexform_rst` = ƒ`ch("../../side_construct/polyextrude4/prexform_rst")` · `prexform_xyz` = ƒ`ch("../../side_construct/polyextrude4/prexform_xyz")` · `prexform_translate` = ƒ`ch("../../side_construct/polyextrude4/prexform_translatex")` ƒ`ch("../../side_construct/polyextrude4/prexform_translatey")` ƒ`ch("../../side_construct/polyextrude4/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../../side_construct/polyextrude4/prexform_rotatex")` ƒ`ch("../../side_construct/polyextrude4/prexform_rotatey")` ƒ`ch("../../side_construct/polyextrude4/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../../side_construct/polyextrude4/prexform_scalex")` ƒ`ch("../../side_construct/polyextrude4/prexform_scaley")` ƒ`ch("../../side_construct/polyextrude4/prexform_scalez")` · `prexform_shear` = ƒ`ch("../../side_construct/polyextrude4/prexform_shear1")` ƒ`ch("../../side_construct/polyextrude4/prexform_shear2")` ƒ`ch("../../side_construct/polyextrude4/prexform_shear3")` · `outputfront` = ƒ`ch("../../side_construct/polyextrude4/outputfront")` · `outputfrontgrp` = ƒ`ch("../../side_construct/polyextrude4/outputfrontgrp")` · `frontgrp` = ƒ`chs("../../side_construct/polyextrude4/frontgrp")` · `outputback` = ƒ`ch("../../side_construct/polyextrude4/outputback")` · `outputbackgrp` = ƒ`ch("../../side_construct/polyextrude4/outputbackgrp")` · `backgrp` = ƒ`chs("../../side_construct/polyextrude4/backgrp")` · `outputside` = ƒ`ch("../../side_construct/polyextrude4/outputside")` · `outputsidegrp` = ƒ`ch("../../side_construct/polyextrude4/outputsidegrp")` · `sidegrp` = ƒ`chs("../../side_construct/polyextrude4/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../../side_construct/polyextrude4/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../../side_construct/polyextrude4/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../../side_construct/polyextrude4/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../../side_construct/polyextrude4/backseamgrp")` · `preservegroups` = ƒ`ch("../../side_construct/polyextrude4/preservegroups")` · `limitinset` = ƒ`ch("../../side_construct/polyextrude4/limitinset")` · `commonlimit` = ƒ`ch("../../side_construct/polyextrude4/commonlimit")` · `addvertexnomrals` = ƒ`ch("../../side_construct/polyextrude4/addvertexnomrals")` · `cuspangle` = ƒ`ch("../../side_construct/polyextrude4/cuspangle")` · `cuspfront` = ƒ`ch("../../side_construct/polyextrude4/cuspfront")` · `cuspback` = ƒ`ch("../../side_construct/polyextrude4/cuspback")` · `genuvs` = ƒ`ch("../../side_construct/polyextrude4/genuvs")` · `uvstyle` = ƒ`ch("../../side_construct/polyextrude4/uvstyle")` · `uvscaling` = ƒ`ch("../../side_construct/polyextrude4/uvscaling")` · `frontmagnitude` = ƒ`ch("../../side_construct/polyextrude4/frontmagnitude")` · `backmagnitude` = ƒ`ch("../../side_construct/polyextrude4/backmagnitude")` · `frontstiffness` = ƒ`ch("../../side_construct/polyextrude4/frontstiffness")` · `backstiffness` = ƒ`ch("../../side_construct/polyextrude4/backstiffness")` · `interpolation` = ƒ`ch("../../side_construct/polyextrude4/interpolation")` · `spacing` = ƒ`ch("../../side_construct/polyextrude4/spacing")` · `reversespinedirection` = ƒ`ch("../../side_construct/polyextrude4/reversespinedirection")` · `axialrotation` = ƒ`ch("../../side_construct/polyextrude4/axialrotation")` · `frontblend` = ƒ`ch("../../side_construct/polyextrude4/frontblend")` · `backblend` = ƒ`ch("../../side_construct/polyextrude4/backblend")` · `thicknessscale` = ƒ`ch("../../side_construct/polyextrude4/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../../side_construct/polyextrude4/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../../side_construct/polyextrude4/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../../side_construct/polyextrude4/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../../side_construct/polyextrude4/usetwistattrib")` · `twistattrib` = ƒ`chs("../../side_construct/polyextrude4/twistattrib")` · `usetwistramp` = ƒ`ch("../../side_construct/polyextrude4/usetwistramp")` · `twistscale` = ƒ`ch("../../side_construct/polyextrude4/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalxattrib")` · `localxattrib` = ƒ`chs("../../side_construct/polyextrude4/localxattrib")` · `uselocalzattirb` = ƒ`ch("../../side_construct/polyextrude4/uselocalzattirb")` · `localzattirb` = ƒ`chs("../../side_construct/polyextrude4/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../../side_construct/polyextrude4/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../../side_construct/polyextrude4/twistramp1pos")` · `twistramp1value` = ƒ`ch("../../side_construct/polyextrude4/twistramp1value")` · `twistramp1interp` = ƒ`ch("../../side_construct/polyextrude4/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../../side_construct/polyextrude4/twistramp2pos")` · `twistramp2value` = ƒ`ch("../../side_construct/polyextrude4/twistramp2value")` · `twistramp2interp` = ƒ`ch("../../side_construct/polyextrude4/twistramp2interp")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- comment: Referenced from polyextrude5
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../../side_construct/polyextrude5/group")` · `splittype` = ƒ`ch("../../side_construct/polyextrude5/splittype")` · `usesplitgroup` = ƒ`ch("../../side_construct/polyextrude5/usesplitgroup")` · `splitgroup` = ƒ`chs("../../side_construct/polyextrude5/splitgroup")` · `extrusionmode` = ƒ`ch("../../side_construct/polyextrude5/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../../side_construct/polyextrude5/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../../side_construct/polyextrude5/ptnormalattrib")` · `dist` = ƒ`ch("../../side_construct/polyextrude5/dist")` · `inset` = ƒ`ch("../../side_construct/polyextrude5/inset")` · `twist` = ƒ`ch("../../side_construct/polyextrude5/twist")` · `divs` = ƒ`ch("../../side_construct/polyextrude5/divs")` · `spinetype` = ƒ`ch("../../side_construct/polyextrude5/spinetype")` · `xformfront` = ƒ`ch("../../side_construct/polyextrude5/xformfront")` · `xformspace` = ƒ`ch("../../side_construct/polyextrude5/xformspace")` · `rst` = ƒ`ch("../../side_construct/polyextrude5/rst")` · `xyz` = ƒ`ch("../../side_construct/polyextrude5/xyz")` · `translate` = ƒ`ch("../../side_construct/polyextrude5/translatex")` ƒ`ch("../../side_construct/polyextrude5/translatey")` ƒ`ch("../../side_construct/polyextrude5/translatez")` · `rotate` = ƒ`ch("../../side_construct/polyextrude5/rotatex")` ƒ`ch("../../side_construct/polyextrude5/rotatey")` ƒ`ch("../../side_construct/polyextrude5/rotatez")` · `scale` = ƒ`ch("../../side_construct/polyextrude5/scalex")` ƒ`ch("../../side_construct/polyextrude5/scaley")` ƒ`ch("../../side_construct/polyextrude5/scalez")` · `shear` = ƒ`ch("../../side_construct/polyextrude5/shear1")` ƒ`ch("../../side_construct/polyextrude5/shear2")` ƒ`ch("../../side_construct/polyextrude5/shear3")` · `pivot` = ƒ`ch("../../side_construct/polyextrude5/pivotx")` ƒ`ch("../../side_construct/polyextrude5/pivoty")` ƒ`ch("../../side_construct/polyextrude5/pivotz")` · `pivotrotate` = ƒ`ch("../../side_construct/polyextrude5/pivotrotatex")` ƒ`ch("../../side_construct/polyextrude5/pivotrotatey")` ƒ`ch("../../side_construct/polyextrude5/pivotrotatez")` · `prexform_rst` = ƒ`ch("../../side_construct/polyextrude5/prexform_rst")` · `prexform_xyz` = ƒ`ch("../../side_construct/polyextrude5/prexform_xyz")` · `prexform_translate` = ƒ`ch("../../side_construct/polyextrude5/prexform_translatex")` ƒ`ch("../../side_construct/polyextrude5/prexform_translatey")` ƒ`ch("../../side_construct/polyextrude5/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../../side_construct/polyextrude5/prexform_rotatex")` ƒ`ch("../../side_construct/polyextrude5/prexform_rotatey")` ƒ`ch("../../side_construct/polyextrude5/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../../side_construct/polyextrude5/prexform_scalex")` ƒ`ch("../../side_construct/polyextrude5/prexform_scaley")` ƒ`ch("../../side_construct/polyextrude5/prexform_scalez")` · `prexform_shear` = ƒ`ch("../../side_construct/polyextrude5/prexform_shear1")` ƒ`ch("../../side_construct/polyextrude5/prexform_shear2")` ƒ`ch("../../side_construct/polyextrude5/prexform_shear3")` · `outputfront` = ƒ`ch("../../side_construct/polyextrude5/outputfront")` · `outputfrontgrp` = ƒ`ch("../../side_construct/polyextrude5/outputfrontgrp")` · `frontgrp` = ƒ`chs("../../side_construct/polyextrude5/frontgrp")` · `outputback` = ƒ`ch("../../side_construct/polyextrude5/outputback")` · `outputbackgrp` = ƒ`ch("../../side_construct/polyextrude5/outputbackgrp")` · `backgrp` = ƒ`chs("../../side_construct/polyextrude5/backgrp")` · `outputside` = ƒ`ch("../../side_construct/polyextrude5/outputside")` · `outputsidegrp` = ƒ`ch("../../side_construct/polyextrude5/outputsidegrp")` · `sidegrp` = ƒ`chs("../../side_construct/polyextrude5/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../../side_construct/polyextrude5/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../../side_construct/polyextrude5/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../../side_construct/polyextrude5/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../../side_construct/polyextrude5/backseamgrp")` · `preservegroups` = ƒ`ch("../../side_construct/polyextrude5/preservegroups")` · `limitinset` = ƒ`ch("../../side_construct/polyextrude5/limitinset")` · `commonlimit` = ƒ`ch("../../side_construct/polyextrude5/commonlimit")` · `addvertexnomrals` = ƒ`ch("../../side_construct/polyextrude5/addvertexnomrals")` · `cuspangle` = ƒ`ch("../../side_construct/polyextrude5/cuspangle")` · `cuspfront` = ƒ`ch("../../side_construct/polyextrude5/cuspfront")` · `cuspback` = ƒ`ch("../../side_construct/polyextrude5/cuspback")` · `genuvs` = ƒ`ch("../../side_construct/polyextrude5/genuvs")` · `uvstyle` = ƒ`ch("../../side_construct/polyextrude5/uvstyle")` · `uvscaling` = ƒ`ch("../../side_construct/polyextrude5/uvscaling")` · `frontmagnitude` = ƒ`ch("../../side_construct/polyextrude5/frontmagnitude")` · `backmagnitude` = ƒ`ch("../../side_construct/polyextrude5/backmagnitude")` · `frontstiffness` = ƒ`ch("../../side_construct/polyextrude5/frontstiffness")` · `backstiffness` = ƒ`ch("../../side_construct/polyextrude5/backstiffness")` · `interpolation` = ƒ`ch("../../side_construct/polyextrude5/interpolation")` · `spacing` = ƒ`ch("../../side_construct/polyextrude5/spacing")` · `reversespinedirection` = ƒ`ch("../../side_construct/polyextrude5/reversespinedirection")` · `axialrotation` = ƒ`ch("../../side_construct/polyextrude5/axialrotation")` · `frontblend` = ƒ`ch("../../side_construct/polyextrude5/frontblend")` · `backblend` = ƒ`ch("../../side_construct/polyextrude5/backblend")` · `thicknessscale` = ƒ`ch("../../side_construct/polyextrude5/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../../side_construct/polyextrude5/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../../side_construct/polyextrude5/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../../side_construct/polyextrude5/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../../side_construct/polyextrude5/usetwistattrib")` · `twistattrib` = ƒ`chs("../../side_construct/polyextrude5/twistattrib")` · `usetwistramp` = ƒ`ch("../../side_construct/polyextrude5/usetwistramp")` · `twistscale` = ƒ`ch("../../side_construct/polyextrude5/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalxattrib")` · `localxattrib` = ƒ`chs("../../side_construct/polyextrude5/localxattrib")` · `uselocalzattirb` = ƒ`ch("../../side_construct/polyextrude5/uselocalzattirb")` · `localzattirb` = ƒ`chs("../../side_construct/polyextrude5/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../../side_construct/polyextrude5/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../../side_construct/polyextrude5/twistramp1pos")` · `twistramp1value` = ƒ`ch("../../side_construct/polyextrude5/twistramp1value")` · `twistramp1interp` = ƒ`ch("../../side_construct/polyextrude5/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../../side_construct/polyextrude5/twistramp2pos")` · `twistramp2value` = ƒ`ch("../../side_construct/polyextrude5/twistramp2value")` · `twistramp2interp` = ƒ`ch("../../side_construct/polyextrude5/twistramp2interp")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/edit2` — `edit`
- inputs: 0 ← `curve4`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 3-4 · `grouptype` = "points" · `t` = 0.99999997578561306 0 0 · `s` = 1 1 1 · `p` = 0.02500000037252903 5.75 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- comment: Referenced from polyextrude4
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../../side_construct/polyextrude4/group")` · `splittype` = ƒ`ch("../../side_construct/polyextrude4/splittype")` · `usesplitgroup` = ƒ`ch("../../side_construct/polyextrude4/usesplitgroup")` · `splitgroup` = ƒ`chs("../../side_construct/polyextrude4/splitgroup")` · `extrusionmode` = ƒ`ch("../../side_construct/polyextrude4/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../../side_construct/polyextrude4/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../../side_construct/polyextrude4/ptnormalattrib")` · `dist` = ƒ`ch("../../side_construct/polyextrude4/dist")` · `inset` = ƒ`ch("../../side_construct/polyextrude4/inset")` · `twist` = ƒ`ch("../../side_construct/polyextrude4/twist")` · `divs` = ƒ`ch("../../side_construct/polyextrude4/divs")` · `spinetype` = ƒ`ch("../../side_construct/polyextrude4/spinetype")` · `xformfront` = ƒ`ch("../../side_construct/polyextrude4/xformfront")` · `xformspace` = ƒ`ch("../../side_construct/polyextrude4/xformspace")` · `rst` = ƒ`ch("../../side_construct/polyextrude4/rst")` · `xyz` = ƒ`ch("../../side_construct/polyextrude4/xyz")` · `translate` = ƒ`ch("../../side_construct/polyextrude4/translatex")` ƒ`ch("../../side_construct/polyextrude4/translatey")` ƒ`ch("../../side_construct/polyextrude4/translatez")` · `rotate` = ƒ`ch("../../side_construct/polyextrude4/rotatex")` ƒ`ch("../../side_construct/polyextrude4/rotatey")` ƒ`ch("../../side_construct/polyextrude4/rotatez")` · `scale` = ƒ`ch("../../side_construct/polyextrude4/scalex")` ƒ`ch("../../side_construct/polyextrude4/scaley")` ƒ`ch("../../side_construct/polyextrude4/scalez")` · `shear` = ƒ`ch("../../side_construct/polyextrude4/shear1")` ƒ`ch("../../side_construct/polyextrude4/shear2")` ƒ`ch("../../side_construct/polyextrude4/shear3")` · `pivot` = ƒ`ch("../../side_construct/polyextrude4/pivotx")` ƒ`ch("../../side_construct/polyextrude4/pivoty")` ƒ`ch("../../side_construct/polyextrude4/pivotz")` · `pivotrotate` = ƒ`ch("../../side_construct/polyextrude4/pivotrotatex")` ƒ`ch("../../side_construct/polyextrude4/pivotrotatey")` ƒ`ch("../../side_construct/polyextrude4/pivotrotatez")` · `prexform_rst` = ƒ`ch("../../side_construct/polyextrude4/prexform_rst")` · `prexform_xyz` = ƒ`ch("../../side_construct/polyextrude4/prexform_xyz")` · `prexform_translate` = ƒ`ch("../../side_construct/polyextrude4/prexform_translatex")` ƒ`ch("../../side_construct/polyextrude4/prexform_translatey")` ƒ`ch("../../side_construct/polyextrude4/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../../side_construct/polyextrude4/prexform_rotatex")` ƒ`ch("../../side_construct/polyextrude4/prexform_rotatey")` ƒ`ch("../../side_construct/polyextrude4/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../../side_construct/polyextrude4/prexform_scalex")` ƒ`ch("../../side_construct/polyextrude4/prexform_scaley")` ƒ`ch("../../side_construct/polyextrude4/prexform_scalez")` · `prexform_shear` = ƒ`ch("../../side_construct/polyextrude4/prexform_shear1")` ƒ`ch("../../side_construct/polyextrude4/prexform_shear2")` ƒ`ch("../../side_construct/polyextrude4/prexform_shear3")` · `outputfront` = ƒ`ch("../../side_construct/polyextrude4/outputfront")` · `outputfrontgrp` = ƒ`ch("../../side_construct/polyextrude4/outputfrontgrp")` · `frontgrp` = ƒ`chs("../../side_construct/polyextrude4/frontgrp")` · `outputback` = ƒ`ch("../../side_construct/polyextrude4/outputback")` · `outputbackgrp` = ƒ`ch("../../side_construct/polyextrude4/outputbackgrp")` · `backgrp` = ƒ`chs("../../side_construct/polyextrude4/backgrp")` · `outputside` = ƒ`ch("../../side_construct/polyextrude4/outputside")` · `outputsidegrp` = ƒ`ch("../../side_construct/polyextrude4/outputsidegrp")` · `sidegrp` = ƒ`chs("../../side_construct/polyextrude4/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../../side_construct/polyextrude4/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../../side_construct/polyextrude4/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../../side_construct/polyextrude4/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../../side_construct/polyextrude4/backseamgrp")` · `preservegroups` = ƒ`ch("../../side_construct/polyextrude4/preservegroups")` · `limitinset` = ƒ`ch("../../side_construct/polyextrude4/limitinset")` · `commonlimit` = ƒ`ch("../../side_construct/polyextrude4/commonlimit")` · `addvertexnomrals` = ƒ`ch("../../side_construct/polyextrude4/addvertexnomrals")` · `cuspangle` = ƒ`ch("../../side_construct/polyextrude4/cuspangle")` · `cuspfront` = ƒ`ch("../../side_construct/polyextrude4/cuspfront")` · `cuspback` = ƒ`ch("../../side_construct/polyextrude4/cuspback")` · `genuvs` = ƒ`ch("../../side_construct/polyextrude4/genuvs")` · `uvstyle` = ƒ`ch("../../side_construct/polyextrude4/uvstyle")` · `uvscaling` = ƒ`ch("../../side_construct/polyextrude4/uvscaling")` · `frontmagnitude` = ƒ`ch("../../side_construct/polyextrude4/frontmagnitude")` · `backmagnitude` = ƒ`ch("../../side_construct/polyextrude4/backmagnitude")` · `frontstiffness` = ƒ`ch("../../side_construct/polyextrude4/frontstiffness")` · `backstiffness` = ƒ`ch("../../side_construct/polyextrude4/backstiffness")` · `interpolation` = ƒ`ch("../../side_construct/polyextrude4/interpolation")` · `spacing` = ƒ`ch("../../side_construct/polyextrude4/spacing")` · `reversespinedirection` = ƒ`ch("../../side_construct/polyextrude4/reversespinedirection")` · `axialrotation` = ƒ`ch("../../side_construct/polyextrude4/axialrotation")` · `frontblend` = ƒ`ch("../../side_construct/polyextrude4/frontblend")` · `backblend` = ƒ`ch("../../side_construct/polyextrude4/backblend")` · `thicknessscale` = ƒ`ch("../../side_construct/polyextrude4/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../../side_construct/polyextrude4/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../../side_construct/polyextrude4/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../../side_construct/polyextrude4/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../../side_construct/polyextrude4/usetwistattrib")` · `twistattrib` = ƒ`chs("../../side_construct/polyextrude4/twistattrib")` · `usetwistramp` = ƒ`ch("../../side_construct/polyextrude4/usetwistramp")` · `twistscale` = ƒ`ch("../../side_construct/polyextrude4/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalxattrib")` · `localxattrib` = ƒ`chs("../../side_construct/polyextrude4/localxattrib")` · `uselocalzattirb` = ƒ`ch("../../side_construct/polyextrude4/uselocalzattirb")` · `localzattirb` = ƒ`chs("../../side_construct/polyextrude4/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../../side_construct/polyextrude4/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../../side_construct/polyextrude4/twistramp1pos")` · `twistramp1value` = ƒ`ch("../../side_construct/polyextrude4/twistramp1value")` · `twistramp1interp` = ƒ`ch("../../side_construct/polyextrude4/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../../side_construct/polyextrude4/twistramp2pos")` · `twistramp2value` = ƒ`ch("../../side_construct/polyextrude4/twistramp2value")` · `twistramp2interp` = ƒ`ch("../../side_construct/polyextrude4/twistramp2interp")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/edit4` — `edit`
- inputs: 0 ← `polyextrude12`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "7 13" · `grouptype` = "points" · `t` = 0.05000007152557373 0.050000190734863281 0 · `s` = 1 1 1 · `p` = 1.6749999523162842 5.0250000953674316 0.05000000074505806 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- comment: Referenced from polyextrude5
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../../side_construct/polyextrude5/group")` · `splittype` = ƒ`ch("../../side_construct/polyextrude5/splittype")` · `usesplitgroup` = ƒ`ch("../../side_construct/polyextrude5/usesplitgroup")` · `splitgroup` = ƒ`chs("../../side_construct/polyextrude5/splitgroup")` · `extrusionmode` = ƒ`ch("../../side_construct/polyextrude5/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../../side_construct/polyextrude5/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../../side_construct/polyextrude5/ptnormalattrib")` · `dist` = ƒ`ch("../../side_construct/polyextrude5/dist")` · `inset` = ƒ`ch("../../side_construct/polyextrude5/inset")` · `twist` = ƒ`ch("../../side_construct/polyextrude5/twist")` · `divs` = ƒ`ch("../../side_construct/polyextrude5/divs")` · `spinetype` = ƒ`ch("../../side_construct/polyextrude5/spinetype")` · `xformfront` = ƒ`ch("../../side_construct/polyextrude5/xformfront")` · `xformspace` = ƒ`ch("../../side_construct/polyextrude5/xformspace")` · `rst` = ƒ`ch("../../side_construct/polyextrude5/rst")` · `xyz` = ƒ`ch("../../side_construct/polyextrude5/xyz")` · `translate` = ƒ`ch("../../side_construct/polyextrude5/translatex")` ƒ`ch("../../side_construct/polyextrude5/translatey")` ƒ`ch("../../side_construct/polyextrude5/translatez")` · `rotate` = ƒ`ch("../../side_construct/polyextrude5/rotatex")` ƒ`ch("../../side_construct/polyextrude5/rotatey")` ƒ`ch("../../side_construct/polyextrude5/rotatez")` · `scale` = ƒ`ch("../../side_construct/polyextrude5/scalex")` ƒ`ch("../../side_construct/polyextrude5/scaley")` ƒ`ch("../../side_construct/polyextrude5/scalez")` · `shear` = ƒ`ch("../../side_construct/polyextrude5/shear1")` ƒ`ch("../../side_construct/polyextrude5/shear2")` ƒ`ch("../../side_construct/polyextrude5/shear3")` · `pivot` = ƒ`ch("../../side_construct/polyextrude5/pivotx")` ƒ`ch("../../side_construct/polyextrude5/pivoty")` ƒ`ch("../../side_construct/polyextrude5/pivotz")` · `pivotrotate` = ƒ`ch("../../side_construct/polyextrude5/pivotrotatex")` ƒ`ch("../../side_construct/polyextrude5/pivotrotatey")` ƒ`ch("../../side_construct/polyextrude5/pivotrotatez")` · `prexform_rst` = ƒ`ch("../../side_construct/polyextrude5/prexform_rst")` · `prexform_xyz` = ƒ`ch("../../side_construct/polyextrude5/prexform_xyz")` · `prexform_translate` = ƒ`ch("../../side_construct/polyextrude5/prexform_translatex")` ƒ`ch("../../side_construct/polyextrude5/prexform_translatey")` ƒ`ch("../../side_construct/polyextrude5/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../../side_construct/polyextrude5/prexform_rotatex")` ƒ`ch("../../side_construct/polyextrude5/prexform_rotatey")` ƒ`ch("../../side_construct/polyextrude5/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../../side_construct/polyextrude5/prexform_scalex")` ƒ`ch("../../side_construct/polyextrude5/prexform_scaley")` ƒ`ch("../../side_construct/polyextrude5/prexform_scalez")` · `prexform_shear` = ƒ`ch("../../side_construct/polyextrude5/prexform_shear1")` ƒ`ch("../../side_construct/polyextrude5/prexform_shear2")` ƒ`ch("../../side_construct/polyextrude5/prexform_shear3")` · `outputfront` = ƒ`ch("../../side_construct/polyextrude5/outputfront")` · `outputfrontgrp` = ƒ`ch("../../side_construct/polyextrude5/outputfrontgrp")` · `frontgrp` = ƒ`chs("../../side_construct/polyextrude5/frontgrp")` · `outputback` = ƒ`ch("../../side_construct/polyextrude5/outputback")` · `outputbackgrp` = ƒ`ch("../../side_construct/polyextrude5/outputbackgrp")` · `backgrp` = ƒ`chs("../../side_construct/polyextrude5/backgrp")` · `outputside` = ƒ`ch("../../side_construct/polyextrude5/outputside")` · `outputsidegrp` = ƒ`ch("../../side_construct/polyextrude5/outputsidegrp")` · `sidegrp` = ƒ`chs("../../side_construct/polyextrude5/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../../side_construct/polyextrude5/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../../side_construct/polyextrude5/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../../side_construct/polyextrude5/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../../side_construct/polyextrude5/backseamgrp")` · `preservegroups` = ƒ`ch("../../side_construct/polyextrude5/preservegroups")` · `limitinset` = ƒ`ch("../../side_construct/polyextrude5/limitinset")` · `commonlimit` = ƒ`ch("../../side_construct/polyextrude5/commonlimit")` · `addvertexnomrals` = ƒ`ch("../../side_construct/polyextrude5/addvertexnomrals")` · `cuspangle` = ƒ`ch("../../side_construct/polyextrude5/cuspangle")` · `cuspfront` = ƒ`ch("../../side_construct/polyextrude5/cuspfront")` · `cuspback` = ƒ`ch("../../side_construct/polyextrude5/cuspback")` · `genuvs` = ƒ`ch("../../side_construct/polyextrude5/genuvs")` · `uvstyle` = ƒ`ch("../../side_construct/polyextrude5/uvstyle")` · `uvscaling` = ƒ`ch("../../side_construct/polyextrude5/uvscaling")` · `frontmagnitude` = ƒ`ch("../../side_construct/polyextrude5/frontmagnitude")` · `backmagnitude` = ƒ`ch("../../side_construct/polyextrude5/backmagnitude")` · `frontstiffness` = ƒ`ch("../../side_construct/polyextrude5/frontstiffness")` · `backstiffness` = ƒ`ch("../../side_construct/polyextrude5/backstiffness")` · `interpolation` = ƒ`ch("../../side_construct/polyextrude5/interpolation")` · `spacing` = ƒ`ch("../../side_construct/polyextrude5/spacing")` · `reversespinedirection` = ƒ`ch("../../side_construct/polyextrude5/reversespinedirection")` · `axialrotation` = ƒ`ch("../../side_construct/polyextrude5/axialrotation")` · `frontblend` = ƒ`ch("../../side_construct/polyextrude5/frontblend")` · `backblend` = ƒ`ch("../../side_construct/polyextrude5/backblend")` · `thicknessscale` = ƒ`ch("../../side_construct/polyextrude5/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../../side_construct/polyextrude5/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../../side_construct/polyextrude5/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../../side_construct/polyextrude5/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../../side_construct/polyextrude5/usetwistattrib")` · `twistattrib` = ƒ`chs("../../side_construct/polyextrude5/twistattrib")` · `usetwistramp` = ƒ`ch("../../side_construct/polyextrude5/usetwistramp")` · `twistscale` = ƒ`ch("../../side_construct/polyextrude5/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalxattrib")` · `localxattrib` = ƒ`chs("../../side_construct/polyextrude5/localxattrib")` · `uselocalzattirb` = ƒ`ch("../../side_construct/polyextrude5/uselocalzattirb")` · `localzattirb` = ƒ`chs("../../side_construct/polyextrude5/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../../side_construct/polyextrude5/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../../side_construct/polyextrude5/twistramp1pos")` · `twistramp1value` = ƒ`ch("../../side_construct/polyextrude5/twistramp1value")` · `twistramp1interp` = ƒ`ch("../../side_construct/polyextrude5/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../../side_construct/polyextrude5/twistramp2pos")` · `twistramp2value` = ƒ`ch("../../side_construct/polyextrude5/twistramp2value")` · `twistramp2interp` = ƒ`ch("../../side_construct/polyextrude5/twistramp2interp")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/merge7` — `merge`
- inputs: 0 ← `polyextrude8`; 1 ← `polyextrude13`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/edit3` — `edit`
- inputs: 0 ← `curve2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 3" · `grouptype` = "points" · `t` = 0 0.025000095367431641 0 · `s` = 1 1 1 · `p` = 2.5 5 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/reverse1` — `reverse`
- inputs: 0 ← `edit3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- comment: Referenced from polyextrude4
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../../side_construct/polyextrude4/group")` · `splittype` = ƒ`ch("../../side_construct/polyextrude4/splittype")` · `usesplitgroup` = ƒ`ch("../../side_construct/polyextrude4/usesplitgroup")` · `splitgroup` = ƒ`chs("../../side_construct/polyextrude4/splitgroup")` · `extrusionmode` = ƒ`ch("../../side_construct/polyextrude4/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../../side_construct/polyextrude4/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../../side_construct/polyextrude4/ptnormalattrib")` · `dist` = ƒ`ch("../../side_construct/polyextrude4/dist")` · `inset` = ƒ`ch("../../side_construct/polyextrude4/inset")` · `twist` = ƒ`ch("../../side_construct/polyextrude4/twist")` · `divs` = ƒ`ch("../../side_construct/polyextrude4/divs")` · `spinetype` = ƒ`ch("../../side_construct/polyextrude4/spinetype")` · `xformfront` = ƒ`ch("../../side_construct/polyextrude4/xformfront")` · `xformspace` = ƒ`ch("../../side_construct/polyextrude4/xformspace")` · `rst` = ƒ`ch("../../side_construct/polyextrude4/rst")` · `xyz` = ƒ`ch("../../side_construct/polyextrude4/xyz")` · `translate` = ƒ`ch("../../side_construct/polyextrude4/translatex")` ƒ`ch("../../side_construct/polyextrude4/translatey")` ƒ`ch("../../side_construct/polyextrude4/translatez")` · `rotate` = ƒ`ch("../../side_construct/polyextrude4/rotatex")` ƒ`ch("../../side_construct/polyextrude4/rotatey")` ƒ`ch("../../side_construct/polyextrude4/rotatez")` · `scale` = ƒ`ch("../../side_construct/polyextrude4/scalex")` ƒ`ch("../../side_construct/polyextrude4/scaley")` ƒ`ch("../../side_construct/polyextrude4/scalez")` · `shear` = ƒ`ch("../../side_construct/polyextrude4/shear1")` ƒ`ch("../../side_construct/polyextrude4/shear2")` ƒ`ch("../../side_construct/polyextrude4/shear3")` · `pivot` = ƒ`ch("../../side_construct/polyextrude4/pivotx")` ƒ`ch("../../side_construct/polyextrude4/pivoty")` ƒ`ch("../../side_construct/polyextrude4/pivotz")` · `pivotrotate` = ƒ`ch("../../side_construct/polyextrude4/pivotrotatex")` ƒ`ch("../../side_construct/polyextrude4/pivotrotatey")` ƒ`ch("../../side_construct/polyextrude4/pivotrotatez")` · `prexform_rst` = ƒ`ch("../../side_construct/polyextrude4/prexform_rst")` · `prexform_xyz` = ƒ`ch("../../side_construct/polyextrude4/prexform_xyz")` · `prexform_translate` = ƒ`ch("../../side_construct/polyextrude4/prexform_translatex")` ƒ`ch("../../side_construct/polyextrude4/prexform_translatey")` ƒ`ch("../../side_construct/polyextrude4/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../../side_construct/polyextrude4/prexform_rotatex")` ƒ`ch("../../side_construct/polyextrude4/prexform_rotatey")` ƒ`ch("../../side_construct/polyextrude4/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../../side_construct/polyextrude4/prexform_scalex")` ƒ`ch("../../side_construct/polyextrude4/prexform_scaley")` ƒ`ch("../../side_construct/polyextrude4/prexform_scalez")` · `prexform_shear` = ƒ`ch("../../side_construct/polyextrude4/prexform_shear1")` ƒ`ch("../../side_construct/polyextrude4/prexform_shear2")` ƒ`ch("../../side_construct/polyextrude4/prexform_shear3")` · `outputfront` = ƒ`ch("../../side_construct/polyextrude4/outputfront")` · `outputfrontgrp` = ƒ`ch("../../side_construct/polyextrude4/outputfrontgrp")` · `frontgrp` = ƒ`chs("../../side_construct/polyextrude4/frontgrp")` · `outputback` = ƒ`ch("../../side_construct/polyextrude4/outputback")` · `outputbackgrp` = ƒ`ch("../../side_construct/polyextrude4/outputbackgrp")` · `backgrp` = ƒ`chs("../../side_construct/polyextrude4/backgrp")` · `outputside` = ƒ`ch("../../side_construct/polyextrude4/outputside")` · `outputsidegrp` = ƒ`ch("../../side_construct/polyextrude4/outputsidegrp")` · `sidegrp` = ƒ`chs("../../side_construct/polyextrude4/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../../side_construct/polyextrude4/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../../side_construct/polyextrude4/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../../side_construct/polyextrude4/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../../side_construct/polyextrude4/backseamgrp")` · `preservegroups` = ƒ`ch("../../side_construct/polyextrude4/preservegroups")` · `limitinset` = ƒ`ch("../../side_construct/polyextrude4/limitinset")` · `commonlimit` = ƒ`ch("../../side_construct/polyextrude4/commonlimit")` · `addvertexnomrals` = ƒ`ch("../../side_construct/polyextrude4/addvertexnomrals")` · `cuspangle` = ƒ`ch("../../side_construct/polyextrude4/cuspangle")` · `cuspfront` = ƒ`ch("../../side_construct/polyextrude4/cuspfront")` · `cuspback` = ƒ`ch("../../side_construct/polyextrude4/cuspback")` · `genuvs` = ƒ`ch("../../side_construct/polyextrude4/genuvs")` · `uvstyle` = ƒ`ch("../../side_construct/polyextrude4/uvstyle")` · `uvscaling` = ƒ`ch("../../side_construct/polyextrude4/uvscaling")` · `frontmagnitude` = ƒ`ch("../../side_construct/polyextrude4/frontmagnitude")` · `backmagnitude` = ƒ`ch("../../side_construct/polyextrude4/backmagnitude")` · `frontstiffness` = ƒ`ch("../../side_construct/polyextrude4/frontstiffness")` · `backstiffness` = ƒ`ch("../../side_construct/polyextrude4/backstiffness")` · `interpolation` = ƒ`ch("../../side_construct/polyextrude4/interpolation")` · `spacing` = ƒ`ch("../../side_construct/polyextrude4/spacing")` · `reversespinedirection` = ƒ`ch("../../side_construct/polyextrude4/reversespinedirection")` · `axialrotation` = ƒ`ch("../../side_construct/polyextrude4/axialrotation")` · `frontblend` = ƒ`ch("../../side_construct/polyextrude4/frontblend")` · `backblend` = ƒ`ch("../../side_construct/polyextrude4/backblend")` · `thicknessscale` = ƒ`ch("../../side_construct/polyextrude4/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../../side_construct/polyextrude4/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../../side_construct/polyextrude4/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../../side_construct/polyextrude4/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../../side_construct/polyextrude4/usetwistattrib")` · `twistattrib` = ƒ`chs("../../side_construct/polyextrude4/twistattrib")` · `usetwistramp` = ƒ`ch("../../side_construct/polyextrude4/usetwistramp")` · `twistscale` = ƒ`ch("../../side_construct/polyextrude4/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../../side_construct/polyextrude4/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalxattrib")` · `localxattrib` = ƒ`chs("../../side_construct/polyextrude4/localxattrib")` · `uselocalzattirb` = ƒ`ch("../../side_construct/polyextrude4/uselocalzattirb")` · `localzattirb` = ƒ`chs("../../side_construct/polyextrude4/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../../side_construct/polyextrude4/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../../side_construct/polyextrude4/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../../side_construct/polyextrude4/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../../side_construct/polyextrude4/twistramp1pos")` · `twistramp1value` = ƒ`ch("../../side_construct/polyextrude4/twistramp1value")` · `twistramp1interp` = ƒ`ch("../../side_construct/polyextrude4/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../../side_construct/polyextrude4/twistramp2pos")` · `twistramp2value` = ƒ`ch("../../side_construct/polyextrude4/twistramp2value")` · `twistramp2interp` = ƒ`ch("../../side_construct/polyextrude4/twistramp2interp")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- comment: Referenced from polyextrude5
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../../side_construct/polyextrude5/group")` · `splittype` = ƒ`ch("../../side_construct/polyextrude5/splittype")` · `usesplitgroup` = ƒ`ch("../../side_construct/polyextrude5/usesplitgroup")` · `splitgroup` = ƒ`chs("../../side_construct/polyextrude5/splitgroup")` · `extrusionmode` = ƒ`ch("../../side_construct/polyextrude5/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../../side_construct/polyextrude5/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../../side_construct/polyextrude5/ptnormalattrib")` · `dist` = ƒ`ch("../../side_construct/polyextrude5/dist")` · `inset` = ƒ`ch("../../side_construct/polyextrude5/inset")` · `twist` = ƒ`ch("../../side_construct/polyextrude5/twist")` · `divs` = ƒ`ch("../../side_construct/polyextrude5/divs")` · `spinetype` = ƒ`ch("../../side_construct/polyextrude5/spinetype")` · `xformfront` = ƒ`ch("../../side_construct/polyextrude5/xformfront")` · `xformspace` = ƒ`ch("../../side_construct/polyextrude5/xformspace")` · `rst` = ƒ`ch("../../side_construct/polyextrude5/rst")` · `xyz` = ƒ`ch("../../side_construct/polyextrude5/xyz")` · `translate` = ƒ`ch("../../side_construct/polyextrude5/translatex")` ƒ`ch("../../side_construct/polyextrude5/translatey")` ƒ`ch("../../side_construct/polyextrude5/translatez")` · `rotate` = ƒ`ch("../../side_construct/polyextrude5/rotatex")` ƒ`ch("../../side_construct/polyextrude5/rotatey")` ƒ`ch("../../side_construct/polyextrude5/rotatez")` · `scale` = ƒ`ch("../../side_construct/polyextrude5/scalex")` ƒ`ch("../../side_construct/polyextrude5/scaley")` ƒ`ch("../../side_construct/polyextrude5/scalez")` · `shear` = ƒ`ch("../../side_construct/polyextrude5/shear1")` ƒ`ch("../../side_construct/polyextrude5/shear2")` ƒ`ch("../../side_construct/polyextrude5/shear3")` · `pivot` = ƒ`ch("../../side_construct/polyextrude5/pivotx")` ƒ`ch("../../side_construct/polyextrude5/pivoty")` ƒ`ch("../../side_construct/polyextrude5/pivotz")` · `pivotrotate` = ƒ`ch("../../side_construct/polyextrude5/pivotrotatex")` ƒ`ch("../../side_construct/polyextrude5/pivotrotatey")` ƒ`ch("../../side_construct/polyextrude5/pivotrotatez")` · `prexform_rst` = ƒ`ch("../../side_construct/polyextrude5/prexform_rst")` · `prexform_xyz` = ƒ`ch("../../side_construct/polyextrude5/prexform_xyz")` · `prexform_translate` = ƒ`ch("../../side_construct/polyextrude5/prexform_translatex")` ƒ`ch("../../side_construct/polyextrude5/prexform_translatey")` ƒ`ch("../../side_construct/polyextrude5/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../../side_construct/polyextrude5/prexform_rotatex")` ƒ`ch("../../side_construct/polyextrude5/prexform_rotatey")` ƒ`ch("../../side_construct/polyextrude5/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../../side_construct/polyextrude5/prexform_scalex")` ƒ`ch("../../side_construct/polyextrude5/prexform_scaley")` ƒ`ch("../../side_construct/polyextrude5/prexform_scalez")` · `prexform_shear` = ƒ`ch("../../side_construct/polyextrude5/prexform_shear1")` ƒ`ch("../../side_construct/polyextrude5/prexform_shear2")` ƒ`ch("../../side_construct/polyextrude5/prexform_shear3")` · `outputfront` = ƒ`ch("../../side_construct/polyextrude5/outputfront")` · `outputfrontgrp` = ƒ`ch("../../side_construct/polyextrude5/outputfrontgrp")` · `frontgrp` = ƒ`chs("../../side_construct/polyextrude5/frontgrp")` · `outputback` = ƒ`ch("../../side_construct/polyextrude5/outputback")` · `outputbackgrp` = ƒ`ch("../../side_construct/polyextrude5/outputbackgrp")` · `backgrp` = ƒ`chs("../../side_construct/polyextrude5/backgrp")` · `outputside` = ƒ`ch("../../side_construct/polyextrude5/outputside")` · `outputsidegrp` = ƒ`ch("../../side_construct/polyextrude5/outputsidegrp")` · `sidegrp` = ƒ`chs("../../side_construct/polyextrude5/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../../side_construct/polyextrude5/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../../side_construct/polyextrude5/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../../side_construct/polyextrude5/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../../side_construct/polyextrude5/backseamgrp")` · `preservegroups` = ƒ`ch("../../side_construct/polyextrude5/preservegroups")` · `limitinset` = ƒ`ch("../../side_construct/polyextrude5/limitinset")` · `commonlimit` = ƒ`ch("../../side_construct/polyextrude5/commonlimit")` · `addvertexnomrals` = ƒ`ch("../../side_construct/polyextrude5/addvertexnomrals")` · `cuspangle` = ƒ`ch("../../side_construct/polyextrude5/cuspangle")` · `cuspfront` = ƒ`ch("../../side_construct/polyextrude5/cuspfront")` · `cuspback` = ƒ`ch("../../side_construct/polyextrude5/cuspback")` · `genuvs` = ƒ`ch("../../side_construct/polyextrude5/genuvs")` · `uvstyle` = ƒ`ch("../../side_construct/polyextrude5/uvstyle")` · `uvscaling` = ƒ`ch("../../side_construct/polyextrude5/uvscaling")` · `frontmagnitude` = ƒ`ch("../../side_construct/polyextrude5/frontmagnitude")` · `backmagnitude` = ƒ`ch("../../side_construct/polyextrude5/backmagnitude")` · `frontstiffness` = ƒ`ch("../../side_construct/polyextrude5/frontstiffness")` · `backstiffness` = ƒ`ch("../../side_construct/polyextrude5/backstiffness")` · `interpolation` = ƒ`ch("../../side_construct/polyextrude5/interpolation")` · `spacing` = ƒ`ch("../../side_construct/polyextrude5/spacing")` · `reversespinedirection` = ƒ`ch("../../side_construct/polyextrude5/reversespinedirection")` · `axialrotation` = ƒ`ch("../../side_construct/polyextrude5/axialrotation")` · `frontblend` = ƒ`ch("../../side_construct/polyextrude5/frontblend")` · `backblend` = ƒ`ch("../../side_construct/polyextrude5/backblend")` · `thicknessscale` = ƒ`ch("../../side_construct/polyextrude5/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../../side_construct/polyextrude5/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../../side_construct/polyextrude5/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../../side_construct/polyextrude5/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../../side_construct/polyextrude5/usetwistattrib")` · `twistattrib` = ƒ`chs("../../side_construct/polyextrude5/twistattrib")` · `usetwistramp` = ƒ`ch("../../side_construct/polyextrude5/usetwistramp")` · `twistscale` = ƒ`ch("../../side_construct/polyextrude5/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../../side_construct/polyextrude5/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalxattrib")` · `localxattrib` = ƒ`chs("../../side_construct/polyextrude5/localxattrib")` · `uselocalzattirb` = ƒ`ch("../../side_construct/polyextrude5/uselocalzattirb")` · `localzattirb` = ƒ`chs("../../side_construct/polyextrude5/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../../side_construct/polyextrude5/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../../side_construct/polyextrude5/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../../side_construct/polyextrude5/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../../side_construct/polyextrude5/twistramp1pos")` · `twistramp1value` = ƒ`ch("../../side_construct/polyextrude5/twistramp1value")` · `twistramp1interp` = ƒ`ch("../../side_construct/polyextrude5/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../../side_construct/polyextrude5/twistramp2pos")` · `twistramp2value` = ƒ`ch("../../side_construct/polyextrude5/twistramp2value")` · `twistramp2interp` = ƒ`ch("../../side_construct/polyextrude5/twistramp2interp")`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/mirror2` — `mirror`
- inputs: 0 ← `merge7`
- parms: `group` = "" · `origin` = 2.5 5 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_01/merge8` — `merge` [display, render]
- inputs: 0 ← `polyextrude11`; 1 ← `mirror2`

### Network `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02` (25 nodes, context Sop)


#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1.5 · `order` = 4 · `divs` = 18 · `arc` = "openarc" · `angle` = 0 360

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 2.5 5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/fuse1` — `fuse`
- inputs: 0 ← `transform1`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.75 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/group1` — `groupcreate`
- inputs: 0 ← `polyextrude18`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 8.2498435974121094 5.25 1 · `t` = 3.6249217987060547 2.125 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/transform17` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` 0

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/fuse2` — `fuse`
- inputs: 0 ← `transform17`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude20` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.025000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude20`
- parms [defaults: consensus(n=2149)]: `group` = p18-19 · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = "p14-15 p22-23" · `dist` = 0.29999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = "p10-11 p26-27" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=2149)]: `group` = "p30-31 p6-7" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `polyextrude19`
- parms [defaults: consensus(n=160)]: `group` = "p7-6 p10-11 p14-15 p18-19 p22-23 p26-27 p30-31"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.050000000000000003 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/group2` — `groupcreate`
- inputs: 0 ← `polyextrude20`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 3.2999999999999998 3.2999999999999998 3.2999999999999998 · `t` = 2.5 5 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2149)]: `group` = group2 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.10000000000000001 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/delete3` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/group3` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 3.2999999999999998 3.2999999999999998 1.6046040058135986 · `t` = 2.5 5 -0.84769797325134277 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/delete2` — `delete`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = -0.050000000000000003 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateDoorTrim/top_trim_02/merge1` — `merge` [display, render]
- inputs: 0 ← `polyextrude14`; 1 ← `polyextrude4`

### Network `/CL_CreateModule_003/subnet1/CreateWallBase` (30 nodes, context Sop)

- dots: __dot1 ← blast2 0 1

#### `/CL_CreateModule_003/subnet1/CreateWallBase/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 5 5 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CL_CreateModule_003/subnet1/CreateWallBase/knife3` — `knife`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 6.25 0 · `dir` = 0 1 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/knife6` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 5 0 · `dir` = 0 1 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/knife4` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 3.5 6.25 0 · `dir` = 1 0 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 6.5 6.25 -0.10000000149011612 · `dir` = 1 0 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2149)]: `group` = 3 · `dist` = 2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/blast2` — `blast`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=1024)]: `group` = 9 · `negate` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1.5 · `order` = 4 · `divs` = 18 · `arc` = "openarc" · `angle` = 0 360

#### `/CL_CreateModule_003/subnet1/CreateWallBase/transform1` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 5 5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CL_CreateModule_003/subnet1/CreateWallBase/knife7` — `knife`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 7 0 · `dir` = 0 1 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/blast1` — `blast`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1024)]: `group` = "4 10 13" · `negate` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=160)]: `group` = "p10-4 p5-14"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/reverse2` — `reverse`
- inputs: 0 ← `(__dot1)`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/blast3` — `blast`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=1024)]: `group` = 8-9 · `negate` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/reverse1` — `reverse`
- inputs: 0 ← `blast3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CL_CreateModule_003/subnet1/CreateWallBase/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -2 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/group1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 5.0746607780456543 1.6613237857818604 9.2999999523162842 · `t` = 5.1876513957977295 3.9193378686904907 -0.94999992847442627 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateWallBase/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CL_CreateModule_003/subnet1/CreateWallBase/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "p1-0 p2-1 p9-8-7" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -27.922177748604572 0 0 · `scale` = 5.4000012105002098 1 1 · `pivotxformsection` = 1 · `pivot` = -1.3999999999999999 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = p7-6-5-4-3-2 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1.2192630767822266 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/edit1` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p2-22 p23-7" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 5.9641809463500977 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "p2-22 p23-7" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.00046634674072265625 1.0358190536499023 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/merge1` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `polyextrude4`

#### `/CL_CreateModule_003/subnet1/CreateWallBase/polybridge1` — `polybridge`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p31-30 p32-31 p33-32 p34-33" · `dstgroup` = p39-38-37-36-35

#### `/CL_CreateModule_003/subnet1/CreateWallBase/switch1` — `switch`
- inputs: 0 ← `reverse2`; 1 ← `polybridge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CONTROL/opening_style")`

#### `/CL_CreateModule_003/subnet1/CreateWallBase/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/CL_CreateModule_003/subnet1/CreateWallBase/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CL_CreateModule_003/subnet1/CreateWallBase/switch2` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../../uv_layout_on")`

#### `/CL_CreateModule_003/subnet1/CreateWallBase/CL_003_gf_walls` — `groupcreate`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CL_CreateModule_003/subnet1/CreateWallBase/OUT` — `null`
- inputs: 0 ← `CL_003_gf_walls`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CL_CreateModule_003/subnet2` (2 nodes, context Sop)


#### `/CL_CreateModule_003/subnet2/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0-728 · `negate` = "off"

#### `/CL_CreateModule_003/subnet2/transform1` — `xform` [display, render]
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=3618)]: `t` = -10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/CL_CreateModule_003/subnet4` (2 nodes, context Sop)


#### `/CL_CreateModule_003/subnet4/blast1` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 0-728 · `negate` = "on"

#### `/CL_CreateModule_003/subnet4/transform2` — `xform` [display, render]
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/subnet1` (34 nodes, context Sop)


#### `/subnet1/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 3 · `cols` = 5

#### `/subnet1/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=744)]: `splitloc` = 0e3:0.797789 · `pathtype` = "quadcut"

#### `/subnet1/edit7` — `edit`
- inputs: 0 ← `polysplit18`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p15-16 p17-15 p18-17 p19-18" · `grouptype` = "edges" · `t` = 0 -0.0011054873466491699 0 · `s` = 1 1 1 · `p` = 0 -0.39889448881149292 0 · `leadislandhint` = p19-18 · `distmetric` = "surface"

#### `/subnet1/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 4e2:0.125354 · `pathtype` = "quadcut"

#### `/subnet1/edit8` — `edit`
- inputs: 0 ← `polysplit20`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p20-21 p22-20 p23-22 p24-23" · `grouptype` = "edges" · `t` = 0 0.00014160200953483582 0 · `s` = 1 1 1 · `p` = 0 -0.050141599029302597 0 · `leadislandhint` = p24-23 · `distmetric` = "surface"

#### `/subnet1/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 6e1:0.193323 · `pathtype` = "quadcut"

#### `/subnet1/edit9` — `edit`
- inputs: 0 ← `polysplit21`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p25-26 p27-25 p28-27 p29-28" · `grouptype` = "edges" · `t` = -0.0016692467033863068 0 0 · `s` = 1 1 1 · `p` = -0.048330750316381454 0 0 · `leadislandhint` = p29-28 · `distmetric` = "surface"

#### `/subnet1/polysplit22` — `polysplit::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e1:0.791347 · `pathtype` = "quadcut"

#### `/subnet1/edit10` — `edit`
- inputs: 0 ← `polysplit22`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p30-31 p32-30 p33-32 p34-33" · `grouptype` = "edges" · `t` = -0.0021632462739944458 0 0 · `s` = 1 1 1 · `p` = 0.052163243293762207 0 0 · `leadislandhint` = p34-33 · `distmetric` = "surface"

#### `/subnet1/polysplit23` — `polysplit::2.0`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e1:0.194334 · `pathtype` = "quadcut"

#### `/subnet1/edit11` — `edit`
- inputs: 0 ← `polysplit23`
- extra files (locked/stashed data?): edit11.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p35-36 p37-35 p38-37 p39-38" · `grouptype` = "edges" · `t` = -0.0014165043830871582 0 0 · `s` = 1 1 1 · `p` = 0.4514164924621582 0 0 · `leadislandhint` = p39-38 · `distmetric` = "surface"

#### `/subnet1/polysplit24` — `polysplit::2.0`
- inputs: 0 ← `edit11`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e1:0.189423 · `pathtype` = "quadcut"

#### `/subnet1/edit12` — `edit`
- inputs: 0 ← `polysplit24`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p40-41 p42-40 p43-42 p44-43" · `grouptype` = "edges" · `t` = 0.002644270658493042 0 0 · `s` = 1 1 1 · `p` = -0.45264425873756409 0 0 · `leadislandhint` = p44-43 · `distmetric` = "surface"

#### `/subnet1/polysplit25` — `polysplit::2.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=744)]: `splitloc` = 10e2:0.244301 · `pathtype` = "quadcut"

#### `/subnet1/edit13` — `edit`
- inputs: 0 ← `polysplit25`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p45-46 p47-45 p48-47 p49-48" · `grouptype` = "edges" · `t` = -0.0011398047208786011 0 0 · `s` = 1 1 1 · `p` = 0.20113979279994965 0 0 · `leadislandhint` = p49-48 · `distmetric` = "surface"

#### `/subnet1/polysplit26` — `polysplit::2.0`
- inputs: 0 ← `edit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 17e0:0.743109 · `pathtype` = "quadcut"

#### `/subnet1/edit14` — `edit`
- inputs: 0 ← `polysplit26`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-7 11 15-23 30-31 38-39" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = 23 · `distmetric` = "surface"

#### `/subnet1/blast4` — `blast`
- inputs: 0 ← `edit14`
- parms [defaults: consensus(n=1024)]: `group` = "0-7 11 15-23 30-31 38-39" · `negate` = "off"

#### `/subnet1/polysplit27` — `polysplit::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=744)]: `splitloc` = 11e0:0.931497 · `pathtype` = "quadcut"

#### `/subnet1/edit15` — `edit`
- inputs: 0 ← `polysplit27`
- extra files (locked/stashed data?): edit15.gdelta
- parms [defaults: consensus(n=786)]: `group` = p31-28-29-30 · `grouptype` = "edges" · `t` = -0.00027545168995857239 0 0 · `s` = 1 1 1 · `p` = 0.060275450348854065 -0.25 0 · `leadislandhint` = p29-30 · `distmetric` = "surface"

#### `/subnet1/polysplit28` — `polysplit::2.0`
- inputs: 0 ← `edit15`
- parms [defaults: consensus(n=744)]: `splitloc` = 17e0:0.929733 · `pathtype` = "quadcut"

#### `/subnet1/edit16` — `edit`
- inputs: 0 ← `polysplit28`
- extra files (locked/stashed data?): edit16.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p32-33-34 p35-32" · `grouptype` = "edges" · `t` = -8.1494450569152832e-05 1.5839934349060059e-05 0 · `s` = 1 1 1 · `p` = 0.19016259908676147 -0.25 0 · `leadislandhint` = p35-32 · `distmetric` = "surface"

#### `/subnet1/polysplit29` — `polysplit::2.0`
- inputs: 0 ← `edit16`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e3:0.570985 · `pathtype` = "quadcut"

#### `/subnet1/edit17` — `edit`
- inputs: 0 ← `polysplit29`
- extra files (locked/stashed data?): edit17.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p36-37-38-39 p40-36 p41-40 p42-41 p43-42 p44-43" · `grouptype` = "edges" · `t` = 0 0.00014731287956237793 0 · `s` = 1 1 1 · `p` = 0.25 -0.20014730095863342 0 · `leadislandhint` = p44-43 · `distmetric` = "surface"

#### `/subnet1/blast10` — `blast`
- inputs: 0 ← `edit17`
- parms [defaults: consensus(n=1024)]: `group` = "2-3 6-9 26-31" · `negate` = "off"

#### `/subnet1/polysplit30` — `polysplit::2.0`
- inputs: 0 ← `blast10`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e0:0.048985 · `pathtype` = "quadcut"

#### `/subnet1/edit18` — `edit`
- inputs: 0 ← `polysplit30`
- extra files (locked/stashed data?): edit18.gdelta
- parms [defaults: consensus(n=786)]: `group` = p35-34-30-31-32-33 · `grouptype` = "edges" · `t` = 0 -0.00020338594913482666 0 · `s` = 1 1 1 · `p` = 0.125 -0.20979660749435425 0 · `leadislandhint` = p32-33 · `distmetric` = "surface"

#### `/subnet1/polysplit31` — `polysplit::2.0`
- inputs: 0 ← `edit18`
- parms [defaults: consensus(n=744)]: `splitloc` = 18e2:0.052489 · `pathtype` = "quadcut"

#### `/subnet1/edit19` — `edit`
- inputs: 0 ← `polysplit31`
- extra files (locked/stashed data?): edit19.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p36-37-38-39 p40-36 p41-40" · `grouptype` = "edges" · `t` = 0 1.958012580871582e-05 0 · `s` = 1 1 1 · `p` = 0.125 -0.39001956582069397 0 · `leadislandhint` = p41-40 · `distmetric` = "surface"

#### `/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit19`
- parms [defaults: consensus(n=2149)]: `group` = "10-11 13 15-16 18 20-23 26-27" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 21-29 · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 39 · `dist` = -0.013863053172826767 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/subnet1/fuse6` — `fuse::2.0` [display, render]
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/subnet1/output0` — `output`
- inputs: 0 ← `fuse6`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
